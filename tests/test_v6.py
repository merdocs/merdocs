from pathlib import Path
import unittest,re
class Scroll(unittest.TestCase):
 def test_links(self):
    for f in Path('.').rglob('*.md'):
        for path in re.findall(r'(?:srcset="|src="|href="|\]\()([^")]+)',f.read_text()):
            if path.startswith(('https://','#')):continue
            self.assertTrue((f.parent/path.split('?')[0].split('#')[0]).exists(),(f,path))
 def test_dual(self):
    for loc in ('','en'):
        for name in ('hero6','day6'):
            src=Path('assets/generated',loc+name+'.svg').read_text()
            self.assertIn('performer',src)
            self.assertIn('animateTransform',src)
