import unittest
from datetime import date
from unittest.mock import patch
from pathlib import Path
import collect

HTML = """<dl><h3>Fri, 25 Dec 2026 (showing 2 of 2 entries )</h3>
<dt><a title="Abstract" id="2612.00123"></a></dt>
<dd><div class="list-title">Title: Robot control</div></dd>
<dt><a title="Abstract" id="2612.00321"></a> (cross-list from cs.LG)</dt>
<dd><div class="list-title">Title: Robot hands</div></dd></dl>"""


class TestBulletins(unittest.TestCase):
    def test_exact_announcement_date(self):
        day = date(2026, 12, 25)
        self.assertEqual(collect.recent_roster(HTML, day)['counts'], dict(New=1, Cross=1))
        self.assertIsNone(collect.recent_roster(HTML, date(2026, 12, 26)))
        for bad in (HTML.replace('of 2', 'of 3'), HTML.replace('00321','00123'), '<html/>'):
            with self.assertRaises(ValueError):
                collect.recent_roster(bad,day)

    @patch('builtins.print')
    def test_new_rollover_does_not_replace_yesterday(self,output):
        with patch.object(collect,'today',return_value=date(2026,12,26)), \
             patch.object(collect,'fetch',side_effect=['',HTML]), \
             patch.object(collect,'listing',return_value={'date':'2026-12-26'}), \
             patch.object(Path,'exists',return_value=False), patch.object(collect,'enrich') as save:
            collect.collect()
            self.assertTrue(any('::warning::Historical' in str(call) for call in output.call_args_list))
            self.assertEqual([c.args[0]['date'] for c in save.call_args_list],['2026-12-25','2026-12-26'])


if __name__=='__main__':
    unittest.main()
