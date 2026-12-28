LAPS={}
def shotnya(k):
    def d(fn):LAPS[k]=fn;return fn
    return d
st=lambda t,a,b:ez(max(0,min(1,(t-a)/(b-a))))
def ngomong(*ks):
    F=[mulut(k) for k in ks]
    def f(t):m=max(q(t) for q in F);return dict(buka=m,o=.30*m*(.5+.5*sn(t*11)))
    return f
def kam(p,q,lens=36,dof=None,f=4.5):
    d=dof if isinstance(dof,(int,float)) else (V(dof)-V(p)).length if dof is not None else None;cam(V(p),V(q),lens,d,f)
def kt(h,q,p,arah=(0,-1,0),tlp=(0,0,-1),pole=(.9,.5,-.7)):   # tangan ke titik dunia
    g=1 if q=='.L' else -1;return (tuple(li(h,p)),(g*pole[0],pole[1],pole[2]),tuple(ld(h,arah)),tuple(ld(h,tlp)))
class TG(tuple):pass
_tgn0=tgn
def tgn(*a,**k):return TG(_tgn0(*a,**k))
def duduk(h,lutut=.62,bk_=.0,**k):   # duduk di lantai; tangan relatif bahu ikut turun & condong
    u=uk(h);T=u['T'];l=k.get('spine',(.32,0,0))[0];dz=-(u['hz']-.105);dy=-sn(l*.8)*(u['s'].z-u['hz'])*.85;p=dict(root=((0,0,dz),(-.06,0,0)),spine=(.32,0,0))
    for b,g in(('.L',1),('.R',-1)):p['foot'+b]=((g*(u['hx']+.015+bk_*T*.4),-lutut*T,u['fz']),(g*(.12+bk_),-.35,1),(0,0,g*.15));p['hand'+b]=((g*(u['hx']+.03+bk_*T*.30),-lutut*T*.62,.105+T*.44),(g*1,.6,-.1),(-g*.15,-1,-.35),(0,-.2,-1));p['curl'+b]=.35
    for q,v in k.items():
        if isinstance(v,TG):v=(V(v[0])+V((0,dy,dz)),*v[1:]);v=(tuple(v[0]),*v[1:])
        p[q]=v
    h.pose(p)
def tampak(h,on):
    h.o.hide_render=not on
    for c in h.o.children_recursive:c.hide_render=not on
TUNJUK=(.4,.05,.95,.95,.95)
def dikotak(A,x,y,u,t,rz=0,rim=1.,**k):   # Nara nongol dari kardus
    hadap(A,x,y,rz,-.84+.52*u);up();r=rim*st(u,.6,.95);p={}
    for q,g in(('.L',1),('.R',-1)):
        a=V(tgn(A,q,.0,-.30,-.25)[0]);w=kt(A,q,(x+g*.19,y-.215,.525),(0,-1,-.45),(0,-.45,-1),(.9,.6,-.5));p['hand'+q]=(tuple(a.lerp(V(w[0]),r)),*w[1:]);p['curl'+q]=.45*r+.3
    p.update(k);pos(A,**p)
def jongkok(h,t=0,tr=.52,**k):
    u=uk(h);T=u['T'];p=dict(root=((0,.03,-tr*T),(.06,0,0)),spine=(.08+.01*sn(t*1.7),0,0));p['foot.L']=((u['hx']+.03,-.30*T,u['fz']),(.25,-1,0),(0,0,.15));p['foot.R']=((-u['hx']-.02,.42*T,u['fz']+.10*T),(-.2,-1,-.25),(1.05,0,-.1));p.update({q:v for q,v in SAN(h,t).items() if q not in k});dz=-tr*T
    for q in('hand.L','hand.R'):
        if q not in k:w=list(p[q]);w[0]=(w[0][0],w[0][1]-.02,w[0][2]+dz);p[q]=tuple(w)
    p.update(k);h.pose(p)
def kertas2(tex,w=.21,h=.297,c=(.80,.74,.60)):   # tulisan menghadap -y, sisi belakang polos
    e=emp();lembar(tex,w,h,.10,e);o=lembar(tex,w,h,.10,e);o.data.materials.clear();o.data.materials.append(polos('blk'+tex,c,.8));o.location=(0,.0022,0);MV.append(e);return e
def duduk2(h,t=0,lutut=.62,bk_=.35,z=0,**k):
    duduk(h,lutut,bk_,**k)
def dudukkursi(h,t=0,**k):   # duduk di kursi tinggi .455
    u=uk(h);T=u['T'];z=.50/h.f;p=dict(root=((0,.02,z-u['hz']+.02),(-.03,0,0)),spine=(.05+.01*sn(t*1.5),0,0));
    for b,g in(('.L',1),('.R',-1)):p['foot'+b]=((g*(u['hx']+.02),-.46*T,u['fz']),(g*.1,-1,.4),(0,0,g*.12));p['hand'+b]=((g*(u['hx']+.03),-.36*T,z+.09/h.f),(g*1,.5,-.2),(-g*.15,-1,-.1),(0,0,-1));p['curl'+b]=.3
    p.update(k);h.pose(p)
# ---------- PART 1
@shotnya('A1')
def _():   # kardus jalan sendiri
    sel();K,bk=kotakroti();kk=kakikecil(K);B=bapak();C=codet();cahaya((0,1.2,.8),1.2)
    def upd(t):
        w=st(t,.0,.15)*(1-st(t,1.05,1.2))+st(t,1.35,1.5)*(1-st(t,2.45,2.6));s=t*13;x=-.52+.40*max(0,min(1,(t-.05)/1.1))+.30*max(0,min(1,(t-1.4)/1.1));z=.19*w+.02*abs(sn(s))*w;j=.02*math.exp(-5*max(0,t-2.6))*sn(t*30)*(t>2.6)
        K.location=(x,.98,z);K.rotation_euler=(0,.05*sn(s)*w+j,.06*sn(s*.5)*w);bk(0,.10*abs(sn(s))*w)
        for q,f in zip(kk,(0,pi)):q.location=(q.location.x,.06*cs(s+f)*w,-z+.05*max(0,sn(s+f))*w)
        hadap(B,-.50,2.0,.25+.25*x,0);pos(B,head=(.18,0,.30*(x+.1)),neck=(.08,0,.1),cemas=.75,senyum=.25,merem=kedip(1,t),look=(.5*x+.1,-.30),**{'hand.L':tgn(B,'.L',.02,-.42,-.42,(1,.4,-.5),(-.5,-.6,.5),(-.6,.3,-.6)),'hand.R':tgn(B,'.R',.02,-.42,-.42,(1,.4,-.5),(-.5,-.6,.5),(-.6,.3,-.6)),'curl.L':.6,'curl.R':.6})
        l=sn(t*1.8);hadap(C,.52,2.05,-.12,0);pos(C,head=(.02,0,.28*l),neck=(0,0,.12*l),senyum=.15,o=.55,buka=.12,naik=.5*(t>1.2),merem=kedip(2,t),look=(.35*l,.10),**{'hand.L':tgn(C,'.L',.05,.18,-.70),'hand.R':tgn(C,'.R',.05,.18,-.70)});kam((.0,-1.55,1.02),(.0,1.5,.88),33,(0,1.2,.8),6)
    return upd
@shotnya('A2')
def _():   # Nara nongol
    sel();K,bk=kotakroti();K.location=(0,1.05,0);A=nara();B=bapak();C=codet();cahaya((0,1.0,.8),1.15)
    def upd(t):
        a=max(0,min(1,(t-.12)/.30));u=1-math.exp(-9*max(0,t-.12))*cs(13*max(0,t-.12)) if t>.12 else 0;bk(min(1,st(t,.05,.28)));g=st(t,.9,1.3);dikotak(A,0,1.05,u,t,0,head=(-.05,.10*sn(t*2.2)*g,.12*sn(t*1.3)),neck=(-.03,0,0),senyum=.95,buka=.42*st(t,.2,.45)*(1-.35*g),naik=.6,belo=.25,merem=kedip(1,t+.7),look=(0,.05))
        hadap(B,-.52,1.85,.35,0);pos(B,head=(.12,0,.25),senyum=.65,merem=kedip(1,t),look=(.2,-.2));hadap(C,.55,1.95,-.30,0);pos(C,head=(.20,0,-.22),senyum=.55,merem=kedip(2,t),look=(-.2,-.2));kam((.0,-.95,1.02),(0,1.1,.76),36,(0,.95,.8),5)
    return upd
@shotnya('B1')
def _():
    kantor();B=bapak(0,'kantor');Z=sapu();cahaya((0,1.6,1.1),.8)
    def upd(t):
        s=sn(t*4.2);hadap(B,-.10,1.75,.30,0);Z.location=(.16+.05*s,1.18+.05*s,.835);Z.rotation_euler=(.30+.12*s,.22*s-.15,0);up();a=Z.matrix_world@V((0,0,.38));b=Z.matrix_world@V((0,0,.05));pos(B,root=((.01*s,0,-.02),(.05,0,.05*s)),spine=(.18,0,.10*s),head=(-.05,.04*s,-.10),senyum=.7,o=.2,merem=kedip(1,t),look=(.05,-.12),**{'hand.L':kt(B,'.L',a,(-.7,-.6,.1),(-.3,.3,-.9)),'hand.R':kt(B,'.R',b,(.8,-.5,.1),(.3,.3,-.9)),'curl.L':.85,'curl.R':.85});kam((.05,-1.45,1.20),(.0,1.7,.90),33,(0,1.6,1.1),6)
    return upd
@shotnya('B2')
def _():   # semua nunjuk
    kantor();B=bapak(0,'kantor');L=[kribo(),codet(),tompel(),sipir()];cahaya((0,1.5,1.3),.9);T=W('tunjuk')
    P=[(-.86,1.28,1.42,.95),(.88,1.24,1.52,1.12),(-.80,.92,1.06,.90),(.80,.92,1.16,1.02)]
    def upd(t):
        for i,(h,(x,y,z,k)) in enumerate(zip(L,P)):
            u=st(t,T+.13*i,T+.13*i+.22);g=1 if x>0 else -1;hadap(h,x,y,-g*1.25,0);q='.L' if g<0 else '.R';up();a=V((g*.40,y+.12,z));b=V((x*1.0,y-.2,.7));p=b.lerp(a,u);q='.L' if x<0 else '.R';pos(h,**{'hand'+q:kt(h,q,p,(-g,.45,.10+.3*(1.30-z)),(0,0,-1),(.6,.5,-.6)),'curl'+q:TUNJUK})
        s=st(t,T,T+.4);l=sn((t-T)*4.2)*s*(1-.6*st(t,T+1.1,T+1.5));hadap(B,0,1.72,0,0);pos(B,root=((0,.05*s,-.02*s),(-.05*s,0,0)),head=(-.02,.03*l,.42*l),neck=(0,0,.15*l),senyum=.45*(1-s)-.45*s,cemas=1.*s,belo=.6*s,naik=.4*s,buka=.18*s,merem=kedip(1,t)*(1-s),look=(.4*l,0),**{'hand.L':tgn(B,'.L',.10,-.42,-.42+.30*s,(1,.4,-.6),(.1,-.35,.95),(0,-1,.2)),'hand.R':tgn(B,'.R',.10,-.42,-.42+.30*s,(1,.4,-.6),(.1,-.35,.95),(0,-1,.2)),'curl.L':.15,'curl.R':.15});kam((.0,-.95,1.40),(0,1.7,1.20),37,mata(B),5)
    return upd
@shotnya('B3')
def _():   # Nara nunggu di depan gerbang
    gerbang('kelabu');A=nara(0);muka((-1.6,.2,2.2),(0,2.8,.5),75,1.6,(1,.86,.74));ar=butir(A,1);a2=butir(A,-1);n=ngomong
    def upd(t):
        A.o.location=(0,2.95,.09);s=.5+.5*sn(t*9)*(sn(t*2.1)>0);u=uk(A);l=st(t,3.2,4.0);duduk(A,.44,.0,spine=(.42+.012*s,0,0),head=(.10-.25*l,0,.05),neck=(.08-.1*l,0,0),senyum=-.75,cemas=1.,buka=.10+.05*s,merem=max(.25*(1-l),kedip(1,t)),look=(0,-.2+.3*l),**{'hand.L':((.10/A.f,-.36*u['T']-.10,.36*u['T']),(1,.2,-.2),(-1,-.35,-.1),(0,.4,-.9)),'hand.R':((-.10/A.f,-.36*u['T']-.12,.33*u['T']),(-1,.2,-.2),(1,-.35,-.1),(0,.4,-.9)),'curl.L':.35,'curl.R':.35});ar((t%2.6)/1.9);a2(((t+1.2)%2.6)/1.9);kam((.0,-1.4,1.15),(0,3.4,1.16),39,(0,2.9,.6),8)
    return upd
@shotnya('C1')
def _():
    sel();C=codet();K,bk=kotakroti();K.location=(-.42,.95,0);K.rotation_euler=(0,0,.25);bk(1);B=bapak();cahaya((0,1.4,1.4),1.1);m1=ngomong('C1a');m2=ngomong('C1b')
    def upd(t):
        s=st(t,W('C1b')-.15,W('C1b')+.25);m=m1(t) if t<W('C1b')-.1 else m2(t);hadap(C,.30,1.55,-.25-.20*s,0);up();pos(C,root=((0,0,.006*sn(t*3)),(0,0,0)),spine=(.04+.06*s,0,.0),head=(.02+.12*s,.05*sn(t*2),.45*(1-s)-.10*s),neck=(0,0,.2*(1-s)),marah=.75,senyum=-.25,merem=kedip(2,t),look=(.35*(1-s)-.2*s,.1-.25*s),**m,**{'hand.R':tgn(C,'.R',.14,-.35-.30*s,-.45+.12*s,(1,.4,-.7),(-.05,-1,-.55),(0,.4,-1)),'curl.R':TUNJUK if s>.3 else .5,'hand.L':tgn(C,'.L',.42,.0,-.52,(1,.8,.1),(-.9,-.3,-.2),(0,.6,-.8)),'curl.L':.5})
        j=st(t,W('C1b')+.6,W('C1b')+1.);hadap(B,-.52,1.95,.55,0);pos(B,head=(-.08,0,.25),senyum=-.35+1.1*j,cemas=.9*(1-.5*j),naik=.6*j,buka=.2*j,merem=kedip(1,t),look=(.3,.12),**{'hand.L':tgn(B,'.L',-.02,-.42,-.30,(1,.4,-.6),(-.4,-.5,.7),(-.8,.2,-.4)),'hand.R':tgn(B,'.R',-.02,-.42,-.30,(1,.4,-.6),(-.4,-.5,.7),(-.8,.2,-.4)),'curl.L':.5,'curl.R':.5});kam((.0,-1.45,1.30),(.0,1.6,1.05),34,mata(C),6)
    return upd
@shotnya('C2')
def _():   # muka paling serem
    sel(1,30,0);C=codet();muka((-.9,.2,1.15),(0,1.5,1.55),24,.7,(1,.52,.30));muka((1.0,.4,2.0),(0,1.5,1.6),18,.6,(.60,.72,1))
    def upd(t):
        s=st(t,W('N6b')+.2,W('N6b')+.8);hadap(C,0,1.5,.10*(1-s),0);pos(C,head=(.20-.06*s,0,-.10*(1-s)),neck=(.06,0,0),marah=1.05,sipit=.18,senyum=-.55,buka=.02,merem=kedip(2,t+1.2)*(1-s),look=(0,.12),root=((0,0,.006*sn(t*2.4)),(0,0,0)));kam((.0,-.05,1.44),(0,1.5,1.60),40,mata(C),4)
    return upd
@shotnya('C3')
def _():   # ngepang rambut
    sel();C=codet();A=nara();N_=kribo();cahaya((0,1.2,.8),1.25);m=ngomong('C2');box('ptk',(0,1.82,.22),(.56,.40,.44),wood('ptkm',(.20,.10,.045),(.30,.16,.075)),.015);pt=sph('pt',(0,0,-5),.022,polos('pta',MRH,.6),(1.5,.6,.8))
    def upd(t):
        s=sn(t*7);hadap(A,0,1.08,0,0);duduk(A,.52,.7,spine=(.20,0,0),head=(-.02,.06+.03*s,.0),senyum=.9,buka=.25+.08*s,naik=.3,merem=kedip(1,t),look=(.2,.05));hadap(C,.0,1.78,0,0);uc=uk(C);kkc={'foot'+b:((g*(uc['hx']+.17),-.40*uc['T'],uc['fz']),(g*.55,-1,.5),(0,0,g*.45)) for b,g in(('.L',1),('.R',-1))};dudukkursi(C,t,**kkc);up();e=V(A.K.c);kp=lambda x,z:bagian(A,'head',V((e.x+x*A.K.R,e.y+.45*A.K.R,e.z+z*A.K.R)))
        dudukkursi(C,t,**kkc,spine=(.26,0,0),head=(.24+.03*s,.10,-.12),neck=(.08,0,0),marah=.55,cemas=.0,senyum=-.05,merem=kedip(2,t),look=(-.12,-.35),**m(t),**{'hand.L':kt(C,'.L',kp(1.55,.10+.12*s),(-.55,-.75,-.25),(-.6,.2,-.7),(1,.4,-.2)),'hand.R':kt(C,'.R',kp(-1.55,.10-.12*s),(.55,-.75,-.25),(.6,.2,-.7),(1,.4,-.2)),'curl.L':.62,'curl.R':.62})
        hadap(N_,-.62,1.95,.45,0);jongkok(N_,t,.40,head=(.06,0,.15),senyum=.9,buka=.2,merem=kedip(3,t),look=(.25,-.2),**{'hand.L':tgn(N_,'.L',-.05,-.62,-.35,(1,.4,-.6),(-.3,-.8,.5),(0,.4,.9)),'curl.L':.3});kam((.0,-1.25,1.22),(0,1.45,.80),35,(0,1.3,.9),6)
    return upd
def _selrame(K_=(-.05,.98)):
    sel();K,bk=kotakroti();K.location=(*K_,0);return K,bk
@shotnya('D1')
def _():
    K,bk=_selrame();A=nara();B=bapak();N_=kribo();P=sipir();cahaya((0,1.3,.9),1.1)
    def upd(t):
        g=st(t,.95,1.20);u=1-g;tampak(A,t<1.24);bk(1-st(t,1.12,1.36));dikotak(A,-.05,.98,u,t,0,rim=1-g,head=(-.05+.2*g,0,-.35*st(t,.3,.6)),neck=(0,0,-.1),belo=.5,naik=.7,cemas=.4,buka=.25,senyum=.3,look=(-.3,.1),merem=0);K.location.z=.03*math.exp(-6*max(0,t-1.25))*abs(sn(t*18))*(t>1.25)
        s=st(t,1.15,1.5)
        for h,x,y,sd in((B,-.60,1.75,1),(N_,.60,1.80,2)):hadap(h,x,y,-.15*(1 if x>0 else -1),0);l=.35*sn(t*2.2+sd)*s;pos(h,head=(-.10*s,0,l),neck=(0,0,.1*l),o=.95*s,buka=.10+.05*sn(t*9)*s,senyum=.1,naik=.6,cemas=.5*(1-s),merem=kedip(sd,t),look=(l,.15*s),**{'hand.L':tgn(h,'.L',.02,.20,-.72),'hand.R':tgn(h,'.R',.02,.20,-.72)})
        x=1.5-.85*t;hadap(P,x,3.65,-1.45,0);jalan(P,t*6,.24,head=(0,0,.35),look=(.25,0),marah=.4);kam((.0,-1.5,1.22),(0,1.8,1.0),33,(0,1.3,.9),6)
    return upd
@shotnya('D2')
def _():   # bersin di dalam kardus
    K,bk=_selrame((0,1.0));B=bapak();cahaya((0,1.1,.6),1.2);T=W('A1')+W('D_A1')*.62;P=sipir()
    def upd(t):
        a=st(t,W('A1'),T-.02)*(t<T);b=math.exp(-7*max(0,t-T))*(t>=T);K.location=(0,1.0,.075*b*abs(cs((t-T)*16)));K.rotation_euler=(0,.05*b*sn((t-T)*22),0);bk(0,1.15*b+.12*a);s=st(t,T,T+.12);hadap(B,.02,1.62,0,0);jongkok(B,t,.46,head=(.16-.05*s,0,0),neck=(.05,0,0),belo=1.1*s,cemas=.6+.5*s,naik=.8*s,senyum=.2-.75*s,buka=.35*s*(1-st(t,T+.35,T+.6)),lebar=1.3,merem=kedip(1,t)*(1-s),look=(0,-.38*(1-st(t,T+.45,T+.6)) +.05),**{'hand.L':tgn(B,'.L',.10,-.40,-.62+.42*s,(1,.4,-.4),(-.1,-.3,.9),(0,-1,0)),'hand.R':tgn(B,'.R',.10,-.40,-.62+.42*s,(1,.4,-.4),(-.1,-.3,.9),(0,-1,0)),'curl.L':.12,'curl.R':.12})
        x=.75-.55*min(t,T)-.0;hadap(P,x,3.65,-1.45+1.4*st(t,T+.15,T+.45),0);jalan(P,min(t,T)*6,.24*(1-s),marah=.6*s);kam((.0,-1.15,.98),(0,1.35,.70),36,(0,1.3,.8),5)
    return upd
def _sipirjeruji(ks,sz=1.):
    sel();P=sipir();muka((.2,1.6,2.1),(.72,3.3,1.6),26,.9,(1,.84,.64));return P,ngomong(*ks)
@shotnya('D3')
def _():
    P,m=_sipirjeruji(('S1',))
    def upd(t):
        s=st(t,.0,.25);hadap(P,.71,3.22,0,0);pos(P,root=((0,.10*(1-s),0),(0,0,0)),head=(.02,0,.22*(1-s)),marah=1.,naik=.0,senyum=-.35,belo=.2,merem=kedip(1,t+.7),look=(-.05,-.12),**m(t),**{'hand.L':kt(P,'.L',(.99,3.02,1.30),(-.3,-.6,.75),(-.5,-.7,-.4)),'curl.L':.85});kam((.45,1.25,1.50),(.70,3.3,1.50),42,mata(P),5)
    return upd
@shotnya('D5')
def _():
    P,m=_sipirjeruji(('S2',))
    def upd(t):
        e=W('S2')+W('D_S2');l=.45*sn(t*3.0)*(t<e+.0)*st(t,0,.2);q=st(t,e+.1,e+.3);hadap(P,.71,3.22,0,0);pos(P,head=(.05,.14*q,l),neck=(0,0,.12*l),marah=.55,sipit=.28+.15*q,senyum=-.3,**{'naik.L':1.1*st(t,.1,.4)},merem=0,look=(.5*l,-.05),**m(t),**{'hand.L':kt(P,'.L',(.99,3.02,1.30),(-.3,-.6,.75),(-.5,-.7,-.4)),'curl.L':.85});kam((.45,1.25,1.50),(.70,3.3,1.50),42,mata(P),5)
    return upd
def bersin(t,T,h):   # tarik napas lalu bungkuk
    a=st(t,T-.45,T-.02)*(t<T);b=math.exp(-4.5*max(0,t-T))*(t>=T);return a,b
@shotnya('D4')
def _():   # semua pura-pura bersin
    sel();K,bk=kotakroti();K.location=(0,.72,0);C=codet();N_=kribo();O=tompel();cahaya((0,1.4,1.3),1.2);m=ngomong('C3a','C3b');T1=W('C3a')+W('D_C3a')*.6;E=W('C3b')+W('D_C3b');T2,T3=E+.17,E+.67
    def upd(t):
        for h,x,y,rz,T,sd in((C,.02,1.45,0,T1,1),(N_,-.60,1.90,.15,T2,2),(O,.62,1.80,-.15,T3,3)):
            a,b=bersin(t,T,h);hadap(h,x,y,rz,0);g=st(t,T1+.45,T1+.8) if h is C else 0;q=m(t) if h is C else dict(buka=.55*a+.75*b);v=(1-a)*(1-min(1,b*2));l=.35*sn(t*2+sd) if h is not C else 0
            pos(h,spine=(-.10*a+.42*b,0,0),head=(-.28*a+.40*b,0,l*v),neck=(-.08*a+.1*b,0,0),merem=max(a*.9,min(1,b*2),kedip(sd,t)),cemas=.7*a,naik=.5*a+.5*v,senyum=.55*g*v if h is C else -.05,look=(l,.05),**q,**{'hand.R':tgn(h,'.R',-.18,-.42,.10+.15*b,(1,.4,-.4),(-.5,-.2,.85),(0,.9,.2)) if (a+b)>.25 else tgn(h,'.R',.14,-.28,-.70),'curl.R':.55});tuple()
        K.location.z=.0;kam((.0,-1.55,1.38),(0,1.6,1.10),34,(0,1.45,1.5),6)
    return upd
def _malam(rr=(-.27,.30),bk_=1,ll=1.):   # Bapak & Nara duduk di lantai, buku di depan
    sel(1);A=nara();B=bapak();muka((-.5,-.9,1.5),(0,1.1,.55),17*ll,.8,(1,.72,.42));Q=bukunya() if bk_ else None
    if bk_:Q.location=(.02,.60,.16);Q.rotation_euler=(-.62,0,pi)
    return A,B,Q
def _dudukdua(A,B,t,kA={},kB={}):
    hadap(A,-.29,1.12,.16,0);duduk(A,.50,.75,**{**dict(spine=(.30,0,0)),**kA});hadap(B,.27,1.28,-.16,0);duduk(B,.56,.80,**{**dict(spine=(.34,0,0)),**kB})
@shotnya('E1')
def _():
    A,B,Q=_malam();O=tompel();O.o.location=(1.60,1.90,.62);O.o.rotation_euler=(-pi/2,0,0);pos(O,merem=1,buka=.1);O.o.location=(1.55,1.10,.60)
    def upd(t):
        s=st(t,W('N8a')+.4,W('N8a')+1.2);p=.05*sn(t*2.2);up();_dudukdua(A,B,t,dict(head=(.22,0,.10),neck=(.08,0,.05),senyum=.7,buka=.12+.12*abs(sn(t*6)),merem=kedip(1,t),look=(.1,-.32)),dict(head=(.26,.12*s,.0),neck=(.08,0,0),cemas=.75,naik=.3,senyum=-.05,merem=kedip(2,t),look=(-.10,-.32),**{'hand.R':tgn(B,'.R',-.05,.0+-.18,.30,(1,.6,-.2),(-.75,.2,.5),(-.4,0,-.8)),'curl.R':.5}));up();_dudukdua(A,B,t,dict(head=(.22,0,.10),neck=(.08,0,.05),senyum=.7,buka=.12+.12*abs(sn(t*6)),merem=kedip(1,t),look=(.1,-.32),**{'hand.L':kt(A,'.L',(-.10+p,.70,.27),(.35,-.9,-.35),(0,.35,-1)),'curl.L':TUNJUK}),dict(head=(.26,.14*s,.0),neck=(.08,0,0),cemas=.75,naik=.3,senyum=-.05,merem=kedip(2,t),look=(-.10,-.32),**{'hand.R':dikep(B,'.R'),'curl.R':.4}));kam((.0,-1.35,1.12),(0,1.25,.68),34,(0,1.1,.7),6)
    return upd
def dikep(h,q):
    u=uk(h);g=1 if q=='.L' else -1;R=u['R'];c=u['k'];return TG(((c[0]+g*R*1.22,c[1]-R*.05,c[2]+R*.40),(g*1,.1,-.2),(-g*.75,.05,.65),(-g*.7,0,-.7)))
@shotnya('E2')
def _():
    A,B,Q=_malam(ll=1.1);m=ngomong('A2a','A2b')
    def upd(t):
        p=-.12+.16*st(t,W('A2b')-.15,W('A2b')+.1)+.02*sn(t*5);n=abs(sn(t*5));kA=dict(head=(.10+.05*n,0,.05),neck=(.05,0,.05),senyum=.65,naik=.45,merem=kedip(1,t),look=(.15,-.20),**m(t));kB=dict(head=(.20,0,-.22),neck=(.05,0,-.1),cemas=.35,naik=.4,senyum=.25,buka=.10*n,merem=kedip(2,t),look=(-.25,-.22));_dudukdua(A,B,t,kA,kB);up();kA.update({'hand.L':kt(A,'.L',(p,.70,.27),(.25,-.9,-.35),(0,.35,-1)),'curl.L':TUNJUK});_dudukdua(A,B,t,kA,kB);kam((-.10,-.62,.98),(-.07,1.15,.60),36,mata(A),5)
    return upd
@shotnya('E3')
def _():   # Bapak bisa baca
    A,B,Q=_malam(ll=1.15);m1=ngomong('B1');m2=ngomong('B2');T=W('B2')
    def upd(t):
        s=st(t,T-.12,T+.15);b=.03*abs(sn((t-T)*8))*s*(1-st(t,T+1.6,T+2.2));m=m1(t) if t<T-.12 else m2(t);h=lambda h_,q,z:tgn(h_,q,.26,-.28,z,(.9,.4,-.7),(.15,-.15,1),(0,-1,0));kB=dict(root=((0,0,b-(uk(B)['hz']-.105)),(-.06,0,0)),spine=(.34-.26*s,0,0),head=(.24-.34*s,0,-.05-.14*s),neck=(.05-.05*s,0,0),cemas=.6*(1-s),naik=.3+.6*s,belo=.35*s,senyum=.05+.95*s,merem=kedip(2,t)*(1-s*.0),look=(-.05,-.32*(1-s)+.05*s),**m)
        if s>.05:kB.update({'hand.L':h(B,'.L',-.25+.55*s),'hand.R':h(B,'.R',-.25+.55*s),'curl.L':.75,'curl.R':.75})
        kA=dict(head=(.0,0,.38*s+.1),neck=(0,0,.12*s),senyum=.5+.5*s,buka=.10+.35*s,naik=.5*s,senang=.0,merem=kedip(1,t),look=(.25,.10*s-.15*(1-s)),**({'hand.L':tgn(A,'.L',-.18-.10*abs(sn(t*9)),-.60,.05,(.9,.4,-.8),(-.3,-.5,.85),(-.9,0,0)),'hand.R':tgn(A,'.R',-.18-.10*abs(sn(t*9)),-.60,.05,(.9,.4,-.8),(-.3,-.5,.85),(-.9,0,0)),'curl.L':.1,'curl.R':.1} if s>.3 else {}));_dudukdua(A,B,t,kA,kB);kam((.06,-.78,1.02),(.05,1.2,.70),36,mata(B),5)
    return upd
def pegangkertas(h,Kt,p,rx=.45,rz=0,w=.105,t=0,g=0.,balik=1):   # dua tangan memegang tepi kertas
    d=.004*g*sn(t*31);Kt.location=(p[0]+d,p[1],p[2]+d*.6);Kt.rotation_euler=(-rx if balik else rx,.03*g*sn(t*27),rz+(pi if balik else 0));up();R3=Kt.matrix_world;o={}
    for q,s in(('.L',1),('.R',-1)):a=R3@V((-s*w if balik else s*w,-.0,-.055));f=V((-s*.25,-.70,.45));o['hand'+q]=kt(h,q,a+V((s*.050,.085,-.050)),f,(-s*.75,.3,-.55),(.9,.5,-.6));o['curl'+q]=.55
    return o
@shotnya('F1')
def _():
    A,B,Q=_malam();Q.location=(.24,.66,.12);Q.rotation_euler=(-.4,0,pi-.2);Kt=kertas2('ngaku');m=ngomong('A3')
    def upd(t):
        kA=dict(head=(.12,0,.05+.35*st(t,W('A3')+.1,W('A3')+.5)),neck=(.04,0,.05),naik=.6,cemas=.15,senyum=.15,merem=kedip(1,t),look=(.2,-.05),**m(t));kB=dict(head=(.26,0,-.05-.25*st(t,W('A3')+.5,W('A3')+.9)),neck=(.06,0,0),senyum=.75,merem=kedip(2,t),look=(-.1,-.25));_dudukdua(A,B,t,kA,kB);up();kA.update(pegangkertas(A,Kt,(-.27,.72,.40),.35,.10,t=t));_dudukdua(A,B,t,kA,kB);kam((-.05,-.85,1.0),(-.02,1.15,.62),35,mata(A),5)
    return upd
def _sisipan(tex,KL_,kulit,lp=1.,wr=(.03,.38,.95),dg=0):   # kertas penuh layar; KL_=[(kata,mulai,lama,xawal,xakhir,z)]
    if dg:sel(1,0,0)
    else:sidang(1)
    Kt=kertas2(tex,.42,.594);Kt.location=(0,1.0,1.20);Kt.rotation_euler=(-.10,0,0);k=polos('jmp',kulit,.5);[sph('jp',(s*.198,-.010,-.215),.026,k,(.62,.42,1.50),Kt).__setattr__('rotation_euler',(0,-s*.42,0)) for s in(-1,1)];muka((-.7,-.6,2.0),(0,1,1.2),16*lp,.8,(1,.78,.52) if dg else (1,.92,.80))
    m=mat('stb',wr,.6,emit=.35);L=[]
    for a,d,x0,x1,z,h in KL_:o=box('stb',(0,-.0036-.002,z),(1,.0008,h),m,0,par=Kt);L.append((o,a,d,x0,x1))
    def upd(t):
        for o,a,d,x0,x1 in L:u=max(0,min(1,(t-a)/max(.05,d)));w=max(1e-4,(x1-x0)*u);o.scale.x=w;o.location.x=x0+w/2;o.location.y=-.004+.10*.42*4*0
        Kt.rotation_euler=(-.10+.008*sn(t*2.1),.010*sn(t*1.7)+(.0 if dg else .006*sn(t*29)),.012*sn(t*1.3));kam((.0,-.02,1.30),(0,1.0,1.20),40,1.03,9)
    return upd
_zk=lambda y:(.5-y/1270)*.594   # tinggi di kertas dari titik gambar
@shotnya('F2')
def _():
    a,d=W('A4'),W('D_A4');return _sisipan('ngaku',[(a,d*.20,-.078,.078,_zk(541),.0088),(a+d*.30,d*.28,-.138,.138,_zk(715),.0088),(a+d*.68,d*.30,-.136,.136,_zk(889),.0088)],(.62,.345,.21),1.,dg=1)
@shotnya('F3')
def _():   # hening
    sel(1);C=codet();N_=kribo();O=tompel();muka((-.6,-1.2,1.7),(0,1.5,1.3),24,.9,(1,.70,.42))
    def upd(t):
        s=st(t,.35,.8)
        for h,x,y,rz,sd in((C,.02,1.55,0,1),(N_,-.58,1.92,.12,2),(O,.60,1.82,-.12,3)):hadap(h,x,y,rz,0);pos(h,head=(.05+.05*s,0,(-.42)*s),neck=(0,0,-.10*s),belo=.5*(1-s),cemas=.55+.35*s,naik=.4*(1-s),senyum=-.25-.25*s,buka=.16*(1-s*.8),merem=0,look=(-.30*s,-.10*s))
        kam((.0,-1.05,1.42),(0,1.6,1.22),35,mata(C),6)
    return upd
@shotnya('F4')
def _():
    A,B,Q=_malam(bk_=0);Kt=kertas2('ngaku');m=ngomong('A5')
    def upd(t):
        s=st(t,.0,.35);kA=dict(head=(-.06*s+.08,0,.55*s),neck=(-.02,0,.18*s),cemas=.95,naik=.2,senyum=-.45,merem=kedip(1,t+.4),look=(.30*s,.22*s),**m(t));kB=dict(head=(.12,0,-.45),neck=(.02,0,-.15),senyum=.35,cemas=.4,merem=kedip(2,t),look=(-.3,-.2));_dudukdua(A,B,t,kA,kB);up();kA.update(pegangkertas(A,Kt,(-.27,.72,.34),.45,.10,t=t));_dudukdua(A,B,t,kA,kB);kam((-.20,-.42,.86),(-.17,1.12,.64),38,mata(A),5)
    return upd
@shotnya('F5')
def _():
    A,B,Q=_malam(bk_=0);m=ngomong('B3a','B3b');T=W('B3b')
    def upd(t):
        s=st(t,T+W('D_B3b')*.55,T+W('D_B3b'));e=st(t,T-.3,T+.2);kA=dict(head=(-.05,0,.55),neck=(-.02,0,.18),cemas=.9,senyum=-.4,merem=kedip(1,t),look=(.3,.2));kB=dict(head=(.10-.08*s,.05*(1-e),-.42*(1-s)-.05*s),neck=(.02,0,-.14*(1-s)),senyum=.35*(1-e)+.15*e-.55*s,cemas=.55+.5*s,naik=.6*(1-e)+.2,belo=.25*s,merem=kedip(2,t+.3),look=(-.28*(1-s),-.12*(1-s)),**m(t));_dudukdua(A,B,t,kA,kB);kam((.24,-.40,.98),(.22,1.25,.82),38,mata(B),5)
    return upd
# ---------- PART 2
@shotnya('G1')
def _():   # Bapak sadar dibohongin
    A,B,Q=_malam(bk_=0);Kt=kertas2('ngaku');ar=butir(B,1);a2=butir(B,-1)
    def upd(t):
        s=st(t,W('N9b')-.1,W('N9b')+.8);g=.4+.8*s;kA=dict(head=(-.05,0,.50),neck=(0,0,.16),cemas=.95,senyum=-.5,merem=kedip(1,t),look=(.3,.15),**{});kB=dict(head=(.20+.10*s,0,-.02),neck=(.06,0,0),spine=(.36+.05*s,0,0),senyum=-.35-.4*s,cemas=1.,naik=.15,buka=.08*s,merem=max(kedip(2,t),.35*s),look=(0,-.30));_dudukdua(A,B,t,kA,kB);up();kB.update(pegangkertas(B,Kt,(.24,.80,.46),.45,-.12,t=t,g=g));_dudukdua(A,B,t,kA,kB);ar(max(0,t-W('N9b')-.2)/1.8);a2(max(0,t-W('N9b')-.9)/1.8);kam((.16,-.50,1.02),(.17,1.22,.76),38,mata(B),5)
    return upd
@shotnya('G2')
def _():   # ketahuan
    sel(1);A=nara();P=sipir();m=ngomong('S3');s_=light('SPOT',(.42,3.0,1.35),(-.28,1.25,.9),0,.05,(1,.95,.84));s_.data.spot_size=.55;s_.data.spot_blend=.6;hd=sph('snt',(.42,3.02,1.33),.045,NS('sntm',(1,.94,.8),60));cyl('snb',(.44,3.14,1.33),.028,.22,polos('snbm',(.03,.03,.03),.4),rot=(pi/2,0,0),bev=0,N=16);muka((-.5,1.4,2.1),(.5,3.3,1.6),20,.8,(1,.80,.56));muka((-1.2,-.4,1.6),(-.25,1.2,.8),12,.7,(.6,.72,1))
    def upd(t):
        s=st(t,.35,.55);s_.data.energy=420*s;hd.scale=(s+.01,)*3;hadap(P,.66,3.32,-.35,0);up();pos(P,head=(.08,0,-.10),belo=.75*s,naik=.8*s,marah=.0,cemas=.2,senyum=-.2,merem=kedip(1,t+.5)*(1-s),look=(-.25,-.15),**m(t),**{'hand.R':kt(P,'.R',(.46,3.20,1.30),(0,-1,.05),(1,0,-.2)),'curl.R':.9})
        hadap(A,-.26,1.35,2.35-.0*s,0);j=.03*s*(1-st(t,.55,.75));pos(A,root=((0,0,j),(0,0,0)),head=(-.08,0,.35),neck=(-.03,0,.1),belo=.8*s,cemas=.6,merem=0,**{'hand.L':tgn(A,'.L',.0,-.55,-.15,(.9,.4,-.8),(-.3,-.6,.7),(-.6,.3,-.6)),'hand.R':tgn(A,'.R',.0,-.55,-.15,(.9,.4,-.8),(-.3,-.6,.7),(-.6,.3,-.6)),'curl.L':.5,'curl.R':.5});kam((-.05,-.75,1.22),(.12,2.4,1.14),35,mata(P),6)
    return upd
def _pisah(ll=1.):   # Bapak berlutut, Nara berdiri
    sel(1);A=nara();B=bapak();muka((-.3,-.9,1.7),(0,1.4,.9),24*ll,.9,(1,.74,.46));return A,B
def _pisahpose(A,B,t,kA={},kB={},pl=0.):
    hadap(B,.30,1.45,-1.05,0);u=uk(B);jongkok(B,t,.46,**{**dict(spine=(.10,0,0),senyum=.2,cemas=.9),**kB});hadap(A,-.27,1.36,1.05,0);pos(A,**{**dict(cemas=.95,senyum=-.6),**kA})
def _pegangpipi(A,B):up();c=mata(A);return {'hand.R':kt(B,'.R',c+V((.17,-.085,-.115)),(-1,.05,.35),(-.1,.9,-.1),(.6,.5,-.8)),'curl.R':.2}
@shotnya('H1')
def _():
    A,B=_pisah();m=ngomong('B4');ar=butir(A,1)
    def upd(t):
        kA=dict(head=(-.02,0,.08),merem=kedip(1,t),look=(0,.05),buka=.06+.03*sn(t*8));kB=dict(head=(.02,0,-.0),merem=kedip(2,t),look=(0,-.05),**{**m(t)});_pisahpose(A,B,t,kA,kB);kB.update(_pegangpipi(A,B));kB.update({'hand.L':tgn(B,'.L',.10,-.55,-.62,(.9,.4,-.7),(-.1,-1,0),(0,0,-1))});_pisahpose(A,B,t,kA,kB);ar((t+.3)/2.2);kam((.0,-.95,1.12),(0,1.4,.88),36,(0,1.35,1.0),5)
    return upd
@shotnya('H2')
def _():
    A,B=_pisah(1.1);m=ngomong('B5');ar=butir(B,-1)
    def upd(t):
        s=st(t,W('B5')+W('D_B5')*.5,W('B5')+W('D_B5'));kA=dict(head=(-.02,0,.05),merem=kedip(1,t));kB=dict(head=(.03,.03,.25),neck=(0,0,.08),senyum=.30+.2*s,cemas=1.05,merem=max(kedip(2,t),.10),look=(-.22,-.08),**m(t));_pisahpose(A,B,t,kA,kB);kB.update(_pegangpipi(A,B));_pisahpose(A,B,t,kA,kB);ar(max(0,t-.5)/2.1);c=mata(B);kam((c.x-.30,-.10,c.z+.06),(c.x-.10,1.42,c.z-.10),40,c,4.5)
    return upd
@shotnya('H3')
def _():
    A,B=_pisah(1.15);m=ngomong('A6');ar=butir(A,1);a2=butir(A,-1)
    def upd(t):
        k=.012*sn(t*13)*(sn(t*2.3)>.2);kA=dict(root=((0,0,k),(0,0,0)),head=(-.02,.03,-.45),neck=(0,0,-.15),cemas=1.1,senyum=-.55,merem=max(kedip(1,t),.12),look=(.30,.08),**m(t));kB=dict(head=(.0,0,.0),merem=kedip(2,t));_pisahpose(A,B,t,kA,kB);kB.update(_pegangpipi(A,B));_pisahpose(A,B,t,kA,kB);ar((t%2.4)/2.);a2(max(0,t-.8)/2.);c=mata(A);kam((c.x+.26,-.12,c.z+.05),(c.x+.09,1.36,c.z-.09),40,c,4.5)
    return upd
@shotnya('H4')
def _():   # Nara dibawa pergi, Bapak di balik jeruji
    sel(1,30,0);A=nara();P=sipir();B=bapak();muka((-.6,2.2,2.3),(-.3,3.7,.9),30,.8,(1,.80,.54));muka((-.9,.2,1.8),(.35,2.4,1.1),16,.7,(.62,.74,1))
    def upd(t):
        x=.35-.30*t;w=t*4.4;hadap(P,x-.42,3.75,-1.45,0);up();h=V((x-.20,3.66,.68));jalan(P,w,.20,head=(.12,0,.1),senyum=-.35,cemas=.5,**{'hand.L':kt(P,'.L',h,(.35,0,-1),(0,1,0))});hadap(A,x,3.62,-1.30,0);up();r=st(t,.3,.9);jalan(A,w*1.35,.20,head=(-.06,0,1.05*r),neck=(0,0,.45*r),spine=(0,0,.35*r),cemas=1.1,senyum=-.8,buka=.32+.1*sn(t*9),merem=kedip(1,t),look=(.3,.1),**{'hand.R':kt(A,'.R',h+V((.02,-.02,-.05)),(-.5,0,1),(0,1,0)),'hand.L':kt(A,'.L',(x+.34,3.36,.86),(.8,-.6,.2),(0,0,-1)),'curl.L':.1})
        hadap(B,.62,2.52,pi+.35,0);up();pos(B,root=((0,-.03,-.02),(.05,0,0)),spine=(.12,0,0),head=(.05,0,-.15+.15*t*.2),cemas=1.,**{'hand.L':kt(B,'.L',(.36,2.80,1.26),(.1,.6,.75),(0,1,0)),'hand.R':kt(B,'.R',(.80,2.80,1.30),(-.1,.6,.75),(0,1,0)),'curl.L':.85,'curl.R':.85});kam((-.05,-.35,1.28),(-.02,3.2,1.02),35,(0,3.6,.9),6)
    return upd
@shotnya('I1')
def _():   # belajar di bawah lampu jalan, meja = kardus roti
    jalanmalam();A=nara();K,bk=kotakroti();K.location=(0,2.66,.11);Q=bukunya(.36,.25);Q.location=(0,2.62,.655);Q.rotation_euler=(-.30,0,pi);box('dkl',(0,3.10,.20),(.34,.28,.18),polos('dklk',(.30,.14,.06),.7),.01);muka((-.8,.9,1.7),(0,2.9,.9),26,.8,(1,.74,.46));pn=cyl('pn',(0,0,0),.006,.13,polos('pnl',(.75,.10,.08),.4),bev=0,N=10);MV.append(pn)
    def upd(t):
        n=.5+.5*sn(t*.9);y=st(t,2.6,3.2)*(1-st(t,3.8,4.3));hadap(A,0,3.10,0,.31);k=dict(spine=(.26,0,0),head=(.24-.22*y,0,.10*sn(t*1.1)),neck=(.08,0,0),naik=.2,senyum=.18,cemas=.2,merem=max(kedip(1,t),.9*y),buka=.06*abs(sn(t*6))+.6*y,o=.5*y,look=(.10*sn(t*2),-.34*(1-y)));duduk(A,.52,.35,**k);up();a=V((-.10+.035*sn(t*7)+.03*n,2.70+.012*sn(t*11),.725));k.update({'hand.R':kt(A,'.R',a+V((0,.05,.02)),(.25,-.85,-.45),(.4,.3,-.9)),'curl.R':.6,'hand.L':kt(A,'.L',(.17,2.74,.70),(-.35,-.9,-.2),(0,.2,-1)),'curl.L':.25});duduk(A,.52,.35,**k);pn.location=a+V((.03,-.045,.02));pn.rotation_euler=(.5,.35,0);kam((.0,-.45,1.42),(.02,3.0,.98),38,(0,2.9,1.),7)
    return upd
def _sendiri(tua,mlm,trs,dekat=0,spr=None):
    sel(mlm,trs);B=bapak(tua);K,bk=kotakroti();K.location=(-.52,1.30,0);K.rotation_euler=(0,0,.22);bk(1);Q=bukunya();Q.location=(.16,.72,.16);Q.rotation_euler=(-.62,0,pi);muka((-.4,-.9,1.5),(.15,1.2,.6),18 if mlm else 26,.8,(1,.72,.42) if mlm else (1,.86,.68));return B,K
@shotnya('I2')
def _():
    B,K=_sendiri(0,1,60);T=W('N11b')
    def upd(t):
        s=st(t,T-.2,T+.6);hadap(B,.20,1.28,-.05,0);k=dict(spine=(.36,0,0),head=(.26-.10*s,0,.05-.50*s),neck=(.08,0,-.16*s),cemas=.7,senyum=-.05-.2*s,buka=.10*abs(sn(t*5))*(1-s),merem=kedip(2,t),look=(.08*sn(t*2.4)*(1-s)-.25*s,-.32));duduk(B,.56,.80,**k);up();k.update({'hand.R':kt(B,'.R',(.10+.05*sn(t*1.6),.82,.27),(-.1,-.95,-.35),(0,.35,-1)),'curl.R':TUNJUK});duduk(B,.56,.80,**k);kam((.0,-1.15,1.08),(.0,1.3,.72),35,mata(B),6)
    return upd
def _tahun(tua,mlm,trs,sd):
    B,K=_sendiri(tua,mlm,trs)
    def upd(t):hadap(B,.20,1.28,-.05,0);k=dict(spine=(.36,0,0),head=(.22+.01*sn(t*2),0,.06*sn(t*1.5+sd)),neck=(.08,0,0),cemas=.45-.15*tua,senyum=.05+.30*tua,buka=.14*abs(sn(t*5+sd)),merem=kedip(sd,t),look=(.10*sn(t*2.4+sd),-.32));duduk(B,.56,.80,**k);up();k.update({'hand.R':kt(B,'.R',(.10+.05*sn(t*1.6+sd),.82,.27),(-.1,-.95,-.35),(0,.35,-1)),'curl.R':TUNJUK});duduk(B,.56,.80,**k);kam((.0,-1.15,1.08),(.0,1.3,.72),35,mata(B),6)
    return upd
@shotnya('I3')
def _():return _tahun(.25,0,100,1)
@shotnya('I4')
def _():return _tahun(.55,1,140,2)
@shotnya('I5')
def _():return _tahun(1,0,180,3)
# ---------- sidang
@shotnya('J1')
def _():   # dari belakang Bapak
    sidang();kursi(0,1.75,pi);B=bapak(1);muka((-1.2,-.6,2.4),(0,1.8,1.1),34,1.2,(1,.86,.66))
    def upd(t):hadap(B,0,1.75,pi,0);dudukkursi(B,t,head=(-.04+.02*sn(t),0,.10*sn(t*.9)),cemas=.6);kam((.0,-1.35,1.55),(0,3.2,1.50),32,(0,1.8,1.2),7)
    return upd
@shotnya('J2')
def _():
    sidang(1);G=narag();mp=box('map',(0,0,0),(.24,.02,.32),polos('mapk',(.36,.05,.05),.5),.004);MV.append(mp);cahaya((0,1.6,1.4),1.5)
    def upd(t):
        s=st(t,0,1.6);y=3.0-1.45*s;v=1-st(t,1.3,1.7);w=t*5.6;hadap(G,0,y,0,0);up();c=V((.10,y-.25,1.02));k=dict(head=(.0,0,0),senyum=.12+.2*st(t,W('N13')+W('D_N13')-.4,W('N13')+W('D_N13')),marah=.18,merem=kedip(1,t),look=(0,.02),**{'hand.L':kt(G,'.L',c+V((.13,.03,-.06)),(-.8,-.45,.1),(-.3,.6,-.6)),'curl.L':.5});jalan(G,w,.24*v,**k) if v>.05 else pos(G,**k);mp.location=c+V((.0,.03,0));mp.rotation_euler=(.12,.10,.12);kam((.0,-.95,1.42),(0,1.8,1.24),36,(0,1.6,1.4),6)
    return upd
@shotnya('J3')
def _():
    sidang(1);G=narag();cahaya((0,1.4,1.4),1.5);m=ngomong('D1');B=bapak(1);kursi(.62,2.05,.1)
    def upd(t):
        s=st(t,W('D1')+.1,W('D1')+.5);hadap(B,.62,2.05,.1,0);dudukkursi(B,t,head=(.18,0,-.2),cemas=.7,merem=kedip(3,t),look=(-.1,-.2));hadap(G,-.18,1.40,.12,0);pos(G,head=(-.02+.03*sn(t*3),0,-.05),marah=.35,senyum=-.05,merem=kedip(1,t),look=(0,.06),**m(t),**{'hand.L':tgn(G,'.L',.35*s,-.35-.15*s,-.45+.10*s,(1,.4,-.6),(.65,-.7,.15),(.1,.2,1)),'curl.L':.15});kam((.05,-.95,1.45),(.10,1.6,1.20),36,mata(G),6)
    return upd
@shotnya('J4')
def _():   # menunjukkan kertas lama
    sidang(1);G=narag();cahaya((0,1.3,1.4),1.6);m=ngomong('D2');Kt=kertas2('ngaku',.24,.34)
    def upd(t):
        s=st(t,.0,.45);g=st(t,W('D2')+W('D_D2')*.6,W('D2')+W('D_D2'));p=V((-.27,.98,1.02+.36*s));Kt.location=p+V((0,.0,.10));Kt.rotation_euler=(-.08+.01*sn(t*9),0,.12);hadap(G,.10,1.40,-.05,0);up();pos(G,spine=(.06,0,0),head=(-.02+.04*sn(t*2.6),0,.06),marah=.45*(1-g)+.1,cemas=.75*g,senyum=-.15-.2*g,merem=max(kedip(1,t),.08*g),look=(0,.05),**m(t),**{'hand.R':kt(G,'.R',p+V((.03,.085,-.115)),(-.15,-.55,.8),(.0,-.85,-.5),(.9,.4,-.7)),'curl.R':(.3,.45,.55,.65,.7)});kam((.0,-.62,1.42),(-.03,1.35,1.26),37,mata(G),6)
    return upd
@shotnya('J5')
def _():   # menunggu putusan
    sidang(1);B=bapak(1);kursi(0,1.55,0);C=codet(1);cahaya((0,1.4,1.1),1.4);kursi(.62,2.55,0);G=narag()
    def upd(t):
        s=st(t,1.35,1.8);hadap(C,.62,2.55,-.1,0);dudukkursi(C,t,cemas=.9,senyum=-.3,merem=kedip(2,t),look=(-.1,.1));hadap(G,-.62,1.75,.25,0);pos(G,cemas=.6,senyum=-.05,merem=kedip(1,t),look=(.1,.1));hadap(B,0,1.55,0,0);u=uk(B);dudukkursi(B,t,head=(.16-.24*s,0,0),neck=(.05-.06*s,0,0),cemas=1.,senyum=-.2,naik=.4*s,buka=.10*s,merem=max(kedip(3,t),.75*(1-s)),look=(0,.12*s),**{'hand.L':((.045/B.f,-.30*u['T'],.66/B.f),(1,.4,-.3),(-.75,-.6,.1),(-.3,.5,-.7)),'hand.R':((-.045/B.f,-.32*u['T'],.67/B.f),(-1,.4,-.3),(.75,-.6,.1),(.3,.5,-.7)),'curl.L':.6,'curl.R':.6});kam((.0,-1.15,1.34),(0,1.65,1.02),36,mata(B),6)
    return upd
# ---------- puncak
def _putus(ll=1.4):sidang(1);B=bapak(1);kursi(.26,1.55,-.25);G=narag();cahaya((0,1.4,1.1),ll);return B,G
@shotnya('K1')
def _():
    B,G=_putus();Kt=kertas2('putusan',c=(.88,.87,.84));m=ngomong('D3')
    def upd(t):
        s=st(t,.15,.8);hadap(G,-.33,1.42,.85,0);jongkok(G,t,.34);up();a=V((-.10,1.05,.78)).lerp(V((.04,1.08,.92)),s);Kt.location=a+V((.0,0,.06));Kt.rotation_euler=(-.55,0,pi-.35);jongkok(G,t,.34,head=(-.10,0,.05),neck=(-.03,0,0),senyum=.45,cemas=.7,merem=kedip(1,t),look=(.1,.15),**m(t),**{'hand.L':kt(G,'.L',a+V((-.05,.03,-.03)),(.85,-.45,.15),(0,.2,-1)),'curl.L':.4,'hand.R':tgn(G,'.R',.15,-.35,-.9)});hadap(B,.26,1.55,-.35,0);up();dudukkursi(B,t,head=(.20,0,-.30),neck=(.05,0,-.1),cemas=.8,naik=.4,senyum=.05,merem=kedip(2,t),look=(-.2,-.2),**{'hand.R':kt(B,'.R',V((.12,1.16,.76)).lerp(a+V((.10,.10,-.05)),s),(-.6,-.7,.3),(.3,.2,-.9)),'curl.R':.45});kam((.0,-.95,1.28),(0,1.5,.98),36,(0,1.4,1.1),6)
    return upd
@shotnya('K2')
def _():
    B,G=_putus(1.5);Kt=kertas2('putusan',c=(.88,.87,.84));m=ngomong('B6a');ar=butir(B,1)
    def upd(t):
        hadap(B,.26,1.55,-.20,0);k=dict(head=(.20,0,.03*sn(t*3)),neck=(.07,0,0),spine=(.12,0,0),cemas=.85,naik=.4,senyum=-.05,merem=kedip(2,t),look=(.10*sn(t*2.2),-.28),**m(t));dudukkursi(B,t,**k);up();k.update(pegangkertas(B,Kt,(.19,1.05,.90),.50,-.18,t=t,g=1.2));dudukkursi(B,t,**k);hadap(G,-.36,1.62,.75,0);jongkok(G,t,.34,head=(-.06,0,.05),cemas=.8,senyum=.35,merem=kedip(1,t),look=(.2,.12));ar(max(0,t-.9)/2.);kam((.10,-.42,1.30),(.14,1.5,1.06),37,mata(B),5)
    return upd
@shotnya('K3')
def _():
    a,d=W('B6b'),W('D_B6b');return _sisipan('putusan',[(0.02,.02,-.105,.105,_zk(578),.0100),(a,d*.22,-.176,-.055,_zk(758),.0100),(a+d*.34,d*.18,-.055,.045,_zk(758),.0100),(a+d*.66,d*.26,.045,.176,_zk(758),.0100)],(.40,.20,.112),1.15,dg=0)
@shotnya('K4')
def _():   # Bang Codet nangis paling kenceng
    sidang(1);C=codet(1);N_=kribo();cahaya((0,1.5,1.3),1.5);m=ngomong('C4');L=[butir(C,s) for s in(1,-1)];kursi(-.60,2.0,.1);kursi(.05,1.75,0);sp=sph('spt',(0,0,0),.085,polos('sptg',(.80,.78,.74),.95),(1.05,.40,.85),noise=.30,seed=4);MV.append(sp)
    def upd(t):
        s=abs(sn(t*7));q=m(t);hadap(C,.05,1.75,0,0);p=dict(root=((0,.02,.50/C.f-uk(C)['hz']+.02+.012*s),(-.03,0,0)),spine=(-.02+.05*s,0,0),head=(-.16+.10*s,.04*sn(t*5),0),cemas=1.35,senyum=-.9,merem=.85,buka=max(q['buka'],.45+.2*s),lebar=1.25);dudukkursi(C,t,**p);up();c=mata(C);sp.location=c+V((.24,-.16,-.18-.02*s));sp.rotation_euler=(.2,.5,.3);p.update({'hand.L':kt(C,'.L',c+V((.29,-.10,-.25-.02*s)),(-.35,-.35,.85),(-.8,.3,-.2),(1,.4,-.4)),'curl.L':.75});dudukkursi(C,t,**p);hadap(N_,-.60,2.0,.25,0);dudukkursi(N_,t,head=(.0,0,.35),senyum=.75,cemas=.6,buka=.2,merem=kedip(1,t),look=(.3,0));[f(((t+.45*i)%.9)/.8) for i,f in enumerate(L)];kam((.0,-.85,1.45),(-.05,1.7,1.16),36,mata(C),6)
    return upd
@shotnya('K5')
def _():
    B,G=_putus(1.6);m=ngomong('B7a','B7b');ar=butir(B,1);a2=butir(B,-1);Kt=kertas2('putusan',c=(.88,.87,.84))
    def upd(t):
        s=st(t,.10,.7);hadap(B,.26,1.55,-.40,0);k=dict(head=(.10-.06*s,.03*sn(t*2),-.32*s),neck=(.03,0,-.12*s),spine=(.10,0,0),cemas=1.1,naik=.3,senyum=.1+.55*s,merem=max(kedip(2,t),.12),look=(-.28*s,-.22*(1-s)),**m(t));dudukkursi(B,t,**k);up();k.update(pegangkertas(B,Kt,(.17,1.10,.80),.75,-.30,t=t,g=.9));dudukkursi(B,t,**k);hadap(G,-.36,1.50,.95,0);jongkok(G,t,.30,head=(-.05,0,.05),cemas=.9,senyum=.6,merem=kedip(1,t),look=(.2,.12));ar((t%2.2)/1.8);a2(((t+.9)%2.2)/1.8);kam((.0,-.55,1.36),(.03,1.5,1.12),36,mata(B),5)
    return upd
@shotnya('K6')
def _():   # pelukan
    sidang(1);B=bapak(1);G=narag();cahaya((0,1.5,1.3),1.6);m=ngomong('D4');ar=butir(G,1);kursi(.75,2.1,-.3)
    def upd(t):
        g=.008*sn(t*7);s=st(t,0,.5);hadap(B,.135+.05*(1-s),1.52,-1.75,0);hadap(G,-.125-.05*(1-s),1.45,1.05,0);up();pos(B,root=((0,0,g),(.05,0,0)),spine=(.10,0,0),head=(.16,0,-.25),neck=(.05,0,-.1),merem=1,senyum=.5,cemas=1.,**{'hand.L':kt(B,'.L',(-.26,1.42,1.12),(-.35,-.9,.1),(.9,-.2,0),(.9,.2,-.4)),'hand.R':kt(B,'.R',(-.27,1.64,1.05),(-.6,-.6,.1),(.8,-.6,0),(.9,.2,-.4)),'curl.L':.25,'curl.R':.25});pos(G,root=((0,0,g),(.04,0,0)),spine=(.08,0,0),head=(.0,.10,-.55),neck=(0,.03,-.2),senyum=.65,cemas=1.,merem=max(kedip(1,t),.30),look=(.0,-.02),**m(t),**{'hand.L':kt(G,'.L',(.27,1.66,1.10),(.5,-.6,.1),(-.8,-.5,0),(.9,.2,-.4)),'hand.R':kt(G,'.R',(.25,1.38,1.16),(.9,.2,.25),(-.2,1,0),(.9,.2,-.4)),'curl.L':.25,'curl.R':.2});ar(max(0,t-.4)/2.);kam((-.02,-.75,1.44),(.0,1.5,1.20),38,mata(G),5)
    return upd
def _pulang(B,G,K,t,y,rz=0,w=0,v=1.,kB={},kG={}):   # bergandengan, Bapak menjinjing kardus di sisi luar
    f=1 if abs(rz)<1 else -1;bx,gx=.30*f,-.30*f;hadap(B,bx,y,rz,0);hadap(G,gx,y-.02,rz,0);up();d=.05*sn(w)*v;h=V((.0,y-.04*f+d,.74));c=V((bx+.30*f,y-.20*f,.86));K.location=c+V((0,0,-.25));K.rotation_euler=(0,0,rz+.1)
    qB,qG=('.R','.L');o='.L'
    jalan(B,w,.22*v,**{**{'hand'+qB:kt(B,qB,h+V((.03*f,0,.05)),(-.3*f,0,-1),(-.9*f,0,.2),(.9,.4,0)),'curl'+qB:.6,'hand.L':kt(B,'.L',c+V((.02*f,-.03*f,-.24)),(-.8*f,-.5*f,.0),(0,0,1),(.9,.6,-.5)),'curl.L':.3},**kB});jalan(G,w+pi,.22*v,**{**{'hand'+qG:kt(G,qG,h+V((-.03*f,0,.05)),(.3*f,0,-1),(.9*f,0,.2),(.9,.4,0)),'curl'+qG:.6},**kG})
def kotakkecil():K,bk=kotakroti();K.scale=(.72,.72,.72);return K
@shotnya('K7')
def _():
    bk=gerbang('siang',.0);B=bapak(1,'kantor');G=narag(0);K=kotakkecil();muka((-1.8,.0,2.6),(0,3.4,1.1),190,1.8,(1,.86,.66))
    def upd(t):
        u=st(t,.0,1.1);bk(u);tampak(B,u>.05);tampak(G,u>.05);y=4.9-.62*max(0,t-.3);_pulang(B,G,K,t,y,0,t*5.2,1.,dict(head=(-.12,0,.12*sn(t)),senyum=.75,cemas=.5,buka=.12,merem=max(kedip(1,t),.25),look=(.1,.15)),dict(head=(0,0,.30),neck=(0,0,.1),senyum=.8,merem=kedip(2,t),look=(.25,0)));kam((.0,-2.3,1.45),(0,3.6,1.72),31,(0,3.6,1.2),8)
    return upd
@shotnya('K8')
def _():   # jalan pulang ke arah matahari
    langit('sore',.0);box('jl',(0,20,-.05),(5.2,60,.1),polos('jls',(.20,.165,.14),.8,noise=.3,scale=1.3,bump=.2,bscale=20),0);tanahlap('sore',0,16000);rumahkp(-5.2,10.5,.25,4.6,3.4,2.5,2,1.2);rumahkp(5.4,13,-.25,4.6,3.4,2.5,0,1.2);[kelapa(x,y,h,1.15,c,i) for i,(x,y,h,c) in enumerate(((-3.6,13,7.2,.6),(4.0,10,7.8,-.6),(-6.5,17,8.,.5),(6.4,19,8.4,-.7)))];B=bapak(1,'kantor');G=narag(0);K=kotakkecil();muka((-1.6,-.6,2.6),(0,3,1.),42,1.5,(1,.72,.50))
    def upd(t):
        s=st(t,W('N14b')+.8,W('N14b')+1.6);_pulang(B,G,K,t,2.7+.62*t,pi,t*4.6,1.,dict(head=(0,0,-.70*s),neck=(0,0,-.25*s),senyum=.7),dict(head=(0,.0,.60*s),neck=(0,0,.22*s),senyum=.8));kam((.0,-1.2,1.15),(0,5,1.35),33,(0,4,1.),8)
    return upd
# ---------- gambar thumbnail (bukan bagian video)
@shotnya('TH')
def _():
    sel();K,bk=kotakroti();K.location=(0,.98,0);bk(1);[setattr(q,'rotation_euler',(pi-.35,0,0)) for q in K.children if q.type=='EMPTY' and q.location.y<0];A=nara();B=bapak();C=codet();cahaya((0,1.0,.8),1.35);muka((1.3,-.6,1.5),(0,1.0,.8),14,1.,(.70,.80,1))
    def upd(t):
        dikotak(A,0,.98,1,t,0,head=(-.04,.12,.0),neck=(-.02,0,0),senyum=.75,buka=.30,naik=.8,belo=.45,cemas=.25,merem=0,look=(0,.03));hadap(C,.40,1.66,-.20,0);jongkok(C,t,.40,head=(-.02,0,-.12),marah=.75,senyum=-.25,merem=0,look=(-.05,.0));hadap(B,-.42,1.62,.22,0);jongkok(B,t,.34,head=(-.02,0,.12),cemas=.95,senyum=-.2,naik=.4,belo=.25,merem=0,look=(.05,.0));kam((.0,-1.05,1.12),(0,1.1,1.0),36,(0,1.05,.9),7)
    return upd
