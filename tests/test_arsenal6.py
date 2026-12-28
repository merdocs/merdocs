"""Cross-check thresholds against both sets of public chapter art."""
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree
from bisect import bisect_right
import sys
sys.path.insert(0, 'scripts')
from arsenal6 import WEAPONS, COMPANIONS, BEAST_EN, BLADE_EN, LIMITS, steps, images, cycles, still

class ArsenalTest(TestCase):
    def test_unlocked_forms(self):
        day='2026-12-28'
        for n in sorted(set(LIMITS+tuple(steps))):
            for value in (max(n-1,0),n):
                d=dict(joined=day,end=day,days=[[day,value],[day,value]])
                for en in (False,True):
                    result=images(d,en)
                    for key,labels,milestones in (
                        ('weapon', BLADE_EN if en else WEAPONS,LIMITS),
                        ('beast',BEAST_EN if en else COMPANIONS,steps[:9])):
                        self.assertIn(labels[bisect_right(milestones,value)-1],result[key])

    def test_cycle(self):
        for en in (False,True):
            s=cycles(en)
            ElementTree.fromstring(s)
            self.assertNotIn('<animate',still(s))
            self.assertEqual(6,sum('/   ' in t.text and t.text[0].isdigit()
                                    for t in ElementTree.fromstring(s).iterfind('./{*}text')))
