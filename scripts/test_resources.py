"""Offline checks for filling and preserving links."""
from datetime import date, timedelta
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import library
import resources as r

KEY='2612.12345'
PAGE='https://hands.example.org/motion/'
REPO='https://github.com/lab/motion'
PAPER='https://www.alphaxiv.org/abs/'+KEY
TITLE='MotionLab: Task-aware dexterity'


class Resources(unittest.TestCase):
    def test_filters(self):
        self.assertTrue(r.homepage(PAGE))
        self.assertTrue(r.github(REPO))
        for url in [REPO,PAPER,'https://doi.org/10.2/a',PAGE+'file.pdf?x=3',PAGE+'template/',PAGE+'x)|','http://example.org','https://a.com@b.com/']:
            self.assertFalse(r.homepage(url),url)
        for url in [PAGE,REPO+'/tree/main',REPO+'-template',REPO+'.git',REPO+'.github.io']:
            self.assertFalse(r.github(url),url)
        self.assertEqual(r.missing({'github':[REPO]},{'github':[REPO+'2'],'projects':[PAPER,PAGE]}),{'projects':[PAGE]})

    def test_page_evidence(self):
        page=dict(title='Demo',text='',links=[(PAPER,'paper'),(REPO,'Source code'),(REPO+'2','Website template')])
        self.assertTrue(r.matches_page(KEY,TITLE,page))
        self.assertFalse(r.matches_page(KEY+'1',TITLE,page))
        self.assertEqual(list(r.code_links(page)),[REPO])
        page['links'].insert(0,('https://arxiv.org/abs/2612.00001','Paper'))
        self.assertFalse(r.matches_page(KEY,TITLE,page))
        self.assertTrue(r.title_match(TITLE,'MotionLab project'))

    def test_discover(self):
        row=dict(title=TITLE,github=[],projects=[])
        page=dict(final=PAGE,title=TITLE,text='',links=[(PAPER,'paper'),(REPO,'Code')])
        repo=dict(private=False,html_url=REPO,description=TITLE)
        with patch.object(r,'public_page',return_value=page),patch.object(r,'api',return_value=repo):
            self.assertEqual(r.discover(KEY,row,PAGE,[]),dict(github=[REPO],projects=[PAGE]))
            repo['private']=True
            self.assertEqual(r.discover(KEY,row,PAGE,[]),dict(projects=[PAGE]))
            repo.update(private=False,description='Unofficial implementation')
            self.assertEqual(r.discover(KEY,row,PAGE,[]),dict(projects=[PAGE]))

    def test_rotation(self):
        day=date(2026,12,26)
        items={str(i):dict(projects=[],github=[]) for i in range(185)}
        items['new']=dict(date=str(day),projects=[PAGE],github=[])
        items['complete']=dict(projects=[PAGE],github=[REPO])
        checked=set()
        for i in range(3):
            keys=r.due(items,day+timedelta(days=i))
            self.assertEqual(keys[0],'new')
            checked.update(keys)
        self.assertEqual(checked,set(items)-{'complete'})

    def test_table_and_feeds(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd=os.getcwd()
            try:
                os.chdir(tmp)
                for name in library.FILES:Path(name).touch()
                table=Path(library.FILES[0])
                table.write_text(f'## 1.1 Hands\n| Title | Paper | Code |\n|---|---|---|\n| **{TITLE}** | [Paper]({PAPER}) | — |\n')
                event=dict(title=TITLE,paper=PAPER,section='1.1',date='2026-12-26',
                           kind='New',month='2026-12',github=[REPO],projects=[])
                paths=[Path('daily/dex/one.json'),Path('archive/month.json')]
                for path in paths:
                    path.parent.mkdir(parents=True)
                    path.write_text(json.dumps([event]))
                links={KEY:dict(projects=[PAGE],github=[REPO+'2'])}
                r.apply(links)
                before=table.read_bytes()
                self.assertIn(f'[Project]({PAGE})<br>[GitHub]({REPO}2)',table.read_text())
                r.apply({KEY:dict(projects=[PAGE+'other'],github=[REPO])})
                self.assertEqual(before,table.read_bytes())
                self.assertEqual(list(r.inventory()),[KEY])
                for path in paths:self.assertEqual(json.loads(path.read_text()),[dict(event,projects=[PAGE])])
                files={f:Path(f).read_text().splitlines() for f in library.FILES}
                library.merge(files,[dict(event,kind='Code')])
                self.assertIn('[Project]('+PAGE+')',files[str(table)][-1])
            finally:
                os.chdir(cwd)


if __name__=='__main__':
    unittest.main()
