import json
import unittest
from pathlib import Path
import library

class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.files = {f: Path(f).read_text().splitlines() for f in library.FILES}
        self.record = dict(date='2026-12-26',month='2026-12',kind='New',title='Testing the daily importer',
                           section='2.5',paper='https://www.alphaxiv.org/abs/9912.12345',github=[],projects=[])

    def test_manipulation_and_supporting_methods(self):
        tables,_=library.curated(self.files)
        headings=[line for line in self.files['manipulation.md'] if line.startswith('## 1.')]
        labels=['Model','Dataset','Learning-Based','Policy-Based','VLA','WAM','Real2Sim','RUA']
        self.assertEqual(headings,[f'## 1.{i} {name}' for i,name in enumerate(labels,1)])
        self.assertEqual([key for key in tables if key.startswith('8.')],[f'8.{i}' for i in range(1,7)])
        for key,name in [('8.4','Dynamics, Planning & Control'),
                         ('8.5','Sim2Real & Domain Randomization'),('8.6','Simulators & Robot Dynamics')]:
            self.assertEqual(tables[key][0],'README.md')
            self.assertEqual(tables[key][-2:],(name,8))
        topics=Path('TOPICS.md').read_text().splitlines()
        for key,(_,_,_,name,group) in tables.items():
            self.assertIn(f'| `{key}` | {library.GROUPS[group-1]} | {name} |',topics)
        for path in Path('archive').glob('*.json'):
            for record in json.loads(path.read_text()):
                self.assertIn(record['section'],tables)

    def test_hand_sections_and_feeds(self):
        tables, library_items=library.curated(self.files)
        expected={'2.1':'Sensor Hardware','2.2':'TeleOp','2.3':'Dataset',
                  '2.4':'Grasping','2.5':'In-Hand Manipulation',
                  '2.6.1':'Tactile','2.6.2':'Deformable'}
        self.assertEqual({k:t[-2] for k,t in tables.items() if k.startswith('2.')},expected)
        headings=[line for line in self.files['dexterous_manipulation.md'] if line.startswith('## 2.')]
        self.assertEqual(headings,[f'## {key} {name}' for key,name in expected.items()
                                   if key.count('.')==1]+['## 2.6 Texture'])
        self.assertIn('2.3',library_items['2612.40532']['sections'])
        self.assertIn('2.2',library_items['2607.11874']['sections'])
        for path in Path('daily').glob('**/*.json'):
            for record in json.loads(path.read_text()):
                self.assertIn(record['section'],tables)
        for path in Path('selected').glob('*.json'):
            record=json.loads(path.read_text())
            self.assertIn(record['section'],tables)
            self.assertTrue(set(record['sections'])<=tables.keys())

    def test_revision_and_replay(self):
        library.merge(self.files,[self.record])
        change = dict(self.record,kind='Replacement',paper='https://arxiv.org/abs/9912.12345v2',
                      title='Revised paper title',github=['https://github.com/example/paper'])
        for _ in range(2):
            library.merge(self.files,[change,self.record])
        rows=[r for r in library.parse(self.files)[1] if library.identity(r)=='9912.12345']
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['github'],change['github'])
        self.assertEqual(rows[0]['section'],'2.5')

    def test_same_paper_in_two_reports(self):
        library.merge(self.files,[self.record,dict(self.record,section='6.2.3')])
        self.assertEqual(sum(library.identity(r)=='9912.12345' for r in library.parse(self.files)[1]),1)

    def test_protect_markdown(self):
        for change in [dict(title='column | break'),dict(paper='http://wrong'),dict(github=['https://notgithub.com/x/y'])]:
            with self.assertRaises(ValueError):
                library.merge(self.files,[dict(self.record,**change)])

    def test_optional_http_project_does_not_block_publication(self):
        tables,_=library.curated(self.files)
        record=dict(self.record,projects=['http://example.com/', 'https://example.org/'])
        paper,=library.paper_index([record],tables)
        self.assertEqual(paper['projects'],['https://example.org/'])
        self.assertEqual(len(record['projects']),2)
        with self.assertRaises(ValueError):
            library.paper_index([dict(record,paper='http://example.org/paper')],tables)

    def test_week_boundaries(self):
        from datetime import date
        end=date(2026,12,26)
        self.assertFalse(library.recent("2026-12-19",end))
        self.assertTrue(library.recent("2026-12-20",end))
        self.assertTrue(library.recent("2026-12-26",end))
        self.assertFalse(library.recent("2026-12-27",end))

    def test_completed_days_across_new_year(self):
        from datetime import date
        from unittest.mock import patch
        from tempfile import TemporaryDirectory
        run=date(2027,1,1)
        tables,_=library.curated(self.files)
        rows=[dict(self.record, date=d, title='Test '+str(i),
                   paper='https://www.alphaxiv.org/abs/9912.1234'+str(i))
              for i,d in enumerate(['2026-12-24','2026-12-25','2026-12-31','2027-01-01'])]
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/'2027-01-01.json'
            path.write_text(json.dumps(rows))
            with patch.object(library,'backfill',return_value=[]), patch.object(
                    Path,'glob',lambda base,pattern:[path] if str(base)=='daily' else []):
                papers,_=library.weekly(run,tables)
                self.assertEqual([p['date'] for p in papers],['2026-12-31','2026-12-25'])

    def test_only_explicit_selection_writes(self):
        from unittest.mock import patch
        from datetime import date
        end=date(2026,12,26)
        with patch.object(library,"read_feed",side_effect=lambda folder,d:[dict(self.record)] if folder=="daily" else []):
            initial={k:v.copy() for k,v in self.files.items()}
            with self.assertRaises(ValueError):
                library.selected(self.files,"bad-key",end)
            self.assertEqual(initial,self.files)
            key=library.selection_key(self.record)
            library.selected(self.files,key,end)
            self.assertIsNone(library.selected(self.files,key,end))
            self.assertEqual([k for k in initial if initial[k]!=self.files[k]],['dexterous_manipulation.md'])
            self.assertEqual(len(self.files['dexterous_manipulation.md'])-len(initial['dexterous_manipulation.md']),1)

    def test_december_selection_beyond_week(self):
        from unittest.mock import patch
        from datetime import date
        end=date(2027,1,20)
        old=dict(self.record,date='2026-12-03')
        tables,_=library.curated(self.files)
        key=library.selection_key(old)
        with patch.object(library,'backfill',return_value=[old,old]):
            self.assertFalse(any(r['saveKey']==key for r in library.weekly(end,tables)[0]))
            self.assertEqual(sum(r['saveKey']==key for r in library.december(end,tables)),1)
            self.assertEqual(library.selected(self.files,key,end)['section'],old['section'])
            self.assertIsNone(library.selected(self.files,key,end))

    def test_december_archive(self):
        from datetime import date
        tables,_=library.curated(self.files)
        rows=library.backfill()
        self.assertGreater(len(rows),0)
        self.assertEqual(len(rows),len({library.identity(r) for r in rows}))
        self.assertEqual(len(rows),len({library.normalized(r['title']) for r in rows}))
        for r in rows:
            library.check(r)
            self.assertIn(r['section'],tables)
            self.assertIn(r['topic'],['Humanoid','RUA','Dex Hand','Manipulation'])
        self.assertEqual(library.december(date(2026,11,30),tables),[])

    def test_issue_subject(self):
        from save import requested_key
        key='deadbeef'*3
        self.assertEqual(requested_key('', '[Loco Papers] '+key),key)
        with self.assertRaises(ValueError):
            requested_key('', '[Loco Papers] '+key+' extra')

    def test_research_scope(self):
        for title in ['World Models for Autonomous Driving','Planning for Self-Driving Cars',
                      'Control of Aerial Manipulators','Flight Control of Quadrotors',
                      'UAV Navigation','无人机抓取','自动驾驶的世界模型']:
            self.assertTrue(library.excluded(title,''),title)
        for title in ['Catching in Flight with Mobile Dexterous Hands',
                      'Differential Drive Dynamics','Aerial and Legged Robots for Exploration',
                      'A Humanoid Learning from Drone Video','Fruit Fly Locomotion']:
            self.assertFalse(library.excluded(title,''),title)

    def test_primary_research_only(self):
        from unittest.mock import patch
        from datetime import date
        end=date(2026,12,26)
        filtered=[dict(self.record,**change) for change in (
            dict(title="A Survey of Motion Control"),dict(title="A systematic review of grasping"),
            dict(section="surveys"),dict(section="2.4.survey"))]
        tables,items=library.curated(self.files)
        self.assertFalse(any(library.excluded(v["title"],k) for k,v in items.items()))
        self.assertFalse(any("survey" in key for key in tables))
        with patch.object(library,"backfill",return_value=[]), patch.object(library,"read_feed",side_effect=lambda folder,d:filtered if folder=="daily" else []):
            self.assertEqual(library.weekly(end,tables),([],[]))
            with self.assertRaises(ValueError):
                library.selected(self.files,library.selection_key(self.record),end)
        for record in filtered:
            with self.assertRaises(ValueError):
                library.merge(self.files,[record])
        self.assertFalse(library.excluded("TelePreview: Robot Teleoperation",""))

if __name__=='__main__':
    unittest.main()
