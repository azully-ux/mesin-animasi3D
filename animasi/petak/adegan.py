LAPS={}
def shotnya(k):
    def d(fn):LAPS[k]=fn;return fn
    return d
@shotnya('T1')
def _():
    langit('cerah',-.5);tanahlap('sore',0,3000);L=[arka(),bapak(),arkag(),omt()];muka((-1.5,-2.5,2.4),(0,1,1),60,2.);k=kalung(L[0])
    def upd(t):
        for h,x in zip(L,(-1.05,-.38,.36,1.06)):hadap(h,x,1.2,-x*.15);pos(h,senyum=.5,buka=.0 if t<.5 else .5,merem=0)
        k();geser((0,-3.4,1.15),(0,-3.4,1.15),(0,1.2,.95),(0,1.2,.95),0,44,4.6,5.6,0,0)
    return upd
@shotnya('T2')
def _():
    langit('cerah',-.5);L=[arka(),bapak(),arkag(),omt()];muka((-1.5,-2.5,2.4),(0,1,1),60,2.);k=kalung(L[0])
    def upd(t):
        i=int(t*12);h=L[i%4];[hadap(q,40,0,0,0) for q in L];hadap(h,0,1.2,.25*(-1)**(i//4),0);pos(h,senyum=.45,buka=0 if i<4 else .5);i%4==0 and k();e=mata(h);geser((0,e.y-1.5,e.z-.02),(0,-3.4,1.15),(0,e.y,e.z-.08),(0,1.2,.95),0,62,1.5,5.6,0,0)
    return upd
# ---------- alat adegan
st=lambda t,a,b:ez(max(0,min(1,(t-a)/(b-a))))
def ngomong(k,t):   # mimik bicara dari suara asli
    m=mulut(k)(t);return dict(buka=m,o=.30*m*(.5+.5*sn(t*11)))
def omongs(t,*ks):
    m=max([mulut(k)(t) for k in ks]);return dict(buka=m,o=.30*m*(.5+.5*sn(t*11)))
def ck(k,t):return st(t,W(k)-.1,W(k)+.15)*(1-st(t,W(k)+W('D_'+k)-.05,W(k)+W('D_'+k)+.25))
def kam(p,q,lens=36,dof=None,f=4.):   # kamera diam
    d=dof if isinstance(dof,(int,float)) else (V(dof)-V(p)).length if dof is not None else None;cam(V(p),V(q),lens,d,f)
def tutupmata(h,q,u=1.,sela=0):   # telapak menutup mata; u 0..1 turun ke dada
    d=uk(h);g=1 if q=='.L' else -1;R=d['R'];c=d['k'];F=h.K.F;a=V((c[0]+g*R*(F['mx']+.42),c[1]-R*1.22,c[2]+R*(F['mz']-.52)));b=V((c[0]+g*R*1.0,c[1]-R*1.75,c[2]-R*1.75));p=b.lerp(a,u)
    return {'hand'+q:(tuple(p),(g*1.,-.1,-.75),(-g*.42,-.12,.90),(-g*.10,1,.05)),'curl'+q:.10}
def tanganban(h,q,z,x=.36,y=-.10):   # lengan bersandar di ban; ukuran dunia -> lokal
    g=1 if q=='.L' else -1;f=h.f;return {'hand'+q:((g*x/f,y/f,z/f),(g*1,.5,.2),(-g*.5,-.85,-.05),(0,0,-1)),'curl'+q:.35}
def digendong(A,B,t=0,x=.13,z=.0,y=.15,**k):   # A di punggung B; panggil sesudah B dipose
    up();u=uk(B);a=uk(A);m=B.o.matrix_world@B.pm['spine03']@B.rest['spine03'].inverted();pin=V((x/B.f,u['s'].y+y/B.f,B.H['spine03'].z+z/B.f));o=m@pin;r=m.to_euler();A.o.location=o-V((0,0,a['hz']*A.f));A.o.rotation_euler=(0,0,B.o.rotation_euler.z);r_=1/A.f
    bh=lambda sx:((B.H['upperarm01.L'].x*sx)*B.f-x)*r_
    p={'root':((0,0,0),(.10,0,0)),'spine':(.10,0,0),'foot.L':(((.17-x*.5)*r_+.06*r_,-.30*r_,a['hz']-.24*r_),(.7,-1,.2),(-.3,0,.2)),'foot.R':(((-.17-x*.5)*r_-.06*r_,-.30*r_,a['hz']-.24*r_),(-.7,-1,.2),(-.3,0,-.2)),
       'hand.L':((bh(.35),-.34*r_,a['s'].z-.10*r_),(1,.2,-.3),(-.5,-.4,-.75),(0,1,0)),'hand.R':((bh(-.55),-.33*r_,a['s'].z-.12*r_),(-1,.2,-.3),(.5,-.4,-.75),(0,1,0)),'curl.L':.45,'curl.R':.45};p.update(k);A.pose(p)
def gendong(B,**k):   # tangan B menopang kaki di samping pinggang
    d={'hand.L':tgn(B,'.L',.14,-.16,-.64,(1,1,-.2),(-.2,-1,.1),(-1,0,.4)),'hand.R':tgn(B,'.R',.14,-.16,-.64,(1,1,-.2),(-.2,-1,.1),(-1,0,.4)),'curl.L':.6,'curl.R':.6};d.update(k);return d
def jongkok(h,t=0,tr=.52,**k):   # satu lutut turun
    u=uk(h);T=u['T'];p=dict(root=((0,.03,-tr*T),(.06,0,0)),spine=(.08+.01*sn(t*1.7),0,0));p['foot.L']=((u['hx']+.03,-.30*T,u['fz']),(.25,-1,0),(0,0,.15));p['foot.R']=((-u['hx']-.02,.42*T,u['fz']+.10*T),(-.2,-1,-.25),(1.05,0,-.1));p.update(SAN(h,t));p.update(k);dz=-tr*T
    for q in('hand.L','hand.R'):w=list(p[q]);w[0]=(w[0][0],w[0][1]+.03-.05,w[0][2]+dz);p[q]=tuple(w)
    h.pose(p)
def duduknaik(h,t=0,turun=.30,maju=.55,**k):   # duduk di tepi/bubungan, kaki di lereng bawah; asal = titik duduk
    u=uk(h);T=u['T'];z0=u['hz']-.10*T;p=dict(root=((0,0,0),(-.04,0,0)),spine=(.12+.012*sn(t*1.6),0,0))
    for b,g in(('.L',1),('.R',-1)):p['foot'+b]=((g*(u['hx']+.03),-maju*T,z0-turun*T),(g*.15,-1,.6),(.25,0,g*.12))
    p.update(SAN(h,t));p.update(k);h.pose(p);return z0*h.f
def taruh(h,x,y,z,rz=0,duduk=0):h.o.location=(x,y,z-(duduk or 0));h.o.rotation_euler=(0,0,rz)
def tawa(t,k=1.):return .012*k*abs(sn(t*10))
# ---------- PART 1: malam banjir
def pundak(A,B,t=0,**k):   # A duduk di pundak B, tangan di rambut B; panggil sesudah B dipose
    up();u=uk(B);a=uk(A);tl='spine01';m=B.o.matrix_world@B.pm[tl]@B.rest[tl].inverted();o=m@V((0,u['s'].y+.115/B.f,u['s'].z+.105/B.f));A.o.location=o-V((0,0,a['hz']*A.f));A.o.rotation_euler=(0,0,B.o.rotation_euler.z);r_=1/A.f;K_=B.K.c;hx=K_[2]*B.f+B.K.R*B.f*.78-(u['s'].z*B.f+.105)
    p={'root':((0,0,0),(.04,0,0)),'spine':(.10+.01*sn(t*2),0,0),'foot.L':((.115*r_,-.285*r_,a['hz']-.235*r_),(.25,-1,.5),(.5,0,.05)),'foot.R':((-.115*r_,-.285*r_,a['hz']-.235*r_),(-.25,-1,.5),(.5,0,-.05)),
       'hand.L':((.125*r_,-.135*r_,a['hz']+hx*r_),(1,.2,-.3),(-.25,-.80,-.10),(-.5,0,-.8)),'hand.R':((-.125*r_,-.135*r_,a['hz']+hx*r_),(-1,.2,-.3),(.25,-.80,-.10),(.5,0,-.8)),'curl.L':.30,'curl.R':.30};p.update(k);A.pose(p)
def pegangkaki(B,q='.L'):return {'hand'+q:tgn(B,q,-.18,-.46,-.36,(1,.6,-.7),(-.55,-.25,.75),(0,1,0)),'curl'+q:.55}
def _wade(t,A,B,x,y,rz,v,z=-.62,tA={},tB={}):
    w=t*4.2;B.o.location=(x,y,z+.012*sn(w*2));B.o.rotation_euler=(0,0,rz);jalan(B,w,.20,root=((.014*sn(w),0,-.01),(.06,0,.04*sn(w))),spine=(.12,0,-.05*sn(w)),**{**pegangkaki(B,'.L'),**pegangkaki(B,'.R'),**tB});pundak(A,B,t,**tA)
@shotnya('A1')
def _():
    global PENUH
    PENUH=True;malambanjir(0,1.3);cahayabulan();B=bapak();A=arka();lt=lentera((0,0,0),34);lx=muka((-1.0,-2.2,2.0),(0,1.4,1.1),26,1.6,(1,.70,.42))
    def upd(t):
        ombak(t);y=2.35-.24*t;_wade(t,A,B,.06-.02*t,y,.06,.26,tA=dict(senyum=.85,buka=.25+.1*sn(t*7),senang=0,merem=kedip(1,t),look=(.05,-.05),head=(.02,.05*sn(t*2),-.10)),tB={'hand.R':tgn(B,'.R',.34,-.62,-.06,(.9,.5,-.9),(-.2,-1,.2),(-1,0,0)),'curl.R':.9,'senyum':.25,'cemas':.55,'merem':kedip(2,t),'look':(.12*sn(t*1.3),0),'head':(.04,.02*sn(t*3),.10*sn(t*1.1))});up();h_=bagian(B,'finger2-1.R' if 'finger2-1.R' in B.rest else 'wrist.R',B.H['wrist.R']);lt.location=h_+V((0,-.03,-.12));lx.location=lt.location+V((.0,-.75,.35));kam((.05,-1.15,.98),(.0,2.2,.80),36,(0,2.0,1.1))
    return upd
@shotnya('A2')
def _():
    global PENUH
    PENUH=True;malambanjir(0,1.3);cahayabulan();B=bapak();A=arka();lx=muka((-.9,-.2,1.7),(.0,1.5,1.15),17,.8,(1,.68,.38))
    def upd(t):
        ombak(t);m=ngomong('B1',t);w=.35*t;tl=st(t,W('B1')+W('D_B1')-.9,W('B1')+W('D_B1')-.4);_wade(t*.55,A,B,0,1.5-.03*t,.0,.1,tA=dict(senyum=.45+.45*tl,buka=.30*tl,merem=kedip(3,t),look=(-.05,-.30),head=(.22,.02+.03*sn(t*1.5),-.04),neck=(.10,0,0)),tB=dict(senyum=.40,cemas=.25,merem=kedip(4,t),look=(.05,.32),head=(-.16,.05,.10),neck=(-.06,0,.04),**m));up();a,b=mata(A),mata(B);c=(a+b)*.5;kam((-.06,-.42,1.12),(.0,1.4,1.10),41,(.0,1.3,1.1))
    return upd
@shotnya('A3')
def _():
    global PENUH
    PENUH=True;malambanjir(0,1.6);cahayabulan(1.);B=bapak();A=arka();lt=lentera((0,0,0),60);light('POINT',(.3,3.6,1.4),(0,0,0),30,.3,(1,.62,.3))
    def upd(t):
        ombak(t);_wade(t,A,B,.35,3.9+.10*t,pi+.15,.2,tA=dict(),tB={'hand.R':tgn(B,'.R',.40,-.62,.0,(.9,.5,-.9),(-.2,-1,.2),(-1,0,0)),'curl.R':.9});up();lt.location=bagian(B,'wrist.R',B.H['wrist.R'])+V((0,.05,-.12));kam((-1.3,-1.6,3.1),(.25,5.2,.75),27,(.3,4,1),8)
    return upd
# ---------- sore cerah
def sorebiasa(kem=0,isi=None):halaman('cerah');return jemuranbesar(**({} if not isi else dict(isi=isi)),kem=kem)
def cahayasore(p=(0,1.6,.9),k=1.):muka((p[0]+1.2,p[1]-3.0,p[2]+1.0),p,20*k,1.8,(1,.86,.70))
@shotnya('B1')
def _():
    K=sorebiasa(0,(('sprei3',-1.9,1.3,.95),));B=bapak();A=arka();cahayasore((.3,2.4,1.),1.2);em=cyl('embr',(1.25,2.55,.16),.17,.30,mat('embr2',(.72,.14,.12),.4),r2=.22,N=32);sph('kn',(1.25,2.55,.30),.17,mat('knn',(.86,.80,.70),.9),(1,1,.5),noise=.25);kn=Sprei(-.05,.82,.70,1.84,'sprei1',3.2,sd=3)
    def upd(t):
        for k in K:k(t,.45)
        kn(t,.35);hadap(B,.62,2.82,-.45);tg=.03*sn(t*3);pos(B,head=(-.10,0,.50*st(t,.7,1.4)),neck=(-.05,0,.15),senyum=.7,merem=kedip(1,t),look=(.25,-.25),**{'hand.R':tgn(B,'.R',.10,-.52,.32+tg,(.9,.3,-.8),(0,-.4,.9),(0,-1,0)),'hand.L':tgn(B,'.L',.06,-.50,.34-tg,(.9,.3,-.8),(0,-.4,.9),(0,-1,0)),'curl.L':.6,'curl.R':.6})
        hadap(A,1.02,2.10,.55);a=st(t,.3,1.1);pos(A,root=((0,0,.01*abs(sn(t*5))),(0,0,0)),head=(-.22,0,.35),neck=(-.10,0,.12),senyum=.85,buka=.25*a,merem=kedip(2,t),look=(-.25,.25),**{'hand.R':tgn(A,'.R',.12,-.42,.35*a-.3,(.9,.4,-.8),(0,-.3,.95),(0,-1,0)),'hand.L':tgn(A,'.L',.12,-.42,.35*a-.3,(.9,.4,-.8),(0,-.3,.95),(0,-1,0)),'curl.L':.4,'curl.R':.4});kam((.72,-1.10,1.10),(.72,2.8,.92),38,(.7,2.5,1),5)
    return upd
@shotnya('B2')
def _():
    halaman('cerah');mangga(-2.1,3.4,n=11000);L=jemuranbesar(4.4,x0=-.55,x1=3.2,isi=(('sprei1',-.35,1.55,1.40),('sprei2',1.35,1.45,1.42)),kem=0);B=bapak();A=arka();cahayasore((-.4,2.,1.),1.2)
    def upd(t):
        for k in L:k(t,.45)
        hadap(A,-1.22,1.55,.35);c=max(0,sn(t*4.6));pos(A,head=(.10+.05*c,0,.0),neck=(.08,0,0),senyum=.65,buka=.32*c,merem=1,root=((0,0,.008*c),(.03,0,0)),**tutupmata(A,'.L'),**tutupmata(A,'.R'))
        w=t*6.0;x=-.12+.33*t;hadap(B,x,2.65+.30*t,1.05+.35*st(t,0,3));jalan(B,w,.24,root=((0,0,-.10+.03*abs(sn(w))),(.16,0,.05*sn(w))),spine=(.18,0,-.06*sn(w)),head=(-.10,0,-.75),neck=(0,0,-.32),senyum=.95,naik=.4,merem=kedip(5,t),look=(-.3,-.1),**{'hand.L':tgn(B,'.L',.12,-.45,-.18,(.9,.5,-.8),(-.1,-.3,1),(0,-1,0)),'hand.R':tgn(B,'.R',.12,-.45,-.18,(.9,.5,-.8),(-.1,-.3,1),(0,-1,0)),'curl.L':.55,'curl.R':.55});kam((-.62,-2.0,1.0),(-.52,2.4,.88),35,(-.9,1.6,.9),5)
    return upd
@shotnya('B3')
def _():   # mengintip ember, kaki Bapak kelihatan di bawah sprei
    L=sorebiasa(0,(('sprei1',-1.75,1.55,1.30),('sprei2',.10,1.65,1.24)));B=bapak();A=arka();cahayasore((0,1.8,.8),1.2);cyl('embr',(-.78,1.55,.17),.17,.34,mat('embr2',(.72,.14,.12),.4),r2=.22,N=32)
    def upd(t):
        for k in L:k(t,.22)
        hadap(B,.95,3.42,0);pos(B,root=((0,0,0),(0,0,0)))
        s=st(t,W('L_B3')*.52,W('L_B3')*.72);a=1-s;hadap(A,-.42-.0*s,1.78,-.35+.55*s);pos(A,root=((0,-.02*a,-.07*a),(.42*a,0,0)),spine=(.30*a,0,0),head=(-.10*a,0,.10*sn(t*2)*s),neck=(0,0,0),senyum=.2-.45*s,cemas=.55*s,naik=.4,merem=kedip(2,t),look=(.2*sn(t*2.4)*s,-.3*a),**{'hand.L':tgn(A,'.L',.16,-.30-.1*a,-.62-.1*a) if s<.5 else dikep(A,'.L'),'hand.R':tgn(A,'.R',.16,-.30-.1*a,-.62-.1*a),'curl.L':.3,'curl.R':.3});kam((.22,-1.5,.80),(.20,2.4,.78),33,(-.2,2.0,.8),5.6)
    return upd
def dikep(h,q):   # garuk kepala
    u=uk(h);g=1 if q=='.L' else -1;R=u['R'];c=u['k'];return ((c[0]+g*R*1.15,c[1]-R*.10,c[2]+R*.45),(g*1,.1,-.2),(-g*.75,.05,.65),(-g*.7,0,-.7))
@shotnya('B4')
def _():
    L=sorebiasa(0);A=arka();cahayasore((0,1.3,.8),1.)
    def upd(t):
        for k in L:k(t,.5)
        m=mulut('A1')(t);s=st(t,0,.25);hadap(A,0,1.35,0);g=lambda q:corongg(A,q);pos(A,root=((0,0,.012*m),(-.05*m,0,0)),head=(-.16-.08*m,0,.06*sn(t*4)),neck=(-.06,0,0),buka=max(.08,m*1.05),o=.35*m,naik=.5,cemas=.25,senang=0,merem=kedip(2,t+1),**g('.L'),**g('.R'));kam((.0,-.72,.90),(0,1.35,.86),42,mata(A),3.5)
    return upd
def corongg(h,q):
    u=uk(h);g=1 if q=='.L' else -1;R=u['R'];c=u['k'];return {'hand'+q:((c[0]+g*R*.95,c[1]-R*.95,c[2]-R*1.10),(g*1,.35,-.55),(-g*.10,-.55,.85),(-g*.85,.45,.1)),'curl'+q:.22}
@shotnya('B5')
def _():   # Bapak nongol dari balik sprei
    L=sorebiasa(0,(('sprei1',-1.75,1.55,1.40),('sprei2',.05,1.65,1.42)));B=bapak();A=arka();cahayasore((.3,2.,1.),1.3)
    def upd(t):
        T=W('B2')-.16;o=st(t,T,T+.22);m=ngomong('B2',t);L[0](t,.4);L[1](t,.35,buka=.70*o,lip=.0)
        bn=.05*math.exp(-5*max(0,t-T))*cs((t-T)*15)*(t>T);hadap(B,.98,3.42-.62*o,-.16);pos(B,root=((0,0,bn+tawa(t,.6)*(t>T)),(-.04,0,0)),spine=(-.05,0,0),head=(-.05,.06,-.12),senyum=.95,naik=.8*o,senang=.0,merem=kedip(3,t),look=(-.25,-.20),**{'buka':max(.35*o,m['buka']),'o':0},**{'hand.L':tgn(B,'.L',.52,-.25,.42*o-.6*(1-o),(.9,.4,-.8),(.35,-.1,1),(0,-1,0)),'hand.R':tgn(B,'.R',.52,-.25,.42*o-.6*(1-o),(.9,.4,-.8),(.35,-.1,1),(0,-1,0)),'curl.L':.05,'curl.R':.05})
        k=st(t,T+.02,T+.16);j=.10*4*max(0,min(1,(t-T-.05)/.34))*(1-max(0,min(1,(t-T-.05)/.34)));hadap(A,-.32,2.20,-.55-1.6*(1-k)*0);A.o.location.z+=j;pos(A,root=((0,.02*k,0),(-.08*k,0,0)),head=(-.16*k,0,-.45),neck=(0,0,-.25),belo=.8*k*(1-st(t,T+.6,T+.9)),naik=.8*k,senyum=.8*st(t,T+.5,T+.9),buka=.65*k,merem=0,**{'hand.L':tgn(A,'.L',.35,-.30,.10*k-.6*(1-k),(.9,.4,-.8),(.3,-.2,1),(0,-1,0)),'hand.R':tgn(A,'.R',.35,-.30,.10*k-.6*(1-k),(.9,.4,-.8),(.3,-.2,1),(0,-1,0)),'curl.L':.1,'curl.R':.1});kam((.25,-1.25,1.05),(.32,2.6,1.05),33,(.6,2.6,1),5)
    return upd
@shotnya('B6')
def _():   # janji kelingking
    L=sorebiasa(1,(('sprei1',-1.75,1.45,1.40),));B=bapak();A=arka();cahayasore((0,1.6,.7),1.2)
    def upd(t):
        for k in L:k(t,.45)
        a=st(t,.2,.9);n=st(t,W('L_B6')-1.6,W('L_B6')-1.1);hadap(B,.36,1.72,-.80);u=uk(B);v=uk(A);jongkok(B,t,.50,head=(.02+.08*n*0,0,-.18),neck=(0,0,-.10),senyum=.75+.1*n,merem=kedip(1,t),look=(-.20,-.12),**{'hand.R':tgn(B,'.R',.10,-.62,.02,(.8,.7,-.8),(.10,-1,.25),(.9,0,.2)),'curl.R':(.35,.95,.95,.85,.10),'hand.L':tgn(B,'.L',.12,-.45,-.62)})
        hadap(A,-.36,1.50,.95);pos(A,head=(.02+.14*n*abs(sn(t*6)),0,.12),neck=(0,0,.08),senyum=.85,buka=.2*n,merem=kedip(2,t),look=(.18,.10),**{'hand.L':tgn(A,'.L',.02,-.66,.10,(.8,.7,-.8),(.0,-1,.2),(-.9,0,.2)),'curl.L':(.35,.95,.95,.85,.10)});kam((-.02,-.75,.86),(.0,1.6,.78),40,(0,1.6,.8),4)
    return upd

# ---------- rumah kebanjiran
def ruang(z=.0,bx=0):   # ruang tengah rumah Arka, air setinggi z
    langit('badai',0.);t1=mat('dd1',(.16,.40,.37),.75,noise=.12,scale=2.5,bump=.12,bscale=18);t2=mat('dd2',(.66,.58,.44),.85,noise=.12,scale=2.,bump=.12,bscale=18);ky=wood('kypt',(.20,.085,.035),(.32,.15,.065));pt=mat('ptkp',(.80,.76,.68),.6);Y=2.7;X=2.0
    def dd(p,s,m):box('dd',p,s,m,0)
    for a,b in((-X-.1,-1.52),(-.60,X+.1)):dd(((a+b)/2,Y,.5),(b-a,.12,1.),t1);dd(((a+b)/2,Y,1.9),(b-a,.12,1.8),t2);dd(((a+b)/2,Y-.07,1.),(b-a,.02,.06),ky)
    dd((-1.06,Y,2.5),(.94,.12,.70),t2)
    for g in(-1,1):dd((g*X,0,.5),(.12,6,1.),t1);dd((g*X,0,1.9),(.12,6,1.8),t2);dd((g*(X-.07),0,1.),(.02,6,.06),ky)
    [box('ks',(x,Y-.05,1.07),(.08,.16,2.16),ky,.006) for x in(-1.52,-.60)];box('ks',(-1.06,Y-.05,2.16),(1.0,.16,.08),ky,.006);e=emp((-1.48,Y-.10,1.05),-1.95);box('dn',(.43,0,0),(.86,.045,2.06),ky,.008,par=e);[box('dn2',(.43,-.028,zz),(.62,.02,.78),mat('kyp2',(.27,.12,.05),.55),.006,par=e) for zz in(-.48,.48)];sph('gg',(.78,-.05,-.05),.03,mat('ggg',(.7,.55,.25),.3,metal=1),par=e)
    box('plf',(0,0,2.82),(4.2,6,.05),mat('plfn',(.70,.64,.52),.9,noise=.12,scale=3),0);[box('lis',(x,0,2.78),(.05,6,.03),pt,0) for x in(-1,0,1)]
    tanahh(mat('lt',(.30,.22,.17),.6),20,6,-6,12,.0,1.) if 0 else box('lt',(0,0,-.03),(4.2,12,.06),tile('ltk',(.52,.44,.36),(.48,.40,.33),(.30,.26,.22),.4,.3),0)
    for i,(x,w,h,c) in enumerate(((.05,.30,.38,(.55,.10,.08)),(.52,.26,.32,(.10,.26,.36)))):box('pg',(x,Y-.08,1.72+.04*i),(w,.03,h),ky,.004);box('pgi',(x,Y-.10,1.72+.04*i),(w-.06,.02,h-.07),mat('pgk%d'%i,(.80,.74,.62),.8),0);sph('pgo',(x-.03,Y-.105,1.70+.04*i),.052,mat('pgo%d'%i,c,.8),(1,.12,1.2));sph('pgo',(x-.03,Y-.108,1.785+.04*i),.034,mat('pgkl',(.40,.21,.12),.8),(1,.12,1.1));sph('pgo',(x+.055,Y-.108,1.68+.04*i),.030,mat('pgkl2',(.55,.30,.18),.8),(1,.12,1.1))
    cyl('jam',(-.28,Y-.08,2.12),.14,.03,pt,rot=(pi/2,0,0),N=32);cyl('jm2',(-.28,Y-.10,2.12),.12,.01,mat('jmp',(.88,.86,.80),.5),rot=(pi/2,0,0),N=32);[box('jr',(-.28+dx,Y-.108,2.12+dz),s,mat('jrm',(.02,.02,.02),.5),0,rot=(0,r_,0)) for dx,dz,s,r_ in((.022,.022,(.01,.005,.07),.8),(-.0,.040,(.008,.005,.09),0))]
    lm=wood('lmr',(.26,.115,.05),(.36,.18,.085));l=emp((1.42,2.30,0));[box('lm',(0,0,.98),(.96,.56,1.80),lm,.012,par=l)];[(box('lmp',(g*.235,-.29,.98),(.44,.02,1.62),mat('lmp',(.32,.15,.065),.45),.008,par=l),sph('kn',(g*.045,-.31,1.0),.018,mat('ggg',(.7,.55,.25),.3,metal=1),par=l)) for g in(-1,1)];box('kpr',(-.12,0,1.98),(.55,.40,.20),mat('kpr',(.10,.18,.28),.6,noise=.1,scale=5),.02,par=l)
    kb=mat('kblh',(.02,.018,.02),.6);batang([(bx,1.1,2.8),(bx,1.1,2.35)],.006,.006,kb,6);cyl('ft',(bx,1.1,2.33),.025,.06,kb,N=16);sph('blm',(bx,1.1,2.26),.045,NS('blmp',(1,.66,.30),30));light('POINT',(bx,1.05,2.18),(0,0,0),62,.10,(1,.66,.34));light('AREA',(-1.1,3.6,1.6),(-.8,1,.5),60,1.2,(.40,.58,1.));muka((-.9,-2.2,1.9),(0,1.2,.9),30,1.8,(1,.72,.46))
    if z>0:air(z,30,60,om=.42,y0=-6)
    return l
def meja(x,y,z=0):
    e=emp((x,y,z));k=wood('mjk',(.30,.14,.06),(.42,.22,.10));box('mj',(0,0,.62),(1.20,.72,.05),k,.01,par=e);[box('mk',(a*.53,b*.30,.30),(.06,.06,.60),k,.006,par=e) for a in(-1,1) for b in(-1,1)];box('ml',(0,-.31,.55),(1.06,.03,.09),k,.004,par=e);return e
@shotnya('C1')
def _():   # air menjalar masuk lewat pintu
    global PENUH
    PENUH=True;ruang(.10);A=arka();S1=sandalj((.70,.10,.08),1.1);S2=sandalj((.10,.45,.25),1.1);bl=sph('bl',(0,0,0),.10,mat('blk',(.80,.12,.10),.4,coat=.3))
    def upd(t):
        ombak(t,.8);s=st(t,W('A2')-.75,W('A2')-.25);hadap(A,.18,1.25,-.12,0);m=ngomong('A2',t);pos(A,head=(.42-.50*s,0,.10-.28*s),neck=(.12-.14*s,0,-.06*s),naik=.6,cemas=.45,senyum=-.1,merem=kedip(1,t),look=(-.1*s,-.30*(1-s)+.18*s),**m,**{'hand.L':tgn(A,'.L',.26,-.14,-.80),'hand.R':tgn(A,'.R',.26,-.14,-.80)});S1.location=(-.55+.10*t,1.55-.10*t,.105);S1.rotation_euler=(0,.05*sn(t*2),.7+.2*t);S2.location=(-1.05+.12*t,2.25-.16*t,.105);S2.rotation_euler=(.05*sn(t*2.3),0,2.2-.2*t);bl.location=(.72+.03*sn(t),1.75-.07*t,.15);kam((.02,-1.35,1.22),(-.02,1.6,.78),33,mata(A),5)
    return upd
@shotnya('C2')
def _():   # Bapak berlutut, jari di bibir
    global PENUH
    PENUH=True;ruang(.26);B=bapak();A=arka();muka((.8,-1.6,1.5),(0,1.2,.8),14,1.,(1,.74,.5))
    def upd(t):
        ombak(t,.8);k3,k4=ck('B3a',t),ck('B3b',t);hadap(B,-.36,1.45,.72,0);u=uk(B);K=u['k'];R=u['R'];s=1-st(t,W('B3a')+.75,W('B3a')+1.15);m=omongs(t,'B3a','B3b');h1=V((K[0]-R*.10,K[1]-R*1.75,K[2]-R*1.95));h0=V(tgn(B,'.R',.05,-.62,-.12)[0]);j=tuple(h0.lerp(V((K[0]-R*.16,K[1]-R*1.62,K[2]-R*1.72)),s));jongkok(B,t,.42,head=(.02,.03*sn(t*1.4),.05),neck=(0,0,.04),senyum=.40,cemas=.18,naik=.35,merem=kedip(2,t),look=(.10,-.12),**{**m,'buka':m['buka']*(1-.6*s)},**{'hand.R':(j,(-1,.3,-.5),(.12*s,-.15-.5*(1-s),1),(.6,.8*s,0)),'curl.R':(.5,.05,.95,.98,.98) if s>.3 else .3,'hand.L':tgn(B,'.L',.0,-.62,-.30,(1,.4,-.4),(-.3,-1,.1),(-.8,0,-.4))})
        hadap(A,.34,1.22,-.85,0);pos(A,head=(-.10,0,-.10),neck=(-.04,0,-.04),naik=.5,belo=.25,senyum=.15+.4*st(t,W('B3b')+.6,W('B3b')+1.2),merem=kedip(1,t+.5),look=(-.12,.12));kam((.02,-.95,.98),(.0,1.4,.80),39,(0,1.35,.9),4)
    return upd
def _naik(z=.42,cam_=None,**kw):   # Arka di atas meja, Bapak berdiri di air
    global PENUH
    PENUH=True;ruang(z);meja(.52,1.62);B=bapak();A=arka();return B,A
@shotnya('C3')
def _():
    B,A=_naik()
    def upd(t):
        ombak(t,.8);T=W('B4');u=st(t,T-.15,T+.55);m=ngomong('B4',t);p=V((.12,1.12,.02)).lerp(V((.46,1.58,.645)),u);z=.12*sn(pi*u);hadap(A,p.x,p.y,-.45*(1-u)-.10,p.z+z);s=st(t,T+.6,T+.9);pos(A,root=((0,0,.02*abs(sn(t*9))*s),(0,0,0)),senyum=.9,buka=.35+.2*sn(t*8)*s,merem=kedip(1,t),head=(-.05,0,-.05),look=(-.2,-.1),**{'hand.L':tgn(A,'.L',.30,-.20,-.5+.95*s,(.9,.4,-.8),(.1,-.2,1),(0,-1,0)),'hand.R':tgn(A,'.R',.30,-.20,-.5+.95*s,(.9,.4,-.8),(-.1,-.2,1),(0,-1,0)),'curl.L':.8,'curl.R':.8})
        hadap(B,-.42,1.42,.75,0);pos(B,spine=(.10,0,.10),head=(-.10,0,.22),neck=(-.02,0,.12),senyum=.65,naik=.5,merem=kedip(2,t),look=(.2,.05),**m,**{'hand.L':tgn(B,'.L',.10,-.70,-.15+.22*u,(1,.5,-.6),(.1,-1,.35),(0,0,1)),'hand.R':tgn(B,'.R',-.05,-.72,-.20+.30*u,(1,.4,-.6),(.1,-1,.35),(0,0,1)),'curl.L':.2,'curl.R':.2});kam((.05,-1.55,1.25),(.05,1.6,1.02),34,(.1,1.5,1.1),5)
    return upd
@shotnya('C4')
def _():
    B,A=_naik()
    def upd(t):
        ombak(t,.8);m=mulut('A3')(t) if t<W('A3')+W('D_A3')+.02 else 0.;L4=.05;m2=mulut('A3')(max(0,t-.3)) if 0 else 0;hadap(A,.46,1.58,-.42,.645);pos(A,root=((0,0,.012*abs(sn(t*7))),(0,0,0)),senyum=.75,buka=max(m,.05),o=.2*m,naik=.6,belo=.2,merem=kedip(1,t+.2),head=(.10,.10*sn(t*2.2),-.12),neck=(.03,0,-.06),look=(-.22,-.12),**{'hand.L':tgn(A,'.L',.26,-.30,.30,(.9,.4,-.8),(.05,-.2,1),(0,-1,0)),'hand.R':tgn(A,'.R',.2,-.35,-.55),'curl.L':(.4,.05,.95,.95,.95),'curl.R':.3});hadap(B,-.42,1.42,.75,0);pos(B,head=(-.10,0,.22),neck=(-.02,0,.12),senyum=.6,look=(.2,.05));kam((.02,.02,1.30),(.42,1.6,1.24),42,mata(A),4)
    return upd
@shotnya('C5')
def _():
    B,A=_naik()
    def upd(t):
        ombak(t,.8);m=ngomong('B5',t);s=st(t,W('L_C5')-.25,W('L_C5')+.0);hadap(B,-.42,1.42,.42,0);pos(B,root=((0,0,.008*abs(sn(t*6))),(0,0,0)),spine=(.03,0,.05),head=(-.12-.05*s,.04,.14),neck=(-.05,0,.10),senyum=.85,naik=.7,merem=kedip(2,t),look=(.18,.18+.10*s),**m,**{'hand.L':tgn(B,'.L',.14,-.52,.06,(.9,.4,-.8),(.10,-.25,1),(0,-1,0)),'curl.L':(.6,.03,.03,.95,.95),'hand.R':tgn(B,'.R',.24,-.12,-.86)});hadap(A,.46,1.58,-.42,.645);pos(A,senyum=.8,head=(.05,0,-.1));kam((.12,-.30,1.40),(-.30,1.4,1.33),42,mata(B),4)
    return upd
@shotnya('C5b')
def _():
    B,A=_naik()
    def upd(t):
        ombak(t,.8);m=ngomong('B6',t);s=st(t,W('B6')+.25,W('B6')+.6);hadap(B,-.42,1.42,.42,0);pos(B,spine=(.03,0,.05),head=(-.12-.16*(1-s),.04,.14),neck=(-.05,0,.10),senyum=.85,naik=.9,belo=.35,merem=kedip(2,t+1),look=(.18,.18+.14*(1-s)),**m,**{q_:v for b,g in(('.L',1),('.R',-1)) for q_,v in(('hand'+b,tgn(B,b,.42,-.40,.02+.10*s,(.9,.4,-.8),(.25,-.25,1),(0,-1,0))),('curl'+b,.08))});hadap(A,.46,1.58,-.42,.645);pos(A,senyum=.8,head=(.05,0,-.1));kam((.12,-.30,1.40),(-.30,1.4,1.33),42,mata(B),4)
    return upd
@shotnya('D1')
def _():   # naik lewat lubang plafon: Arka di pundak ketawa
    global PENUH
    PENUH=True;ruang(.78,-.95);B=bapak();A=arka();meja(.0,1.55);fl=muka((-.6,-1.2,2.2),(0,1.4,1.7),22,1.,(1,.72,.46))
    def upd(t):
        ombak(t,.8);b=.018*sn(t*8);hadap(B,0,1.45,.0,.0);pos(B,root=((0,0,b),(0,0,0)),head=(-.10,0,.08*sn(t*2)),senyum=.75,naik=.4,buka=.2,merem=kedip(2,t),look=(0,.25),**pegangkaki(B,'.L'),**pegangkaki(B,'.R'));pundak(A,B,t,senyum=1.,buka=.55+.2*sn(t*10),senang=.0,merem=.0+kedip(1,t),naik=.6,head=(-.12+.05*sn(t*8),.08*sn(t*3),.0),**{'hand.R':tgn(A,'.R',.22,-.12,.62+.08*sn(t*8),(.9,.4,-.8),(-.05,-.1,1),(0,-1,0)),'curl.R':.8});kam((.0,-1.25,1.62),(.0,1.5,1.50),37,mata(A),5)
    return upd
@shotnya('D2')
def _():   # senyum Bapak hilang
    global PENUH
    PENUH=True;ruang(.78,-.95);B=bapak();A=arka();muka((-.7,-.2,1.9),(0,1.4,1.45),12,.7,(1,.72,.46))
    def upd(t):
        ombak(t,.8);a=st(t,W('N3b')+.9,W('N3b')+1.7);h=st(t,W('N3c')-.15,W('N3c')+.75);d=st(t,W('N3c')+.5,W('N3c')+1.5);hadap(B,0,1.45,.0,.0);pos(B,head=(-.10+.20*h,0,.06*(1-h)-.16*d),neck=(-.03+.06*h,0,0),senyum=.75-1.10*h,cemas=.95*h,naik=.3*(1-h),buka=.18*(1-h),merem=max(kedip(2,t),.22*d),look=(-.12*d,.28*(1-h)-.16*d),**pegangkaki(B,'.L'),**pegangkaki(B,'.R'));pundak(A,B,t,senyum=.8,buka=.2,merem=kedip(1,t),head=(-.05,.05,1.0*a),neck=(0,0,.4*a),look=(.3*a,.05));kam((.0,-.18,1.52),(.0,1.5,1.50),40,mata(B),4)
    return upd
# ---------- di atas genteng
def genteng_(lt=1,e=30,hx=0):
    global PENUH
    langit('badai',0.);atapbesar(0);air(-1.05);tetangga(-3.0,.0);pohonbj(-2.9);hj=mat('jauhb',(.012,.020,.034),1);[sph('jh',(x,40+3*sn(x),-1),6.0+1.5*sn(x*1.7),hj,(1.6,.4,.6),noise=.25,seed=int(x)) for x in range(-36,37,9)];cahayabulan(.8);return lentera((.0,-.30,.05),e) if lt else None
ZA=lambda y:-.546*abs(y)+.05   # tinggi genteng
def ditepi(h,x,y,rz=0,t=0,**k):z0=duduknaik(h,t,**k);taruh(h,x,y,ZA(y)+.03,rz,z0)
def _duo(t,A,B,kA={},kB={}):   # duduk berdampingan di bubungan
    ditepi(B,-.34,-.12,.30,t,**kB);ditepi(A,.32,-.16,-.30,t,**kA)
@shotnya('E1')
def _():
    lt=genteng_(1,46);B=bapak();A=arka();bn=bannya(.30,.115);bn.location=(1.02,-.42,ZA(-.42)+.30);bn.rotation_euler=(1.22,0,-.35);lt.location=(-.02,-.52,ZA(-.52)+.15);muka((-1.3,-2.4,1.3),(0,-.2,.4),20,1.4,(1,.68,.40))
    def upd(t):
        m=ngomong('A5',t);s=st(t,W('A5')-.5,W('A5')-.05);_duo(t,A,B,dict(head=(-.05,0,.55*s-.55*(1-s)),neck=(0,0,.2*(2*s-1)),naik=.5,cemas=.35,senyum=.05,merem=kedip(1,t),look=(.3*(2*s-1)*0,.1),**m),dict(head=(.05,0,.35),neck=(0,0,.12),senyum=.15,cemas=.5,merem=kedip(2,t)));kam((.35,-3.55,1.25),(.18,.0,.22),33,(0,-.2,.4),6)
    return upd
@shotnya('E2')
def _():
    lt=genteng_(1,30);B=bapak();A=arka();lt.location=(-.02,-.52,ZA(-.52)+.15);bn=bannya(.30,.115);muka((-1.0,-1.9,1.2),(0,-.2,.5),16,1.,(1,.68,.40))
    def upd(t):
        m=ngomong('B7',t);k=st(t,W('B7')+.5,W('B7')+1.);bn.location=(.02,-.66-.04*k,-.06);bn.rotation_euler=(.95,0,0);_duo(t,A,B,dict(head=(-.02,0,.30),neck=(0,0,.10),naik=.4+.3*k,belo=.3*k,senyum=.1+.75*k,buka=.3*k,merem=kedip(1,t),look=(.2,.05),**{'hand.R':tgn(A,'.R',-.1,-.75,-.35,(.9,.4,-.6),(-.3,-1,0),(0,0,-1))}),dict(head=(.04,0,.42),neck=(0,0,.16),senyum=.55,cemas=.35,merem=kedip(2,t),look=(.25,-.1),**m,**{'hand.L':tgn(B,'.L',-.15,-.62,-.30,(1,.4,-.6),(-.4,-1,0),(0,0,-1)),'curl.L':.4}));lt.location=(-.78,-.62,ZA(-.62)+.15);kam((.02,-2.25,1.02),(.02,.0,.36),35,(0,-.2,.6),5)
    return upd
@shotnya('E3')
def _():   # mengalungkan peluit
    lt=genteng_(1,26);B=bapak();A=arka();k=kalung(A);lt.location=(.62,-.62,ZA(-.62)+.15);muka((-.9,-1.5,1.1),(.1,-.2,.5),19,.9,(1,.70,.42))
    def upd(t):
        m=ngomong('B8',t);n=st(t,W('B8')+W('D_B8')-1.2,W('B8')+W('D_B8')-.7);r=st(t,.9,1.6);ditepi(A,.22,-.16,-.42,t,head=(.16*(1-r)-.03,0,.12),neck=(.06*(1-r),0,.06),naik=.5,senyum=.35+.5*n,buka=.3*n,merem=kedip(1,t),look=(.2,-.3*(1-r)+.05));k();up();p=A.plt[0].matrix_world.translation;ditepi(B,-.36,-.10,.62,t);up();q=li(B,p+V((-.045,-.02,-.01)));q0=V(tgn(B,'.L',.0,-.6,-.4)[0]);q=q.lerp(q0,r);kk=dict(head=(.06,0,.16),neck=(0,0,.08),senyum=.45,cemas=.35,merem=kedip(2,t),look=(.2,-.2),**m,**{'hand.L':(tuple(q),(1,.4,-.7),(-.1,-1,.2),(-.9,0,-.2)),'curl.L':(.4,.5,.6,.7,.7)});ditepi(B,-.36,-.10,.62,t,**kk);kam((.02,-1.60,.78),(-.06,-.1,.47),37,mata(A),4)
    return upd
def dalamban(A,bn,x,y,z,t,rz=0,**k):   # Arka duduk di lubang ban, dada di atas ban
    bn.location=(x,y,z);u=uk(A);T=u['T'];zd=(u['hz']+.30*(u['s'].z-u['hz']))*A.f;A.o.location=(x,y+.02,z-zd+.05);A.o.rotation_euler=(0,0,rz);p=dict(root=((0,0,0),(0,0,0)));p.update({'foot.L':((u['hx'],-.1*T,u['fz']+.25*T),(.2,-1,0),(.3,0,.1)),'foot.R':((-u['hx'],-.1*T,u['fz']+.25*T),(-.2,-1,0),(.3,0,-.1))});h_=(bn.location.z+.125-A.o.location.z);p.update(tanganban(A,'.L',h_,.33,-.10));p.update(tanganban(A,'.R',h_,.33,-.10));p.update(k);A.pose(p)
@shotnya('E4')
def _():   # wajah Bapak dari dekat
    lt=genteng_(1,24);B=bapak();A=arka();k=kalung(A);bn=bannya(.30,.115);lt.location=(-.72,-.55,ZA(-.55)+.15);muka((-.9,-1.4,1.1),(0,-.1,.5),20,.9,(1,.70,.42))
    def upd(t):
        m=omongs(t,'B9','B9b');c=st(t,W('B9b')+.05,W('B9b')+.6);ditepi(B,-.28,-.08,.50,t,head=(.08,.03*sn(t*1.2),.20),neck=(0,0,.10),senyum=.60-.10*c,cemas=.45+.3*c,naik=.25,merem=kedip(2,t),look=(.22,-.18),**m,**{'hand.L':tgn(B,'.L',-.16,-.60,.02+.03*sn(t*1.1),(1,.4,-.7),(-.35,-1,.15),(0,0,-1)),'curl.L':.25})
        dalamban(A,bn,.34,-.50,.13,t,-.55,head=(-.12,0,-.32),neck=(-.05,0,-.14),senyum=.5,naik=.5,merem=kedip(1,t),look=(-.2,.22));bn.rotation_euler=(.30,0,0);k();kam((.18,-1.95,.82),(.09,-.1,.44),36,mata(B),4)
    return upd
@shotnya('E5')
def _():   # "Bapak deket kok"
    lt=genteng_(1,24);B=bapak();A=arka();k=kalung(A);bn=bannya(.30,.115);lt.location=(-.72,-.55,ZA(-.55)+.15);muka((-.9,-1.3,1.1),(0,-.1,.6),20,.9,(1,.70,.42));ar=butir(B,1)
    def upd(t):
        a=ngomong('A6',t);b=ngomong('B10',t);c=st(t,W('B10')+.3,W('B10')+1.);ditepi(B,-.20,-.10,.62,t,head=(.10,.05,.10),neck=(.04,0,.05),spine=(.18,0,.05),senyum=.45+.25*c,cemas=.85,merem=kedip(2,t)*.9,look=(.2,-.22),**b,**{'hand.L':tgn(B,'.L',-.20,-.55,.06,(1,.4,-.7),(-.4,-1,.15),(0,0,-1)),'curl.L':.25});ar(max(0,(t-W('B10')-.5)/2.2))
        dalamban(A,bn,.34,-.44,.13,t,-.70,head=(-.16,0,-.22),neck=(-.05,0,-.10),senyum=.10+.4*c,cemas=.65*(1-.6*c),naik=.4,merem=kedip(1,t),look=(-.15,.25),**a,**{'hand.R':tgn(A,'.R',-.02,-.80,-.18,(.9,.4,-.7),(-.1,-1,.1),(0,0,-1)),'curl.R':.75});bn.rotation_euler=(.30,0,0);k();kam((.12,-1.45,.80),(.09,-.1,.52),38,(.0,-.2,.6),4)
    return upd
@shotnya('E6')
def _():   # Arka menghitung, Bapak mundur masuk gelap
    lt=genteng_(1,26);B=bapak();A=arka();k=kalung(A);bn=bannya(.30,.115);lt.location=(.86,-.42,ZA(-.42)+.15);muka((-.6,-2.0,1.0),(0,-.4,.4),20,.9,(1,.70,.42))
    def upd(t):
        c=mulut('A7')(t);s=st(t,W('A7')+.5,W('L_E6'));dalamban(A,bn,.05,-.62,.05,t,0,head=(.08+.04*c,0,.03*sn(t*2)),neck=(.05,0,0),senyum=.35,merem=1,buka=c,o=.2*c,**tutupmata(A,'.L'),**tutupmata(A,'.R'));bn.rotation_euler=(.30,0,0);k()
        ditepi(B,-.52+.0*s,.02+.10*s,.55-.3*s,t,head=(.10,0,.18),neck=(.03,0,.08),senyum=.35-.6*s,cemas=.9,merem=max(kedip(2,t),.15),look=(.15,-.2),**{'hand.L':tgn(B,'.L',-.02,-.55+.25*s,-.10-.35*s,(1,.4,-.7),(-.3,-1,.1),(0,0,-1)),'curl.L':.3});kam((.0,-2.75,.80),(-.10,-.2,.36),40,mata(A),4)
    return upd

# ---------- PART 2: terapung
def lautan(k=1.,ny=0):
    global PENUH
    PENUH=True;langit('badai',0.);air(0);tetangga(-2.1,ny);pohonbj(-2.0);hj=mat('jauhb',(.012,.020,.034),1);[sph('jh',(x,40+3*sn(x),0),6.0+1.5*sn(x*1.7),hj,(1.6,.4,.6),noise=.25,seed=int(x)) for x in range(-36,37,9)];cahayabulan(k)
def apung(A,bn,x,y,t,rz=0,sd=0,**k):   # ban + Arka naik turun oleh ombak
    b=.022*sn(t*1.7+sd);dalamban(A,bn,x,y,.055+b,t,rz,**k);bn.rotation_euler=(.035*sn(t*1.3+sd),.045*sn(t*1.1+sd+1),0);bn.location.z=.055+b
@shotnya('G1')
def _():
    lautan(1.1);A=arka();bn=bannya(.30,.115);k=kalung(A);muka((-.8,-1.6,1.3),(0,.3,.5),32,1.2,(.72,.82,1))
    def upd(t):
        ombak(t,.6);m=mulut('A8')(t);c=max(0,sn(t*2));o=1-st(t,W('A8')+W('D_A8')-.15,W('L_G1'));apung(A,bn,0,.35,t,0,head=(.08*o+.03*m-.04*(1-o),.03*sn(t*1.3),.02),neck=(.05,0,0),senyum=.35+.4*(1-o),merem=1 if o>.35 else 0,naik=.6*(1-o),buka=m,o=.2*m,**tutupmata(A,'.L',o),**tutupmata(A,'.R',o));k();kam((.10,-1.55,.72),(.0,.35,.40),38,mata(A),4)
    return upd
@shotnya('G2')
def _():   # sendirian di tengah air
    lautan(1.2);A=arka();bn=bannya(.30,.115);k=kalung(A);muka((-1.0,-.6,2.),(0,1.5,.4),60,1.2,(.70,.80,1))
    def upd(t):
        ombak(t,.6);s=.75*sn(t*1.15);apung(A,bn,.05,1.6,t,0,head=(-.02,0,s),neck=(0,0,.35*s),naik=.4,senyum=.0,merem=kedip(1,t));k();kam((-.9,-2.4,2.3),(.1,2.6,.55),30,(0,1.6,.4),7)
    return upd
@shotnya('G3')
def _():
    lautan(1.1);A=arka();bn=bannya(.30,.115);k=kalung(A);muka((-.7,-1.2,1.2),(0,.3,.5),27,1.,(.76,.84,1))
    def upd(t):
        ombak(t,.6);T=W('A9');m=ngomong('A9',t);s=-.55+1.0*st(t,.1,T+.5)-.40*st(t,T+.8,T+1.5);apung(A,bn,0,.35,t,0,head=(-.04,.05*sn(t),s),neck=(0,0,.35*s),naik=.7,belo=.3*(1-st(t,T+.3,T+.8)),senyum=.30+.30*st(t,T+.3,T+.9),merem=kedip(1,t+.8),look=(.4*s,.02),**m);k();kam((.05,-1.15,.66),(.0,.35,.46),40,mata(A),4)
    return upd
def lampusorot(p,tj,e=900,b=.42):
    l=light('SPOT',p,tj,e,.05,(1,.95,.82));l.data.spot_size=b;l.data.spot_blend=.6;return l
@shotnya('G4')
def _():   # tiup peluit, senter menyapu
    lautan(1.0);A=arka();bn=bannya(.30,.115);k=kalung(A,1.5);muka((-.8,-1.4,1.2),(0,.3,.5),15,1.,(.70,.80,1));sp=lampusorot((-2.6,-2.5,1.6),(0,.35,.4),650,.34);bk=light('SPOT',(1.6,9,1.4),(0,.3,.4),900,.1,(1,.94,.8));bk.data.spot_size=.3;hd=sph('snt',(1.6,9.2,1.35),.07,NS('sntm',(1,.94,.8),90));pr=perahukaret(2.0,9.6,pi*.96,0.);O=omt();O.o.location=(1.75,9.75,-.12);O.o.rotation_euler=(0,0,.15);pos(O)
    def upd(t):
        ombak(t,.6);w=st(t,.55,1.05);s=st(t,.15,.55);x=1.6*(1-st(t,.2,1.0))**1.;sp.rotation_euler=(V((x*-1.8,.35,.45))-sp.location).to_track_quat('-Z','Y').to_euler();sp.data.energy=650*st(t,.25,.7);bk.data.energy=900*st(t,.3,.9);u=uk(A);K=u['k'];R=u['R'];F=A.K.F;pf=.5+.5*sn(t*16);n=w*(1-st(t,W('O1')+.2,W('O1')+.7));p0=V(tanganban(A,'.R',.0,.12,-.15)['hand.R'][0]);h_=V((K[0]-R*.55,K[1]-R*1.55,K[2]-R*1.22))
        apung(A,bn,0,.35,t,0,head=(-.03,0,.25*st(t,W('O1'),W('O1')+.5)),neck=(0,0,.1),naik=.6,belo=.3*s,gembung=.75*n*pf,o=.8*n,buka=.10*n,senyum=.6*(1-n)*s,merem=kedip(1,t));P=dict(A.__dict__.get('_p',{}))
        b=.022*sn(t*1.7);zd=A.o.location.z;tb=(bn.location.z+.125-zd);q0=V(tanganban(A,'.R',tb)['hand.R'][0]);q=q0.lerp(h_,n);apung(A,bn,0,.35,t,0,head=(-.03,0,.25*st(t,W('O1'),W('O1')+.5)),neck=(0,0,.1),naik=.6,belo=.3*s,gembung=.75*n*pf,o=.8*n,buka=.10*n,senyum=.6*(1-n)*s,merem=kedip(1,t),**{'hand.R':(tuple(q),(-1,.3,-.5),(.45*n+.5*(1-n),-.2-.6*(1-n),.8*n),(.3,.9*n,-1+n)),'curl.R':.35+.4*n});k()
        if n>.05:
            up();v,nn=A.K.muka(0,F['mul']);m_=bagian(A,'head',v+V((0,-.012/A.f,0)));e=A.plt[0];g=e.matrix_world.translation.lerp(m_,n);e.matrix_world=M.Translation(g)@Euler((0,0,A.o.rotation_euler.z+pi)).to_matrix().to_4x4()@M.Scale(1.0,4)
        kam((.12,-1.45,.72),(.10,.35,.46),36,mata(A),5)
    return upd
def perahukaret(x,y,rz=0,z=0.):   # perahu karet penolong, haluan ke -y
    e=emp((x,y,z),rz);m=mat('prh',(.80,.10,.01),.45,coat=.2,noise=.08,scale=6);g=mat('prg',(.05,.05,.055),.6);P=[]
    for i in range(49):a=2*pi*i/48;c,s=cs(a),sn(a);P.append(V((.62*abs(s)**.55*(1 if s>0 else -1)*(1 if c<.2 else (1-.30*((c-.2)/.8)**2)),-1.25*c,.16+.13*max(0,c)**3)))
    vs=[];fs=[];_tabung(vs,fs,P[:-1],.175,True,20);ob('pr',vs,fs,m,e);vs=[];fs=[];_tabung(vs,fs,[p+V((.0,0,.10))+V((p.x,p.y,0)).normalized()*.145 for p in P[:-1]],.012,True,8);ob('prt',vs,fs,mat('prtl',(.85,.85,.82),.7),e);box('dsr',(0,.0,.05),(1.0,2.1,.05),g,0,par=e);box('bgk',(0,.45,.24),(1.05,.26,.06),mat('bgkm',(.30,.16,.08),.6),.01,par=e);box('mtr',(0,1.45,.35),(.22,.24,.40),g,.03,par=e);MV.append(e);return e
def selimut(A,c=(.42,.10,.10)):   # selimut melingkari bahu
    h=A;nk=h.H['neck01'];u=uk(h);vs=[];fs=[];n=44
    for j in range(12):
        v=j/11;z=nk.z+.02-(nk.z-u['hz']+.10)*v
        for i in range(n):
            a=-pi/2+.42+.10*v+(2*pi-.84-.2*v)*i/(n-1);r=.62+.38*min(1,v*3.2);rx=(u['s'].x+.085)*(r if v<.3 else 1+.10*v);ry=(.135+.05*v)*(r if v<.3 else 1.08)*1.05;ff=1+.05*sn(a*9+v*2)*min(1,v*2);vs.append(V((rx*ff*cs(a),nk.y-.01+ry*ff*sn(a),z)))
        if j:fs+=[((j-1)*n+i,(j-1)*n+i+1,j*n+i+1,j*n+i) for i in range(n-1)]
    m=mat('slm',c,.95,sheen=.5,bump=.3,bscale=60);o=h.headobj('slm',vs,fs,m,1);o.vertex_groups['head'].name='spine03';d=o.modifiers.new('S','SOLIDIFY');d.thickness=.022;d.offset=1;return o
def diperahu(k=1.):
    lautan(.9);pr=perahukaret(0,.4,0);A=arka();O=omt();pl=kalung(A);selimut(A);sph('snt',(.36,-.62,.42),.035,NS('sntm',(1,.94,.8),40));light('POINT',(.30,-.60,.62),(0,0,0),16*k,.12,(1,.84,.60));muka((-1.0,-1.8,1.4),(0,.3,.6),12,1.2,(.8,.85,1));return pr,A,O,pl
def _prh(t,A,O,pl,kA={},kO={}):
    b=.018*sn(t*1.5);A.o.location=(.0,0,0);z0=duduknaik(A,t,.36,.50,**{'hand.L':tgn(A,'.L',-.25,-.50,-.50),'hand.R':tgn(A,'.R',-.25,-.50,-.50),**kA});taruh(A,-.20,.05,.30+b,.10,z0);pl();u=uk(O);jongkok(O,t,.46,**kO);O.o.location=(.40,.55,.04+b);O.o.rotation_euler=(0,0,-.62)
@shotnya('G5')
def _():
    pr,A,O,pl=diperahu()
    def upd(t):
        ombak(t,.6);m=ngomong('O2',t);_prh(t,A,O,pl,dict(head=(-.10,0,.45),neck=(0,0,.15),naik=.3,senyum=.25,merem=kedip(1,t),look=(.2,.2)),dict(head=(.12,.04,-.14),neck=(.04,0,-.06),cemas=.75,naik=.2,senyum=.05,merem=kedip(2,t),look=(-.2,-.2),**m,**{'hand.R':tgn(O,'.R',.0,-.55,-.18,(.9,.4,-.7),(-.2,-1,0),(0,0,-1))}));kam((.0,-2.35,1.25),(.08,.3,.66),35,(0,.2,.8),5)
    return upd
@shotnya('G6')
def _():   # bisik-bisik
    pr,A,O,pl=diperahu()
    def upd(t):
        ombak(t,.6);T=W('A10b');m=omongs(t,'A10a','A10b','A10c');b=st(t,T-.2,T+.25);c=st(t,W('A10c')-.1,W('A10c')+.3);u=uk(A);K=u['k'];R=u['R'];_prh(t,A,O,pl,dict(head=(-.02+.05*b,.05*b,.28+.14*b),neck=(0,0,.10),naik=.6,senyum=.45+.45*c,belo=.2*b,merem=kedip(1,t),look=(.28,.16),**m,**{'hand.R':(tuple(V(tgn(A,'.R',-.25,-.50,-.50)[0]).lerp(V((K[0]-R*1.02,K[1]-R*1.05,K[2]-R*1.30)),b)),(-1,.3,-.5),(.30*b,-.5,.85*b),(.8,-.3,0)),'curl.R':.15}),dict(head=(.12,.04,-.14),neck=(.04,0,-.06),cemas=.6,merem=kedip(2,t),look=(-.2,-.2)));kam((-.10,-1.30,1.02),(-.10,.1,.78),40,mata(A),4)
    return upd
@shotnya('G7')
def _():   # Om menahan tangis
    pr,A,O,pl=diperahu();ar=butir(O,-1)
    def upd(t):
        ombak(t,.6);T=W('O3');m=ngomong('O3',t);s=st(t,.25,.95);n=st(t,T-.3,T+.2);_prh(t,A,O,pl,dict(head=(-.10,0,.55),neck=(0,0,.2),senyum=.6,merem=kedip(1,t),look=(.2,.2)),dict(head=(-.06+.14*s-.10*n+.05*n*abs(sn((t-T)*3)),.05,-.10),neck=(.04,0,-.04),cemas=.55+.45*s,senyum=-.15*s+.40*n,merem=max(kedip(2,t),.35*s*(1-n)),look=(-.12,-.30*s+.10*n),**m,**{'hand.R':tgn(O,'.R',.0,-.55,-.18,(.9,.4,-.7),(-.2,-1,0),(0,0,-1))}));ar((t-.8)/2.4);kam((.10,-1.10,1.06),(.32,.45,1.06),42,mata(O),4)
    return upd
# ---------- pagi di pengungsian
def tenda(x,y,rz=0,c=(.10,.22,.12),w=2.6,d=3.0,h=2.0):
    e=emp((x,y,0),rz);m=mat('tnd%.2f'%c[0],c,.75,noise=.12,scale=3,bump=.15,bscale=9);q=mat('tndd',(.28,.26,.22),.9);N=14;vs=[];fs=[]
    for j in range(9):
        for i in range(N+1):
            u=i/N*2-1;z=h*(1-abs(u)**1.15*.98);yy=d*j/8;vs.append((u*w/2*(1+.03*sn(j*1.7)),yy,z-.05*sn(pi*j/8)*(1-abs(u))+.015*sn(j*3+i)))
            if j and i:a=j*(N+1)+i;fs.append((a-N-2,a-N-1,a,a-1))
    o=ob('td',vs,fs,m,e);k=o.modifiers.new('S','SOLIDIFY');k.thickness=.015;ob('tdb',[(-w/2,d,0),(w/2,d,0),(0,d,h)],[(0,1,2)],m,e,False);cyl('tt',(0,.03,h/2),.025,h,mat('ttm',(.55,.55,.55),.4,metal=.7),par=e,N=12);[batang([(s*w/2*.55,.0,h*.52),(s*w/2*1.35,-.55,.02)],.006,.006,mat('tl2',(.8,.78,.7),.8),5,e) for s in(-1,1)];box('trp',(0,d/2,.02),(w*.92,d*.95,.03),mat('trpl',(.18,.24,.20),.7),0,par=e);return e
def posko(w='pagi',az=.5):
    langit(w,az);tanahlap('sore',0,14000);tenda(-2.2,5.2,.15);tenda(1.0,6.0,-.06,(.34,.15,.06));tenda(4.2,5.4,-.22);tenda(-5.6,6.6,.2,(.34,.15,.06));kd=mat('krds',(.46,.30,.16),.85,noise=.1,scale=4);[box('kd',(x,y,z),(.52,.40,.34),kd,.008,rot=(0,0,r_)) for x,y,z,r_ in((-.75,4.5,.17,.1),(-.20,4.6,.17,-.08),(-.50,4.52,.51,.2),(2.7,4.4,.17,.3))];jr=mat('jrg',(.70,.74,.70),.3,coat=.3);[(box('jg',(x,y,.18),(.24,.16,.34),jr,.03),cyl('jt',(x+.06,y,.38),.03,.05,mat('jgt',(.75,.08,.06),.4),N=14)) for x,y in((2.05,4.35),(2.35,4.5),(-3.6,4.7))]
    kg=mat('krg',(.62,.54,.38),.95,bump=.3,bscale=50);[sph('kr',(x,y,z),.30,kg,(1.2,.75,.50),noise=.06,seed=i) for i,(x,y,z) in enumerate(((3.2,4.3,.14),(3.75,4.4,.14),(3.45,4.35,.40)))]
    for i,(x,y,h,c) in enumerate(((-3.4,13,7.4,.7),(3.2,14,7.8,-.8),(6.8,12,7.,.6))):kelapa(x,y,h,1.15,c,i)
    hj=mat('jauhh',(.12,.18,.14),1);[sph('jh',(x,42+3*sn(x),0),6.0+1.5*sn(x*1.7),hj,(1.6,.4,.7),noise=.25,seed=int(x)) for x in range(-36,37,9)];pass
@shotnya('H1')
def _():
    posko();A=arka();k=kalung(A);selimut(A);bx=box('dk',(0,1.72,.17),(.95,.42,.34),mat('krds',(.46,.30,.16),.85),.01);muka((-1.3,-1.6,1.5),(0,1.5,.6),26,1.4,(1,.86,.70))
    def upd(t):
        z0=duduknaik(A,t,.62,.42,head=(.02,0,.35-.5*st(t,.6,1.6)),neck=(0,0,.10),senyum=.25,naik=.25,merem=max(kedip(1,t),.18),look=(.15,.0),**{'hand.L':tgn(A,'.L',-.25,-.50,-.52),'hand.R':tgn(A,'.R',-.25,-.50,-.52)});taruh(A,0,1.62,.35,0,z0);k();kam((.25,-1.35,.92),(.05,1.7,.66),34,mata(A),4)
    return upd
@shotnya('H2')
def _():
    posko();A=arka();k=kalung(A);muka((-1.1,-1.6,1.5),(0,1.3,.7),22,1.2,(1,.86,.70))
    def upd(t):
        m=mulut('A11')(t);T=W('A11')+W('D_A11')-.55;s=st(t,T-.15,T+.12);hadap(A,0,1.35,0);j=.06*max(0,sn((t-T)*7))*(t>T)*(t<T+.45);A.o.location.z+=j;pos(A,head=(-.12-.06*s,.04,.05),neck=(-.05,0,0),senyum=.85,buka=max(m,.15),naik=.6,merem=kedip(1,t+.7),**{'hand.L':tgn(A,'.L',.24+.22*s,-.22,-.6+1.35*s,(.9,.4,-.8),(.05,-.1,1),(0,-1,0)),'hand.R':tgn(A,'.R',.24+.22*s,-.22,-.6+1.35*s,(.9,.4,-.8),(-.05,-.1,1),(0,-1,0)),'curl.L':.9,'curl.R':.9});k();kam((.05,-1.15,.92),(.0,1.35,.80),37,mata(A),4)
    return upd
@shotnya('H3')
def _():   # menunggu, sendiri di tengah tenda
    posko();A=arka();k=kalung(A);muka((-1.6,-.6,2.),(0,2.2,.7),30,1.6,(1,.86,.70))
    def upd(t):
        s=st(t,.6,1.5);d=st(t,W('N5b')+1.4,W('N5b')+2.3);hadap(A,.0,2.3,.0);pos(A,head=(-.05+.25*d,0,.6*sn(t*1.4)*(1-d)),neck=(.10*d,0,.2*sn(t*1.4)*(1-d)),spine=(.05*d,0,0),senyum=.55-.85*s,cemas=.75*s,naik=.3,merem=kedip(1,t),look=(0,-.2*d),**{'hand.L':tgn(A,'.L',.26,-.12,-.86+.3*(1-s)),'hand.R':tgn(A,'.R',.26,-.12,-.86+.3*(1-s))});k();kam((.35,-2.1,1.35),(.05,2.8,.80),31,(0,2.3,.7),6)
    return upd
@shotnya('I1')
def _():   # di bawah meja
    posko('cerah',2.4);e=emp((0,.62,0));ky=wood('mjk',(.30,.14,.06),(.42,.22,.10));box('mj',(0,0,.74),(1.5,.80,.05),ky,.01,par=e);[box('mk',(a*.66,b*.33,.36),(.06,.06,.72),ky,.006,par=e) for a in(-1,1) for b in(-1,1)];A=arka();k=kalung(A);muka((.3,-1.1,.5),(0,1.2,.5),16,.9,(1,.86,.70))
    def upd(t):
        s=st(t,.1,.7);d=st(t,W('L_I1')-.7,W('L_I1')-.1);u=uk(A);jongkok(A,t,.58,spine=(.42,0,0),head=(-.30,.10,.35*sn(t*2.6)),neck=(-.12,0,.1*sn(t*2.6)),senyum=.45-.6*d,naik=.6-.3*d,cemas=.5*d,merem=kedip(1,t),look=(.3*sn(t*2.6),0),**{'hand.L':tgn(A,'.L',.18,-.55,-.10),'hand.R':tgn(A,'.R',.18,-.55,-.10)});A.o.location=(.0,1.72-.12*s,0);A.o.rotation_euler=(0,0,0);k();kam((.10,-.85,.27),(.0,1.4,.47),32,mata(A),4)
    return upd
@shotnya('I2')
def _():
    posko('cerah',2.4);tenda(.95,1.7,0.0,(.10,.22,.12),2.0,2.6,1.75);A=arka();k=kalung(A);muka((-1.1,-1.3,1.4),(-.3,1.5,.7),16,1.,(1,.86,.70))
    def upd(t):
        w=t*7;x=-.85+.18*t;hadap(A,x,1.75-.30*t,.75);jalan(A,w,.22,head=(-.02,.06,-.75+.5*sn(t*2.2)),neck=(0,0,-.2),senyum=.25,naik=.5,cemas=.2,merem=kedip(2,t),look=(.2,.0));k();kam((-.05,-1.7,.95),(-.05,1.7,.74),32,mata(A),5)
    return upd
@shotnya('I3')
def _():   # menyingkap sprei: kosong
    halaman('cerah',az=2.5);L=jemuranbesar(2.6,isi=(('sprei1',-1.65,1.35,1.40),('sprei2',-.10,1.60,1.42)),kem=0);A=arka();k=kalung(A);cahayasore((0,1.6,.7),1.)
    def upd(t):
        T=.55;o=st(t,T-.1,T+.35);d=st(t,T+.45,T+1.1);L[0](t,.3);L[1](t,.25,buka=.62*o);hadap(A,.16,2.02,pi-.55+1.05*0);hadap(A,-.05,2.05,2.35);pos(A,head=(-.05+.20*d,0,-.25),neck=(0,0,-.1),senyum=.3-.6*d,cemas=.7*d,merem=kedip(1,t),**{'hand.R':tgn(A,'.R',.18,-.62,.05,(.9,.4,-.8),(0,-.5,.8),(0,0,-1)),'curl.R':.7,'hand.L':tgn(A,'.L',.24,-.12,-.86)});k();kam((.55,-.95,.98),(.30,2.6,.82),34,(0,2.1,.8),5)
    return upd
@shotnya('I4')
def _():   # duduk sendiri di teras, senja
    langit('senja',.45);tanahlap('sore',0,16000);rumahkp(0,3.0,0,4.8,3.6,2.5,2,0);kelapa(3.6,9,7.4,1.15,.7,1);kelapa(-3.8,11,8.,1.15,-.6,2);A=arka();k=kalung(A);[setattr(o,'hide_render',True) for o in bpy.data.objects if 0];muka((-1.8,-1.4,1.6),(0,1.7,.6),62,1.4,(1,.64,.40));muka((1.6,-.4,1.8),(0,1.7,.6),12,1.,(.6,.62,1))
    def upd(t):
        T=W('N6e');d=st(t,T+.3,T+1.2);u=st(t,W('L_I4')-1.5,W('L_I4')-.6);z0=duduknaik(A,t,.52,.42,head=(.18+.12*d-.30*u,0,.06),neck=(.08-.08*u,0,0),spine=(.24,0,0),senyum=-.25+.35*u,cemas=.9-.3*u,merem=max(kedip(1,t),.25*d*(1-u)),look=(0,-.30*(1-u)),**{'hand.L':tgn(A,'.L',-.24,-.55,-.42,(1,.4,-.5),(-.6,-.8,.1),(0,0,1)),'hand.R':tgn(A,'.R',-.24,-.55,-.42,(1,.4,-.5),(-.6,-.8,.1),(0,0,1)),'curl.L':.6,'curl.R':.6});taruh(A,0,1.72,.19,0,z0);k();kam((.5,-1.55,1.02),(.05,1.9,.62),39,mata(A),4)
    return upd
# ---------- dua puluh tahun kemudian
def tuabaru(kem=1,isi=(('sprei1',-1.75,1.55,1.40),('sprei3',.0,1.55,1.42)),w='sore',az=.55,L=.35):halaman(w,L,1,az);return jemuranbesar(3.2,isi=isi,kem=kem)
@shotnya('J1')
def _():
    L=tuabaru(1,(('sprei1',-1.9,1.45,1.40),('sprei3',-.10,1.55,1.42)));G=arkag();muka((-1.6,-2.4,2.),(0,1.6,1.1),46,1.6,(1,.80,.60))
    def upd(t):
        for k in L:k(t,.5)
        d=W('L_J1');v=.52;y=lambda q:0;x=-.35;s=st(t,d-1.3,d-.6);w=min(t,d-.9)*5.0;hadap(G,.10,-.0+min(t,d-.9)*v,pi-.12);jalan(G,w,.24*(1-s),head=(-.02,0,.35*sn(t*1.1)),neck=(0,0,.1*sn(t*1.1)),merem=kedip(1,t));kam((.45,-3.0,1.42),(.10,2.6,1.02),33,(0,1.4,1.1),6)
    return upd
@shotnya('J2')
def _():   # peluit di telapak
    L=tuabaru(0);G=arkag();p=peluit(None,1.9);muka((-1.0,-1.0,2.),(0,1.2,1.2),22,1.2,(1,.80,.60))
    m=mat('tlpl',(.85,.84,.80),.7);tl=batang([V((.01*sn(i),.02*i,.0)) for i in range(2)],.002,.002,m)
    def upd(t):
        for k in L:k(t,.5)
        s=st(t,W('N7b')+1.5,W('N7b')+2.3);hadap(G,0,1.45,0);pos(G,head=(.34-.26*s,0,-.04),neck=(.12-.08*s,0,0),spine=(.05,0,0),senyum=.30-.15*s,cemas=.45+.2*s,merem=max(kedip(1,t),.16*(1-s)),look=(0,-.32*(1-s)+.02),**{'hand.R':tgn(G,'.R',-.34,-.56,-.34,(1,.4,-.6),(.55,-.80,.12),(0,.1,1)),'curl.R':.28,'hand.L':tgn(G,'.L',-.34,-.50,-.42,(1,.4,-.6),(-.55,-.80,.12),(0,.1,1)),'curl.L':.35});up();q=bagian(G,'finger3-1.R' if 'finger3-1.R' in G.rest else 'wrist.R',G.TL['finger3-1.R'] if 'finger3-1.R' in G.rest else G.H['wrist.R']);p.location=q+V((.0,.0,.035));p.rotation_euler=(0,0,.9);kam((.0,-.55,1.62),(.0,1.4,1.28),40,(0,1.25,1.25),5)
    return upd
@shotnya('J3')
def _():   # menghitung lagi, kali ini sudah besar
    L=tuabaru(1,(('sprei1',-1.9,1.45,1.40),('sprei3',-.10,1.55,1.42)));G=arkag();muka((-1.2,-1.4,2.1),(0,1.3,1.3),30,1.3,(1,.80,.60))
    def upd(t):
        for k in L:k(t,.5)
        m=mulut('D1')(t);o=1-st(t,W('L_J3')-.45,W('L_J3')+.1)*.0;hadap(G,-.10,1.40,0);pos(G,head=(.10,0,0),neck=(.04,0,0),senyum=.1,cemas=.5,merem=1,buka=m*.9,o=.2*m,**tutupmata(G,'.L',o),**tutupmata(G,'.R',o));kam((.10,-1.35,1.45),(.0,1.4,1.22),35,mata(G),4)
    return upd
@shotnya('J4')
def _():   # "Keluar dong, Pak."
    L=tuabaru(0);G=arkag();ar=butir(G,1);ar2=butir(G,-1);muka((-1.0,-.8,2.0),(0,1.3,1.4),17,1.1,(1,.80,.60))
    def upd(t):
        for k in L:k(t,.5)
        m=omongs(t,'D2','D3');T=W('D3');s=st(t,T-.5,T+.2);hadap(G,0,1.40,.10);pos(G,head=(.06-.10*s+.012*sn(t*13)*s,.05,.05),neck=(.03,0,0),senyum=-.05+.10*s,cemas=1.,naik=.15,merem=max(kedip(1,t),.14+.10*s),look=(.04,.02-.10*(1-s)),buka=m['buka']*.8,o=m['o'],**{'hand.L':tgn(G,'.L',.2,-.1,-.88),'hand.R':tgn(G,'.R',.2,-.1,-.88)});ar((t-W('D2')-.5)/2.6);ar2((t-T-.1)/2.4);kam((.03,-.30,1.52),(.0,1.4,1.42),42,mata(G),3.5)
    return upd
@shotnya('J5')
def _():   # jemuran, tidak ada siapa-siapa
    L=tuabaru(1,(('sprei1',-1.75,1.55,1.40),('sprei3',-.05,1.55,1.42)))
    def upd(t):
        for k in L:k(t,.8)
        kam((.35,-1.0,1.15),(.35,3.2,1.15),32,4.2,5)
    return upd
# ---------- puncak: yang sebenarnya terjadi
def dalamair(B,x,y,z,rz,t=0,**k):   # Bapak terendam sampai dada
    u=uk(B);B.o.location=(x,y,z-u['s'].z*B.f);B.o.rotation_euler=(0,0,rz);pos(B,**k)
def tpegang(B,q,p,kel=.55,arah=(0,-.9,-.2),tlp=(0,0,-1)):   # tangan B ke titik dunia p
    g=1 if q=='.L' else -1;up();return {'hand'+q:(tuple(li(B,p)),(g*1,.5,-.3),arah,tlp),'curl'+q:kel}
@shotnya('K1')
def _():   # Arka menghitung... dan ada tangan di ban
    lautan(1.2);A=arka();B=bapak();bn=bannya(.30,.115);k=kalung(A);muka((-.9,-1.8,1.3),(0,.4,.4),40,1.2,(.76,.84,1))
    def upd(t):
        ombak(t,.6);c=max(0,sn(t*3));apung(A,bn,.10,.45,t,0,head=(.08,0,.02),neck=(.05,0,0),senyum=.3,merem=1,buka=.4*c,**tutupmata(A,'.L'),**tutupmata(A,'.R'));k();z=bn.location.z;dalamair(B,-.52,.62,-.05+.012*sn(t*1.7),.55,t);up();dalamair(B,-.52,.62,-.05+.012*sn(t*1.7),.55,t,head=(-.10,.06,.18),neck=(-.05,0,.10),senyum=.35,cemas=.75,merem=max(kedip(2,t),.12),look=(.25,.22),**tpegang(B,'.L',V((-.20,.30,z+.13))),**tpegang(B,'.R',V((-.42,.22,z+.02)),.6));kam((-.02,-1.85,.78),(-.08,.5,.28),34,mata(B),5)
    return upd
@shotnya('K2')
def _():   # dari jauh: Bapak menahan ban di tengah arus
    lautan(1.3);A=arka();B=bapak();bn=bannya(.30,.115);k=kalung(A);muka((-1.0,-.6,2.),(0,1.6,.4),85,1.2,(.74,.82,1));T_=batang([(.75,2.25,-.6),(.70,2.2,1.5)],.05,.05,mat('tlk',(.18,.16,.15),.8))
    def upd(t):
        ombak(t,1.0);apung(A,bn,-.15,1.7,t,0,head=(.08,0,.02),neck=(.05,0,0),merem=1,senyum=.3,**tutupmata(A,'.L'),**tutupmata(A,'.R'));k();z=bn.location.z;q=dict(head=(-.05,.05,.30),neck=(0,0,.1),cemas=.9,merem=max(kedip(2,t),.15),senyum=-.1)
        dalamair(B,.42,2.0,-.02,-.75,t);dalamair(B,.42,2.0,-.02+.014*sn(t*2),-.75,t,**{**q,'head':(-.05,.05,-.10)},**tpegang(B,'.R',V((.14,1.62,z+.12))),**tpegang(B,'.L',V((.70,2.14,.34)),.8,(0,-.3,.9),(1,0,0)));kam((-.75,-1.7,1.75),(.10,2.4,.42),31,(0,1.8,.4),7)
    return upd
@shotnya('K3')
def _():   # wajah Bapak, menggigil tapi senyum
    lautan(1.1);A=arka();B=bapak();bn=bannya(.30,.115);k=kalung(A);muka((-.8,-.9,1.1),(-.1,.6,.2),19,.8,(.82,.88,1));ar=butir(B,1)
    def upd(t):
        ombak(t,.7);apung(A,bn,.42,.62,t,-.1,head=(.08,0,.02),neck=(.05,0,0),merem=1,senyum=.3,**tutupmata(A,'.L'),**tutupmata(A,'.R'));k();z=bn.location.z;s=st(t,W('L_K3')*.4,W('L_K3')*.8);g=.010*sn(t*38);dalamair(B,-.22,.55,-.06,.35,t);dalamair(B,-.22,.55,-.06+.012*sn(t*1.7),.35,t,head=(-.06+g,.06,.25+g),neck=(-.02,0,.10),senyum=.05+.60*s,cemas=1.,buka=.12*s,merem=max(kedip(2,t),.18),look=(.30,.24),**tpegang(B,'.L',V((.06,.38,z+.13))));ar(t/2.4);kam((-.02,-.95,.44),(.02,.6,.24),42,mata(B),4)
    return upd
@shotnya('K4')
def _():   # tangan di ban, dekat; peluit; Arka masih menghitung
    lautan(1.2);A=arka();B=bapak();bn=bannya(.30,.115);k=kalung(A);muka((-.6,-1.1,1.0),(0,.2,.2),20,.8,(.80,.86,1))
    def upd(t):
        ombak(t,.7);apung(A,bn,.05,.45,t,0,head=(.10,0,.0),neck=(.05,0,0),merem=1,senyum=.4,buka=.35*max(0,sn(t*3)),**tutupmata(A,'.L'),**tutupmata(A,'.R'));k();z=bn.location.z;dalamair(B,-.56,.52,-.08,.60,t);dalamair(B,-.56,.52,-.08,.60,t,head=(-.10,.05,.1),cemas=.8,senyum=.3,look=(.2,.2),merem=kedip(2,t),**tpegang(B,'.L',V((-.16,.16,z+.135)),.45),**tpegang(B,'.R',V((-.40,.10,z+.06)),.6));kam((-.22,-1.25,.62),(-.20,.4,.27),35,(-.15,.2,.2),4)
    return upd
@shotnya('K5')
def _():   # pagi hampir datang: senter di kejauhan, Bapak mendorong ban
    global PENUH
    PENUH=True;WK_['subuh']=dict(L=[(0,(.95,.50,.28)),(.05,(.70,.36,.32)),(.14,(.34,.26,.40)),(.35,(.10,.13,.28)),(1,(.03,.05,.14))],k=1.,isi=1.8,sun=(0,(1,1,1)),el=6,aw=.6,halo=.0);langit('subuh',0.);air(0);tetangga(-2.1,0);pohonbj(-2.0);cahayabulan(.7);A=arka();B=bapak();bn=bannya(.30,.115);k=kalung(A);muka((-1.0,-.6,1.8),(0,1.4,.4),26,1.2,(.80,.82,1));pr=perahukaret(1.5,10.5,.1);O=omt();O.o.location=(1.4,10.6,-.10);pos(O);sph('snt',(1.15,9.9,1.0),.10,NS('sntm',(1,.94,.8),90));l=light('SPOT',(1.15,9.8,1.0),(0,1.4,.2),1400,.1,(1,.92,.74));l.data.spot_size=.35
    def upd(t):
        ombak(t,.8);y=1.25+.18*t;apung(A,bn,.05,y+.45,t,pi*.0,head=(.08,0,.02),neck=(.05,0,0),merem=1,senyum=.35,**tutupmata(A,'.L'),**tutupmata(A,'.R'));k();z=bn.location.z;dalamair(B,-.30,y+.10,-.05,2.55,t);dalamair(B,-.30,y+.10,-.05+.014*sn(t*2),2.55,t,head=(-.05,0,.10),cemas=.8,merem=kedip(2,t),**tpegang(B,'.L',V((-.05,y+.08,z+.12)),.4,(0,-.9,-.1)),**tpegang(B,'.R',V((-.30,y+.44,z+.12)),.4,(0,-.9,-.1)));kam((-.55,-1.9,1.25),(.25,2.6,.55),31,(0,1.5,.4),7)
    return upd
@shotnya('K6')
def _():   # jemuran keemasan mulai tersingkap
    halaman('emas',.35,1,.25);L=jemuranbesar(3.2,isi=(('sprei1',-1.75,1.55,1.40),('sprei3',-.05,1.60,1.42)),kem=0);B=bapak();G=arkag();muka((-1.3,-1.4,1.8),(.2,2.6,1.1),24,1.6,(1,.80,.56))
    def upd(t):
        d=W('L_K6');o=st(t,d*.30,d*.85);L[0](t,.7);L[1](t,.4,buka=.72*o);hadap(B,.95,3.62-.25*o,-.10);pos(B,head=(-.02,.05,-.05),senyum=.85,naik=.4,merem=kedip(2,t+1),look=(-.05,-.05),**{'hand.R':tgn(B,'.R',.20,-.55,.15,(.9,.4,-.8),(0,-.4,.9),(-1,0,0)),'curl.R':.6});kam((.40,-1.0,1.20),(.62,3.2,1.10),42,(.7,3.2,1.2),5)
        G.o.location=(-20,-20,0);G.o.rotation_euler=(0,0,0)
    return upd
@shotnya('K7')
def _():   # "Ketemu!" Arka kecil lari ke Bapak
    halaman('emas',.35,1,.25);L=jemuranbesar(3.9,isi=(('sprei1',-1.75,1.45,1.40),('sprei3',.95,1.40,1.42)),kem=0);B=bapak();A=arka();muka((-1.5,-1.2,1.9),(0,2.6,.9),34,1.8,(1,.80,.56))
    def upd(t):
        d=W('L_K7');T=d-.95;u=min(1,t/T);y=.35+1.72*u;m=mulut('A12')(t);hadap(B,.62,3.05,-.30);jongkok(B,t,.50,head=(-.02,0,-.05),senyum=1.,buka=.35,naik=.5,cemas=.25,merem=kedip(2,t),look=(-.05,-.05),**{'hand.L':tgn(B,'.L',.52-.35*st(t,T-.1,T+.35),-.48,-.10,(.9,.5,-.6),(.35-.9*st(t,T-.1,T+.35),-1,.2),(-1,.3,0)),'hand.R':tgn(B,'.R',.52-.35*st(t,T-.1,T+.35),-.48,-.10,(.9,.5,-.6),(.35-.9*st(t,T-.1,T+.35),-1,.2),(-1,.3,0)),'curl.L':.15,'curl.R':.15})
        x=-.50+.86*u;hadap(A,x+.06*st(t,T,T+.3),y+.30*st(t,T,T+.3),pi-.46)
        if t<T:lari(A,t*13.5,.9)
        else:p=st(t,T,T+.3);pos(A,root=((0,0,0),(.16*p,0,0)),head=(.10,0,-.35*p),**{'hand.L':tgn(A,'.L',.10,-.80,.10,(1,.3,.2),(-.5,-1,.2),(-1,0,0)),'hand.R':tgn(A,'.R',.10,-.80,.10,(1,.3,.2),(-.5,-1,.2),(-1,0,0)),'curl.L':.3,'curl.R':.3})
        kam((.10,-1.35,1.12),(.20,2.9,.86),35,(.3,2.8,.9),5)
    return upd
@shotnya('K8')
def _():   # peluk
    halaman('emas',.35,1,.25);L=jemuranbesar(3.9,isi=(('sprei1',-1.75,1.45,1.40),('sprei3',.95,1.40,1.42)),kem=0);B=bapak();A=arka();muka((-1.2,-.5,1.7),(0,1.6,.8),20,1.2,(1,.80,.56));ar=butir(B,1)
    def upd(t):
        m=ngomong('B11',t);b=.008*sn(t*1.8);hadap(B,.10,1.86,-.10);jongkok(B,t,.40,spine=(.16,0,0),head=(.12,.20,-.10),neck=(.05,.08,-.04),senyum=.62,cemas=.55,merem=max(.92*(1-st(t,W('B11')-.4,W('B11'))),kedip(1,t)),look=(-.10,-.20),**m,**{'hand.L':tgn(B,'.L',-.42,-.62,-.12,(1,.3,-.4),(-1,-.15,-.05),(-.1,1,0)),'hand.R':tgn(B,'.R',-.20,-.66,-.30,(1,.3,-.4),(-.9,-.25,.1),(-.1,1,0)),'curl.L':.22,'curl.R':.22})
        hadap(A,-.13,1.52,pi-.12);pos(A,root=((0,0,b),(.06,0,0)),spine=(.03,0,0),head=(.04,.10,.95),neck=(0,0,.35),senyum=.85,merem=st(t,.3,.7),naik=.4,**{'hand.L':tgn(A,'.L',.0,-.75,.20,(1,.3,.2),(-.6,-1,.2),(-1,0,0)),'hand.R':tgn(A,'.R',.05,-.78,.12,(1,.3,.2),(-.6,-1,.2),(-1,0,0)),'curl.L':.3,'curl.R':.3});ar((t-.6)/2.6);kam((.10,-.60,1.12),(.0,1.7,.92),40,mata(B),4)
    return upd
@shotnya('K9')
def _():   # kembali: Arka dewasa sendiri, peluit digantung di sebelah kemeja
    L=tuabaru(1,(('sprei1',-1.9,1.45,1.40),('sprei3',-.30,1.45,1.42)),'emas',.25);G=arkag();p=peluit(None,1.6);p.location=(1.50,3.17,1.52);p.rotation_euler=(pi/2,0,0);batang([(1.50,3.18,1.56),(1.50,3.19,1.86)],.0025,.0025,mat('tlpl',(.85,.84,.80),.7),6);muka((-1.3,-1.0,2.),(.3,2.2,1.2),30,1.5,(1,.80,.56))
    def upd(t):
        for k in L:k(t,.55)
        p.rotation_euler=(pi/2+.10*sn(t*1.6),0,.12*sn(t*1.2));n=st(t,1.8,3.0);hadap(G,.62,2.15,pi-.75+1.5);pos(G,head=(-.06,.05,.30+.0*n),neck=(-.02,0,.10),senyum=.6,cemas=.4,merem=kedip(1,t),**{'hand.L':tgn(G,'.L',.24,-.06,-.88),'hand.R':tgn(G,'.R',.24,-.06,-.88)});kam((.85,-2.2,1.30),(1.06,3.1,1.12),36,(.9,2.6,1.2),5)
    return upd
