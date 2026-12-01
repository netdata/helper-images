#!/usr/bin/env python3

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

from ruamel.yaml import YAML


ROOT = Path(__file__).resolve().parents[2]
WORKFLOW_GENERATORS = {
    'base-builder': 'base',
    'legacy': 'legacy',
    'package-builders': 'pkgs',
    'static-builder': 'static',
}


class ImageMatrixTests(unittest.TestCase):
    def test_buildx_receives_the_generated_platforms(self):
        yaml = YAML(typ='safe')
        for workflow_name, generator in WORKFLOW_GENERATORS.items():
            path = ROOT / '.github' / 'workflows' / f'{workflow_name}.yml'
            workflow = yaml.load(path.read_text(encoding='utf-8'))
            for job, mode, expected_field in (
                ('pr-checks', 'pr', 'platform'),
                ('publish', 'publish', 'platforms'),
            ):
                with self.subTest(workflow=workflow_name, job=job):
                    output = subprocess.check_output(
                        [sys.executable, f'.github/scripts/gen-matrix-{generator}.py', mode],
                        cwd=ROOT,
                    )
                    rows = json.loads(output)['include']
                    self.assertTrue(rows)
                    step = next(
                        step for step in workflow['jobs'][job]['steps']
                        if step.get('uses', '').startswith('docker/build-push-action@')
                    )
                    expression = step['with']['platforms']
                    field = re.fullmatch(r'\$\{\{\s*matrix\.(\w+)\s*}}', expression)
                    self.assertIsNotNone(field, expression)
                    for row in rows:
                        self.assertTrue(row[expected_field], row)
                        self.assertEqual(row.get(field[1]), row[expected_field], row)


if __name__ == '__main__':
    unittest.main()
