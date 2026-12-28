import sys, unittest, json
from pathlib import Path
from xml.etree import ElementTree
sys.path.insert(0,'scripts')
from universe6 import images
from art import still
from fetch_github import flagship

class Universe(unittest.TestCase):
    def test_author(self):
        m=dict(visibility='public',private=False,full_name='merdocs/merdocs',fork=False,
               language='Python',stargazers_count=0,forks_count=0)
        row=dict(sha='id',commit={'committer':{'date':'2026-12-27T00:00:00Z'}},author={'login':'merdocs'},parents=[{},{}])
        def read(path):
            if '/commits?' in path:return [row,row,dict(row,sha='bot',author={'login':'github-actions[bot]'})]
            if '/releases?' in path:return [{'draft':True}]
            return []
        result=flagship(m,read)
        self.assertEqual((result['commits'],result['merges'],result['releases']),(1,1,0))
        for override in [dict(private=True),dict(visibility='private'),dict(full_name='other/merdocs'),dict(fork=True)]:
            with self.assertRaises(ValueError):flagship(dict(m,**override),read)

    def test_sky(self):
        d=json.loads(Path('public.json').read_text())
        for en in (False,True):
            a=images(d,en)
            self.assertEqual(a,images(dict(d,days=d['days'][::-1]+d['days']),en))
            for s in a.values():
                ElementTree.fromstring(s)
                ElementTree.fromstring(still(s))
                self.assertNotIn('<animate',still(s))
                self.assertNotIn('<script',s)
