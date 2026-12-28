"""Celestial Engine. Geometry uses public counts, never arbitrary labels from the API."""
from math import cos, sin, pi, log1p
from random import Random
from art import anim, blade, blue, gold, motion, ring, silver, svg, text, white
from calculate_cultivation import calendar, history, rank
from lang51 import theme

def frame(height, body):
    dust=''.join(f'<circle cx="{(73*i*i+17)%1000}" cy="{(i*47)%height}" r="{.3+i%4*.29}" opacity=".34" fill="{silver}"/>' for i in range(120))
    defs='<defs><radialGradient id="aurora"><stop stop-color="#74e3ff" stop-opacity=".43"/><stop offset="1" stop-color="#729fea" stop-opacity="0"/></radialGradient></defs>'
    result=theme('analytics',svg(height,defs+dust+body))
    return result.replace('#173352','#102945').replace('#07101f','#070D17').replace('</svg>','<style>@media(prefers-color-scheme:light){.trail{stroke:#317298}.jewel{fill:#285274}}</style></svg>')

def star(x,y,r=4,c=blue):
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({r/5:.2f})">'
            '<circle r="23" fill="url(#aurora)"/>'
            f'<path class="jewel" d="M0 -9Q0 0 -6 0Q0 0 0 9Q0 0 6 0Q0 0 0 -9" fill="{c}"/></g>')

def arc(path, strength=.6, color=blue, speed=0):
    start=f'<path d="{path}" fill="none" class="trail" stroke="{color}" '
    s=start+f'opacity="{strength}" stroke-width="1.25"/>'
    if speed:
        s+=start+f'pathLength="100" stroke-width="3" stroke-dasharray="5 95">{anim("0;-100",speed,"stroke-dashoffset")}</path>'
    return s

def matrix(en):
    names=['GitHub API','Data validation','Generative art','SVG renderer','Verification','GitHub Profile'] if en else ['GitHub API','Lọc dữ liệu','Sinh địa hình','Dựng SVG','Kiểm thử','Hồ sơ GitHub']
    points=[(195,70),(500,39),(805,70),(805,272),(500,303),(195,272)]
    flow='M195 70Q320 39 500 39Q680 39 805 70C984 98 984 245 805 272Q680 303 500 303Q320 303 195 272'
    b=arc(flow,.46,silver,12)
    b+=ring(500,171,92,silver,96,36)+ring(500,171,73,blue,-80,12)
    for j,(x,y) in enumerate(points):
        b+=arc(f'M500 171L{x} {y}',.16)
        b+=star(x,y,6,white)+text(x,y-9 if j<3 else y+32,names[j],22)
    b+='<ellipse cx="500" cy="171" rx="174" ry="74" fill="url(#aurora)"/>'
    b+=text(500,167,'CELESTIAL',25,white,spacing=4)+text(500,198,'ENGINE',19,gold,spacing=6)
    return frame(355,b)

def universe(d,en):
    repo=d.get('flagship')
    if not repo:
        return frame(175,ring(130,88,67)+text(570,95,'Awaiting public Git history' if en else 'Đang chờ lịch sử Git công khai'))
    b='<ellipse cx="254" cy="177" rx="230" ry="144" fill="url(#aurora)"/>'
    b+='<g transform="translate(252 177) rotate(-23)">'
    for j in range(min(6,repo['branches'])):
        b+=f'<ellipse class="trail" rx="{215-15*j}" ry="{65+4*j}" stroke="{silver}" stroke-width="1.4" opacity=".52" fill="none" transform="rotate({j*27})"/>'
    for j in range(min(repo['merges'],10)):
        b+=arc(f'M-152 {-108+j*12}Q-116 {j*5} 0 0',.4,gold,8)
    for j in range(min(120,repo['commits'])):
        t=j*2.39996
        b+=star(202*cos(t),65*sin(t),2+j%4,silver)
    for j in range(min(10,repo['releases'])):
        t=j*2.39996
        b+=f'<circle cx="{143*cos(t):.1f}" cy="{76*sin(t):.1f}" r="11" fill="url(#metal)"/>'
    for j in range(min(20,repo['tags'])):
        b+=star(177*cos(j),95*sin(j),7,gold)
    b+='</g>'+ring(252,177,108,silver,-170,48)+blade(252,177,1.03)
    b+=text(540,65,'merdocs / merdocs',32,white,'start')
    labels=('Owner commits','Merge commits','Branches','Tags','Releases') if en else ('Commit chủ kho','Commit hợp nhất','Nhánh','Thẻ Git','Bản phát hành')
    for j,name in enumerate(('commits','merges','branches','tags','releases')):
        y=113+40*j
        b+=text(540,y,labels[j],23,silver,'start')+text(940,y,repo[name],24,blue,'end','monospace')
    b+=text(540,327,'Commits by @merdocs · default branch' if en else 'Commit của @merdocs · nhánh mặc định',18,gold,'start')
    return frame(360,b)

def dna(d,en):
    dates,v,*_=calendar(d['days'],d['end'])
    strands=[[],[]]
    b=''
    for i,a in enumerate(v):
        x=45+2.5*i
        y=round(52*sin(i*pi/52),2)
        for k in range(2):
            strands[k].append(f'{x} {121+(-1)**k*y:.2f}')
        if i%4==0:b+=arc(f'M{x} {121-y:.2f}v{2*y:.2f}',.14,silver)
        if a:
            radius=2+min(4,log1p(a))
            b+=f'<g data-day="{dates[i]}" data-count="{a}">'+star(x,121+y,radius,white)+star(x,121-y,radius,gold)+'</g>'
    for path,color in zip(strands,(blue,silver)):
        b+=arc('M'+' '.join(path),.77,color,30)
    b+=text(500,37,'DNA    /    365 DAYS' if en else 'DNA    /    365 NGÀY',23,silver,spacing=3)
    b+=text(46,216,dates[0],19,silver,'start')+text(954,216,dates[-1],19,silver,'end')
    b+=text(500,216,'One pair per active day' if en else 'Mỗi cặp sao là một ngày hoạt động',20,gold)
    return frame(242,b)

def timeline(en):
    b=arc('M60 144C250 40 350 218 500 126S772 218 940 115',.22)
    b+=arc('M60 123H940',.75,silver,16)
    versions=['V3LITE','V5','V5.1','V6']
    titles=['Swordheart','Genesis','Ascension','Cold Moon'] if en else ['Kiếm Tâm','Sáng Thế','Phá Cảnh','Hàn Nguyệt']
    for i,label in enumerate(versions):
        x=137+242*i
        b+=text(x,63,label,33,white)+ring(x,123,25+i*4,blue,72,12)+star(x,123,6+i,gold)
        b+=text(x,207,titles[i],25,white)+text(x,241,f'{27+(i==3)}.12.2026',18,silver,'middle','monospace')
    return frame(270,b)

def imprint(d,en):
    total,medals=history(d['days'],d['joined'],d['end'])
    tier=rank(total)[0]
    rnd=Random(str(d['uid'])+d['joined'])
    phase=rnd.uniform(0,2*pi)
    direction=rnd.choice((-1,1))
    palette=(blue,silver,gold,'#A78BFA','#91CAFF')
    color=palette[(sum(map(ord,''.join(sorted(d['langs']))))+tier)%len(palette)]
    x,y=500,177
    b=ring(x,y,154,silver,132*direction,36+3*tier)+ring(x,y,124,color,-86*direction,24)
    for j in range(1+len(medals)):
        r=91-8*j
        b+=f'<circle class="trail" cx="500" cy="177" r="{r}" fill="none" stroke="{silver}" opacity=".55" stroke-dasharray="2 7"/>'
    for sign in (-1,1):
        for j in range(5):
            b+=arc(f'M{500+sign*108} {178+j*3}Q{500+sign*252} {84+j*19} {500+sign*492} {186-j*10}',.32,color)
    points='M449 207L453 149L500 193L547 149L551 207'
    b+=arc(points,.82,white,12)
    for a,h in [(449,207),(453,149),(500,193),(547,149),(551,207)]:
        b+=star(a,h,5)
    for j in range(min(150,total)):
        t=phase+j*2.39996
        radius=160+rnd.random()*310
        b+=star(x+radius*cos(t),y+142*sin(t),1+rnd.random()*2,color)
    b+=text(58,64,'CELESTIAL',19,silver,'start',spacing=4)
    b+=text(942,305,'FINGERPRINT' if en else 'ĐẠO ẤN',19,gold,'end',spacing=4)
    return frame(355,b)

def images(d,en=False):
    return dict(matrix=matrix(en),universe=universe(d,en),dna=dna(d,en),timeline=timeline(en),imprint=imprint(d,en))
