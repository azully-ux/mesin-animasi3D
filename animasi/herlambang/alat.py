CEPAT.update({});sys.path.insert(0,RD)
BIRU=(.01,.20,1.0)
exec(compile(open(RD+'tokoh.py').read(),'tokohH','exec'))
KRM=lambda:mat('krs',(.0,.20,.90),.05,coat=1,emit=.30)
def kristal(p,n,s,sd,rb=.05,par=None):
    r=random.Random(sd);m=KRM()
    for i in range(n):
        a=r.random()*6.28;d=rb*r.random()**.6;k=s*(.6+r.random()*.9);o=cyl('krs',(p[0]+d*cs(a),p[1]+d*sn(a),p[2]+k*.45*(1-d/rb*.4)),k*.42,k*1.6,m,k*.20,rot=(r.uniform(-1,1),r.uniform(-1,1),a),bev=.0008,N=6,par=par);o.data.shade_flat()
import random
def labu(p,r,isi,h=.6,em=.5):
    g=kaca('gls_',(.75,.9,1),.16);bub('lb',[(0,0),(r*.98,.003),(r,.012),(r*.30,r*1.75),(r*.28,r*2.3),(r*.34,r*2.34)],g,emp(p),48);t=h*r*1.75;q=1-h*.70;bub('ls',[(0,.004),(r*.94,.005),(r*.95,.012),(r*.95*q,t),(0,t)],mat('cr'+str(isi[0]),isi,.08,coat=1,emit=em),emp(p),48)
def tabungr(p,isi,em=.5):cyl('tr',(p[0],p[1],p[2]+.075),.013,.15,kaca('gls_',(.75,.9,1),.16));cyl('ti',(p[0],p[1],p[2]+.045),.0115,.085,mat('ct'+str(isi[0]),isi,.08,coat=1,emit=em))
def lab(terang=.05):
    D=mat('dl',(.055,.075,.085),.85,noise=.25,scale=3,bump=.15,bscale=30);box('db',(0,1.9,2.4),(7,.1,5.2),D,0);box('lt',(0,0,-.05),(7,8,.1),mat('ltl',(.05,.055,.06),.25,coat=.3),0);box('dk',(-2.0,0,2.4),(.1,6,5.2),D,0);box('dn',(2.0,0,2.4),(.1,6,5.2),D,0);k=mat('rk',(.09,.055,.03),.55,noise=.4,scale=12)
    for z in(1.35,1.78,2.2):box('rk',(-.95,1.72,z),(1.35,.26,.03),k,.004)
    r=random.Random(4)
    for z in(1.365,1.795,2.215):
        for i in range(7):
            x=-1.5+i*.18+r.uniform(-.02,.02);c=[(.35,.12,.03),(.05,.22,.14),(.30,.28,.24),(.02,.12,.30)][r.randrange(4)];a=.035+r.random()*.02;t=.12+r.random()*.10;cyl('bt',(x,1.70,z+t/2),a,t,mat('bt'+str(c[0]),c,.12,coat=.8));cyl('btl',(x,1.70,z+t+.012),a*.55,.03,mat('tp_',(.02,.02,.02),.5))
    bk=mat('jd',(.10,.10,.11),.5);W=1.05;box('jk',(W,1.86,1.85),(.78,.03,1.0),mat('jc',(.10,.20,.38),.2,emit=.55),0);[box('jb',(W+a,1.82,1.85+b),s,bk,.004) for a,b,s in((0,.52,(.88,.08,.06)),(0,-.52,(.88,.08,.06)),(-.41,0,(.06,.08,1.1)),(.41,0,(.06,.08,1.1)),(0,0,(.03,.06,1.0)),(0,.05,(.8,.06,.03)))]
    rn=mat('hj',(.45,.65,.9),.1,emit=.5);[cyl('hj',(W+r.uniform(-.36,.36),1.835,1.85+r.uniform(-.48,.48)),.0016,r.uniform(.02,.09),rn,rot=(0,.08,0)) for _ in range(90)]
    mj=mat('mjl',(.045,.05,.055),.18,coat=.6);box('ml',(0,.15,.86),(2.6,.80,.05),mj,.008);box('mlb',(0,.22,.42),(2.4,.62,.84),mat('mlk',(.035,.04,.045),.6),.01);dunia((.10,.17,.30),terang);light('AREA',(1.05,1.5,2.1),(0,-.2,1.2),26,.9,(.45,.65,1))
def api(p,s=1.):   # api biru kompor bunsen
    cyl('bn',(p[0],p[1],p[2]+.06),.012,.12,mat('krom',(.80,.81,.83),.12,metal=1));cyl('bnk',(p[0],p[1],p[2]+.008),.04,.016,mat('hitam',(.02,.02,.022),.45));z=p[2]+.12
    for a,b,c,e in((.022,.15,(.0,.10,1.),1.5),(.011,.07,(.10,.55,1.),3.)):
        a*=s;b*=s;m=mat('ap'+str(e),c,1,emit=e);bsdf(m).inputs['Alpha'].default_value=.42;bub('ap',[(a*sn(pi*min(1,(k/24)**.62)),b*k/24) for k in range(25)],m,emp((p[0],p[1],z)),32)
up_=lambda:None
def pencet(h,W,b,q='.R'):
    for _ in range(6):
        diri(h,**b);up();tp=h.o.matrix_basis@(h.pm['finger2-3'+q]@h.rest['finger2-3'+q].inverted()@V(h.TL['finger2-3'+q]));d=h.o.matrix_basis.to_3x3().inverted()@(V(W)-tp);p=list(b['hand'+q]);p[0]=tuple(V(p[0])+d);b['hand'+q]=tuple(p)
