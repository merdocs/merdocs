from genesis import scene_time
import json,os,re,time,urllib.request as web
from datetime import datetime,timezone,timedelta
from collections import Counter
BASE='https://api.github.com/'
START='2026-12-26T17:43:00Z'
def api(path,q=None):
    headers={'User-Agent':'merdocs-profile','Authorization':'Bearer '+os.environ['GITHUB_TOKEN']}
    for delay in (2,6,12):
        try:
            with web.urlopen(web.Request(BASE+path,json.dumps(q).encode() if q else None,headers),timeout=25) as f:
                return json.load(f)
        except web.HTTPError as e:
            if e.code not in (429,500,502,503,504):raise
            time.sleep(min(60,int(e.headers.get('Retry-After',delay))))
    raise RuntimeError('API busy')
def eligible(r):
    return (r.get('visibility')=='public' and r.get('private') is False and r['owner']['login']=='merdocs'
        and r['created_at']>START and not r['fork'] and r['name'].lower()!='merdocs' and re.fullmatch('[A-Za-z0-9_.-]+',r['name']))
def activity(events,allowed):
    actions={'PushEvent':'Luyện hóa công pháp','WatchEvent':'Thu nhận pháp bảo','CreateEvent':'Khai mở động phủ','IssuesEvent':'Phá giải tâm ma','PullRequestEvent':'Hoàn thành lịch luyện'}
    for e in events:
        t=e['type'];p=e['payload'];n=e['repo']['name']
        if not e['public'] or n not in allowed or t not in actions:continue
        if t=='CreateEvent' and p.get('ref_type')!='repository':continue
        if t=='IssuesEvent' and p.get('action')!='closed':continue
        if t=='PullRequestEvent' and not (p.get('action')=='closed' and p.get('pull_request',{}).get('merged')):continue
        yield [e['created_at'][:16].replace('T',' '),actions[t],n]
def flagship(repo, read=None):
    """Publish aggregate metadata only. Bot commits must not trigger updates."""
    read = read or api
    if (repo['full_name'] != 'merdocs/merdocs' or repo['visibility'] != 'public'
            or repo['private'] is not False or repo['fork']):
        raise ValueError('Unexpected profile repository')
    def pages(resource, parameters=''):
        for page in range(1, 101):
            rows=read(f'repos/merdocs/merdocs/{resource}?{parameters}per_page=100&page={page}')
            if not isinstance(rows,list):
                raise ValueError('Incomplete metadata')
            yield from rows
            if len(rows)<100:
                return
        raise ValueError('Pagination limit')
    commits={}
    for row in pages('commits','author=merdocs&'):
        if (row.get('author') or {}).get('login')=='merdocs':
            commits[row['sha']]=row
    dates=[c['commit']['committer']['date'][:10] for c in commits.values()]
    for day in dates:
        datetime.fromisoformat(day)
    releases=[r for r in pages('releases') if not r['draft'] and r.get('published_at')]
    out=dict(lang=repo['language'] or '—',stars=repo['stargazers_count'],
             forks=repo['forks_count'],commits=len(commits),updated=max(dates,default='—'),
             branches=len({r['name'] for r in pages('branches')}),
             tags=len({r['name'] for r in pages('tags')}),
             releases=len({r['id'] for r in releases}),
             merges=sum(len(r['parents'])>1 for r in commits.values()))
    if any(type(v)!=int or v<0 for k,v in out.items() if k not in ('lang','updated')):
        raise ValueError('Invalid public counters')
    return out

def fetch():
    now=datetime.now(timezone.utc)
    u=api('users/merdocs')
    rs=[]
    last=now.date()
    first=datetime.fromisoformat(u['created_at'].replace('Z','+00:00')).date()
    days=[]
    counts=None
    q="""query($start:DateTime!,$end:DateTime!){user(login:"merdocs"){contributionsCollection(from:$start,to:$end){
    totalCommitContributions totalIssueContributions totalPullRequestContributions restrictedContributionsCount
    contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    while last>=first:
        start=max(first,last-timedelta(days=364))
        args=dict(start=start.isoformat()+'T00:00:00Z',end=now.strftime('%Y-%m-%dT%H:%M:%SZ') if last==now.date() else last.isoformat()+'T23:59:59Z')
        result=api('graphql',dict(query=q,variables=args))
        if result.get('errors'):raise ValueError('GraphQL')
        c=result['data']['user']['contributionsCollection']
        if c['restrictedContributionsCount']:raise ValueError('Restricted activity')
        if counts is None:counts=[c['total'+k+'Contributions'] for k in ('Commit','PullRequest','Issue')]
        days.extend([d['date'],d['contributionCount']] for w in c['contributionCalendar']['weeks'] for d in w['contributionDays'] if start.isoformat()<=d['date']<=last.isoformat())
        last=start-timedelta(days=1)
    days.sort()
    for page in range(1,101):
        batch=api(f'users/merdocs/repos?type=owner&per_page=100&page={page}')
        rs.extend(r for r in batch if r['visibility']=='public' and not r['private'] and r['owner']['login']=='merdocs')
        if len(batch)<100:break
    if len(set(r['id'] for r in rs))!=len(rs) or len(rs)!=u['public_repos']:raise ValueError('Incomplete repository list')
    new=sorted(filter(eligible,rs),key=lambda r:r['created_at'])
    projects=[]
    for r in new[:6]:
        n=r['name']
        a=api('graphql',dict(query='query($n:String!){repository(owner:"merdocs",name:$n){isPrivate defaultBranchRef{target{... on Commit{history{totalCount}}}}}}',variables={'n':n}))
        if a.get('errors') or a['data']['repository']['isPrivate']:raise ValueError(n)
        b=a['data']['repository']['defaultBranchRef']
        projects.append([n,r['language'] or '—',b['target']['history']['totalCount'] if b else 0,r['stargazers_count'],r['forks_count'],r['description'] or ''])
    logs=[]
    release=None
    for repo in projects:
        tag=api(f"repos/merdocs/{repo[0]}/releases?per_page=1")
        if tag and not tag[0]["draft"] and (tag[0].get("published_at") or "")[:10]==now.date().isoformat():release=now.date().isoformat()
    featured=flagship(next(r for r in rs if r['full_name']=='merdocs/merdocs'))
    return dict(flagship=featured,release=release,uid=u['id'],scene_at=scene_time(now),end=now.date().isoformat(),days=days,joined=u['created_at'][:10],repos=len(rs),stars=sum(r['stargazers_count'] for r in rs),followers=u['followers'],langs=Counter(r['language'] for r in rs if r['language'] and not r['fork']),counts=counts,projects=projects,logs=logs)
