"""Draws the animated intro at the top of the profile. Run it from the repository folder: python scripts/intro.py"""

W,H=880,332
MAIN=258
MONO='ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace'
T={'dark':dict(ink='#f0f6fc',sub='#9198a1',line='#3d444d',a='#3fb950',b='#ab7df8',bg='#0d1117'),
   'light':dict(ink='#1f2328',sub='#59636e',line='#d1d9e0',a='#1a7f37',b='#8250df',bg='#ffffff')}
B=[('mobile',40,250,202),('web',150,330,302),('backend',290,470,202),('Go',375,560,302),('automation',505,730,202),('AI tools',605,770,302)]
SAY=['mobile apps in Flutter','web apps in React and Next.js','backends in Go and Python','AI tools and bots','automations for the boring work']
DUR=8.5; EACH=3.4; ALL=EACH*len(SAY); FS=21; CH=FS*0.6
def path(a,b,y):
    c=34
    return f'M{a} {MAIN}C{a+c} {MAIN} {a+c*.6:.0f} {y} {a+c*1.7:.0f} {y}H{b-c*1.7:.0f}C{b-c*.6:.0f} {y} {b-c} {MAIN} {b} {MAIN}'
for name,t in T.items():
    css=[];lines=[]
    p=100/len(SAY); x0=26+len('I build ')*CH
    for i,s in enumerate(SAY):
        n=len(s); w=n*CH
        # typed in the first 38% of its turn, held, then cleared
        a,b_,c,d=0,p*.38,p*.86,p*.97
        css.append(f'@keyframes c{i}{{0%{{transform:translateX(0);opacity:1;animation-timing-function:steps({n})}}{b_:.2f}%,{c:.2f}%{{transform:translateX({w:.1f}px);opacity:1;animation-timing-function:steps({n})}}{d:.2f}%{{transform:translateX(0);opacity:1}}{p-.01:.2f}%{{transform:translateX(0);opacity:1}}{p:.2f}%,100%{{transform:translateX(0);opacity:0}}}}'
                   f'@keyframes k{i}{{0%{{transform:scaleX(0);animation-timing-function:steps({n})}}{b_:.2f}%,{c:.2f}%{{transform:scaleX(1);animation-timing-function:steps({n})}}{d:.2f}%,100%{{transform:scaleX(0)}}}}'
                   f'.c{i}{{animation:c{i} {ALL:.1f}s {i*EACH:.1f}s infinite;opacity:0}}.k{i}{{transform-origin:{x0:.1f}px 0;animation:k{i} {ALL:.1f}s {i*EACH:.1f}s infinite backwards}}')
        lines.append(f'<clipPath id="p{i}"><rect class="k{i}" x="{x0:.1f}" y="108" width="{w:.1f}" height="32"/></clipPath>'
                     f'<text class="y" clip-path="url(#p{i})" x="{x0:.1f}" y="131" textLength="{w:.1f}">{s}</text>'
                     f'<rect class="u c{i}" x="{x0+2:.1f}" y="113" width="10" height="23"/>')
    o=[f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
<title id="t">Kashyap Dhola, independent developer. I build mobile apps, web apps, backends, AI tools and automations.</title>
<style>
text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif}}
.n{{font-size:68px;font-weight:700;letter-spacing:-2px;fill:{t['ink']}}}
.l,.s,.y{{font-family:{MONO}}}
.l{{font-size:14px;fill:{t['sub']}}}
.s,.y{{font-size:{FS}px;white-space:pre}}.s{{fill:{t['sub']}}}.y{{fill:{t['b']}}}.u{{fill:{t['b']}}}
.r{{fill:none;stroke-width:2.5;stroke-linecap:round;stroke:{t['line']}}}
.g{{fill:none;stroke-width:2.5;stroke-linecap:round;stroke:{t['b']};stroke-dasharray:100;stroke-dashoffset:100;animation:grow {DUR}s linear infinite both}}
.m{{fill:{t['bg']};stroke:{t['line']};stroke-width:2.5;animation:merge {DUR}s linear infinite both}}
@keyframes grow{{0%{{stroke-dashoffset:100;stroke:{t['a']}}}20%{{stroke-dashoffset:0;stroke:{t['a']}}}25%,88%{{stroke-dashoffset:0;stroke:{t['b']};opacity:1}}96%,100%{{stroke-dashoffset:0;stroke:{t['b']};opacity:0}}}}
@keyframes merge{{0%,19%{{fill:{t['bg']};stroke:{t['line']}}}23%,88%{{fill:{t['b']};stroke:{t['b']}}}96%,100%{{fill:{t['bg']};stroke:{t['line']}}}}}
{''.join(css)}
@media (prefers-reduced-motion:reduce){{.g{{animation:none;stroke-dashoffset:0}}.m{{animation:none;fill:{t['b']};stroke:{t['b']}}}.u,[class^=k]{{animation:none}}.k0{{transform:none}}{''.join(f'.k{i}{{transform:scaleX(0)}}' for i in range(1,len(SAY)))}}}
</style>
<text class="n" x="22" y="82">Kashyap Dhola</text>
<text class="s" x="26" y="131" textLength="{7*CH:.1f}">I build</text>
{chr(10).join(lines)}
<path class="r" d="M26 {MAIN}H{W-74}"/><text class="l" x="{W-62}" y="{MAIN+5}">main</text>''']
    for lab,a,b,y in B: o.append(f'<path class="r" d="{path(a,b,y)}"/>')
    for i,(lab,a,b,y) in enumerate(B): o.append(f'<path class="g" pathLength="100" style="animation-delay:{i*.43:.2f}s" d="{path(a,b,y)}"/>')
    for i,(lab,a,b,y) in enumerate(B):
        o.append(f'<circle class="m" style="animation-delay:{i*.43:.2f}s" cx="{b}" cy="{MAIN}" r="6.5"/>')
        o.append(f'<text class="l" text-anchor="middle" x="{(a+b)/2:.0f}" y="{y-10 if y<MAIN else y+20}">{lab}</text>')
    o.append('</svg>\n')
    open(f'assets/intro-{name}.svg','w',encoding='utf8',newline='\n').write('\n'.join(o))
