"""A count with a dot between thousands must stop the run, never be read as a fraction."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


class CsvNumberTests(unittest.TestCase):
    def check(self, script, text, readable, *extra):
        with self.subTest(script=script, text=text), tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'export.csv'
            path.write_text(text, encoding='utf-8')
            result = subprocess.run([sys.executable, '-B', SCRIPTS / script, path, *extra],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode == 0, readable, result.stdout + result.stderr)
            self.assertNotIn('Traceback', result.stderr)

    def test_reconciliation(self):
        for leads, readable in (('1,234', True), ('1.234', False)):
            self.check('cpl-reconciliation.py',
                       f'campaign,spend,leads,sql,opportunities\nA,"1.234,56","{leads}",1,1\n', readable)

    def test_demographics(self):
        for impressions, readable in (('45,123', True), ('45.123', False)):
            self.check('demographics-leak.py',
                       f'dimension,segment,impressions\nSeniority,Director,"{impressions}"\nSeniority,Entry,923\n',
                       readable, '--icp', 'director')


if __name__ == '__main__':
    unittest.main()
