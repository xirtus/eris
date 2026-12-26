import csv
from itertools import groupby
S,T,T2,G='#191919','#efefef','#9c9c9c','#333333'
BL,OR,AQ,YE,MA='#338ced','#e76624','#00a888','#d28e05','#e24d8b'
F='font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'
OUT='../media/'
def t(x,y,s,c=T2,z=13,a='start',w=400): return f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-size="{z}" text-anchor="{a}" font-weight="{w}">{s}</text>'
def page(w,h,b,alt): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {F} role="img"><title>{alt}</title><rect width="{w}" height="{h}" rx="14" fill="{S}"/>'+''.join(b)+'</svg>'

# --- three days of one person
l=[x for x in csv.DictReader(open('days.csv')) if x['name']=='Rosa Doyle']
W,H,L,R=1200,520,120,30
x0=21*1440; X=lambda m:L+(m-x0)/4320*(W-L-R)
b=[t(28,38,'Three days of Rosa Doyle, a student',T,20,w=600),t(28,60,'The college and the shops keep hours. Everything else is what won when needs, money and other people were weighed.')]
KIND={'Sleep':0,'Study':1,'Eat':2,'EatOut':2,'Shop':2,'Fish':2,'Date':3,'Bar':3,'Park':3,'Meet':3}
C=[BL,YE,AQ,MA]; N=['Asleep','At college','Food: eating, shopping, fishing','With others: a date, the bar, the park']
lx=28
for c,n in zip(C,N): b+=[f'<rect x="{lx}" y="78" width="12" height="12" rx="3" fill="{c}"/>',t(lx+18,89,n,T)]; lx+=40+len(n)*7.1
b+=[f'<rect x="{lx}" y="78" width="12" height="12" rx="3" fill="#4a4a4a"/>',t(lx+18,89,'At ease, washing, on the way',T)]
yb,hb=118,44
b.append(t(28,yb+27,'Doing',T,14))
WORD={'Date':'date','Bar':'bar','Fish':'fishing','Study':'college','Sleep':'asleep','Park':'park'}
for k,g in groupby(l,key=lambda a:a['act']):
    g=list(g); a=int(g[0]['minute'])-10; e=int(g[-1]['minute'])
    if a<x0:a=x0
    w=X(e)-X(a); c=C[KIND[k]] if k in KIND else '#4a4a4a'
    b.append(f'<rect x="{X(a):.1f}" y="{yb}" width="{max(w-2,1.6):.1f}" height="{hb}" rx="3" fill="{c}"/>')
    if k in WORD and w>24 and k!='Study' and k!='Sleep': b.append(t(X(a)+w/2-1,yb+hb+16,WORD[k],T,12,'middle'))
def panel(y,h,name,key,lo,hi,ticks,fmt,c,sub):
    Y=lambda v:y+h-(v-lo)/(hi-lo)*h
    o=[t(28,y+h/2-2,name,T,14),t(28,y+h/2+15,sub,T2,11)]
    for k in ticks: o+=[f'<line x1="{L}" x2="{W-R}" y1="{Y(k):.1f}" y2="{Y(k):.1f}" stroke="{G}"/>',t(L-6,Y(k)+4,fmt(k),T2,11,'end')]
    p=' '.join(f"{X(int(r['minute'])):.1f},{Y(float(r[key])/(100 if key=='cents' else 1)):.1f}" for r in l)
    return o+[f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>']
b+=panel(205,72,'Hungry','hunger',0,1,[0,1],lambda v:f'{v:.0f}',AQ,'0 to 1')
b+=panel(301,72,'Tired','tired',0,1,[0,1],lambda v:f'{v:.0f}',BL,'0 to 1')
b+=panel(397,72,'Money','cents',100,300,[100,300],lambda v:f'${v}',OR,'in the pocket')
for d in range(4):
    m=x0+d*1440
    if d: b.append(f'<line x1="{X(m):.1f}" x2="{X(m):.1f}" y1="{yb}" y2="469" stroke="#5a5a5a" stroke-dasharray="3 4"/>')
    if d<3:
        b.append(t(X(m+720),498,'noon',T2,11,'middle')); b.append(t(X(m)+6,498,['Monday','Tuesday','Wednesday'][d],T,12))
open(OUT+'one-persons-days.svg','w').write(page(W,H,b,'Three days in the life of one simulated person'))

# --- four years of food
r=list(csv.DictReader(open('years.csv')))[:191]; W,H,L,R=1200,470,120,30
X=lambda d:L+(d-1)/191*(W-L-R)
b=[t(28,38,'Four years of food prices',T,20,w=600),t(28,60,'What the groceries for one meal cost in a town of 84 to 104 people. Nobody sets the price: harvests, appetites and traders move it.')]
SH={'spring':'#1d2a1f','summer':'#2b2718','autumn':'#2d211a','winter':'#1b2430'}
for s,g in groupby(r,key=lambda a:a['season']):
    g=list(g); a,e=int(g[0]['day']),int(g[-1]['day'])
    b+=[f'<rect x="{X(a):.1f}" y="84" width="{X(min(e+1,192))-X(a)-1:.1f}" height="336" fill="{SH[s]}"/>',t((X(a)+X(min(e+1,192)))/2,440,s,T2,11,'middle')]
for i in range(4): b.append(t(X(1+48*i)+24*4.0+(X(25)-X(1))-96,458,f'year {i+1}',T,12,'middle'))
def pan(y,h,name,sub,f,lo,hi,ticks,fmt,c):
    Y=lambda v:y+h-(v-lo)/(hi-lo)*h
    o=[t(28,y+h/2-2,name,T,14),t(28,y+h/2+15,sub,T2,11)]
    for k in ticks:o+=[f'<line x1="{L}" x2="{W-R}" y1="{Y(k):.1f}" y2="{Y(k):.1f}" stroke="#4a4a4a"/>',t(L-6,Y(k)+4,fmt(k),T2,11,'end')]
    return o+[f'<polyline points="{" ".join(f"{X(int(q["day"])):.1f},{Y(f(q)):.1f}" for q in r)}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'],Y
o,Y=pan(100,170,'A meal','groceries',lambda q:6.5*float(q['price']),4,14,[4,8,12],lambda v:f'${v}',OR); b+=o
m=max(r,key=lambda q:float(q['price'])); px,py=X(int(m['day'])),Y(6.5*float(m['price']))
b+=[f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="{OR}" stroke="{S}" stroke-width="2"/>',t(px-10,py-2,f'${6.5*float(m["price"]):.2f}',T,13,'end',600)]
o,Y=pan(310,100,'In store','days of food',lambda q:float(q['days_of_food']),0,12,[0,6,12],lambda v:f'{v}',BL); b+=o
open(OUT+'four-years-of-food.svg','w').write(page(W,H,b,'Food price and food in store through four simulated years'))

# --- the watering holes by the hour
r={l.split(',')[0]:[float(v) for v in l.strip().split(',')[1:]] for l in open('water.csv')}
rows=[('crow','Crows'),('rabbit','Rabbits'),('deer','Deer'),('hawk','Hawks'),('person','People fishing'),('bear','Bear'),('raccoon','Raccoons'),('coyote','Coyotes'),('puma','Puma')]
W,H,L,R=1200,500,170,30; cw=(W-L-R)/24
RAMP=['#0e3d7e','#1757ac','#2370cd','#338ced','#6aabf1','#9dc8f7','#cce3fd']
b=[t(28,38,'Two watering holes, hour by hour',T,20,w=600),t(28,60,'When each kind is there, averaged over 96 days. Each kind keeps its own hours: deer at dawn, the puma after dark.')]
def row(y,n,v,h=32):
    m=max(v); o=[t(28,y+h/2+5,n,T,14)]
    for i,x in enumerate(v):
        s=x/m; c='#242424' if s<.02 else RAMP[min(6,int(s*7))]
        o.append(f'<rect x="{L+i*cw:.1f}" y="{y}" width="{cw-2:.1f}" height="{h-2}" rx="3" fill="{c}"/>')
    return o
y=82
for k,n in rows: b+=row(y,n,r[k]); y+=32
y+=16; b+=row(y,'People at the bar',r['bar']); y+=32
for i in range(0,24,3): b.append(t(L+i*cw,y+18,f'{i:02}:00',T2,11))
b.append(t(L,H-20,'less often',T2,11,'end') if 0 else t(L,H-20,'rarely'))
for i,c in enumerate(RAMP): b.append(f'<rect x="{L+48+i*24}" y="{H-32}" width="22" height="14" rx="3" fill="{c}"/>')
b.append(t(L+48+7*24+8,H-20,"at this kind's busiest hour"))
open(OUT+'watering-holes.svg','w').write(page(W,H,b,'Who is at the waterhole and at the bar, by hour of the day'))
