from datetime import date
import unittest
from unittest.mock import patch

import daily_request


class TestDaily(unittest.TestCase):
    def test_owner_request_modes_and_midnight(self):
        run = date(2027, 1, 1)
        req = dict(run='2027-01-01',target='2026-12-31',mode='preview')
        self.assertTrue(daily_request.validate(req,run))
        self.assertFalse(daily_request.validate(dict(req,mode='daily'),run))
        for change in [dict(target='2027-01-01'),dict(run='2026-12-31'),dict(mode='typo')]:
            with self.assertRaises(ValueError):
                daily_request.validate(dict(req,**change),run)


    @patch('daily_request.api')
    def test_schedule_skips_only_published_daily(self, api):
        run = date(2027, 1, 1)
        api.side_effect = [
            {'workflow_runs': [{'id': 5}, {'id': 4}]},
            {'jobs': [{'name': 'library / publish', 'conclusion': 'skipped'}]},
            {'jobs': [{'name': 'library / publish', 'conclusion': 'success'}]},
        ]
        self.assertEqual(daily_request.plan('schedule', run), (False, 4))
        self.assertIn('2026-12-31T16:00:00Z', api.call_args_list[0].args[0])

    @patch('daily_request.time.sleep')
    @patch('daily_request.published_today', side_effect=[None, 42])
    def test_delayed_deployment_record(self, published, sleep):
        self.assertEqual(daily_request.plan('schedule', date(2027, 1, 1)), (False, 42))
        sleep.assert_called_once_with(30)

    @patch('daily_request.time.sleep')
    @patch('daily_request.api', return_value={'workflow_runs': []})
    def test_missing_report_still_runs(self, api, sleep):
        run = date(2027, 1, 1)
        self.assertEqual(daily_request.plan('schedule', run), (False, None))
        with patch.dict('os.environ', PREVIEW='true'):
            self.assertEqual(daily_request.plan('workflow_dispatch', run), (True, None))
        with patch('pathlib.Path.read_text', return_value='{"mode":"daily","run":"2027-01-01","target":"2026-12-31"}'):
            with patch('daily_request.published_today', return_value=4):
                self.assertEqual(daily_request.plan('push', run), (False, 4))


if __name__=='__main__':
    unittest.main()
