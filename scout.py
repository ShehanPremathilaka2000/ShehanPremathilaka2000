"""Animate a little survey robot along one cell per week of the GitHub calendar."""
from math import sin, pi

def render(counts,frame=None):
    route=[]
    for i in range(52):
        week=counts[i*7:i*7+7]
        row=week.index(max(week)) if any(week) else round(3+2.6*sin(i*.49))
        route.append((52+i*19,108+row*19))
    path=route+route[-2:0:-1]
    n=len(path)
    def move(lag,art):
        seq=[path[(i-lag)%n] for i in range(n+1)]
        if frame is not None:
            i=int(frame)
            t=frame-i
            x,y=(a+(b-a)*t for a,b in zip(seq[i],seq[i+1]))
            return f'<g transform="translate({x} {y})">{art}</g>'
        key=''.join(f'{i*100/n:.4f}%{{transform:translate({x}px,{y}px)}}' for i,(x,y) in enumerate(seq))
        return f'<style>@keyframes scan{lag}{{{key}}}@media (prefers-reduced-motion:no-preference){{.t{lag}{{animation:scan{lag} 18s linear infinite}}}}</style><g class="t{lag}" transform="translate({seq[0][0]} {seq[0][1]})">{art}</g>'
    a=['''<svg xmlns="http://www.w3.org/2000/svg" width="1073" height="273" viewBox="0 0 1073 273">
<title>Scout scans 52 weeks of GitHub contributions</title>
<defs>
<linearGradient id="case" x2="0" y2="1"><stop stop-color="#fff"/><stop offset="1" stop-color="#99aedd"/></linearGradient>
<linearGradient id="trail" x2="0" y2="1"><stop stop-color="#7affef" stop-opacity=".65"/><stop offset="1" stop-color="#53d9ff" stop-opacity=".08"/></linearGradient>
</defs>
<rect width="1073" height="273" fill="#090f20" rx="18"/>
<g font-family="monospace" font-size="15" fill="#b0c3df"><text x="46" y="258">52 WEEKS AGO</text><text x="1028" y="258" text-anchor="end">LATEST</text></g>''']
    for i,v in enumerate(counts):
        color=['#1f2c48','#16668c','#17a7ba','#65ffe1'][sum(v>=k for k in [1,2,5])]
        a.append(f'<rect x="{45+i//7*19}" y="{101+i%7*19}" width="14" height="14" rx="3" fill="{color}"/>')
    for lag in range(5,0,-1):
        a.append(move(lag,f'<circle r="{7-lag}" fill="#d2acff" opacity="{1-lag*.14}"/>'))
    blink=1 if frame is None or int(frame)%23 else .2
    a.append(move(0,f'''<path d="M-5 -38H5L12 0H-12Z" fill="url(#trail)"/>
<rect x="-9" y="-9" width="18" height="18" rx="4" stroke="#88ffee" stroke-width="2" fill="none"/>
<circle r="3" fill="#fff"/>
<g stroke="#091329" stroke-width="2">
<path d="M0 -72V-85" stroke="#aaf3ff" stroke-width="3"/>
<circle cy="-85" r="5" fill="#68ffe0"/>
<rect x="-37" y="-66" rx="5" width="74" height="18" fill="#ada1ff"/>
<rect x="-17" y="-52" width="34" height="17" rx="8" fill="url(#case)"/>
<rect x="-31" y="-77" width="62" height="37" rx="16" fill="url(#case)"/>
<rect x="-24" y="-71" width="48" height="25" rx="12" fill="#0d203c"/>
</g><g transform="translate(0 -59) scale(1 {blink})" fill="#6ffff0">
<rect x="-14" y="-6" width="6" height="12" rx="3"/><rect x="8" y="-6" width="6" height="12" rx="3"/></g>
<path d="M-4 -56q4 5 8 0" stroke="#84ffef" stroke-width="2" fill="none"/>'''))
    return ''.join(a)+'</svg>'
