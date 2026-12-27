from itertools import groupby
from collections import Counter
from datetime import date,timedelta
levels="Luyện Khí|Trúc Cơ|Kết Đan|Nguyên Anh|Hóa Thần|Anh Biến|Vấn Đỉnh|Âm Hư|Dương Thực|Khuy Niết|Tịnh Niết|Toái Niết".split('|')
steps=[0,100,300,600,1000,1500,2500,4000,6000,10000,15000,20000]
def rank(n):
    if type(n)!=int or n<0:raise ValueError(n)
    i=max(i for i,v in enumerate(steps) if n>=v)
    if i==11:return i,100,0
    return i,100*(n-steps[i])/(steps[i+1]-steps[i]),steps[i+1]-n

def calendar(rows,end):
    by={}
    for d,v in rows:
        if type(v)!=int or v<0 or by.get(d,v)!=v:raise ValueError(d)
        by[d]=v
    dates=[(date.fromisoformat(end)-timedelta(days=i)).isoformat() for i in reversed(range(365))]
    vals=[by[d] for d in dates]
    streaks=[len(list(run)) if active else 0 for active,run in groupby(vals,bool)]
    months=Counter()
    for d,v in zip(dates,vals):months[d[:7]]+=v
    return dates,vals,sum(vals),streaks[-1],max(streaks),sum(map(bool,vals)),max(months,key=months.get) if sum(vals) else '—'

def history(rows,joined,end):
    first,last=map(date.fromisoformat,(joined,end))
    ledger={}
    for day,value in rows:
        if type(value)!=int or value<0 or ledger.get(day,value)!=value:raise ValueError(day)
        ledger[day]=value
    keys=[(first+timedelta(days=i)).isoformat() for i in range((last-first).days+1)]
    if not keys or set(keys)!=set(ledger):raise ValueError("Incomplete history")
    unlocked={}
    total=active=streak=0
    for day in keys:
        value=ledger[day]
        total+=value
        active+=bool(value)
        streak=streak+1 if value else 0
        for j,achieved in [(0,total>0),(1,active>=100),(2,total>=1000),(6,streak>=30)]:
            if achieved:unlocked.setdefault(j,day)
    return total,unlocked
