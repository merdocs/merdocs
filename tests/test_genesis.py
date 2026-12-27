from collections import Counter
from datetime import datetime,timedelta,timezone
import json,sys,unittest
from pathlib import Path
import xml.etree.ElementTree as ET
sys.path.insert(0,'scripts')
from genesis import genesis,scene_time,event,HOURS,LOCAL,COMPANIONS,LIMITS,WEAPONS,skyline
from art import still

class Genesis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=json.loads(Path('public.json').read_text())

    def test_deterministic(self):
        d=self.d
        self.assertEqual(genesis(d),genesis(dict(d,days=d['days'][::-1]+d['days'])))
        with self.assertRaises(ValueError):
            genesis(dict(d,days=d['days']+[[d['days'][0][0],-1]]))

    def test_svg_and_fallback(self):
        images=genesis(self.d)
        self.assertEqual(set(images),{'stars','terrain','skyline'})
        for name,image in images.items():
            ET.fromstring(image)
            ET.fromstring(still(image))
            self.assertNotIn('<animate',still(image))
            self.assertNotIn('GITHUB_TOKEN',image)
            self.assertIn('<animate',image)

    def test_daily_columns(self):
        s=genesis(self.d)['terrain']
        grid=ET.fromstring(s)
        self.assertEqual(len(grid.findall('.//{*}use')),365)
        actual={e.attrib['data-day']:int(e.attrib['data-count']) for e in grid.findall('.//*[@data-day]')}
        expected={day:n for day,n in sorted(self.d['days'])[-365:] if n}
        self.assertEqual(actual,expected)

    def test_event_distribution(self):
        self.assertEqual(Counter(map(event,range(1000))),dict(enumerate([700,120,80,50,30,15,5])))
        with self.assertRaises(ValueError):
            event(1000)

    def test_time_slots(self):
        for minute in range(1440):
            utc=datetime(2026,12,31,tzinfo=timezone.utc)+timedelta(minutes=minute)
            local=utc.astimezone(LOCAL)
            slot=datetime.fromisoformat(scene_time(utc))
            self.assertEqual(slot.hour,max(h for h in HOURS if h<=local.hour))
            self.assertEqual(slot.date(),local.date())
            self.assertEqual(slot.minute,0)
            self.assertEqual(scene_time(slot),scene_time(utc))

    def test_artifacts(self):
        for i,n in enumerate(LIMITS):
            self.assertIn(WEAPONS[i],skyline(self.d,n,0))
        for i in range(12):
            self.assertIn(COMPANIONS[min(i,8)],skyline(self.d,100,i))
