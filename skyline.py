from datetime import date, datetime, timezone, timedelta
from collections import Counter
from html import escape
from pathlib import Path
import os, json, subprocess, random, math
DAY=timedelta(days=1)
def fetch(end):
    owner=os.environ['GITHUB_REPOSITORY_OWNER']
    def gh(*args):
        return json.loads(subprocess.check_output(['gh','api',*args],timeout=90))
    repos=sum(gh('--paginate','--slurp',f'users/{owner}/repos?type=owner&per_page=100'),[])
    def period(start,end):
        return f'contributionsCollection(from:"{start}T00:00:00Z",to:"{end}T23:59:59Z")'
    def query(s):
        return gh('graphql','-f','query=query($login:String!){user(login:$login){'+s+'}}','-f','login='+owner)['data']['user']
    year=query('year:'+period(end-363*DAY,end)+'{contributionCalendar{weeks{contributionDays{date contributionCount}}}}')['year']
    days={d['date']:d['contributionCount'] for w in year['contributionCalendar']['weeks'] for d in w['contributionDays']}
    return days,repos
def draw(days,repos,end):
    counts=[days[str(end-i*DAY)] for i in reversed(range(364))]
    weeks=[sum(counts[i:i+7]) for i in range(0,364,7)]
    top=max(1,max(weeks))
    streak=best=0
    for v in counts:
        streak=streak+1 if v else 0
        best=max(best,streak)
    langs=Counter(r['language'] for r in repos if not r['fork'] and r['language'])
    mint='#75f9db'
    ink='#f7f4ff'
    soft='#bbbfe4'
    rng=random.Random(86)
    out=['''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="510" viewBox="0 0 1080 510" font-family="Arial,sans-serif">
<title>Shehan’s GitHub skyline · 52 weeks of contributions</title>
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#080e21"/><stop offset=".57" stop-color="#252258"/><stop offset=".78" stop-color="#975d8f"/><stop offset="1" stop-color="#fc997f"/></linearGradient>
<linearGradient id="glass" x2="0" y2="1"><stop stop-color="#333568"/><stop offset="1" stop-color="#0a1022"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#ffe0bf" stop-opacity=".36"/><stop offset="1" stop-color="#ff9b85" stop-opacity="0"/></radialGradient>
<linearGradient id="moon" x2="0" y2="1"><stop stop-color="#ffead1"/><stop offset="1" stop-color="#ff8c80"/></linearGradient>
</defs><style>@media (prefers-reduced-motion:no-preference){.lit{animation:lit 4s ease-in-out infinite alternate}.trail{animation:trail 13s linear infinite}.blink{animation:lit 1.8s ease-in-out infinite alternate}}
@keyframes lit{0%{opacity:.48}100%{opacity:1}}@keyframes trail{0%{transform:translate(-80px,-35px);opacity:0}8%{opacity:1}28%,100%{transform:translate(430px,80px);opacity:0}}</style>
<rect width="1080" height="510" rx="22" fill="#090f20"/>
<path d="M0 410V22Q0 0 22 0H1058Q1080 0 1080 22V410Z" fill="url(#sky)"/>''']
    def txt(x,y,v,size,color=ink,b=400,anchor='start'):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{b}" text-anchor="{anchor}">{escape(str(v))}</text>')
    for i in range(230):
        x,y=rng.randrange(1080),rng.randrange(10,350)
        if y<150 and (x<530 or x>785):continue
        out.append(f'<circle cx="{x}" cy="{y}" r="{rng.choice([.65,1,1.4])}" fill="#ccccff" opacity=".55"/>')
    out.append('''<circle cx="805" cy="251" r="215" fill="url(#halo)"/><circle cx="805" cy="251" r="84" fill="url(#moon)"/>
    <g class="trail" opacity=".8"><path stroke="#ffe7d8" d="M610 70l75 9"/><circle cx="685" cy="79" r="2" fill="white"/></g>''')
    txt(33,46,'GITHUB    /    52 WEEKS',18,mint,700)
    txt(30,103,'Code after dark',54,ink,700)
    txt(33,141,'One building per week. One lit window per active day.',20,soft)
    txt(1044,46,end.strftime('Through %d %b %Y'),18,soft,400,'end')
    for layer in range(2):
        for x in range(0,1080,18):
            y=rng.randrange(286+layer*30,367)
            out.append(f'<rect x="{x}" y="{y}" width="18" height="{410-y}" fill="{["#4c376b","#2d2552"][layer]}" opacity=".72"/>')
    for i,n in enumerate(weeks):
        x=21+20*i
        h=65+int(159*n/top)
        y=410-h
        c=mint if n else '#746fa5'
        out.append(f'<g><title>Week ending {end-(51-i)*7*DAY} · {n} contributions</title><rect x="{x}" y="{y}" width="17" height="{h}" fill="url(#glass)"/><path stroke="{c}" stroke-width="2" d="M{x} {y}h17"/>')
        if n:
            out.append(f'<path stroke="{mint}" d="M{x+8} {y}v-17"/><circle class="blink" cx="{x+8}" cy="{y-17}" r="2.6" fill="#fff1cc"/>')
        for j,v in enumerate(counts[i*7:i*7+7]):
            fill=mint if v else '#474877'
            out.append(f'<rect x="{x+4}" y="{y+7+j*8}" width="9" height="4" rx="1" fill="{fill}" class="{"lit" if v else "off"}" style="animation-delay:-{i%4}s"/>')
        out.append('</g>')
    for i,(k,v) in enumerate([('Contributions',sum(counts)),('Active days',sum(n>0 for n in counts)),('Best streak',f'{best}d'),('Public repos',len(repos))]):
        txt(32+264*i,455,v,32,mint if i==0 else ink,700)
        txt(32+264*i,484,k,19,soft)
    out.append('</svg>')
    return ''.join(out),langs,counts
def save(days,repos,end):
    svg,langs,counts=draw(days,repos,end)
    p=Path('README.md')
    s=p.read_text()
    start,stop='<!-- skyline -->','<!-- /skyline -->'
    assert s.count(start)==s.count(stop)==1 and s.index(start)<s.index(stop)
    lines=[f'<img width="100%" src="./skyline.svg" alt="GitHub skyline over 52 weeks through {end}. {sum(counts)} contributions on {sum(n>0 for n in counts)} active days." />','','<details>','<summary><strong>Explore the skyline · languages and daily activity</strong></summary>','','Taller buildings mean more contributions. The newest week is on the right. Each window represents a day, from oldest to newest down the building.','','**Primary languages of my public projects**','','| Language | Repositories |','| --- | ---: |']
    for name,v in langs.most_common():
        lines.append(f'| {escape(name)} | {v} |')
    lines+=['','Forks and repositories without a detected language are excluded.','','**Daily contributions over the last four weeks**','','| Week ending | '+' | '.join((end-i*DAY).strftime('%a') for i in reversed(range(7)))+' |','| --- |'+' ---: |'*7]
    for i in range(4):
        lines.append(f'| {end-i*7*DAY} | '+' | '.join(map(str,counts[357-i*7:364-i*7]))+' |')
    lines+=['','</details>']
    from scout import render
    Path('scout.svg').write_text(render(counts))
    Path('skyline.svg').write_text(svg)
    p.write_text(s.split(start)[0]+start+'\n'+'\n'.join(lines)+'\n'+stop+s.split(stop)[1])
if __name__=='__main__':
    end=datetime.now(timezone.utc).date()-DAY
    save(*fetch(end),end)
