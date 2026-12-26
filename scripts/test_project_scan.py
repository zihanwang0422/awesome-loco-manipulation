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
            self.assertEqual(ps.relevant(dict(self.repo,description=description),self.details,''),topic)

    def test_only_creation_counts(self):
        candidate=dict(self.repo,pushedAt='2026-12-25T11:00:00Z')
        self.assertFalse(ps.is_new(candidate,self.low,self.high))
        for stamp,expected in [('2026-12-19T15:59:59Z',False),('2026-12-19T16:00:00Z',True),
                              ('2026-12-26T15:59:59Z',True),('2026-12-26T16:00:00Z',False)]:
            candidate['createdAt']=stamp
            self.assertEqual(ps.is_new(candidate,self.low,self.high),expected)
            for flag in ('isFork','isPrivate','isArchived'):
                self.assertFalse(ps.is_new(dict(candidate,**{flag:True}),self.low,self.high))

    def test_purpose(self):
        repo=dict(self.repo,description='Unitree G1 stair climbing in MuJoCo')
        text=ps.purpose(repo,'','Humanoid')
        self.assertIn('宇树 G1',text)
        self.assertIn('楼梯',text)
        self.assertIsNone(ps.purpose(self.repo,'','Humanoid'))
        self.assertIsNone(ps.relevant(repo,self.details,'Code coming soon'))

    def test_public_search_pagination_and_overflow(self):
        def fake(query,variables,cache):
            q=variables['q']
            self.assertIn('created:',q)
            self.assertNotIn('pushed:',q)
            big='00:00:00Z..2026-12-20T00:00:01Z' in q
            more=variables['cursor'] is None
            node=dict(self.repo,id=q+str(more),createdAt=q.split('created:')[1].split('..')[0])
            return dict(search=dict(repositoryCount=1001 if big else 2,nodes=[node],
                        pageInfo=dict(endCursor='next',hasNextPage=more)))
        with patch.object(ps,'api',side_effect=fake):
            result=ps.discover('humanoid',datetime.fromisoformat('2026-12-20T00:00:00+00:00'),
                               datetime.fromisoformat('2026-12-20T00:00:01+00:00'),None)
        self.assertEqual(len(result),4)

    def test_previous_day_and_report_overlap(self):
        row=dict(repo='example/robot',node='id',topic='Humanoid',createdAt='2026-12-19T16:00:00Z',
                 date='2026-12-20',stars=0,summary='控制双足机器人走路。')
        for bad in (dict(kind='版本发布'),dict(createdAt='2026-01-01T00:00:00Z'),
                    dict(summary='Fix typo'),dict(fork=True),dict(stars=-1)):
            self.assertFalse(library.new_project(dict(row,**bad)))
        with tempfile.TemporaryDirectory() as temp:
            cwd=os.getcwd()
            try:
                os.chdir(temp)
                for _ in range(2):
                    ps.save_rows([row])
                report=Path('projects/humanoid/2026-12-27.json')
                report.parent.mkdir()
                item=dict(row,summary='在仿真中控制双足机器人走路。')
                item.pop('node')
                report.write_text(json.dumps([item]))
                projects=library.weekly(date(2026,12,27),{})[1]
                self.assertEqual(len(projects),1)
                self.assertEqual(projects[0]['summary'],item['summary'])
                self.assertEqual(projects[0]['stars'],0)
                self.assertFalse(library.weekly(date(2026,12,28),{})[1])
            finally:
                os.chdir(cwd)


if __name__=='__main__':
    unittest.main()
