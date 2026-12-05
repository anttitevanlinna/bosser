import html
BG='#efe6d2'; TEAL='#2f6b6b'; RUST='#a05a2c'; INK='#1f1a13'; MUTE='#786c56'; DIM='#4a4234'; RED='#8a3a2a'
MONO='ui-monospace,Menlo,Consolas,monospace'; SANS='Inter,-apple-system,sans-serif'; SLAB='Roboto Slab,Georgia,serif'; SER='EB Garamond,Georgia,serif'
e=html.escape
def t(x,y,s,font=SANS,size=11,fill=DIM,anchor='middle',ls=0,weight=None,style=None,halo=False,rot=None):
    a=f' text-anchor="{anchor}"' if anchor!='start' else ''
    a+=f' letter-spacing="{ls}"' if ls else ''
    a+=f' font-weight="{weight}"' if weight else ''
    a+=f' font-style="{style}"' if style else ''
    a+=f' paint-order="stroke" stroke="{BG}" stroke-width="4" stroke-linejoin="round"' if halo else ''
    a+=f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}"{a}>{e(s)}</text>'
def mono(x,y,s,size=11,fill=INK,ls=2,weight=700,**k): return t(x,y,s,MONO,size,fill,ls=ls,weight=weight,**k)
def box(x,y,w,h,title,lines=(),col=TEAL,sw=2.4,tsize=11.5,fill=BG):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'
    n=len(lines); cy=y+h/2-(n*15)/2+4
    o+=mono(x+w/2,cy,title,tsize)
    for i,l in enumerate(lines): o+=t(x+w/2,cy+19+i*15,l,size=10.5,fill=MUTE)
    return o
def path(d,col=TEAL,sw=2.4,dash=None,arrow=True):
    m=f' marker-end="url(#a-{ "teal" if col==TEAL else "rust" if col==RUST else "mute"})"' if arrow else ''
    ds=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"{ds}{m}/>'
def target(cx,cy,r=22):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RUST}" stroke-width="2.4"/><circle cx="{cx}" cy="{cy}" r="{r*0.58:.0f}" fill="none" stroke="#c97942" stroke-width="1.8"/><circle cx="{cx}" cy="{cy}" r="{r*0.2:.0f}" fill="{RUST}"/>'
def frame(H,label,kicker,title,sub,caption,tag,body):
    return f'''<figure class="paper-figure">
<svg viewBox="0 0 1200 {H}" role="img" aria-label="{e(label)}" style="display:block;width:100%;height:auto;background:{BG};border:1px solid #c5b68d;border-radius:7px;">
<rect x="0.5" y="0.5" width="1199" height="{H-1}" rx="7" fill="{BG}"/><rect x="12" y="12" width="1176" height="{H-24}" fill="none" stroke="#d6c8a3" stroke-width="1"/>
<defs><marker id="a-teal" markerWidth="5.5" markerHeight="5.5" viewBox="0 0 8 8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{TEAL}"/></marker><marker id="a-rust" markerWidth="5.5" markerHeight="5.5" viewBox="0 0 8 8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{RUST}"/></marker><marker id="a-mute" markerWidth="5.5" markerHeight="5.5" viewBox="0 0 8 8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{MUTE}"/></marker></defs>
{t(48,47,kicker,MONO,10,RED,'start',ls=3)}{t(48,74,title,SLAB,20,INK,'start')}{t(48,96,sub,SANS,11.5,MUTE,'start')}
{body}
{t(600,H-38,caption,SER,16,DIM,style='italic')}
{t(1160,H-22,tag,MONO,9,RED,'end',ls=2,)}
</svg>
</figure>'''

# ---------- Figure 1: the line
b=''
xs=[60,282,504,726,948]; w=184; y=170; h=104
steps=[('STRATEGY',['storyline · big points','who “us” is · stance']),('TITLES',['the titles alone','tell the story']),('LIBRARY',['lectures · exercises','slides · prompts']),('JUDGES',['seven angles','on every file']),('STUDENT RUN',['a real agent walks','every module'])]
for i,(x,(ti,li)) in enumerate(zip(xs,steps)):
    b+=mono(x+w/2,y-14,f'0{i+1}',10,MUTE,ls=2,weight=400)
    b+=box(x,y,w,h,ti,li,col=TEAL if i<3 else RUST)
    if i<4: b+=path(f'M{x+w} {y+h/2} H{xs[i+1]-3}')
# brackets
b+=path('M60 292 V300 H370 L374 306 L378 300 H688 V292',MUTE,1.4,arrow=False)
b+=mono(374,326,'DECIDE, THEN WRITE',10.5,DIM,ls=2.5,weight=400)+t(374,342,'nothing is written before the story holds',size=10.5,fill=MUTE)
b+=path('M726 292 V300 H925 L929 306 L933 300 H1132 V292',MUTE,1.4,arrow=False)
b+=mono(880,326,'CHECK, THEN SHIP',10.5,DIM,ls=2.5,weight=400)+t(880,342,'another model reads what the first one wrote',size=10.5,fill=MUTE)
# room + return
b+=box(950,392,190,70,'THE ROOM',['a clean laptop · real learners'],col=RUST,sw=2.4)
b+=path('M1082 277 V389',RUST,2.2)
b+=box(420,392,280,70,'RULES AND TASTE',['what the factory now knows'],col=TEAL)
b+=path('M950 427 H704',RUST,2.2)
b+=mono(827,417,'WHAT WENT WRONG',9,RUST,ls=1.2,weight=400,halo=True)
b+=path('M420 427 H152 V277',TEAL,2.2)
b+=mono(286,417,'THE NEXT RUN STARTS BETTER',9,TEAL,ls=1.2,weight=400,halo=True)
f1=frame(560,'The factory line. Five steps from left to right: strategy, titles, library, judges, student run. The first three decide and write, the last two check. Below, the room with real learners feeds what went wrong back into rules and taste, which feed the next run.','THE FACTORY LINE','From strategy to correct details','five steps · one direction · one way back','Decide first. Write from one library. Check before anything is called done.','FIGURE 1',b)

# ---------- Figure 2: write then check
b=''
b+=box(80,168,230,96,'THE RULES',['300+ of them','what a good training looks like'],col=TEAL)
b+=box(410,120,270,76,'A MODEL WRITES',['with the rules in view'],col=TEAL)
b+=box(410,232,270,84,'A SEPARATE CHECK READS',['a plain text search, or a second model','its only job: find what breaks a rule'],col=RUST)
b+=path('M310 196 H360 V158 H407')+path('M310 236 H360 V274 H407',RUST)
b+=path('M545 196 V229')
b+=mono(592,217,'THE TEXT',9,MUTE,ls=1.2,weight=400)
# decision
b+=f'<path d="M790 270 L850 232 L910 270 L850 308 Z" fill="{BG}" stroke="{RUST}" stroke-width="2.4"/>'+mono(850,274,'CLEAN?',10,INK,ls=1.5)
b+=path('M680 270 H787',RUST)
# no: back
b+=path('M850 232 V158 H683',RUST,2.2)
b+=mono(782,148,'FLAGGED · REMOVED OR CORRECTED',9,RUST,ls=1.2,weight=400,halo=True)
# yes: stamp
b+=path('M910 270 H985',TEAL)
b+=mono(947,261,'YES',9,TEAL,ls=1.5,weight=400)
b+=f'<rect x="988" y="232" width="150" height="76" rx="8" fill="{BG}" stroke="{TEAL}" stroke-width="2.4" stroke-dasharray="7 4"/>'+mono(1063,266,'STAMPED',11.5)+t(1063,285,'passed, on this text',size=10.5,fill=MUTE)
# stale
b+=path('M1063 308 V392 H548 V319',MUTE,1.8,dash='5 4')
b+=mono(806,383,'THE TEXT CHANGES · THE STAMP GOES STALE · THE CHECK RUNS AGAIN',9,MUTE,ls=1.2,weight=400,halo=True)
# example strip
b+=f'<rect x="80" y="424" width="1058" height="56" rx="6" fill="none" stroke="#cbbd98" stroke-width="1"/>'
b+=mono(104,448,'TWO OF THE RULES',9,RED,ls=2.5,weight=400,anchor='start')
b+=t(104,468,'The material never refers to a classroom.',SER,15,INK,'start',style='italic')+t(470,468,'There is no pep talk for students.',SER,15,INK,'start',style='italic')
f2=frame(560,'How rules and checks work together. More than 300 rules feed two models. One model writes with the rules in view. A separate check, a plain text search or a second model whose only job is to find what breaks a rule, reads the text. If the text is not clean it is flagged and removed or corrected. If clean it is stamped. When the text moves the stamp goes stale and the check runs again.','WRITE, THEN CHECK','The rule is checked after the writing','one model writes · a separate check reads','A rule in context is not a rule in the output.','FIGURE 2',b)

# ---------- Figure 3: levels + damage test
b=''
levels=[('THE WHOLE TRAINING','run end to end, as a student','Does it hold together for a real person?'),
        ('POINT OF VIEW','frame · story · stance on the future','Is it ours, or could anyone have written it?'),
        ('THE LEARNING','one cold question after each module','Do students carry the one idea home?'),
        ('THE RULES','judged on every file, every change','Does the text follow them?')]
for i,(a,s,q) in enumerate(levels):
    wv=330+i*70; x=60+ (540-wv)/2; yy=132+i*84
    col=RUST if i<2 else TEAL
    b+=f'<rect x="{x}" y="{yy}" width="{wv}" height="68" rx="8" fill="{BG}" stroke="{col}" stroke-width="2.4"/>'
    b+=mono(x+wv/2,yy+29,a,11.5)+t(x+wv/2,yy+48,s,size=10.5,fill=MUTE)
b+=mono(40,300,'CHEAP, EVERY EDIT  →  RARE, HIGH SIGNAL',9,MUTE,ls=1.5,weight=400,rot=-90)
# divider
b+=f'<line x1="640" y1="128" x2="640" y2="468" stroke="#cbbd98" stroke-width="1" stroke-dasharray="2 6"/>'
b+=mono(680,146,'TESTING THE MEASURE ITSELF',10,RED,ls=2.5,weight=400,anchor='start')
b+=t(680,170,'“A colleague missed this module. What is the',SER,15.5,INK,'start',style='italic')
b+=t(680,190,'one idea they should not miss?”',SER,15.5,INK,'start',style='italic')
base=430
b+=f'<line x1="680" y1="{base}" x2="1140" y2="{base}" stroke="{MUTE}" stroke-width="1.4"/>'
hb=75*2.6; b+=f'<rect x="740" y="{base-hb}" width="120" height="{hb}" fill="{TEAL}"/>'+t(800,base-hb-12,'75%',SLAB,26,INK)
hb2=4*2.6; b+=f'<rect x="960" y="{base-hb2}" width="120" height="{hb2}" fill="{RUST}"/>'+t(1020,base-hb2-12,'4%',SLAB,26,INK)
b+=mono(800,base+20,'THE PAGE AS SHIPPED',9.5,DIM,ls=1.5,weight=400)+mono(1020,base+20,'THE IDEA TAKEN OUT',9.5,DIM,ls=1.5,weight=400)
b+=t(910,base+42,'students who state the idea Module 1 was built to teach',size=10.5,fill=MUTE)
f3=frame(560,'Four levels of measurement stacked from the rules at the base, through the learning and the point of view, to the whole training run as a student at the top. Beside it, a test of the learning measure: 75 percent of simulated students state the idea of Module 1 on the page as shipped, 4 percent when the idea is taken out.','EVERY LEVEL OF A QUALITY TRAINING','Four measures, and a test of the measure','rules · learning · point of view · the whole training','If the number does not fall when the idea is removed, the measure sees nothing.','FIGURE 3',b)

# ---------- Figure 4: act of training
b=''
cx=[110,400,690]; yy=176
b+=box(80,yy,230,92,'THE FACTORY',['creates the material'],col=TEAL)
b+=box(385,yy,230,92,'YOU SAMPLE',['read a part of it','not all of it'],col=RUST)
b+=box(690,yy,230,92,'YOU JUDGE',['is this the outcome','I really need?'],col=RUST)
b+=path(f'M310 {yy+46} H382')+path(f'M615 {yy+46} H687',RUST)
b+=target(1040,yy+46,30)
b+=path(f'M920 {yy+46} H1006',RUST)
b+=mono(1040,yy-4,'LOOKS LIKE YOU',10,RUST,ls=2,weight=400)
b+=t(1040,yy+100,'differentiated · precise',size=10.5,fill=MUTE)
# feedback
b+=box(575,346,290,84,'FEEDBACK',['the more information you pack in','the better it aligns'],col=RUST)
b+=path('M805 268 V343',RUST,2.2)
b+=mono(852,312,'NOT YET',9,RUST,ls=1.5,weight=400,halo=True)
b+=box(160,346,300,84,'TASTE · CHOICES · WILL',['encoded as rules','calibrated on real text'],col=TEAL)
b+=path('M575 388 H464',RUST,2.2)
b+=path('M160 388 H110 Q104 388 104 382 V271',TEAL,2.2)
b+=mono(92,330,'THE NEXT RUN',9,TEAL,ls=1.2,weight=400,rot=-90,halo=True)
b+=f'<rect x="80" y="452" width="1058" height="34" rx="6" fill="none" stroke="#cbbd98" stroke-width="1"/>'
b+=mono(609,474,'FIND THE CORE CLAIM  ·  AMPLIFY IT  ·  DAMPEN THE REST',10.5,DIM,ls=3,weight=400)
f4=frame(570,'Using a factory as a training loop. The factory creates material. You sample a part of it and judge whether it is the outcome you really need. If it looks like you, it is done. If not yet, your feedback is encoded as taste, choices and will, which shape the next run.','AN ACT OF TRAINING','You sample. You judge. The factory learns.','the work is not going away · it transforms','Differentiation doesn’t come out of thin air.','FIGURE 4',b)

import sys
for i,f in enumerate([f1,f2,f3,f4],1): open(f'/tmp/training-factory-figs/fig{i}.html','w').write(f)
open('/tmp/training-factory-figs/all.html','w').write('<body style="margin:0;background:#0a0a0a;padding:20px;width:1200px">'+'<div style="height:20px"></div>'.join([f1,f2,f3,f4])+'</body>')
