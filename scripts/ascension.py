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

def publish(d,md):
    for path in Path('assets/generated').glob('*.svg'):
        name=path.stem
        if name.startswith('en'):continue
        s=theme(name,path.read_text())
        save(name,s)
        translated=english(s)
        if translated!=s:save('en'+name,translated)
    def enlink(m):
        a=Path(m[1]+'en'+m[2]+'.svg')
        return str(a) if a.exists() else m[0]
    def international(s):
        return re.sub(r'(assets/(?:generated|fallback)/)([a-z0-9]+)\.svg',enlink,s)
    dates,v,total,cur,longest,active,month=calendar(d['days'],d['end'])
    n=history(d['days'],d['joined'],d['end'])[0]
    i,p,left=rank(n)
    def art(n,title,day=None):return international(panel(n,title,day))
    en=[art('hero','MERDOC · Ascension','daylight'),'[Tiếng Việt](README.md) · [Studio](STUDIO.en.md) · [Still images](assets/fallback)',
        art('profile','Mặc Trần · Sword cultivator'),
        'Some nights I code until sunrise. Some days I fix one bug. I’m still learning and building things I like. There’s a long way to go.',
        f"**{d['repos']}** public repositories · **{d['stars']}** stars received · **{d['followers']}** followers · Joined **{d['joined']}**",
        art('pulse','Account age and 90 days of contributions'),art('cultivation','Cultivation progress'),
        f"Each public contribution from {d['joined']} to {d['end']} UTC counts once. The ranks are fictional.",
        art('skyline','Sky, weapon and companion'),art('skills','Tools and languages'),art('map','World map')]
    if not d['projects']:en.append(art('forge','The forge is still working.'))
    for j,r in enumerate(d['projects']):
        en.append('<a href="https://github.com/merdocs/'+r[0]+'">'+art('card'+str(j),r[0])+'</a>')
    en.extend([art('contributions','Contribution calendar'),f'**Past 365 days** · Current streak **{cur} days** · Longest **{longest} days** · Peak month **{month}**',art('analytics','Primary languages'),'Share of non-fork public repositories with a primary language. {} commits, {} pull requests and {} issues in 365 days.'.format(*d['counts']),art('stars','Star chart'),'<a href="https://github.com/merdocs">'+art('contact','GitHub @merdocs')+'</a>',art('footer','The Creator','footerlight')])
    Path('README.en.md').write_text('\n\n'.join(en)+'\n')
    for lang in (0,1):
        a=['# MERDOC   /   ASCENSION','[MERDOC](README'+('.en' if lang else '')+'.md) · [VI](STUDIO.md) · [EN](STUDIO.en.md) · [GitHub](https://github.com/merdocs/merdocs/actions)']
        for k,vi,eng in [('twins','Song Sinh','Twin Worlds'),('dance','Kiếm Vũ','Sword Dance'),('tea','Tuyết Sơn Cô Độc','Snowbound'),('portal','Tiên cảnh trong kiếm','Inside the blade'),('terminal','Thiên Cơ Các','The archive'),('terrain','Hồi ức 365 ngày','365 days of creation'),('dream','Mộng cảnh vô hạn','Infinite dream'),('lake','Thiên địa đảo chuyển','Reflections'),('idcard','Danh thiếp','Calling card'),('signature','Mặc Trần','Mặc Trần')]:
            title=eng if lang else vi
            a+=['## '+title,(art if lang else panel)(k,title,'idlight' if k=='idcard' else None)]
        a+=["[V3LITE](https://github.com/merdocs/merdocs/tree/feb92652c8e7cb059dccecb026b2ceab50407d86) · [V5 Genesis](https://github.com/merdocs/merdocs/tree/ca22344) · [Issues](https://github.com/merdocs/merdocs/issues/new)","「我命由我，不由天。」"]
        Path('STUDIO.en.md' if lang else 'STUDIO.md').write_text('\n\n'.join(a)+'\n')
