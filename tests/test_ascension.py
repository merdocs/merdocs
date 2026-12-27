import sys,unittest,json,re
from pathlib import Path
sys.path.insert(0,'scripts')
from ascension import weather,pulse
from lang51 import theme
class Ascension(unittest.TestCase):
    def test_weather(self):
        self.assertEqual(weather(300,1,True),'Nhật thực')
        self.assertEqual(weather(200,1,True),'Bình minh')
        self.assertEqual(weather(200,1),'Thiên lôi')
        self.assertEqual(weather(200,0),'Sương mù')
    def test_graph(self):
        d=json.loads(Path('public.json').read_text())
        d['days']=[[date,0] for date,value in d['days']]
        s=pulse(d)
        self.assertEqual(re.findall(r"\d+,143[.]00",s.split("points=")[1].split(chr(34))[1]),[f"{224+i*8},143.00" for i in range(90)])
        self.assertEqual(theme('pulse',s),theme('pulse',theme('pulse',s)))
    def test_studio(self):
        for page in ('STUDIO.md','STUDIO.en.md','README.en.md'):
            for path in re.findall(r'(?:src|srcset)="([^"]+)"',Path(page).read_text()):
                self.assertTrue(Path(path).is_file())
