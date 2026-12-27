import unittest
from xml.etree import ElementTree as ET
from pathlib import Path

class Motion(unittest.TestCase):
    def test_hand(self):
        root=ET.parse('assets/generated/hero.svg')
        anim=root.find('.//{*}animateTransform[@calcMode="discrete"]')
        poses=anim.get('values').split(';')
        times=list(map(float,anim.get('keyTimes').split(';')))
        self.assertEqual(len(set(poses)),12)
        self.assertEqual(poses[0],poses[-1])
        self.assertEqual(len(poses),len(times))
        self.assertEqual(times,sorted(set(times)))
        self.assertEqual((times[0],times[-1]),(0,1))
        self.assertNotIn('<animate',Path('assets/fallback/hero.svg').read_text())
