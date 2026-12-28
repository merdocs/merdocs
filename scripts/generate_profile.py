from ascension import pulse, panel
from art import *
from genesis import genesis
from scroll import terminal
from calculate_cultivation import *
from fetch_github import fetch
from xml.etree import ElementTree as ET
import sys,json
def core(d):
    dates,v,year,now,best,active,month=calendar(d['days'],d['end'])
    n,_=history(d['days'],d['joined'],d['end'])
    i,p,left=rank(n)
    c=[blue,'#A7D8FF','#A78BFA',gold][i%4]
    images=genesis(d)
    images['terminal']=terminal(d)
    def add(name,alt,s=None,link=None):
        if s:
            ET.fromstring(s)
            images[name]=s
    add('pulse','Nhịp đóng góp trong 90 ngày',pulse(d))
    msg=f'Còn {left} tu vi tới {levels[i+1]}' if left else 'Viên mãn'
    b=ring(210,165,138,c,48,18+i*3)+ring(210,165,110,silver,-32)+f'<g>{anim(".38;1;.38",5)}{ring(210,165,78,c,16)}</g>'+blade(210,165,1.12)
    for a in (0,90,180,270):
        b+=f'<g transform="rotate({a} 210 165)"><circle r="3" fill="{c}" cx="210" cy="29">{motion("0 0;0 118",4,start=a/90)}{anim("0;1;0",4,start=a/90)}</circle></g>'
    b+=text(652,64,'04   /   ĐẠO CƠ',21,silver,spacing=2)+text(652,139,levels[i],58,c)+text(652,191,f'{n} tu vi   ·   {p:.1f}%',31)+rect(402,219,500,5,'#344758')+rect(402,219,5*p,5,c)+text(652,278,msg,28)
    add('cultivation',f'{levels[i]} · {n} tu vi · {msg}',svg(330,b))
    projects=d['projects']
    add('map','Cửu Thiên Sơn Hà Đồ',world(([['merdocs']] if d.get('flagship') else [])+projects))
    places=['Thanh Vân Phong','Vạn Kiếm Sơn','Thiên Cơ Các','Tử Lôi Cốc','Hàn Nguyệt Cung','Thượng Cổ Bí Cảnh']
    weapons=['Vấn Đạo Kiếm','Vô Tự Thiên Thư','Cửu Chuyển Linh Đỉnh','Trấn Hồn Tháp','Thiên Lôi Ấn','Huyết Nguyệt Kiếm']
    for j,(name,lang,num,stars,forks,desc) in enumerate(projects):
        if not re.fullmatch('[a-zA-Z0-9_.-]+',name):raise ValueError()
        b='<g>'+motion('0 -4;0 4;0 -4',6)+pic('relic'+str(j),24,24,156,156)+'</g>'+ring(102,102,87,[blue,gold,'#FFA663','#AC92FF','#74b9ff','#FF8888'][j])
        b+=text(220,55,f'0{j+1}   /   {places[j]}   ·   {weapons[j]}',26,silver,'start')+text(220,114,name[:28],31,white,'start')+text(220,164,f'{lang}  ·  {num} commits  ·  {stars} sao  ·  {forks} forks',23,blue,'start')
        add('card'+str(j),name,svg(205,b),'https://github.com/merdocs/'+name)
    colors=['#142c47','#2e6388','#82BEFA','#74E3FF','#fff3c8']
    b=pic('sky',0,0,1000,238,.66)+chapter(11,'Vạn Cổ Trường Hà')
    offset=(date.fromisoformat(dates[0]).weekday()+1)%7
    weeks=[0]*53
    for j,(day,a) in enumerate(zip(dates,v)):
        k,l=divmod(j+offset,7);weeks[k]+=a
        x=40+k*17.4
        b+=rect(x,250+l*17,14,14,colors[min(4,a)])
        if day.endswith('-01'):b+=text(x,397,'T'+str(int(day[5:7])),17)
    b+=flight('M'+' L'.join(f'{47+k*17.4:.1f} {214-121*a/max(1,max(weeks)):.1f}' for k,a in enumerate(weeks)))
    b+='<g>'+motion('0 0;911 0',24)+anim('0;.85;.85;0',24)+''.join(f'<rect x="40" y="{250+j*17}" width="14" height="14" fill="none" stroke="#b9ebff" stroke-width="1"/>' for j in range(7))+'</g>'
    b+=text(235,448,f'{year} đóng góp   ·   {active} ngày',29)
    for j,a in enumerate(colors):b+=rect(535+j*82,429,19,19,a)+text(580+j*82,446,['0','1','2','3','4+'][j],19)
    add('contributions',f'{year} đóng góp trong 365 ngày',svg(478,b))
    b=chapter(13,'Thiên Cơ Kính')+ring(155,183,101,silver,60,8)+ring(155,183,77,blue,-36,8)+blade(155,183,.74)
    langs=Counter(d['langs'])
    for j,(lang,count) in enumerate(langs.most_common(4)):
        y=100+j*54
        b+=text(294,y+10,lang,25,white,'start')+rect(505,y-6,330*count/sum(langs.values()),13,[blue,silver,'#A78BFA',gold][j])+text(897,y+10,f'{count/sum(langs.values()):.1%}',23)
    if not langs:b+=text(610,190,'Chưa có kho gốc xác định ngôn ngữ',26)
    add('analytics','Ngôn ngữ chính theo số kho công khai có ngôn ngữ, trừ fork',svg(308,b))
    return images

from lang51 import english,theme
import arsenal6,universe6
from datetime import datetime

def report(d,en=False):
    n,marks=history(d['days'],d['joined'],d['end'])
    dates,v,total,cur,longest,active,month=calendar(d['days'],d['end'])
    i,p,left=rank(n)
    suffix='.en.md' if en else '.md'
    def tr(vi,eng):return eng if en else vi
    def art(name,title='',day=None,link=None):
        name=('en' if en and name not in ('last','twins','life','portal') else '')+name
        if en and day and day!='lastday':day='en'+day
        im=panel(name,title or name,day)
        return f'<a href="{link}">{im}</a>' if link else im
    a=[art('hero6','MERDOC · 寒月神境','day6'),
       tr('[English](README.en.md)','[Tiếng Việt](README.md)')+'　·　[仙 '+tr('Tiên đạo','Art')+'](STUDIO'+suffix+')　·　[劍 '+tr('Kiếm đạo','Engineering')+'](ENGINE'+suffix+')　·　[道 '+tr('Đại đạo','History')+'](CHANGELOG'+suffix+')',
       art('moonface','Mặc Trần','sunface','STUDIO'+suffix),
       tr('**02　Thiên Đạo Mệnh Thư**','**02　The Celestial Scroll**'),
       tr('Có những đêm ngồi viết code đến sáng. Có những ngày chỉ sửa được một lỗi.  \nVẫn đang học, vẫn đang xây dựng những thứ mình thích.  \nĐường còn dài, cứ đi tiếp.','Some nights I write code until sunrise. Some days I fix a single bug.  \nI’m still learning and building things I like.  \nThere’s a long way to go. I’ll keep walking.'),
       tr("Nhập đạo","Joined")+f" **{d['joined']}**　·　**{d['repos']}** "+tr('kho công khai','public repos')+f"　·　**{d['stars']}** "+tr('sao','stars')+f"　·　**{d['followers']}** "+tr('người theo dõi','followers'),
       art('pulse','Pulse'),tr('**03　Nguyên Thần Chân Thân**','**03　Spirit Form**'),art('life','Mặc Trần',link='assets/studio/hours'+suffix),
       art('cultivation',tr('Nghịch Thiên Tu Luyện','Cultivation')),
       tr(f"Mỗi đóng góp công khai từ {d['joined']} đến {d['end']} UTC tính một điểm tu vi. Cảnh giới chỉ để giải trí.",f"Each public contribution from {d['joined']} to {d['end']} UTC counts once. The realms are fictional."),
       art('skyline','UTC+7'),art('weapon','Vấn Đạo Kiếm',link='ARMORY'+suffix),art('beast',tr('Linh thú','Companion'),link='ARMORY'+suffix),art('library6','Stack'),art('rack','Blades'),
       art('map',tr('Cửu Thiên Sơn Hà Đồ','World map'),link='ENGINE'+suffix),tr('**10　Thiên Công Khai Vật**','**10　The Celestial Workshop**')]
    if d.get('flagship'):
        a.extend([art('flag','MERDOC Celestial Engine',link='https://github.com/merdocs/merdocs'),tr('Kho hồ sơ điều khiển cả bức tranh. Số commit và ngày cập nhật chỉ tính @merdocs trên nhánh mặc định.','This profile repository drives the scroll. Commit count and latest date cover @merdocs on the default branch.')])
    for j,r in enumerate(d['projects']):
        a.append(art('card'+str(j),r[0],link='https://github.com/merdocs/'+r[0]))
    a.extend([art('contributions','365 '+tr('ngày','days')),
        tr(f'Chuỗi hiện tại **{cur} ngày** · Dài nhất **{longest} ngày** · Tháng mạnh nhất **{month}**',f'Current streak **{cur} days** · Longest **{longest} days** · Peak month **{month}**'),
        art('terrain','365',link='YEAR.md'),tr('**12　Thiên Cơ Đại Trận**','**12　Celestial Architecture**'),art('matrix','Celestial Engine',link='ENGINE'+suffix),
        art('terminal','Immortal Terminal'),tr('**13　Tinh Hà Vô Tận**','**13　Infinite Galaxy**'),art('analytics','Languages'),
        tr('Tỷ lệ theo số kho công khai có ngôn ngữ chính, trừ fork.  \n{} commit · {} pull request · {} issue trong 365 ngày.','Share of public repositories by primary language, excluding forks and unclassified repos.  \n{} commits · {} pull requests · {} issues over 365 days.').format(*d['counts']),
        art('universe','Git · merdocs/merdocs'),art('stars','MERDOC',link='YEAR.md'),
        tr('**14　Luân Hồi Ký**','**14　Time Capsule**'),art('timeline','History',link='CHANGELOG'+suffix),art('contact','GitHub @merdocs',link='https://github.com/merdocs'),
        '[GitHub Issues](https://github.com/merdocs/merdocs/issues/new)　·　[Studio](STUDIO'+suffix+')　·　[墨塵](assets/studio/vault'+suffix+')',
        tr('**16　Song Sinh Chi Giới**','**16　Twin Worlds**'),art('twins','Developer × Immortal'),tr('**17　Thiên Ngoại Thiên**','**17　Beyond the Heavens**'),art('last','The world sleeps. The code remains.','lastday')])
    return '\n\n'.join(a)+'\n'

def generate(d):
    images=core(d)
    images['contact']=Path('assets/generated/contact.svg').read_text().replace('08    /','15    /')
    n,marks=history(d['days'],d['joined'],d['end'])
    i,progress,left=rank(n)
    if 90<=progress<100:
        images['cultivation']=images['cultivation'].replace('</svg>',f'<path d="M926 106l-32 49h24l-19 42" fill="none" stroke="#A78BFA" stroke-width="4">{anim(".3;1;.3",4)}</path></svg>')
    if d.get('flagship'):
        f=d['flagship']
        b='<g>'+motion('0 -5;0 5;0 -5',6)+pic('relic0',27,26,164,164)+'</g>'+ring(109,108,93,blue,30)
        b+=text(232,58,'MERDOC   /   CELESTIAL ENGINE',31,white,'start')+text(232,111,'merdocs/merdocs    ·    Python    /    SVG',26,silver,'start')
        b+=text(232,166,f"{f['commits']} commits   ·   {f['stars']} ★   ·   {f['forks']} forks   ·   {f['updated']}",23,blue,'start')
        images['flag']=svg(217,b)
    for name,s in list(images.items()):
        s=theme(name,s)
        images[name]=s
        images['en'+name]=english(s)
    for en in [False,True]:
        for module in (universe6,arsenal6):
            for key,v in module.images(d,en).items():images[('en' if en else '')+key]=v
    t=datetime.fromisoformat(d['scene_at'])
    idx=12 if d['end'] in marks.values() and n else 10 if d['days'][-1][1] else (t.hour//2+t.month//3+i)%11+1
    life=Path('assets/studio/life%02d.svg'%idx).read_text()
    images['life']=life
    for s in images.values():ET.fromstring(s)
    return report(d),images

if __name__=='__main__':
    data=json.loads(Path('public.json').read_text()) if '--offline' in sys.argv else fetch()
    md,imgs=generate(data)
    for name,s in imgs.items():save(name,s)
    for name in ['hero6','day6','enhero6','enday6','moonface','sunface','enmoonface','ensunface','last','lastday']:
        path=Path('assets/generated/'+name+'.svg')
        target=Path('assets/fallback/'+name+'.svg')
        if not target.exists():target.write_text(still(path.read_text()))
    for folder in ('generated','fallback'):
        for path in Path('assets',folder).glob('*card*.svg'):
            if re.fullmatch(r'(en)?card[0-9]+',path.stem) and path.stem not in imgs:path.unlink()
    counts=Counter()
    for day,value in data['days']:counts[day[:4]]+=value
    Path('YEAR.md').write_text('# MERDOC · Niên giám / Yearbook\n\nUTC · '+data['end']+'\n\n'+'\n'.join(f'- **{y}** · {a}' for y,a in sorted(counts.items()))+'\n\n![DNA](assets/generated/dna.svg)\n\n![M](assets/generated/imprint.svg)\n\n[MERDOC](README.md)\n')
    Path('README.en.md').write_text(report(data,True))
    Path('README.md').write_text(md)
    Path('public.json').write_text(json.dumps(data,sort_keys=True,ensure_ascii=False))
