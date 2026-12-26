import json
import unittest

import abstracts
import library
import translate

KEY = '2612.12345'
TODAY = '2026-12-26'
TEXT = 'A complete abstract describing the method, its evaluation, and its results.'
PAPER = dict(id=KEY, date=TODAY)


def page(key):
    record = {'@type':'ScholarlyArticle', 'url':'https://www.alphaxiv.org/abs/'+key, 'abstract':TEXT}
    return '<meta name="description" content="truncated..."><script type="application/ld+json">'+json.dumps(record)+'</script>'


class AbstractTests(unittest.TestCase):
    def test_full_abstract_and_exact_id(self):
        self.assertEqual(abstracts.alpha(page(KEY), KEY), TEXT)
        self.assertIsNone(abstracts.alpha(page('2612.99999'), KEY))
        self.assertIsNone(abstracts.alpha(page(KEY).replace(TEXT, TEXT+'...'), KEY))

    def test_fallback_and_stale_revision(self):
        def fetch(url):
            if 'alphaxiv' in url:
                raise TimeoutError()
            return f'<feed><entry><id>https://arxiv.org/abs/{KEY}v2</id><summary>{TEXT}</summary></entry></feed>'
        old = {KEY: dict(date='2026-12-20', abstract='old'), 'stale': {}}
        result = abstracts.refresh([PAPER], old, TODAY, fetch, lambda _:None)
        self.assertEqual(result, {KEY: dict(date=TODAY, abstract=TEXT, source='arXiv')})
        p = PAPER.copy()
        library.attach_abstracts([p], old)
        self.assertNotIn('abstract', p)
        library.attach_abstracts([p], result)
        self.assertTrue(p['awaitingTranslation'])
        self.assertNotIn('abstract',p)
        zh='完整的摘要，说明了研究方法、评估过程以及实验结果。'
        result[KEY].update(zh=zh,translatedFrom=translate.digest(TEXT))
        p=PAPER.copy()
        library.attach_abstracts([p], result)
        self.assertEqual(p['abstract'],zh)
        self.assertEqual(p['abstractOriginal'],TEXT)
        self.assertNotIn('abstractSource',p)
        result[KEY]['abstract']=TEXT+' Revised.'
        self.assertEqual(translate.pending(result),[KEY])
        self.assertEqual(translate.render(dict(abstract=zh)),zh)

    def test_quantities_and_terminology(self):
        src='At 9B, a gain of 6.5 percentage points after 64k steps.'
        self.assertEqual(translate.polish(src,'90B，64万步后提高6.5%'), '9B，6.4 万步后提高6.5 个百分点')
        self.assertEqual(translate.polish('a gain of 6.5%', '提高6.5%'),'提高6.5%')
        self.assertIn('手内操作',translate.instructions('In-hand manipulation using vision.'))
        self.assertEqual(translate.numbers('11,000 tasks'),translate.numbers('11,000项任务'))

    def test_openalex_order_and_crossref(self):
        key = '10.1000/test'
        rec = {'doi':'https://doi.org/'+key, 'abstract_inverted_index':{'there.':[2], 'hello'*6:[0,1]}}
        self.assertEqual(abstracts.openalex(rec,key), 'hello'*6+' '+'hello'*6+' there.')
        self.assertIsNone(abstracts.openalex(rec,key+'1'))
        self.assertEqual(abstracts.crossref(dict(DOI=key,abstract='<jats:p>'+TEXT+'</jats:p>'),key), TEXT)

    def test_reuse_and_retry(self):
        key = '10.1000/test'
        prior = dict(date=TODAY,checked=TODAY,brief='题名导读')
        rows = [dict(id=key,date=TODAY)]
        cache = {key: prior}
        self.assertEqual(abstracts.refresh(rows,cache,TODAY,self.fail,self.fail),cache)
        fetch = lambda _:json.dumps({'message':dict(DOI=key, abstract=TEXT)})
        result = abstracts.refresh(rows,cache,'2026-12-27',fetch,lambda _:None)
        self.assertEqual(result[key],dict(date=TODAY,abstract=TEXT,source='Crossref'))

if __name__ == '__main__':
    unittest.main()
