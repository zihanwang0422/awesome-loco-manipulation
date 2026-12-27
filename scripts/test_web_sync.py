from datetime import date
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import library
import web_sync as sync


class WebEdits(unittest.TestCase):
    def test_reject_unknown_values(self):
        request=dict(paper='a'*24, source='1.2.3', destination='6.1')
        for change in (dict(paper='../README.md'),dict(destination='1.2.x'),dict(source=2),
                       dict(destination=''),dict(id='other'),dict(path='extra'),dict(preview='true')):
            with self.assertRaises(ValueError):
                sync.validate(dict(request,**change))

    def test_replay_restart_and_order(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'edits.sqlite3'
            queue=sync.Queue(path)
            first=sync.validate(dict(paper='b'*24,destination='2.3'))
            move=sync.validate(dict(paper='b'*24,source='2.3',destination='1.2.2'))
            self.assertEqual(queue.submit(first),'queued')
            self.assertEqual(queue.submit(first),'queued')
            self.assertEqual(queue.submit(move),'queued')
            with self.assertRaises(ValueError):
                queue.submit(first[:3]+('2.5',))
            queue=sync.Queue(path)
            self.assertEqual(queue.pending(),[first,move])
            queue.finish([('done',first[0]),('conflict',move[0])])
            self.assertEqual(queue.pending(),[])
            self.assertEqual(queue.submit(move),'conflict')
            self.assertEqual(queue.statuses([first[0],move[0]]),{first[0]:'done',move[0]:'conflict'})

    def test_new_month_uses_event_date_not_report_date(self):
        with tempfile.TemporaryDirectory() as folder:
            daily=Path(folder)/'2027-01-18.json'
            rows=[dict(title='Control '+str(i), section='6.1', month=day[:7], kind='New',
                       date=day,github=[],projects=[],paper=f'https://arxiv.org/abs/2701.0000{i}')
                  for i,day in enumerate(['2026-12-31','2027-01-01','2027-01-17','2027-01-18'])]
            daily.write_text(json.dumps(rows))
            files={f:Path(f).read_text().splitlines() for f in library.FILES}
            tables,_=library.curated(files)
            with patch.object(Path,'glob',lambda base,pattern:[daily] if str(base)=='daily' else []):
                papers=library.month_feed(date(2027,1,17),tables)
                self.assertEqual([p['date'] for p in papers],['2027-01-17','2027-01-01'])
                saved=library.selected(files,papers[-1]['saveKey'],date(2027,1,18),'2.4')
                self.assertEqual(saved['sections'],['2.4'])


if __name__=='__main__':
    unittest.main()
