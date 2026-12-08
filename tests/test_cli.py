import json
import subprocess
import sys
import unittest
class CliTests(unittest.TestCase):
    def test_example(self):
        result = subprocess.run([sys.executable, '-m', 'reviewbench.cli', 'score', 'examples/rubric.json'], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)['percent'], 75)
    def test_missing_file(self):
        result = subprocess.run([sys.executable, '-m', 'reviewbench.cli', 'score', 'does-not-exist.json'], capture_output=True)
        self.assertEqual(result.returncode, 2)
