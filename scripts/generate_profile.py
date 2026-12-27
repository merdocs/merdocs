from ascension import pulse, panel, publish
from art import *
from genesis import genesis
from scroll import terminal, documents
from calculate_cultivation import *
from fetch_github import fetch
from xml.etree import ElementTree as ET
import sys,json
def generate(d):
    dates,v,year,now,best,active,month=calendar(d['days'],d['end'])
    n,_=history(d['days'],d['joined'],d['end'])
    i,p,left=rank(n)
    c=[blue,'#A7D8FF','#A78BFA',gold][i%4]
    rows=[];images=genesis(d)
    images['terminal']=terminal(d)
    def add(name,alt,s=None,link=None):
        path='assets/generated/'+name+'.svg'
        if s:
            ET.fromstring(s)
            images[name]=s
        im=f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/fallback/{name}.svg"><img width="100%" src="{path}" alt="{escape(alt)}"></picture>'
        rows.append(f'<a href="{link}">{im}</a>' if link else im)
    rows.append('<picture><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/fallback/daylight.svg"><source media="(prefers-reduced-motion: reduce)" srcset="assets/fallback/hero.svg"><source media="(prefers-color-scheme: light)" srcset="assets/generated/daylight.svg"><img width="100%" src="assets/generated/hero.svg" alt="MERDOC · ASCENSION · Phá cảnh"></picture>')
    rows.append('[English](README.en.md)　 ·　 [墨塵](STUDIO.md)　 ·　 [Niên giám](YEAR.md)　 ·　 [Ảnh tĩnh](assets/fallback)')
    add('profile','Mặc Trần · Nghịch Thiên Kiếm Tu · Vạn Kiếm Tông',link='STUDIO.md')
    rows.append('Có những đêm ngồi viết code đến sáng. Có những ngày chỉ sửa được một lỗi.  \nVẫn đang học, vẫn đang xây dựng những thứ mình thích. Đường còn dài, cứ đi tiếp.')
    rows.append(f"**{d['repos']}** động phủ công khai　·　**{d['stars']}** tinh tú　·　**{d['followers']}** đạo hữu　·　Nhập đạo **{d['joined']}**")
    add('pulse','Nhịp đóng góp trong 90 ngày',pulse(d))
    msg=f'Còn {left} tu vi tới {levels[i+1]}' if left else 'Viên mãn'
    b=ring(210,165,138,c,48,18+i*3)+ring(210,165,110,silver,-32)+f'<g>{anim(".38;1;.38",5)}{ring(210,165,78,c,16)}</g>'+blade(210,165,1.12)
    for a in (0,90,180,270):
        b+=f'<g transform="rotate({a} 210 165)"><circle r="3" fill="{c}" cx="210" cy="29">{motion("0 0;0 118",4,start=a/90)}{anim("0;1;0",4,start=a/90)}</circle></g>'
    b+=text(652,64,'02   /   ĐẠO CƠ',21,silver,spacing=2)+text(652,139,levels[i],58,c)+text(652,191,f'{n} tu vi   ·   {p:.1f}%',31)+rect(402,219,500,5,'#344758')+rect(402,219,5*p,5,c)+text(652,278,msg,28)
    add('cultivation',f'{levels[i]} · {n} tu vi · {msg}',svg(330,b))
    rows.append(f'Mỗi đóng góp công khai từ {d["joined"]} đến {d["end"]} UTC tính một điểm tu vi. Cảnh giới chỉ để giải trí.')
    add('skyline','Thiên tượng · thần binh và linh thú')
    add('skills','HTML · CSS · JavaScript · Python')
    projects=d['projects']
    add('map','Cửu Thiên Sơn Hà Đồ',world(projects))
    places=['Thanh Vân Phong','Vạn Kiếm Sơn','Thiên Cơ Các','Tử Lôi Cốc','Hàn Nguyệt Cung','Thượng Cổ Bí Cảnh']
    weapons=['Vấn Đạo Kiếm','Vô Tự Thiên Thư','Cửu Chuyển Linh Đỉnh','Trấn Hồn Tháp','Thiên Lôi Ấn','Huyết Nguyệt Kiếm']
    if not projects:add('forge','Thần binh đang được luyện hóa.')
    for j,(name,lang,num,stars,forks,desc) in enumerate(projects):
        if not re.fullmatch('[a-zA-Z0-9_.-]+',name):raise ValueError()
        b='<g>'+motion('0 -4;0 4;0 -4',6)+pic('relic'+str(j),24,24,156,156)+'</g>'+ring(102,102,87,[blue,gold,'#FFA663','#AC92FF','#74b9ff','#FF8888'][j])
        b+=text(220,55,f'0{j+1}   /   {places[j]}   ·   {weapons[j]}',26,silver,'start')+text(220,114,name[:28],31,white,'start')+text(220,164,f'{lang}  ·  {num} commits  ·  {stars} sao  ·  {forks} forks',23,blue,'start')
        add('card'+str(j),name,svg(205,b),'https://github.com/merdocs/'+name)
        rows.append('**'+name+'** '+re.sub(r'[^\w .,À-ỹ-]',' ',desc[:140]))
    colors=['#142c47','#2e6388','#82BEFA','#74E3FF','#fff3c8']
    b=pic('sky',0,0,1000,238,.66)+chapter(6,'Vạn Cổ Trường Hà')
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
    rows.append(f'**365 ngày gần nhất** · Chuỗi hiện tại **{now} ngày** · Dài nhất **{best} ngày** · Tháng mạnh nhất **{month}**')
    b=chapter(7,'Thiên Cơ Kính')+ring(155,183,101,silver,60,8)+ring(155,183,77,blue,-36,8)+blade(155,183,.74)
    langs=Counter(d['langs'])
    for j,(lang,count) in enumerate(langs.most_common(4)):
        y=100+j*54
        b+=text(294,y+10,lang,25,white,'start')+rect(505,y-6,330*count/sum(langs.values()),13,[blue,silver,'#A78BFA',gold][j])+text(897,y+10,f'{count/sum(langs.values()):.1%}',23)
    if not langs:b+=text(610,190,'Chưa có kho gốc xác định ngôn ngữ',26)
    add('analytics','Ngôn ngữ chính theo số kho công khai có ngôn ngữ, trừ fork',svg(308,b))
    rows.append('Tỷ lệ theo số kho công khai có ngôn ngữ chính, trừ fork.  \n**{}** commit · **{}** pull request · **{}** issue trong 365 ngày.'.format(*d['counts']))
    add('stars','Tinh đồ MERDOC',link='YEAR.md')
    add('contact','GitHub @merdocs',link='https://github.com/merdocs')
    rows.append(panel('footer','Người sáng tạo','footerlight'))
    md='\n\n'.join(rows)+'\n'
    # Separate V5 images from previously cached V3 files sharing their names.
    md=re.sub(r'(assets/(?:generated|fallback)/[a-z0-9]+[.]svg)"',r'\1?v=ascension51"',md)
    return md,images
if __name__=='__main__':
    data=json.loads(Path('public.json').read_text()) if '--offline' in sys.argv else fetch()
    md,images=generate(data)
    for name,s in images.items():save(name,s)
    for folder in ('generated','fallback'):
        for path in Path('assets',folder).glob('card*.svg'):
            if path.stem not in images:
                path.unlink()
                path.with_name('en'+path.name).unlink(missing_ok=True)
    documents(data)
    publish(data,md)
    Path('README.md').write_text(md)
    Path('public.json').write_text(json.dumps(data,sort_keys=True,ensure_ascii=False))
