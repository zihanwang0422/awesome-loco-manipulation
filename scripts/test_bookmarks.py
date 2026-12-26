import json
import unittest
from unittest.mock import patch
from pathlib import Path
import bookmarks as b
import library


def folder(*papers, name="Robot learning"):
    return dict(type='custom',name=name,paper_count=len(papers),papers=list(papers))


def paper(key='9912.12345', title='Human Motion Retargeting for Humanoids', kind='public'):
    return dict(universal_paper_id=key,title=title,type=kind)


class Bookmarks(unittest.TestCase):
    def setUp(self):
        self.files={n:Path(n).read_text().splitlines() for n in library.FILES}

    def prepare(self,folders,metadata):
        with patch.object(b,'metadata',return_value=metadata),patch.object(b,'links',return_value=(
                ['https://github.com/example/robot'],['https://example.github.io/robot'])):
            return b.prepare(self.files,folders,None)

    def test_overlap_and_restart(self):
        folders=[folder(paper(),paper(kind='private')),folder(paper('9912.12345v2'),name='WBC')]
        info={'9912.12345':(paper()['title'],'We present a motion retargeting policy.','')}
        add,left=self.prepare(folders,info)
        self.assertEqual((len(add),left),(1,0))
        self.assertEqual(add[0]['section'],'6.2.2')
        self.assertEqual(b.apply(self.files,add),1)
        self.assertEqual(b.apply(self.files,add),0)
        self.assertEqual(self.prepare(folders,{}),([],0))
        self.assertEqual(self.prepare([folder(paper('9912.67890'))],{}),([],0))
        item=library.curated(self.files)[1]['9912.12345']
        self.assertEqual(item['projects'],add[0]['projects'])
        self.assertEqual(item['github'],add[0]['github'])

    def test_exclusions(self):
        rows=folder(paper(),paper('9912.23456','A Survey of Robots'),
                    paper('9912.34567','Private PDF','private'),paper('9912.45678','Robot learning'))
        self.assertNotIn('9912.34567',b.public_entries([rows]))
        data={'9912.12345':(paper()['title'],'We survey prior work on robot design.','')}
        self.assertEqual(self.prepare([rows],data),([],1))
        self.assertFalse(b.REVIEW.search('Under review at a robotics conference.'))

    def test_only_valid_library(self):
        with self.assertRaises(ValueError):
            b.read_library(lambda *_:json.dumps({'folders':[dict(folder(),paper_count=2)]}))
        f=dict(folder(paper()),paper_count=51,papers_truncated=True)
        self.assertEqual(b.read_library(lambda *_:json.dumps({'folders':[f]})),[f])

    def test_directions(self):
        for title,topic in [('WBC for Humanoid Retargeting','6.2.2'),('Humanoid Dataset','6.6'),
                            ('Learning Dexterous Grasping with Reinforcement Learning','2.4'),
                            ('Tactile Control of Dexterous Hands','2.6.1'),('Robot-Use Agents for Assembly','1.8'),
                            ('Diffusion Policy for Assembly','1.4'),('VLA with an Action Expert','1.5.1'),
                            ('A Vision-Language-Action Model','1.5.2'),('VLM for Manipulation','1.5.3'),
                            ('World Action Models for Assembly','1.6'),('Real2Sim for Grasping','1.7'),
                            ('Humanoid Real2Sim','6.3.4'),('Physics Simulator for Robots','8.8'),
                            ('Sim2Real with Domain Randomization','8.7'),('Perceptive Locomotion','6.3.2')]:
            self.assertEqual(b.classify(title,'',[]),topic)

    def test_dexterous_hand_topics(self):
        cases = [
            ('An Open-Source Tendon-Driven Robotic Hand','2.1'),
            ('A Miniature Tactile Sensor for Dexterous Hands','2.1'),
            ('Hand Pose Retargeting for Dexterous Manipulation','2.2'),
            ('Teleoperation for Dexterous Hands','2.2'),
            ('EgoDex: Learning Dexterous Manipulation from Video','2.3'),
            ('A Tactile Dataset for Dexterous Grasping','2.3'),
            ('TeleOpBench: A Dexterous Teleoperation Benchmark','2.3'),
            ('Diffusion for Dexterous Grasping','2.4'),
            ('A World Model for In-Hand Manipulation','2.5'),
            ('Tactile Feedback for Dexterous Manipulation','2.6.1'),
            ('Dexterous Manipulation of Deformable Objects','2.6.2')]
        for title,expected in cases:
            with self.subTest(title=title):
                self.assertEqual(b.classify(title,'',[]),expected)
        self.assertEqual(b.classify('Grasping with Diffusion','',['dex hand']),'2.4')
        self.assertEqual(b.classify('EgoHands','We introduce a new hand dataset.',['dex hand']),'2.3')

    def test_verified_project_code(self):
        from io import BytesIO
        url='https://github.com/example/robot'
        html='<a href="https://github.com/example/template">Website template</a><a href="'+url+'">Code</a>'
        with patch.object(b,'build_opener') as client,patch('collect.fetch') as fetch:
            client.return_value.open.return_value=BytesIO(html.encode())
            fetch.return_value=json.dumps({'html_url':url,'private':False})
            self.assertEqual(b.links('9912.12345','See https://example.github.io/robot/',lambda *_:''),
                             ([url],['https://example.github.io/robot/']))
            self.assertEqual(b.project_code('https://example.github.io.example.com/'),([],''))
            client.return_value.open.assert_called_once()

if __name__=='__main__':
    unittest.main()
