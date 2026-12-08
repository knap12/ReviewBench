import tempfile
import unittest
from pathlib import Path
from reviewbench.core import inspect_file, score

class ReviewTests(unittest.TestCase):
    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/'sample.py').write_text('try:\n    eval("1")\nexcept:\n    pass\n')
            result = inspect_file(root, 'sample.py')
            self.assertEqual([f['rule'] for f in result['findings']], ['dynamic-execution', 'bare-except'])
            self.assertEqual(len(result['sha256']), 64)
    def test_syntax(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/'bad.py').write_text('def :')
            self.assertEqual(inspect_file(root, 'bad.py')['findings'][0]['rule'], 'syntax')
    def test_escape(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)/'workspace'; root.mkdir()
            (root.parent/'outside.py').touch()
            with self.assertRaises(ValueError):
                inspect_file(root, '../outside.py')
    def test_score(self):
        self.assertEqual(score([{'id':'a','weight':3},{'id':'b','weight':1}], {'a':True,'b':False})['percent'],75)
    def test_missing(self):
        with self.assertRaises(ValueError): score([{'id':'a','weight':1}], {})
    def test_duplicate(self):
        with self.assertRaises(ValueError): score([{'id':'a','weight':1}]*2, {'a':True})
    def test_invalid_boolean(self):
        with self.assertRaises(ValueError): score([{'id':'a','weight':1}], {'a':1})
    def test_extra(self):
        with self.assertRaises(ValueError): score([{'id':'a','weight':1}], {'a':True,'b':False})
