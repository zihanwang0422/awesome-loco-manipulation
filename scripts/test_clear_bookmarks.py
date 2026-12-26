import json
from pathlib import Path
import unittest
import clear_bookmarks as cleanup
import library


def paper(aid,kind='public',title='Robot control'):
    return dict(type=kind,title=title,universal_paper_id=aid)


def folder(rows,kind='custom'):
    return dict(folder_id='test',type=kind,name='test',papers=rows[:50],
                paper_count=len(rows),papers_truncated=len(rows)>50)


class TestCleanup(unittest.TestCase):
    def test_public_intersection_only(self):
        files={n:Path(n).read_text().splitlines() for n in library.FILES}
        _,items=library.curated(files)
        real=next(p for p in items.values() if cleanup.SOURCE.fullmatch(p['paper']))
        key=cleanup.SOURCE.fullmatch(real['paper'])[1]
        not_in_main=dict(real,paper='https://arxiv.org/abs/9912.99887')
        self.assertEqual(cleanup.confirmed(files,{'items':[not_in_main]}),set())
        self.assertEqual(cleanup.confirmed(files,{'items':[real,not_in_main]}),{key})
        self.assertEqual(cleanup.indexed([dict(real,paper='https://example.com/abs/'+key)]),set())

    def test_protected_records(self):
        confirmed={'2512.12345','2512.23456','2512.34567','2611.non-arxiv'}
        data=[paper('2512.12345','private'),paper('2512.23456',title='Robot control: a survey'),
              paper('2512.34567v3'),paper('9912.11111'),paper('2611.non-arxiv')]
        self.assertEqual(cleanup.plan([folder(data)],confirmed),{'test':{'2512.34567','2611.non-arxiv'}})
        for kind in ('default-publications','private-papers','other'):
            self.assertFalse(cleanup.plan([folder(data,kind)],confirmed))

    def test_paged_removal_and_rerun(self):
        keys=['2601.'+str(10000+i) for i in range(105)]
        visible=[paper(k) for k in keys]+[paper('2512.99999')]
        def call(method,args):
            if method=='list_library':
                return json.dumps(dict(folders=[folder(visible)]))
            self.assertEqual(method,'remove_papers_from_folder')
            selected=args['paper_ids_or_urls']
            self.assertLessEqual(len(selected),50)
            visible[:]=[p for p in visible if p['universal_paper_id'] not in selected]
            return json.dumps(dict(folder_id='test',removed=selected))
        self.assertEqual(cleanup.clear(call,set(keys),pause=0),105)
        self.assertEqual(cleanup.clear(call,set(keys),pause=0),0)
        self.assertEqual(visible,[paper('2512.99999')])

if __name__=='__main__':
    unittest.main()
