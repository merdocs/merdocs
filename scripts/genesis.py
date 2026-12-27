"""Deterministic MERDOC art. No network, randomness or clock reads while rendering."""
from bisect import bisect_right
from datetime import datetime, timedelta, timezone
import math
from random import Random
from art import anim, motion, ring, text, rect, svg, silver, white, blue, gold, navy
from calculate_cultivation import rank, history, calendar, steps

LOCAL = timezone(timedelta(hours=7))
HOURS = (0, 5, 8, 17, 19)
SCENES = ("Thiên Kiếp Giáng Thế", "Bình Minh Khai Đạo", "Thanh Thiên Kiếm Vũ",
          "Hoàng Hôn Vấn Đạo", "Nguyệt Hạ Kiếm Tiên")
PALETTES = (("#0c102d","#7c71b8"),("#203e66","#f7bba0"),("#12406e","#a8deff"),
            ("#382744","#e28871"),("#050d1f","#5884b2"))
SEASONS = ("Đông","Xuân","Hạ","Thu")
EVENTS = ("", "Mưa sao băng", "Thanh long xuất thế", "Nhật thực",
          "Huyết nguyệt", "Cổ thần thức tỉnh", "Thiên địa đại kiếp")
WEAPONS = ("Phàm Kiếm","Thanh Linh Kiếm","Hàn Nguyệt Kiếm","Thiên Lôi Kiếm",
           "Tinh Thần Kiếm","Hư Không Kiếm","Nghịch Thiên Kiếm","Vấn Đạo Đế Kiếm")
LIMITS = (0,100,300,600,1000,2500,5000,10000)
COMPANIONS = ("Linh Hồ","Tiên Hạc","Bạch Hổ","Huyền Vũ","Chu Tước","Thanh Long",
              "Kỳ Lân","Hắc Long","Thượng Cổ Thần Long")
# Celestial line drawings. Local origin at center, y points down.
SIGNS = (
    "M-24 -26L-11 -17Q0 -21 11 -17L24 -26L19 -5L26 4L0 25L-26 4L-19 -5Z M-14 -2L-5 5M14 -2L5 5",
    "M-43 -13Q-22 -17 -4 -1Q3 5 12 -16Q15 -23 33 -19L17 -17Q14 12 -4 10L-24 16L-15 6Q-28 6 -43 -13ZM-9 -8Q-2 -23 20 -33L9 -19",
    "M-18 -12Q-33 -29 -12 -20Q0 -25 12 -20Q33 -29 18 -12Q26 9 0 24Q-26 9 -18 -12ZM0 -22V-9M-12 -15L0 -11L12 -15M-15 -4L-7 0M15 -4L7 0M-6 10H6L0 15Z",
    "M-30 10Q-3 -38 24 6L37 -11L35 9L24 11H-30ZM-15 11L-20 19M11 11L18 19M-12 -9L0 4L10 -11",
    "M-34 -25Q-27 16 0 7Q27 16 34 -25L6 -3L0 -15L-6 -3ZM0 4Q25 16 0 29Q-25 16 0 4Z",
    "M-41 20C1 30 -40 -24 7 -5S39 15 20 -14L34 -12L17 -26L7 -14L19 -14Q39 25 6 0T-41 20Z",
    "M-25 23Q-29 -7 -5 -20L-16 -31L1 -22L24 -35L10 -16L24 9L11 13L-4 1L-9 21ZM4 -8L9 -6",
    "M-37 -26L-8 -7L0 -22L8 -7L37 -26L23 10L7 2L0 29L-7 2L-23 10ZM-16 -8L0 11L16 -8",
    "M-38 -30L-10 -12L0 -31L10 -12L38 -30L21 2L26 15L0 28L-26 15L-21 2ZM-12 1L-4 5M12 1L4 5M-6 15H6",
)

def scene_time(now):
    if now.tzinfo is None:
        raise ValueError("Timezone required")
    local = now.astimezone(LOCAL)
    return local.replace(hour=HOURS[bisect_right(HOURS,local.hour)-1],
                         minute=0,second=0,microsecond=0).isoformat()

def event(ticket):
    if ticket not in range(1000):
        raise ValueError("Invalid event bucket")
    return bisect_right((700,820,900,950,980,995),ticket)

def identity(d):
    return str(d.get("uid",220682011)) + "/" + d["joined"]

def sparkle(x,y,size=3,c=white):
    return (f'<g transform="translate({x} {y})"><circle r="{size*4}" fill="url(#fog)"/>'
            f'<path fill="{c}" d="M0 {-size*2}L1 -1L{size} 0L1 1L0 {size*2}L-1 1L{-size} 0L-1 -1Z"/></g>')

def weapon(i):
    # Evolving crossguard, fuller and rune count.
    w=4+i
    a=19+2*i
    color=(silver,blue,"#b5d6ff","#ac9efa","#ffa97b","#c4a7ff","#ff879d",gold)[i]
    s=(f'<g>{motion("0 2;0 -3;0 2",5)}<path d="M0 -69 L{w} -44L4 21H-4L{-w} -44Z" fill="url(#metal)"/>'
       f'<path d="M0 -66L{w-1} -44L3 21H0Z" fill="#2c5177"/>'
       f'<path d="M{-a} {8-i}L0 19L{a} {8-i}L{a-10} 26H3V48L0 56L-3 48V26H{10-a}Z" fill="{color}"/>')
    for n in range(i):
        s+=f'<path d="M-3 {17+n*5}h6" stroke="#193854"/>'
    return s+sparkle(0,-43,3,color)+'</g>'

def skyline(d,n,rank_index):
    t=scene_time(datetime.fromisoformat(d.get("scene_at") or d["end"]+"T00:00:00+00:00"))
    local=datetime.fromisoformat(t)
    season=local.month%12//3
    phase=HOURS.index(local.hour)
    e=event(Random(identity(d)+t).randrange(1000))
    first,last=PALETTES[phase]
    s=(f'<defs><linearGradient id="air" x2="0" y2="1"><stop stop-color="{first}"/>'
       f'<stop offset=".68" stop-color="{last}"/><stop offset="1" stop-color="#07111f"/></linearGradient></defs>'
       +rect(0,0,1000,220,"url(#air)"))
    s+='<circle cx="501" cy="93" r="93" fill="url(#fog)"/>'
    moon=("#9d2841" if e==4 else "#ffedce" if phase in (1,3) else white)
    s+=f'<circle cx="501" cy="93" r="44" fill="{moon}" opacity=".94"/>'
    if e==3:
        s+='<circle cx="505" cy="94" r="43" fill="#091122"/>'
    rnd=Random(identity(d))
    for i in range(3):
        line=[]
        for x in range(0,1005,4):
            y=round(84+i*33+22*math.sin(.016*x+3*i)+13*math.cos(.034*x+i)+
                    7*math.cos(.08*x+2*i)+rnd.randrange(-5,6))
            line.append(f'{x} {y}')
        s+=f'<path d="M{"L".join(line)}V220H0Z" fill="#0b213c" opacity="{(.41,.58,.89)[i]}"/>'
        s+=f'<ellipse cx="490" cy="{106+i*34}" rx="460" ry="25" fill="url(#fog)">{motion("-140 0;115 0;-140 0",22,start=i*5)}</ellipse>'
    s+=rect(0,0,1000,220,"url(#shade)")
    for j in range(22):
        x,y=rnd.randrange(345,994),rnd.randrange(15,175)
        c=(white,"#ffbbc6","#8deacc","#ffac68")[season]
        s+=f'<ellipse cx="{x}" cy="{y}" rx="{(1.6,4,7,5)[season]}" ry="1.5" fill="{c}">{motion("-22 -65;13 69",10,start=j*.8)}{anim("0;.8;0",10,start=j*.8)}</ellipse>'
    for j in range(min(12,d["followers"])):
        s+=f'<g>{motion("0 36;8 -45",15,start=j*1.7)}{anim("0;1;0",15,start=j*1.7)}{rect(rnd.randrange(390,705),100,7,11,gold)}</g>'
    if e==1:
        for j in range(6):
            s+=f'<path d="M{490+j*90} 0l-110 38" stroke="white">{motion("0 -23;-160 103",6,start=j)}{anim("0;.8;0",6,start=j)}</path>'
    if e in (2,5):
        s+=f'<g transform="translate(579 77) scale(1.7)"><path d="{SIGNS[5 if e==2 else 8]}" stroke="{white}" stroke-width="1.2" fill="none">{anim(".2;.9;.2",6)}</path></g>'
    if phase==0 or e==6:
        s+='<path d="M590 0l-36 58h15l-46 68 25-58h-13Z" fill="#c5baff" opacity=".3">'+anim('.1;.1;.7;.2;.1;.1',7)+'</path>'
    iw=bisect_right(LIMITS,n)-1
    ic=min(8,rank_index)
    for x in (719,900):
        s+=f'<circle cx="{x}" cy="91" r="69" fill="#07162b" opacity=".88"/>'+ring(x,91,64,silver,45,12+rank_index)
    s+=f'<g transform="translate(719 95) scale(.84)">{weapon(iw)}</g>'
    s+=f'<g transform="translate(900 91)"><path d="{SIGNS[ic]}" fill="none" stroke="{white}" stroke-width="2" stroke-linejoin="round">{anim(".6;1;.6",5)}</path></g>'
    s+=text(719,188,WEAPONS[iw],18)+text(900,188,COMPANIONS[ic],18)
    title=EVENTS[e] or 'Thiên tượng'
    if t[5:10]==d['joined'][5:10]:
        title="Kỷ niệm nhập đạo"
    if n in steps[1:]:
        title="Đột phá cảnh giới"
    s+=text(39,62,title.upper(),17,gold,'start',spacing=3)
    s+=text(37,113,SCENES[phase],32,white,'start')
    s+=text(39,160,f'Mùa {SEASONS[season]}  ·  {local:%d/%m}  ·  {local:%H}h  UTC+7',20,silver,'start')
    return svg(220,s)

def terrain(dates,counts):
    s=text(39,45,'365 ngày sáng thế',29,white,'start')
    s+=text(961,42,'Mỗi ô là một ngày',19,silver,'end')
    s+='<defs><path id="tile" d="M0 0l15 -2 16 8 -15 2Z" fill="#203f5b" stroke="#081321" stroke-width="1.5"/></defs>'
    floor=[]
    peaks=[]
    for j,num in enumerate(counts):
        week,day=divmod(j,7)
        x,y=48+15*week+16*day,254-2*week+8*day
        floor.append(f'<use href="#tile" x="{x}" y="{y}"/>')
        if num:
            h=min(88,round(36*math.log2(1+num)))
            color=(silver,blue,"#97cbff",white,gold)[min(num,4)]
            a=round(.02+.78*j/365,5)
            peaks.append(f'''<g data-day="{dates[j]}" data-count="{num}" transform="translate({x} {y})">
                <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{a};{a+.006:.5f};.97;1" dur="20s" repeatCount="indefinite"/>
                <path d="M0 0l16 8v-{h}l-16 -8Z" fill="#4588bf"/>
                <path d="M16 8l15 -2v-{h}l-15 2Z" fill="#26517b"/>
                <path d="M0 -{h}l15 -2 16 8 -15 2Z" fill="{color}"/>
                {sparkle(15,3-h,4,color)}</g>''')
    s+=''.join(floor)+''.join(peaks)
    s+=f'<path d="M50 232l108 55" stroke="{blue}" stroke-width="2" opacity="0">{anim("0;.94;.94;.94;0;0",20)}<animateTransform attributeName="transform" type="translate" values="0 0;0 0;795 -106;795 -106" keyTimes="0;.02;.8;1" dur="20s" repeatCount="indefinite"/></path>'
    s+=text(47,341,dates[0],19,silver,'start')+text(950,260,dates[-1],19,silver,'end')
    return svg(362,s)

def stars(d,active,streak,medals):
    rng=Random(identity(d))
    width=4+streak%5
    lang=sorted(d['langs'].items(),key=lambda item:(-item[1],item[0]))
    accent=("#82BEFA","#A78BFA","#74E3FF","#8ED7E4")[sum(map(ord,lang[0][0]))%4 if lang else 0]
    s=ring(500,145,124,silver,120,24)+ring(500,145,106,accent,-75,24+sum(active)%32)
    for _ in range(min(200,d['repos'])):
        x,y=rng.randrange(34,966),rng.randrange(13,272)
        s+=f'<circle cx="{x}" cy="{y}" r="{rng.randint(1,3)}" fill="#a7d8ff" opacity=".55"/>'
    for j in range(min(24,d['stars'])):
        s+=sparkle(86+((j*301)%860),92+j*73%120,5,gold)
    points=[(172,222),(340,69),(500,177),(660,69),(828,222)]
    chain=' '.join(f'{x},{y}' for x,y in points)
    s+=f'<polyline points="{chain}" stroke="{accent}" stroke-width="{width}" opacity=".22" fill="none"/>'
    s+=f'<polyline points="{chain}" stroke="{white}" stroke-width="1.3" fill="none" stroke-dasharray="8 4">{anim("0;-48",10,"stroke-dashoffset")}</polyline>'
    for j,(x,y) in enumerate(points):
        s+=sparkle(x,y,9)+f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="{accent}">{anim(".3;1;.3",6,start=j)}</circle>'
    for j in range(12):
        a=math.pi*j/6
        s+=f'<circle cx="{500+round(math.sin(a)*86)}" cy="{145-round(math.cos(a)*86)}" r="3" fill="{gold if j<len(medals) else silver}"/>'
    for i in range(min(d['counts'][0],48)):
        x=375+i*241%250
        s+=f'<path d="M{x} 134l2 13 -2 6 -2 -6Z" fill="{accent}">{motion("0 37;0 -54",9,start=i*1.23)}{anim("0;.95;0",9,start=i*1.23)}</path>'
    s+=text(36,42,'M   /   Tinh đồ',21,silver,'start',spacing=2)
    s+=text(964,42,d["end"],18,silver,'end',spacing=1)
    return svg(290,s)

def genesis(d):
    n,medals=history(d['days'],d['joined'],d['end'])
    dates,counts,_,streak,*_=calendar(d['days'],d['end'])
    return {'skyline':skyline(d,n,rank(n)[0]), 'terrain':terrain(dates,counts),
            'stars':stars(d,counts,streak,medals)}
