import unittest
from pathlib import Path
import library

class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.files = {f: Path(f).read_text().splitlines() for f in library.FILES}
        self.record = dict(date='2026-12-26',month='2026-12',kind='New',title='Testing the daily importer',
                           section='2.4.2',paper='https://www.alphaxiv.org/abs/9912.12345',github=[],projects=[])

    def test_revision_and_replay(self):
        library.merge(self.files,[self.record])
        change = dict(self.record,kind='Replacement',paper='https://arxiv.org/abs/9912.12345v2',
                      title='Revised paper title',github=['https://github.com/example/paper'])
        for _ in range(2):
            library.merge(self.files,[change,self.record])
        rows=[r for r in library.parse(self.files)[1] if library.identity(r)=='9912.12345']
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['github'],change['github'])
        self.assertEqual(rows[0]['section'],'2.4.2')

    def test_same_paper_in_two_reports(self):
        library.merge(self.files,[self.record,dict(self.record,section='6.2.3')])
        self.assertEqual(sum(library.identity(r)=='9912.12345' for r in library.parse(self.files)[1]),1)

    def test_protect_markdown(self):
        for change in [dict(title='column | break'),dict(paper='http://wrong'),dict(github=['https://notgithub.com/x/y'])]:
            with self.assertRaises(ValueError):
                library.merge(self.files,[dict(self.record,**change)])

if __name__=='__main__':
    unittest.main()
