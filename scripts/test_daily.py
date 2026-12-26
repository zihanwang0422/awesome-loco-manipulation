from datetime import date
import unittest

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


if __name__=='__main__':
    unittest.main()
