# Builds one inline SVG diagram per study tip and inserts it after a chosen anchor line in the markdown.
import math, re, sys, os
G='/home/claude/phywivan-site/src/content/guides/'
W=420
def T(x,y,s,c='fk',a='start',w=400,z=13,extra=''): return f'<text x="{x:.1f}" y="{y:.1f}" class="{c}" text-anchor="{a}" font-weight="{w}" font-size="{z}"{extra}>{s}</text>'
def L(x1,y1,x2,y2,c='k',w=1.5,d=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{c}" stroke-width="{w}"{" stroke-dasharray=%s"%chr(34)+d+chr(34) if d else ""}/>'
def P(pts,c='k',w=1.5,fill='none',d=''): return f'<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+f'" class="{c}" fill="{fill}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{" stroke-dasharray=%s"%chr(34)+d+chr(34) if d else ""}/>'
def R(x,y,w,h,c='k',fc='',r=3,sw=1.5): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{c} {fc}" {"" if fc else "fill=%snone%s"%(chr(34),chr(34))} stroke-width="{sw}"/>'
def C(x,y,r,c='k',fc=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="{c} {fc}" {"" if fc else "fill=%snone%s"%(chr(34),chr(34))} stroke-width="1.5"/>'
def AR(x1,y1,x2,y2,c='k',w=1.5,both=False):
    a=math.atan2(y2-y1,x2-x1);o=L(x1,y1,x2,y2,c,w)
    def head(x,y,a): return f'<path d="M{x:.1f} {y:.1f} L{x-7*math.cos(a-.42):.1f} {y-7*math.sin(a-.42):.1f} L{x-7*math.cos(a+.42):.1f} {y-7*math.sin(a+.42):.1f} Z" class="{c} f{c}" stroke-width="1"/>'
    o+=head(x2,y2,a)
    if both: o+=head(x1,y1,a+math.pi)
    return o
def fig(h,body,cap,label): return f'<figure class="fig"><svg viewBox="0 0 {W} {h}" role="img" aria-label="{label}">{"".join(body)}</svg><figcaption>{cap}</figcaption></figure>'

F={}
# 1 half-life: decay curve with construction lines
def f1():
    x0,y0,x1,y1=62,188,400,22;Tp=92;b=[]
    X=lambda t:x0+t*Tp;Y=lambda n:y0-(y0-y1-10)*n
    b+=[L(x0,y0,x1,y0,'m'),L(x0,y0,x0,y1,'m')]
    for i,(n,lab) in enumerate([(1,'N₀'),(.5,'½N₀'),(.25,'¼N₀'),(.125,'⅛N₀')]):
        b.append(T(x0-8,Y(n)+4,lab,'fk','end',500))
        if i: b+=[L(x0,Y(n),X(i),Y(n),'a',1.3,'4 3'),L(X(i),Y(n),X(i),y0,'a',1.3,'4 3'),T(X(i),y0+17,['','t½','2t½','3t½'][i],'fk','middle',500)]
    b.append(P([(X(t/40),Y(.5**(t/40))) for t in range(0,136)],'k',2.2))
    for i in range(1,4): b.append(C(X(i),Y(.5**i),3.5,'a','fb'))
    for i in range(3): b+=[AR(X(i)+4,y0+30,X(i+1)-4,y0+30,'m',1,True)]
    b+=[T(X(1.5),y0+47,'the same time for every halving','fm','middle'),T(x0-8,y1-6,'nuclei left','fm','start'),T(x1,y0-8,'time','fm','end'),T(x0-8,y0+4,'0','fm','end')]
    return fig(242,b,'Half of N₀, across to the curve, down to the axis. Repeat from ½N₀ to ¼N₀ and the time gap is the same.','Decay curve with construction lines at one, two and three half-lives')
F['how-to-calculate-half-life']=('Draw the construction lines on the graph.',f1,'after')
# 2 background: stacked bars
def f2():
    b=[];x0=96;k=1.2
    for i,(lab,src) in enumerate([('At the start',160),('After 9.0 h',20)]):
        y=30+i*62
        b+=[T(x0-10,y+17,lab,'fk','end',500),R(x0,y,24*k,26,'m','fl',2),R(x0+24*k,y,src*k,26,'k','fk',2)]
        b+=[T(x0+24*k/2,y+42,'24','fm','middle'),T(x0+24*k+src*k/2,y+42,str(src),'fk','middle',600),T(x0+(24+src)*k+8,y+17,f'reads {24+src}','fg','start',600)]
    b+=[R(x0,160,12,12,'m','fl',2),T(x0+18,171,'background, stays the same','fm'),R(x0+196,160,12,12,'k','fk',2),T(x0+214,171,'source, halves','fm')]
    b+=[T(x0+44*k+84,109,'160 → 80 → 40 → 20','fm','start')]
    return fig(184,b,'Counts per minute in the worked example. Only the source’s share halves, so the reading can never fall below the background of 24.','Bar diagram of a detector reading split into background and source, at the start and after three half-lives')
F['background-radiation-and-count-rate']=('The common wrong answer is',f2,'after')
# 3 double slit
def f3():
    b=[];bx=120;sx=372;cy=104;a=26
    b+=[AR(16,cy,bx-44,cy,'m',1.5),T(16,cy-10,'laser','fm')]
    b+=[L(bx,24,bx,cy-a/2-4,'k',3),L(bx,cy-a/2+4,bx,cy+a/2-4,'k',3),L(bx,cy+a/2+4,bx,184,'k',3)]
    b+=[L(sx,20,sx,188,'k',3),T(sx,204,'screen','fm','middle'),T(bx,204,'double slit','fm','middle')]
    ys=[cy+i*30 for i in range(-2,3)]
    for y in ys: b.append(R(sx+6,y-6,12,12,'g','fg',2))
    for s in (-1,1):
        b.append(L(bx,cy+s*a/2,sx,ys[3],'m',1,'3 3'))
    b+=[AR(bx-12,cy-a/2,bx-12,cy+a/2,'a',1.2,True),T(bx-19,cy+5,'a','fa','end',600,15)]
    b+=[AR(bx+4,176,sx-4,176,'a',1.2,True),T((bx+sx)/2,170,'D','fa','middle',600,15)]
    b+=[AR(sx+30,ys[2],sx+30,ys[3],'a',1.2,True),T(sx+36,ys[2]+19,'x','fa','start',600,15)]
    b+=[T(sx-8,ys[0]-10,'bright fringes','fg','end')]
    return fig(212,b,'a is the gap between the slit centres, D is the distance to the screen, and x is the spacing between neighbouring bright fringes. Not to scale.','Double-slit setup with slit separation a, screen distance D and fringe spacing x labelled')
F['youngs-double-slit-experiment']=('It only works when D is much bigger than a',f3,'after')
# 4 path difference: in phase vs antiphase
def f4():
    b=[]
    for p,(ttl,ph,res) in enumerate([('Path difference λ: in phase',0,'bigger wave, constructive'),('Path difference ½λ: antiphase',math.pi,'they cancel, destructive')]):
        ox=14+p*206;w=186
        b.append(T(ox,18,ttl,'fk','start',600,12.5))
        for j,(yy,phs,cls,amp) in enumerate([(54,0,'k',12),(102,ph,'m',12),(160,None,'g',24 if ph==0 else 0)]):
            b.append(L(ox,yy,ox+w,yy,'l',1))
            pts=[(ox+i*w/90,yy-(amp*math.sin(i/90*4*math.pi+(phs or 0)))) for i in range(91)]
            b.append(P(pts,cls,2))
        b+=[T(ox,36,'wave 1','fm','start',400,11.5),T(ox,84,'wave 2','fm','start',400,11.5),T(ox,200,'sum: '+res,'fg','start',500,12)]
    b.append(L(210,10,210,204,'l',1))
    return fig(210,b,'Add the two waves point by point. A whole wavelength of path difference lines the crests up; half a wavelength puts crest on trough.','Two pairs of waves: in phase adding to a bigger wave, and in antiphase cancelling')
F['path-difference-and-phase-difference']=('If the sources are in **antiphase**',f4,'after')
# 5 specific heat capacity apparatus
def f5():
    b=[];bx,by,bw,bh=150,84,120,96
    b+=[R(bx-14,by-6,bw+28,bh+12,'m','fl',6,1),R(bx,by,bw,bh,'k','fb',3,2),T(bx+bw/2,by+bh-12,'metal block','fk','middle',500)]
    b+=[R(bx-22,by+bh+8,bw+44,9,'m','fl',2,1),T(bx+bw+30,by+bh+17,'insulating mat','fm')]
    hx=bx+38;tx=bx+86
    b+=[R(hx-7,by-26,14,84,'k','fk',3),T(hx,by-34,'heater','fk','middle',500)]
    b+=[R(tx-3,by-58,6,112,'k','fb',3),C(tx,by+56,5,'a','fa'),L(tx,by+52,tx,by-10,'a',2.5),T(tx+12,by-46,'thermometer','fk','start',500)]
    b+=[R(14,40,92,36,'k','',4),T(60,56,'joulemeter','fk','middle',500,12),T(60,70,'energy in J','fm','middle',400,11)]
    b+=[R(14,124,92,36,'k','',4),T(60,146,'power supply','fk','middle',500,12)]
    b+=[P([(60,124),(60,76)],'k',1.3),P([(106,58),(hx,58)],'k',1.3)]
    b+=[T(bx+bw+22,by+30,'insulation','fm'),L(bx+bw+20,by+26,bx+bw+12,by+26,'m',1)]
    b+=[T(14,216,'Use a balance first to find the mass m of the block.','fm')]
    return fig(226,b,'The joulemeter gives ΔE, the balance gives m and the thermometer gives Δθ. Insulation keeps the energy in the block.','Apparatus for measuring specific heat capacity: insulated metal block with heater, thermometer, joulemeter and power supply')
F['specific-heat-capacity']=('5. Record the highest temperature reached',f5,'after')
# 6 suvat v-t graph
def f6():
    b=[];x0,y0,x1,y1=70,180,380,24;xa,xb=x0,330;yu,yv=y0-52,y0-138
    b.append(f'<path d="M{xa} {y0} L{xa} {yu} L{xb} {yv} L{xb} {y0} Z" class="fl" opacity=".75"/>')
    b+=[L(x0,y0,x1,y0,'m'),L(x0,y0,x0,y1,'m'),P([(xa,yu),(xb,yv)],'k',2.4)]
    b+=[L(x0,yv,xb,yv,'m',1,'3 3'),L(xb,yv,xb,y0,'m',1,'3 3')]
    b+=[T(x0-8,yu+4,'u','fk','end',600,15),T(x0-8,yv+4,'v','fk','end',600,15),T(xb,y0+18,'t','fk','middle',600,15),T(x0,y0+18,'0','fm','middle')]
    b+=[T((xa+xb)/2,y0-26,'area = s','fk','middle',600,14),T((xa+xb)/2,y0-10,'displacement','fm','middle',400,12)]
    b+=[L(150,yu-22.2,230,yu-22.2,'a',1.3),L(230,yu-22.2,230,yu-44.4-0,'a',1.3),T(238,yu-28,'gradient = a','fa','start',600,13)]
    b+=[T(x0-8,y1-4,'velocity','fm','start'),T(x1,y0-8,'time','fm','end')]
    return fig(206,b,'All five equations describe this one graph: the gradient is the acceleration a and the area under the line is the displacement s.','Velocity-time graph rising from u to v in time t, with gradient a and area s')
F['suvat-equations']=('Each equation leaves out one quantity.',f6,'after')
# 7 transverse and longitudinal
def f7():
    b=[];x0,x1=28,392;y=78;A=24;lam=104
    b+=[T(x0,14,'Transverse','fk','start',600),L(x0,y,x1,y,'l',1),P([(x0+i,y-A*math.sin(i/lam*2*math.pi)) for i in range(0,x1-x0+1,2)],'k',2.2)]
    c1=x0+lam/4;c2=c1+lam
    b+=[AR(c1,y-A-10,c2,y-A-10,'a',1.2,True),T((c1+c2)/2,y-A-15,'wavelength λ','fa','middle',600,12)]
    c3=c1+2*lam;b+=[AR(c3,y,c3,y-A,'g',1.2,True),T(c3+10,y-A-8,'amplitude','fg','start',600,12)]
    b+=[AR(250,y+54,250,y+32,'m',1.2,True),T(258,y+47,'vibration','fm','start',400,11.5),AR(x0,y+44,x0+54,y+44,'m',1.2),T(x0+60,y+48,'wave travels','fm','start',400,11.5)]
    y2=196;b+=[T(x0,154,'Longitudinal','fk','start',600)]
    xs=[];i=0
    while True:
        u=i*5.2;xx=x0+u+13*math.sin((u)/lam*2*math.pi+math.pi/2)*(-1)
        if xx>x1: break
        xs.append(xx);i+=1
    for xx in xs: b.append(L(xx,y2-20,xx,y2+20,'k',1.4))
    k1=x0+lam*0+0;  # compressions sit where spacing is smallest
    comp=[x0+lam*.75+lam*n for n in range(3)]
    b+=[AR(comp[1],y2-30,comp[2],y2-30,'a',1.2,True),T((comp[1]+comp[2])/2,y2-35,'wavelength λ','fa','middle',600,12)]
    b+=[T(comp[1],y2+38,'compression','fk','middle',500,11.5),T(comp[2]+lam/2,y2+38,'rarefaction','fm','end',400,11.5)]
    b+=[AR(x0,y2+34,x0+40,y2+34,'m',1.2,True),T(x0+46,y2+38,'vibration','fm','start',400,11.5)]
    return fig(242,b,'Wavelength is one full cycle: crest to crest, or compression to compression. Amplitude is from the middle line to a crest, not crest to trough.','A transverse wave with wavelength and amplitude labelled, and a longitudinal wave with compressions, rarefactions and wavelength labelled')
F['transverse-vs-longitudinal-waves']=('- **Wave speed:** v = fλ.',f7,'after')
# 8 paper 5: straight-line graph
def f8():
    b=[];x0,y0,x1,y1=70,180,390,22;g=.46
    X=lambda m:x0+m*290;Y=lambda v:y0-v*150
    b+=[L(x0,y0,x1,y0,'m'),L(x0,y0,x0,y1,'m'),P([(X(0),Y(0)),(X(1.04),Y(1.04))],'k',2)]
    for m,dv in [(.15,.02),(.3,-.025),(.45,.015),(.6,-.02),(.75,.03),(.9,-.015)]:
        cx,cyy=X(m),Y(m+dv);b+=[L(cx-4,cyy-4,cx+4,cyy+4,'k',1.4),L(cx-4,cyy+4,cx+4,cyy-4,'k',1.4)]
    b+=[L(X(.25),Y(.25),X(.85),Y(.25),'a',1.3,'4 3'),L(X(.85),Y(.25),X(.85),Y(.85),'a',1.3,'4 3'),T(X(.55),Y(.25)+16,'Δm','fa','middle',600),T(X(.85)+8,Y(.55)+4,'Δ(T²)','fa','start',600)]
    b+=[T(x0+14,y1+12,'gradient = Δ(T²) ÷ Δm','fk','start',600,12.5),T(x0+14,y1+29,'= 4π² ÷ k','fk','start',600,12.5)]
    b+=[T(x0-10,y1+6,'T² / s²','fk','end',500),T(x1,y0+18,'m / kg','fk','end',500),T(x0-6,y0+16,'0','fm','end')]
    return fig(206,b,'T² against m is a straight line through the origin if the relationship holds. Read the gradient from a large triangle, then k = 4π² ÷ gradient.','Graph of T squared against mass: a straight line through the origin with a gradient triangle')
F['a-level-physics-paper-5-planning']=('- **gradient = 4π² / k**',f8,'after')
# 9 revision plan timeline
def f9():
    b=[];x0=16;cw=48.5;y=44;h=40
    names=['Motion','Thermal','Waves','Electricity','Nuclear, space','Practical','Papers','Weak spots']
    for i in range(8):
        late=i>=5;b+=[R(x0+i*cw,y,cw-5,h,'k','fk' if late else '',4),T(x0+i*cw+(cw-5)/2,y+25,str(i+1),'fb' if late else 'fk','middle',600,16)]
    b+=[T(x0,y-12,'Week','fm')]
    def brace(a,c,lab,sub):
        xa=x0+a*cw;xb=x0+c*cw-5;yy=y+h+12
        return [P([(xa,yy-5),(xa,yy),(xb,yy),(xb,yy-5)],'m',1.2),T((xa+xb)/2,yy+17,lab,'fk','middle',600,12.5),T((xa+xb)/2,yy+33,sub,'fm','middle',400,11.5)]
    b+=brace(0,5,'Learn the content','one topic a week')+brace(5,8,'Exam practice','skills, papers, fixes')
    return fig(140,b,'Five weeks of content, then three weeks that turn it into marks. Start the plan eight weeks before your first paper.','Eight-week revision timeline: weeks 1 to 5 learning content, weeks 6 to 8 exam practice')
F['how-to-revise-igcse-physics']=('| 8 | Weak spots |',f9,'after')
# 10 equations: a model answer
def f10():
    b=[];x=22
    b+=[T(x,20,'Energy needed to heat 500 g of water by 20 °C?','fm','start',400,12.5),R(x-8,32,206,118,'m','',8,1)]
    rows=[('ΔE = mcΔθ','1  equation in symbols'),('m = 500 g = 0.50 kg','2  base units'),('ΔE = 0.50 × 4200 × 20','3  then substitute'),('= 42 000 J','4  unit   5  sig. figs')]
    for i,(l,n) in enumerate(rows):
        yy=56+i*27;b+=[T(x+6,yy,l,'fk','start',600 if i in(0,3) else 500,14),AR(250,yy-4,230,yy-4,'a',1.2),T(256,yy,n,'fa','start',500,12)]
    b+=[T(x,170,'c for water = 4200 J/(kg °C)','fm','start',400,11.5)]
    return fig(180,b,'One answer, all five habits. The equation line and the unit are marks you can collect even when the arithmetic goes wrong.','A model calculation annotated with the five habits: equation first, base units, substitute, unit and significant figures')
F['igcse-physics-equations']=('5. **Match the significant figures**',f10,'after')

for slug,(anchor,fn,_) in F.items():
    p=G+slug+'.md';t=open(p).read()
    t=re.sub(r'\n<figure class="fig">.*?</figure>\n','',t,flags=re.S)
    lines=t.split('\n');idx=[i for i,l in enumerate(lines) if l.startswith(anchor)]
    assert len(idx)==1,(slug,anchor,len(idx))
    i=idx[0]
    # move to the end of the block (table or list) the anchor line belongs to
    while i+1<len(lines) and lines[i+1].strip()!='' : i+=1
    lines[i+1:i+1]=['',fn()]
    open(p,'w').write('\n'.join(lines));print('ok',slug)
