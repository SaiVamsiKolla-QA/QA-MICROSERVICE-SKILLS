"""Local packaging and normalizer checks; these do not evaluate agent behavior."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / '.agents/skills'
NORMALIZER = SKILLS / 'qa-zephyr-case-review/scripts/normalize.py'


class SkillPackagingTests(unittest.TestCase):
    def test_metadata_and_index(self):
        index = (SKILLS / 'INDEX.md').read_text()
        entries = list(SKILLS.glob('*/SKILL.md'))
        self.assertEqual(len(entries), 39)
        self.assertCountEqual(re.findall(r'\]\(([^/]+)/SKILL.md\)', index),
                              [entry.parent.name for entry in entries])
        policy = (SKILLS / 'ask/agents/openai.yaml').read_text()
        self.assertRegex(policy, r'(?m)^policy:\n  allow_implicit_invocation: false$')
        for entry in entries:
            with self.subTest(skill=entry.parent.name):
                text = entry.read_text()
                self.assertTrue(text.startswith('---\n'))
                metadata = text.split('---', 2)[1]
                name = re.search(r'^name:\s*(.+)$', metadata, re.M)
                self.assertIsNotNone(name)
                self.assertEqual(name.group(1).strip('\"\''), entry.parent.name)
                self.assertRegex(metadata, r'(?m)^description:\s*\S.+$')
                self.assertIn(f'({entry.parent.name}/SKILL.md)', index)

    def test_local_markdown_links(self):
        documents = [ROOT / 'README.md', ROOT / 'AGENTS.md', *SKILLS.rglob('*.md')]
        for document in documents:
            # Ignore illustrative code, which can contain Markdown-like syntax.
            text = re.sub(r'```.*?```', '', document.read_text(), flags=re.S)
            for target in re.findall(r'\]\(([^)]+)\)', text):
                if '://' in target or target.startswith(('#', '/')):
                    continue
                path = target.split('#', 1)[0]
                with self.subTest(document=str(document.relative_to(ROOT)), target=target):
                    self.assertTrue((document.parent / path).exists())

    def test_json_resources(self):
        for resource in SKILLS.rglob('*.json'):
            with self.subTest(resource=str(resource)):
                json.loads(resource.read_text())


class NormalizerTests(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.folder = Path(self.workspace.name)

    def run_normalizer(self, source, output):
        return subprocess.run(
            [sys.executable, str(NORMALIZER), str(source), str(output)],
            capture_output=True, text=True, check=False,
        )

    def test_supported_exports_preserve_source(self):
        exports = [
            ('array.json', '[{"id":"QA-1","title":"Café","extra":{"keep":true}}]'),
            ('envelope.json', '{"testCases":[{"id":"QA-1"}]}'),
            ('bom.json', '\ufeff[{"id":"QA-1"}]'),
            ('cases.csv', 'Case ID,Title,Steps\nQA-1,"quoted, title","step 1\nstep 2"\n'),
        ]
        for filename, content in exports:
            with self.subTest(filename=filename):
                source = self.folder / filename
                output = self.folder / (filename + '.normalized.json')
                raw = content.encode('utf-8')
                source.write_bytes(raw)
                result = self.run_normalizer(source, output)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(source.read_bytes(), raw)
                normalized = json.loads(output.read_text())
                self.assertEqual(normalized['sourceText'], content)
                self.assertEqual(normalized['sourceSha256'], hashlib.sha256(raw).hexdigest())
                self.assertEqual(normalized['cases'][0]['caseId'], 'QA-1')
                if filename == 'array.json':
                    self.assertEqual(normalized['cases'][0]['original']['extra'], {'keep': True})
                if filename == 'cases.csv':
                    self.assertEqual(normalized['cases'][0]['fields']['steps'], 'step 1\nstep 2')

    def test_invalid_exports_fail_without_output(self):
        invalid = [
            ('.json', '[]'), ('.json', '[{"id":"X"},{"id":"X"}]'),
            ('.json', '[{}]'), ('.json', '[{"id":1}]'), ('.json', '[42]'),
            ('.json', '{"testCases":[],"other":1}'), ('.json', '['),
            ('.csv', 'Case ID,Custom\nX,a\n'),
            ('.csv', 'Case ID,Case ID\nX,Y\n'),
            ('.csv', 'Case ID,Title\nX\n'), ('.csv', 'Case ID\nX,Y\n'),
            ('.txt', '[]'),
        ]
        for index, (extension, content) in enumerate(invalid):
            with self.subTest(index=index):
                source = self.folder / f'invalid-{index}{extension}'
                output = self.folder / f'output-{index}.json'
                source.write_text(content)
                result = self.run_normalizer(source, output)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('Normalization failed:', result.stderr)
                self.assertFalse(output.exists())
                self.assertEqual(source.read_text(), content)

    def test_existing_output_and_source_are_protected(self):
        source = self.folder / 'source.json'
        source.write_text('[{"id":"X"}]')
        existing = self.folder / 'existing.json'
        existing.write_text('KEEP')
        for target in [source, existing]:
            with self.subTest(target=target.name):
                before = target.read_bytes()
                result = self.run_normalizer(source, target)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(target.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
