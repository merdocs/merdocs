from art import *
from calculate_cultivation import *
from fetch_github import fetch
import json,sys,os,re
from xml.etree import ElementTree as ET
from tempfile import TemporaryDirectory
def generate(d):
    dates,v,year,now,best,active,month=calendar(d['days'],d['end'])
    n,unlocked=history(d['days'],d['joined'],d['end'])
    i,p,left=rank(n)
    c=[jade,gold,'#9F86FF','#74B9FF'][i%4]
    rows=[]
    images={}
    def add(name,alt,s,link=None):
        ET.fromstring(s)
        images[name]=s
        img=f'![{alt}](assets/generated/{name}.svg)'
        rows.append(f'[{img}]({link})' if link else img)
        if name in ('banner','map','contributions'):
            rows.append(f'[Xem ảnh tĩnh {alt}](assets/generated/{name}.static.svg)')
    add('banner','MERDOC · The Immortal Path · Nghịch Thiên Kiếm Tu',hero())
    rows.append('<p align="center"><b>Nhất niệm thành tiên, nhất kiếm khai thiên.</b><br/><i>Tu tâm giữa nhân gian, luyện kiếm giữa vạn dòng code.</i></p>')
    add('profile','Mặc Trần · Vạn Kiếm Tông · Vấn Đạo Kiếm',profile())
    rows.append('<details><summary>Đọc mệnh thư bằng văn bản</summary>\n\n**Mặc Trần** · Nghịch Thiên Kiếm Tu · Vạn Kiếm Tông  \nThiên Cơ Các · Vấn Đạo Kiếm · Lập trình và sáng tạo\n\n</details>')
    rows.append('> Giữa vạn dòng mã, ta tìm đạo của riêng mình. Mỗi dự án là một lần lịch luyện. Mỗi lỗi sai là một lần phá cảnh. Con đường phía trước còn dài, kiếm trong tay chưa từng buông.')
    rows.append(f"**{n}** tu vi · **{d['repos']}** kho công khai · **{d['stars']}** sao · **{d['followers']}** đạo hữu · Nhập đạo **{d['joined']}**")
    msg=f'Còn {left} tu vi tới {levels[i+1]}' if left else 'Đã đạt cảnh giới cuối'
    b=title(2,'Cảnh Giới Tu Luyện')+wheel(193,203,117,c,12+i)+wheel(193,203,99,gold)+sword(193,203)
    b+=text(578,132,levels[i],49,c)+text(578,185,f'{n} tu vi   /   {p:.1f}%',30)+box(368,214,420,9,'#375054')+box(368,214,4.2*p,9,c)+text(578,276,msg,27,gold)
    add('cultivation',levels[i]+' · '+msg,svg(350,b))
    rows.append(f"**{levels[i]}** · {p:.1f}% · {msg}  \n**{d['joined']} → {d['end']} UTC** · Mỗi đóng góp công khai tính 1 tu vi. Cảnh giới chỉ để giải trí.")
    add('skills','HTML · CSS · JavaScript · Git · GitHub · Vercel',skills())
    rows.append('**Kiếm pháp** · HTML, CSS, JavaScript  \n**Pháp bảo** · Git, GitHub, Vercel')
    projects=d['projects']
    add('map','Cửu Thiên Sơn Hà Đồ',world(projects))
    if not projects:rows.append('*Tiên đồ sơ khởi — Bí cảnh chưa khai mở.*')
    names=['Vấn Đạo Kiếm','Vô Tự Thiên Thư','Cửu Chuyển Linh Đỉnh','Trấn Hồn Tháp','Thiên Lôi Ấn','Huyết Nguyệt Kiếm']
    places=['Thanh Vân Phong','Kiếm Khí Trường Thành','Thiên Cơ Các','Vạn Kiếm Sơn','Tử Lôi Cốc','Thượng Cổ Bí Cảnh']
    if not projects:
        b=title(5,'Thần Binh Pháp Bảo')
        for j,t in enumerate(names):
            x=163+287*(j%3);y=160+209*(j//3)
            b+=pic('relic'+str(j),x-76,y-76,152,152,.88)+wheel(x,y,79,gold,8+j)+text(x,y+111,t,24)
        add('forge','Thần binh đang được luyện hóa.',svg(578,b+text(450,541,'Thần binh đang được luyện hóa.',30,jade)))
    else:rows.append('### 05　Thần Binh Pháp Bảo')
    for j,(name,lang,num,stars,forks,desc) in enumerate(projects):
        if not re.fullmatch('[a-zA-Z0-9_.-]+',name):raise ValueError()
        color=[jade,gold,'#ec9247','#ae89ff','#74b9ff','#e17676'][j]
        b=pic('relic'+str(j),23,33,134,134)+wheel(90,100,69,color)+text(185,55,f'0{j+1}  /  {places[j]}  ·  {names[j]}',25,color,'start')+text(185,112,name[:25],min(33,630//max(1,len(name[:25]))),white,'start')+text(185,162,f'{lang}   ·   {num} commits   ·   {stars} sao   ·   {forks} forks',23,gold,'start')
        add('card'+str(j),name,svg(200,b),'https://github.com/merdocs/'+name)
        rows.append('**'+name+'** '+re.sub(r'[^\w .,À-ỹ-]',' ',desc[:160]))
    colors=['#1b383c','#22756d','#52D6BE','#a0f4e7','#efd48b']
    b=pic('dusk',0,0,900,214,.32)+title(6,'Linh Mạch Thiên Địa')
    offset=(date.fromisoformat(dates[0]).weekday()+1)%7
    weeks=[0]*54
    for j,(day,a) in enumerate(zip(dates,v)):
        k,l=divmod(j+offset,7);weeks[k]+=a
        x=36+k*15.5
        b+=box(x,232+l*16,13,13,colors[min(4,a)])
        if day.endswith('-01'):b+=text(x,373,'T'+str(int(day[5:7])),17)
    b+=flight('M'+' L'.join(f'{42+k*15.5} {202-112*a/max(1,max(weeks)):.1f}' for k,a in enumerate(weeks[:k+1])))
    b+=text(229,421,f'{year} đóng góp  ·  {active} ngày',26,jade)
    for j,a in enumerate(colors):b+=box(504+j*62,402,18,18,a)+text(540+j*62,420,['0','1','2','3','4+'][j],17)
    add('contributions',f'{year} đóng góp trong 365 ngày',svg(454,b))
    rows.append(f'**{year} đóng góp** trong **{active} ngày hoạt động** · {dates[0]} → {dates[-1]}  \nChuỗi hiện tại **{now} ngày** · Dài nhất **{best} ngày** · Tháng mạnh nhất **{month}**. Đường kiếm tính theo tuần, mỗi ô là một ngày.')
    b=title(7,'Thiên Cơ Kính')+wheel(163,191,97)+text(163,197,d['repos'],54,jade)+text(163,232,'kho',24)
    langs=Counter(d['langs'])
    for j,(lang,count) in enumerate(langs.most_common(4)):
        y=105+j*53
        b+=text(310,y+10,lang,24,white,'start')+box(516,y-6,283*count/sum(langs.values()),15,[jade,gold,'#9F86FF','#74B9FF'][j])+text(825,y+10,count,23)
    add('analytics','Ngôn ngữ chính theo số kho gốc',svg(326,b))
    rows.append('**Ngôn ngữ chính** · '+' · '.join(f'{lang} ({count})' for lang,count in langs.most_common(4))+'  \nTheo số kho công khai có ngôn ngữ chính, loại trừ fork. Sao tính trên toàn bộ kho công khai.')
    if d['counts']:rows.append('365 ngày · **{}** commit · **{}** pull request · **{}** issue'.format(*d['counts']))
    b=title(8,'Thiên Đạo Thành Tựu')
    for j,(label,cond,ok) in enumerate([('Sơ Nhập Tiên Môn','1 đóng góp',n),('Bách Nhật Tu Hành','100 ngày',1 in unlocked),('Thiên Đạo Chứng Nhận','1.000 tu vi',n>=1000),('Khai Tông Lập Phái','1 kho mới',projects),('Vạn Kiếm Quy Tông','500 commit',d['counts'] and d['counts'][0]>=500),('Tinh Quang Hội Tụ','1 sao',d['stars']),('Đạo Tâm Bất Diệt','Chuỗi 30 ngày',6 in unlocked)]):
        y=110+j*65
        col=gold if ok else '#8da5ac'
        status=unlocked.get(j,'Đã mở') if ok else ('Chưa rõ' if j==4 and not d['counts'] else 'Phong ấn')
        b+=wheel(72,y,25,col,j+4)+text(72,y+6,j+1,17,col)+text(122,y+8,label,26,col,'start')+text(568,y+8,cond,23)+text(775,y+8,status,22,col)
    add('awards','Thành tựu theo kỳ thống kê và số kho, sao hiện tại',svg(552,b))
    rows.append('### 09　Tu Tiên Nhật Ký')
    rows.append('\n'.join(f'- `{stamp} UTC` · {act} · [{name}](https://github.com/{name})' for stamp,act,name in d['logs']) or 'Đạo hữu đang bế quan tu luyện.')
    add('contact','Truyền Âm Phù · GitHub @merdocs',svg(116,wheel(78,58,34)+text(460,70,'10   /   Truyền Âm Phù     ·     GitHub  @merdocs   ↗',29,jade)),'https://github.com/merdocs')
    rows.append('> Mỗi dòng code là một bước tu hành. Mỗi lỗi sai là một lần lịch luyện. Mỗi dự án là một lần phá cảnh. Đại đạo vô tận, đạo tâm bất diệt.')
    add('footer','Đường tu vô tận, đạo tâm bất diệt.',svg(338,pic('dusk',0,0,900,338)+mist()+petals()+box(0,210,900,128,'#0D1117',.64)+text(450,257,'Đường tu vô tận, đạo tâm bất diệt.',34)+text(450,301,'MERDOC   /   THE IMMORTAL PATH',20,gold)+seal(813,248)))
    return '\n\n'.join(rows)+'\n',images
if __name__=='__main__':
    data=json.loads(Path('public.json').read_text()) if '--offline' in sys.argv else fetch()
    md,images=generate(data)
    root=Path('assets/generated')
    for name,s in images.items():
        (root/(name+'.svg')).write_text(s)
        if name in ('banner','map','contributions'):
            still=re.sub(r'<animate(?:Transform|Motion)?\b[^>]*/>', '', s)
            ET.fromstring(still)
            (root/(name+'.static.svg')).write_text(still)
    for path in root.glob('card*.svg'):
        if path.stem not in images:path.unlink()
    Path('README.md').write_text(md)
    Path('public.json').write_text(json.dumps(data,sort_keys=True,ensure_ascii=False))
