import json
import os
import tempfile
import unittest
from datetime import datetime, date
from pathlib import Path
from unittest.mock import patch

import library
import project_scan as ps


class ProjectScanTest(unittest.TestCase):
    def setUp(self):
        self.low,self.high=ps.window(datetime(2026,12,27,9,tzinfo=ps.TZ))
        self.repo=dict(nameWithOwner='example/robot',description='',isPrivate=False,
                       createdAt='2026-02-20T00:00:00Z',isFork=False,isArchived=False,
                       repositoryTopics=dict(nodes=[]),primaryLanguage=dict(name='Python'),diskUsage=120)
        self.details=dict(id='id',nameWithOwner='example/robot',isPrivate=False,releases=dict(nodes=[]),
                          defaultBranchRef=dict(name='main',target=dict(
                              tree=dict(entries=[dict(name='src')]),history=dict(nodes=[]))))

    def test_beijing_half_open_interval(self):
        self.assertEqual(ps.utc(self.low),'2026-12-19T16:00:00Z')
        self.assertEqual(ps.utc(self.high),'2026-12-26T15:59:59Z')
        self.assertEqual(ps.day('2026-12-26T16:00:00Z'),'2026-12-27')
        self.assertEqual(ps.window(datetime(2026,12,27,20,tzinfo=ps.TZ)),(self.low,self.high))

    def test_topics(self):
        for description,topic in [('Robot Use Agents for manipulation','RUA'),
                                  ('Dexterous hand teleoperation','Dex Hand'),
                                  ('Unitree G1 humanoid simulation','Humanoid'),
                                  ('Biped robot walking control','Humanoid'),
                                  ('Humanoid avatar for VRChat',None),
                                  ('A curated list of humanoid robot papers',None),
                                  ('Tiangong space station simulator',None)]:
            self.assertEqual(ps.relevant(dict(self.repo,description=description),self.details,'',{}),topic)

    def test_documentation_does_not_hide_code(self):
        history=ps.target(self.details)['history']
        history['nodes']=[dict(oid=k,messageHeadline=title,committedDate=ts) for k,title,ts in [
            ('a','Update README.md','2026-12-26T15:59:59Z'),
            ('b','Improve overview','2026-12-26T14:00:00Z'),
            ('c','Change actuator gains','2026-12-26T13:00:00Z'),
            ('d','New planner','2026-12-26T16:00:00Z')]]
        changes=dict(a=['README.md'],b=['docs'],c=['src'],d=['motion.py'])
        rows=list(ps.events(self.repo,self.details,'Humanoid',self.low,self.high,changes))
        self.assertEqual(len(rows),1)
        self.assertTrue(rows[0]['evidence'][0].endswith('/commit/c'))
        self.assertEqual(rows[0]['date'],'2026-12-26')

    def test_public_search_pagination_and_overflow(self):
        def fake(query,variables,cache):
            q=variables['q']
            big='00:00:00Z..2026-12-20T00:00:01Z' in q
            more=variables['cursor'] is None
            node=dict(id=q+str(more),isArchived=False,isPrivate=False)
            return dict(search=dict(repositoryCount=1001 if big else 2,nodes=[node],
                        pageInfo=dict(endCursor='next',hasNextPage=more)))
        with patch.object(ps,'api',side_effect=fake):
            result=ps.discover('humanoid',datetime.fromisoformat('2026-12-20T00:00:00+00:00'),
                               datetime.fromisoformat('2026-12-20T00:00:01+00:00'),None)
        self.assertEqual(len(result),4)

    def test_previous_day_and_report_overlap(self):
        row=ps.evidence_row(self.details,'Humanoid','2026-12-19T16:00:00Z',
                            '代码更新','Test commit','https://github.com/example/robot/commit/1234')
        with tempfile.TemporaryDirectory() as temp:
            cwd=os.getcwd()
            try:
                os.chdir(temp)
                for _ in range(2):
                    ps.save_rows([row],self.low,self.high)
                report=Path('projects/humanoid/2026-12-27.json')
                report.parent.mkdir()
                report.write_text(json.dumps([dict(row,summary='日报',scan=False)]))
                projects=library.weekly(date(2026,12,27),{})[1]
                self.assertEqual(len(projects),1)
                self.assertEqual(len(projects[0]['events']),1)
                self.assertEqual(projects[0]['events'][0]['summary'],'日报')
                self.assertFalse(library.weekly(date(2026,12,28),{})[1])
            finally:
                os.chdir(cwd)


if __name__=='__main__':
    unittest.main()
