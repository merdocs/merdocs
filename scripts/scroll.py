from art import *
from calculate_cultivation import *
def profile():
    b=rect(0,0,1000,365,'#edf1f2')+pic('map',0,0,1000,365,.09)+pic('face',0,0,365,365)
    for x in (160,226):
        b+=f'<g transform="translate({x} 151)"><ellipse rx="4" ry="2" fill="#a1f5ff">{anim(".08;.46;.08",4)}{motion("0 0;-1.5 0;0 0",6)}</ellipse><path fill="#422f34" d="M-13 -4Q0 -9 13 -4Q0 -9 -13 -4Z"><animate attributeName="d" keyTimes="0;.7;.72;.74;1" values="'+ ';'.join(f'M-13 -4Q0 -9 13 -4Q0 {y} -13 -4Z' for y in (-9,-9,13,-9,-9))+'" dur="6s" repeatCount="indefinite"/></path></g>'
    for j in range(6):
        d=[f'M{94+j*3} 79 Q{90+j*4} {152+v} {v+6} {221+j*5}' for v in (0,13,-6,0)]
        b+=f'<path d="{d[0]}" fill="none" stroke="#c5d7fa" opacity=".52">{anim(";".join(d),6,"d",j*.21)}</path>'
    ink='#17283b'
    for y,copy,size in [(51,'01    /    THIÊN ĐẠO MỆNH THƯ',20),(119,'MERDOC',56),(160,'@merdocs    ·    Nghịch Thiên Kiếm Tu',24),(226,'Mặc Trần    /    Vạn Kiếm Tông',27),(270,'Linh căn    Lôi – Băng      ·      Kiếm tâm    Bất Diệt',21),(314,'Bản mệnh    Vấn Đạo Kiếm      ·      Hộ pháp    Thanh Long',19)]:
        b+=text(410,y,copy,size,ink,'start')
    return svg(365,b+rect(410,185,541,1,'#8398ab')+rect(900,62,44,74,'#B83B45')+text(922,92,'墨',25)+text(922,123,'塵',25))
def library():
    b=pic('sky',0,0,1000,265,.24)+chapter(3,'Tàng Kinh Các   ·   Thiên Kiếm Phổ')
    for j,(lang,label,col) in enumerate([('HTML','Xích Viêm','#f4a087'),('CSS','Hàn Băng','#a7d8ff'),('JavaScript','Kim Lôi',gold),('Python','Thanh Xà','#9cddc9')]):
        x=143+j*237
        b+=f'<g transform="translate({x} 128)"><g>{motion("0 3;0 -4;0 3",5,start=j)}<path fill="{col}" d="M0 -57L6 -32L3 14H-3L-6 -32Z M-18 9L0 15L18 9L9 19H2V34H-2V19H-9Z"/>{ring(0,0,37,col,40,12)}</g></g>'+text(x,200,lang,27)+text(x,232,label+' Kiếm',20,col)
    return svg(265,b)
def terminal(d):
    n,_=history(d['days'],d['joined'],d['end'])
    b=rect(0,0,1000,219,'#07111F')+ring(865,110,87,'#406487')+blade(865,110,.72)
    for i,(line,col) in enumerate([('merdocs@immortal:~$ whoami',blue),('Mặc Trần  /  Vạn Kiếm Tông',white),('merdocs@immortal:~$ cultivate',blue),(f'{levels[rank(n)[0]]}   ·   {n} tu vi   ·   {d["end"]} UTC',silver)]):
        v=';'.join(str(650 if k>i else 0) for k in range(7))
        b+=f'<clipPath id="r{i}"><rect width="650" height="219">{anim(v,12,"width")}</rect></clipPath><g clip-path="url(#r{i})">'+text(46,53+i*42,line,25,col,'start','monospace')+'</g>'
    return svg(219,b)
def documents(d):
    n,_=history(d['days'],d['joined'],d['end'])
    dates,v,total,cur,longest,active,month=calendar(d['days'],d['end'])
    intro=f"""# MERDOC · Genesis

[Tiếng Việt](README.md) · [Studio](STUDIO.md) · [GitHub](https://github.com/merdocs)

![Genesis](assets/generated/daylight.svg)

I sometimes write code until sunrise. Some days I fix a single bug. I’m still learning and building things I like.

**{n} public contributions** since {d['joined']} · **{d['repos']} public repositories** · **{d['stars']} stars received** · **{d['followers']} followers**

## The path

Every public contribution counts once. This fictional rank is for fun. Current realm **{levels[rank(n)[0]]}**.

![Personal sky](assets/generated/skyline.svg)

## Tools and projects

HTML, CSS, JavaScript, Python, Git and GitHub.

![World](assets/generated/map.svg)

"""
    intro+='\n'.join(f'- [{r[0]}](https://github.com/merdocs/{r[0]})' for r in d['projects']) or 'The six gates are sealed until new projects arrive.'
    intro+=f"""

## Activity · {dates[0]} to {dates[-1]} UTC

{total} public contributions across {active} active days. Current streak {cur} days, longest {longest}. Peak month {month}.

![Calendar](assets/generated/contributions.svg)

![Two worlds](assets/generated/footer.svg)
"""
    Path('README.en.md').write_text(intro)
    counts=Counter()
    for day,value in d['days']:counts[day[:4]]+=value
    Path('YEAR.md').write_text('# Niên giám · MERDOC\n\nTổng đóng góp công khai từng năm UTC đến '+d['end']+'.\n\n'+'\n'.join(f'- **{y}** · {a}' for y,a in sorted(counts.items()))+'\n\n![Tinh đồ](assets/generated/stars.svg)\n\n[Trở về](README.md)\n')
