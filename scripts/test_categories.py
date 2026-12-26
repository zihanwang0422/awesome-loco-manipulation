from datetime import date
from pathlib import Path
import unittest
from unittest.mock import patch
import library
import save

class CategoryTests(unittest.TestCase):
    def setUp(self):
        self.files={f:Path(f).read_text().splitlines() for f in library.FILES}
        self.now=date(2026,12,26)
        self.event=dict(title='Example for category tests',date='2026-12-25',
            month='2026-12',kind='New',section='6.1',paper='https://www.alphaxiv.org/abs/9912.99999',
            github=['https://github.com/example/test'],projects=['https://example.org/test'])
        self.key=library.selection_key(self.event)

    def test_first_save_then_move_and_replay(self):
        with patch.object(library,'backfill',return_value=[self.event]):
            self.assertEqual(library.selected(self.files,self.key,self.now)['section'],'6.1')
            self.assertEqual(library.selected(self.files,self.key,self.now,'2.4','6.1')['sections'],['2.4'])
            self.assertIsNone(library.selected(self.files,self.key,self.now,'2.4','6.1'))
            self.assertIsNone(library.selected(self.files,self.key,self.now))
        rows=[r for r in library.parse(self.files)[1] if library.identity(r)=='9912.99999']
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['section'],'2.4')
        self.assertEqual(rows[0]['github'],self.event['projects']+self.event['github'])

    def test_explicit_before_default(self):
        with patch.object(library,'backfill',return_value=[self.event]):
            r=library.selected(self.files,self.key,self.now,'7.4.2','6.1')
            self.assertEqual(r['sections'],['7.4.2'])
            self.assertIsNone(library.selected(self.files,self.key,self.now))
            self.assertEqual(library.selected(self.files,self.key,self.now,'6.2.1','7.4.2')['sections'],['6.2.1'])

    def test_multiple_memberships_and_move_preserves_row(self):
        _,items=library.curated(self.files)
        p=next(v for v in items.values() if len(v['sections'])==2)
        key=library.paper_key(p['id'])
        a,b=p['sections']
        target=next(x for x in ('2.3','1.1','6.1') if x not in (a,b))
        before=sorted(line for lines in self.files.values() for line in lines)
        with self.assertRaises(ValueError):
            library.selected(self.files,key,self.now,target)
        library.selected(self.files,key,self.now,target,a)
        moved=library.curated(self.files)[1][p['id']]
        self.assertEqual(set(moved['sections']),{b,target})
        self.assertEqual(before,sorted(line for lines in self.files.values() for line in lines))

    def test_candidate_alias_uses_real_classification(self):
        lib={'9912.99999':dict(id='9912.99999',title='Exact title', sections=['6.1'])}
        candidate=dict(title='Exact title',id='10.0000/test',section='7.1',sections=['7.1'])
        library.bookmark_state(lib,[candidate])
        self.assertEqual(candidate['sections'],['6.1'])
        self.assertEqual(candidate['section'],'7.1')
        self.assertEqual(candidate['saveKey'],self.key)
        self.assertTrue(candidate['included'])

    def test_issue_format_and_validation(self):
        issue='[Loco Papers] '+self.key
        self.assertEqual(save.request('',issue+' 6.2.3 1.1'),(self.key,'6.2.3','1.1'))
        self.assertEqual(save.request('',issue),(self.key,'',''))
        for bad in [' 8.1;',' /etc',' 6.2.1 1.8 extra']:
            with self.assertRaises(ValueError):
                save.request('',issue+bad)
        with self.assertRaises(ValueError):
            library.selected(self.files,self.key,self.now,'6.2')
        with self.assertRaises(ValueError):
            library.selected(self.files,self.key,self.now,'1.1','unknown')

if __name__=='__main__':
    unittest.main()
