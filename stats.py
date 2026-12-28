"""Generate a public GitHub activity card using the workflow's built-in token."""
import json
import os
import subprocess
from pathlib import Path
from html import escape

QUERY = """query($login:String!) {
 user(login:$login) {
  repositories(privacy:PUBLIC,ownerAffiliations:[OWNER]) { totalCount }
  followers { totalCount }
  contributionsCollection {
   totalCommitContributions
   totalPullRequestContributions
   totalPullRequestReviewContributions
   totalIssueContributions
   contributionCalendar { weeks { contributionDays { contributionCount date } } }
  }
 }
}"""

def build(user):
    c = user['contributionsCollection']
    weeks = c['contributionCalendar']['weeks']
    counts = [sum(day['contributionCount'] for day in w['contributionDays']) for w in weeks]
    metrics = [('Commits',c['totalCommitContributions']),('Pull requests',c['totalPullRequestContributions']),
               ('Reviews',c['totalPullRequestReviewContributions']),('Issues',c['totalIssueContributions'])]
    repos, followers = user['repositories']['totalCount'], user['followers']['totalCount']
    alt = f'{repos} public repositories, {followers} followers. Past year: '+', '.join(f'{v} {k.lower()}' for k,v in metrics)
    svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="316" viewBox="0 0 1000 316">
    <defs><linearGradient id="bg"><stop stop-color="#090d20"/><stop offset="1" stop-color="#1c2151"/></linearGradient>
    </defs>
    <rect width="1000" height="316" rx="18" fill="url(#bg)"/>''',f'<title>{escape(alt)}</title>']
    def label(x,y,text,size,color='#eef2ff',weight=400):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-family="Arial,sans-serif" fill="{color}" font-weight="{weight}">{escape(str(text))}</text>')
    label(36,46,"PAST 12 MONTHS",20,"#68ffde",700)
    label(564,46,f"{repos:,} public repos   ·   {followers:,} followers",21,"#d1c8ff")
    for i,(key,value) in enumerate(metrics):
        label(36+238*i,115,f'{value:,}',49,'#ffffff',700)
        label(36+238*i,148,key,23,'#c2cee8')
    step = 928/len(counts)
    for i,n in enumerate(counts):
        h = max(3, 80*n/max(1,max(counts)))
        svg.append(f'<rect x="{36+step*i:.2f}" y="{254-h:.2f}" width="{step-4:.2f}" height="{h:.2f}" rx="2" fill="{"#393e65" if not n else "#68ffde"}"/>')
    label(36,292,'Weekly contributions',20,'#b8c4df')
    label(750,292,'Through '+weeks[-1]['contributionDays'][-1]['date'],18,'#b8c4df')
    return ''.join(svg)+'</svg>', alt

if __name__ == '__main__':
    result = subprocess.check_output(['gh','api','graphql','-f','query='+QUERY,'-f','login='+os.environ['GITHUB_REPOSITORY_OWNER']])
    svg, alt = build(json.loads(result)['data']['user'])
    path = Path('README.md')
    text = path.read_text(encoding='utf-8')
    start,end = '<!-- stats -->','<!-- /stats -->'
    if text.count(start)!=1 or text.count(end)!=1 or text.index(start)>=text.index(end):
        raise ValueError('Check stats markers')
    block = f'<img src="./activity.svg" width="100%" alt="{escape(alt)}" />'
    Path('activity.svg').write_text(svg,encoding='utf-8')
    path.write_text(text.split(start)[0]+start+'\n'+block+'\n'+end+text.split(end)[1],encoding='utf-8')
