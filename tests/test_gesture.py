"""Regression checks for both ASCENSION titles and the isolated cast."""
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree as ET
import re

class Motion(TestCase):
    def test_actor(self):
        for name in ('hero','daylight'):
            root=ET.parse(f'assets/generated/{name}.svg')
            actor=root.find('.//*[@id="actor"]')
            self.assertIsNotNone(actor)
            self.assertIsNone(actor.find('.//{*}animateTransform[@calcMode="discrete"]'))
            for joint in ("spine","neck","shoulder","elbow","wrist","jade","hem","ponytail"):
                track=actor.find(f'.//*[@id="{joint}"]/{{*}}animateTransform')
                self.assertEqual(track.get("dur"),"24s")
                frames=track.get("values").split(";")
                self.assertEqual(frames[0],frames[-1])
                self.assertGreater(len(set(frames)),10)
            self.assertGreaterEqual(len(actor.findall('.//{*}animate[@attributeName="d"]')),8)
            for n in root.iter():
                if 'keyTimes' not in n.attrib: continue
                times=list(map(float,n.get('keyTimes').split(';')))
                self.assertEqual((times[0],times[-1]),(0,1))
                self.assertEqual(times,sorted(set(times)))
                self.assertEqual(len(times),len(n.get('values').split(';')))
            static=Path(f'assets/fallback/{name}.svg').read_text()
            self.assertNotIn('<animate',static)
            self.assertIn('以碼為劍，以心問道',static)
            self.assertEqual(len(re.findall('data:image/webp;',static)),1)

    def test_worlds_have_different_layers(self):
        a,b=[ET.parse(f'assets/generated/{name}.svg') for name in ('hero','daylight')]
        for tag in ('jpeg','webp'):
            def layer(doc):
                return next(im.get('href') for im in doc.iterfind('.//{*}image')
                            if im.get('href','').startswith('data:image/'+tag))
            self.assertNotEqual(layer(a),layer(b))
