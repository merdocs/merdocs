import unittest,sys,json,re
from pathlib import Path
sys.path.insert(0,'scripts')
from generate_profile import generate
from calculate_cultivation import rank,calendar,steps
from fetch_github import eligible,activity
from unittest.mock import patch
import runpy
d=json.loads(Path('public.json').read_text())
class Profile(unittest.TestCase):
    def test_thresholds(self):
        for i,v in enumerate(steps):self.assertEqual(rank(v)[0],i)
        for v in range(50001):
            i,p,n=rank(v)
            self.assertTrue(0<=p<=100 and n>=0 and v>=steps[i])
        with self.assertRaises(ValueError):rank(-1)
    def test_dates(self):
        a=d['days']
        self.assertEqual(calendar(a,d['end']),calendar(a+a,d['end']))
        with self.assertRaises(ValueError):calendar(a+[[a[0][0],a[0][1]+1]],d['end'])
    def test_privacy(self):
        r=dict(visibility='public',private=False,owner=dict(login='merdocs'),created_at='2027-01-01',fork=False,name='example')
        self.assertTrue(eligible(r))
        for diff in [dict(private=True),dict(visibility='private'),dict(owner=dict(login='other')),dict(created_at='2025'),dict(name='merdocs'),dict(fork=True)]:
            self.assertFalse(eligible({**r,**diff}))
        self.assertFalse(list(activity([dict(type='PushEvent',payload={},repo=dict(name='merdocs/old'),public=True)],set())))
    def test_render(self):
        md,imgs=generate(d)
        self.assertEqual((md,imgs),generate(d))
        for f in re.findall(r'\((assets/[^)]+)\)',md):self.assertTrue(Path(f).exists())
        self.assertNotIn('<script',md)
        self.assertEqual(md,Path('README.md').read_text())
    def test_failure(self):
        old=Path('README.md').read_bytes()
        with patch('fetch_github.fetch',side_effect=RuntimeError),self.assertRaises(RuntimeError):
            runpy.run_path('scripts/generate_profile.py',run_name='__main__')
        self.assertEqual(old,Path('README.md').read_bytes())
    def test_cards(self):
        md,imgs=generate(dict(d,projects=[['test'+str(i),'C++',1,0,0,'<script>'] for i in range(6)]))
        self.assertEqual(md.count('https://github.com/merdocs/test'),6)
        self.assertNotIn('<script>',md)
    def test_lifetime(self):
        from calculate_cultivation import history
        a=d['days']
        self.assertEqual(history(a,d['joined'],d['end']),history(a+a,d['joined'],d['end']))
        with self.assertRaises(ValueError):history(a[1:],d['joined'],d['end'])
        with self.assertRaises(ValueError):history(a+[[a[0][0],-1]],d['joined'],d['end'])
    def test_year_boundary(self):
        from calculate_cultivation import history
        a=[['2024-12-31',2],['2025-01-01',1]]
        self.assertEqual(history(a,a[0][0],a[1][0]),(3,{0:'2024-12-31'}))
    def test_seals(self):
        from art import pic
        self.assertEqual(len({pic('relic'+str(i),0,0,50,50) for i in range(6)}),6)
    def test_markdown_and_motion(self):
        import xml.etree.ElementTree as ET
        md=Path('README.md').read_text()
        self.assertGreater(len(md.splitlines()),15)
        self.assertNotIn(chr(92)+'n',md)
        paths=re.findall(r'(?:src|srcset)="([^"]+)"',md)
        self.assertGreaterEqual(len(paths),20)
        for p in paths:
            root=ET.parse(p.split("?")[0]).getroot()
            anims=[el for el in root.iter() if el.tag.split('}')[-1].startswith('animate')]
            self.assertEqual(bool(anims),'/generated/' in p)
            self.assertNotIn('script>',Path(p.split("?")[0]).read_text())
    def test_heatmap(self):
        import xml.etree.ElementTree as ET
        def cells(folder):
            r=ET.parse('assets/'+folder+'/contributions.svg')
            return [e.attrib['fill'] for e in r.iter() if e.get('width')=='14' and e.get('fill')!='none']
        self.assertEqual(len(cells('generated')),365)
        self.assertEqual(cells('generated'),cells('fallback'))
