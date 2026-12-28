from art import *
from calculate_cultivation import rank,history,calendar,date
from lang51 import theme,english

def weather(n,today,release=False):
    if rank(n)[0]>rank(n-today)[0]:return 'Nhật thực'
    if release:return 'Bình minh'
    if n//100>(n-today)//100:return 'Thiên lôi'
    return 'Gió mạnh' if today>=10 else 'Thanh thiên' if today>=3 else 'Tuyết rơi' if today else 'Sương mù'

def pulse(d):
    start,end=map(date.fromisoformat,(d['joined'],d['end']))
    age=end.year-start.year+1-((end.month,end.day)<(start.month,start.day))
    values=calendar(d['days'],d['end'])[1][-90:]
    n=history(d['days'],d['joined'],d['end'])[0]
    sky=weather(n,values[-1],d.get('release')==d['end'])
    pts=' '.join(f'{224+8*i},{143-66*a/max(1,max(values)):.2f}' for i,a in enumerate(values))
    body=ring(106,100,78,silver,120,12)+ring(106,100,61,blue,-84,24)+text(106,95,f'{end.month:02}',33)+text(106,124,end.year,19,silver)
    body+=text(224,48,f'Năm thứ {age}   ·   {(end-start).days} ngày từ khi tạo tài khoản',26,white,'start')
    body+=text(938,48,sky,25,blue,'end')
    body+=f'<polyline points="{pts}" fill="none" stroke="{blue}" stroke-width="2.6" stroke-linejoin="round"/>'
    body+=f'<circle r="4" fill="{white}"><animateMotion dur="16s" path="M{pts}" repeatCount="indefinite"/></circle>'
    body+=text(224,180,'PULSE    /    90 ngày gần nhất   ·   UTC',18,silver,'start',spacing=1)
    if sky=='Nhật thực':body+=f'<circle cx="106" cy="100" r="81" stroke="{gold}" fill="none">{anim(".2;1;.2",6)}</circle>'
    elif sky=='Sương mù':body+='<g opacity=".29">'+mist(136)+'</g>'
    elif sky=='Tuyết rơi':body+=snow(200,18)
    elif sky=='Thiên lôi':body+=f'<path d="M952 74l-20 33h15l-19 28" stroke="#ae93ff" fill="none">{anim(".3;1;.3",4)}</path>'
    elif sky=='Gió mạnh':body+=flight('M210 100Q600 40 958 129')
    elif sky=='Bình minh':body+='<circle cx="106" cy="100" r="78" fill="url(#fog)"/>'
    return svg(200,body)

def panel(n,label,day=None):
    layers=f'<source media="(prefers-reduced-motion: reduce)" srcset="assets/fallback/{n}.svg">'
    if day:
        layers=f'<source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="assets/fallback/{day}.svg">'+layers+f'<source media="(prefers-color-scheme: light)" srcset="assets/generated/{day}.svg">'
    return f'<picture>{layers}<img width="100%" src="assets/generated/{n}.svg" alt="{escape(label)}"></picture>'

