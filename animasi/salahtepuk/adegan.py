CEPAT.update(dict(A1=[(0,40)],A2=[(0,16)],B1=[(0,87)],C2=[(24,40)],D2=[(0,37)],E2=[(0,20)],E3=[(8,35)],E4=[(0,50)],F2=[(14,40)],F3=[(0,49)],G1=[(0,46)],G2=[(6,18)],H1=[(0,62)],H3=[(24,62)],I1=[(16,48)],I3=[(0,34)],I4=[(0,70)],J1=[(8,30)],K1=[(30,50)],L2=[(14,30)],M1=[(0,32)],M2=[(0,42)],Z1=[(0,31)],Z2=[(0,16)],Z4=[(0,43)]))
sh=shot;TG=1.12
_ds=open('/home/user/animasi/salaman/adegan.py').read();exec(compile('def putarkepala'+_ds.split('def putarkepala',1)[1].split('UM,UB=',1)[0],'bantus','exec'))
def dada(h,q='.R',d=0.):s=-1 if q=='.R' else 1;return h
def tepukpundak(a,pa,b,t,t0,q='.R',bq='.R',k=1.,j=.24,n=2,d=(0,0,0),f=(1,.05,-.12)):   # telapak a turun-naik di pundak b
    w=0 if t<t0 or t>t0+j*n else .5-.5*cs((t-t0)*2*pi/j);c=titik(b,'upperarm01'+bq)+V(d)+V((0,0,.095+.085*w));return raih(a,pa,q,tuple(c),f,(0,0,-1),k,.18,.10)
def dudukp(h,**k):p=dasarp(h);p.update(duduk(h,-.40,.44,.11));p['hand.L']=((.15,-.34,.80),(1,.5,-.3),(-.3,-1,-.05),(0,0,-1));p['hand.R']=((-.15,-.34,.80),(-1,.5,-.3),(.3,-1,-.05),(0,0,-1));p.update(k);return p
def lambaian(h,p,t,q='.R',v=9,k=1.,dz=0.):   # tangan diangkat tinggi, dadah lebar
    s=-1 if q=='.R' else 1;w=.10*k*sn(t*v);p['hand'+q]=((s*.36+w,-.08,h.top+.02+dz-.3*abs(w)),(s*1,.4,-.7),(w*4,-.05,1),(0,-1,0));p['curl'+q]=.08;return p
RK_=1.25   # hadap kamu (ke kanan layar, agak ke kamera)
RA=1.95    # hadap orang asing: membelakangi kamera sedikit
UK,UA=-.36,.20
def eksp(h,t,L):   # L=[(mulai,ekspresi)...]; muka asli = muka utama
    e=L[0][1]
    for a,b in L:
        if t>=a-1e-6:e=b
    h.eks(e)
# ---------- FOTO ALBUM ----------
if sh=='FT':
    dirumah();N1['full']=1;box('lt',(0,0,-.05),(8,8,.1),mat('ftl',(.42,.62,.30),.9),0);box('bg',(0,1.6,1.5),(8,.1,5),mat('ftb',(.45,.75,.95),.9),0);dunia((.9,.9,.95),.7);light('SUN',(-3,-5,5),(0,0,0),3.4,col=(1,.95,.85)).data.angle=.1;C_=cewek();bl=sph('bln',(.26,.16,1.10),.13,mat('blnm',(.95,.12,.10),.15,coat=1),(1,1,1.2));cyl('tlb',(.27,.0,.86),.003,.40,mat('pt',(1,1,1),.6),bev=0,N=6)
    def upd(t):
        taruh(C_,0,0,0);p=dasarp(C_);z=C_.H['upperleg01.L'].z;p['hand.R']=((-.22,-.17,z+.36),(-1,.4,-.6),(.1,-.2,1),(.2,-1,0));p['curl.R']=(.9,.0,.0,1.2,1.2);p['hand.L']=((.24,-.10,z+.16),(1,.4,-.6),(.0,-.4,.8),(-1,0,0));p['curl.L']=1.;putarkepala(C_,p,.0,-.02);p['head']=(p['head'][0],.10,0);C_.pose(p);C_.eks('girang');e=mata_(C_);cam((0,-1.55,e.z-.02),(0,0,e.z-.085),50)
# ---------- THUMBNAIL ----------
if sh=='TH':
    jalanan();P_=mc();A_=asing()
    def upd(t):
        taruh(P_,-.27,0,.75);taruh(A_,.20,.10,RA);q=dasarp(A_);q['spine']=(.05,0,-.60);putarkepala(A_,q,-1.62,.02);A_.pose(q);p=dasarp(P_);tepukpundak(P_,p,A_,t,-9);putarkepala(P_,p,-.45,.02);P_.pose(p);P_.eks('kaku');A_.eks('melotot');kam((-.14,-1.95,1.56),(-.01,.0,1.56),46)
# ---------- A B C: salah tepuk ----------
if sh in('A1','A2','A3','B1','C2'):
    jalanan(lalu=[('angkot',(.05,.32,.62),-1.75,-3.,4.5),('mobil',(.75,.76,.78),1.55,17.,-3.)] if sh!='B1' else [('mobil',(.62,.05,.05),-1.75,-2.,4.)]);P_=mc();A_=asing()
    M_=temen() if sh=='B1' and 0 else None
if sh=='A1':
    T1=WK.get('A1',.8)
    def upd(t):
        k=ez(t/(T1-.18));u=-1.22+(UK+1.22)*k;taruh(P_,u,0,RK_);taruh(A_,UA+.02,.06,RA);q=dasarp(A_);w=max(0,1-abs(t-T1-.14)/.12)+max(0,1-abs(t-T1-.38)/.12);q['spine']=(.05+.05*w,0,0);b=ez((t-T1-.55)/.4);putarkepala(A_,q,.10-.75*b*.9,.05);A_.pose(q)
        g=1-ez((t-T1+.42)/.25);p=jalankaki(P_,2*pi*t*2.1,.30*g) if g>.02 else dasarp(P_);tepukpundak(P_,p,A_,t,T1,k=ez((t-T1+.40)/.32));p['hand.L']=lp(p['hand.L'],((.34,-.12,1.42),(1,.4,-.6),(.2,-.1,1),(0,-1,0)),.0);putarkepala(P_,p,-.35,.0);P_.pose(p);eksp(P_,t,[(0,'girang'),(T1-.1,'girang'),(T1+.75,'datar')]);A_.eks('kaget')
        kam((-.55+.10*t,-2.95,1.52),(-.28+.12*k,.1,1.20),37)
if sh=='A2':   # nengok
    def upd(t):
        taruh(P_,UK,0,RK_);taruh(A_,UA+.02,.06,RA);k=ez((t-.05)/.38);q=dasarp(A_);q['spine']=(.05,0,-.45*k);putarkepala(A_,q,-1.55*k-.1,.02);A_.pose(q);p=dasarp(P_);tepukpundak(P_,p,A_,t,-9);putarkepala(P_,p,-.25,.02);P_.pose(p);eksp(A_,t,[(0,'kaget'),(1.12,'melotot')]);P_.eks('datar');kam((-.55,-1.75,1.62),(.10,.02,1.50),42)
if sh=='A3':
    def upd(t):
        taruh(P_,UK,0,RK_-.35);taruh(A_,UA+.02,.06,RA);q=dasarp(A_);q['spine']=(.05,0,-.45);putarkepala(A_,q,-1.6,.02);A_.pose(q);p=dasarp(P_);tepukpundak(P_,p,A_,t,-9);putarkepala(P_,p,-.80*ez((t-.15)/.3),.02);P_.pose(p);eksp(P_,t,[(0,'datar'),(.42,'kaku')]);A_.eks('kaget');kam((-.52,-1.45,1.58),(-.30,.0,1.46),42)
if sh=='B1':   # minta maaf lalu kabur
    TB=WK.get('B1',1.95)
    def upd(t):
        k=ez((t-TB-.35)/.25);u=UK-.12-max(0,t-TB-.45)*2.7;b=(.30+.26*sn(t*8.5-1.2))*ez(t/.3)*(1-k);r_=RK_-(RK_+1.35)*k;taruh(P_,u,-.02,r_);taruh(A_,UA+.10,.06,RA-3.3)
        p=jalankaki(P_,2*pi*t*2.4,.34) if k>.6 else dasarp(P_);p['spine']=(b+.14*k,0,0);p['neck']=(.1*b,0,0);p['head']=(-.35*b,0,0)
        if k<.9:s_,c_=sn(b),cs(b);z=(0,-.33-.24*s_,1.30-.30*s_);p['hand.L']=((.022,z[1],z[2]),(1,.3,-.5),(-.05,-.35,1),(-1,0,0));p['hand.R']=((-.022,z[1],z[2]),(-1,.3,-.5),(.05,-.35,1),(1,0,0));p['curl.L']=p['curl.R']=.03
        P_.pose(p);q=dasarp(A_);putarkepala(A_,q,-.10-.35*k,.03);A_.pose(q);eksp(P_,t,[(0,'datar'),(TB-.35,'takut')]);A_.eks('kaget');kam((-.30,-3.35,1.45),(-.32,.05,1.10),36)
if sh=='C2':   # tangan masih di pundak
    TC=WK.get('C2',1.2)
    def upd(t):
        taruh(P_,UK,0,RK_-.25);taruh(A_,UA+.02,.06,RA);q=dasarp(A_);q['spine']=(.05,0,-.45);k=ez((t-TC)/.3);putarkepala(A_,q,-1.45+.35*k,.02+.18*k);A_.pose(q);p=dasarp(P_);tepukpundak(P_,p,A_,t,TC,n=1,j=.30);putarkepala(P_,p,-.15-.45*(1-k),.02+.10*k);P_.pose(p);eksp(P_,t,[(0,'datar'),(TC+.35,'lirik')]);A_.eks('kaget');kam((-.22,-1.90,1.66),(.0,.02,1.44),40)
# ---------- D E F: pura-pura kenal ----------
if sh in('D1','D2','E1','E2','E3','E4','F1','F2','F3'):
    jalanan(sd=8 if sh[0]=='F' else 5,lalu=[('angkot',(.05,.32,.62),1.55,19.,-3.2),('mobil',(.85,.60,.08),-1.75,1.,4.5)]);P_=mc();A_=asing();UP,UQ=-.42,.40
    def pas(rp=1.0,ra=-1.0,du=0.):taruh(P_,UP-du,0,rp);taruh(A_,UQ+du,.04,ra)
if sh=='D1':
    def upd(t):
        pas();q=dasarp(A_);putarkepala(A_,q,.10,.02);A_.pose(q);p=dasarp(P_);k=ez((t-.55)/.5);p['spine']=(.02-.05*k,0,0)
        for h_,s in(('.R',-1),('.L',1)):p['hand'+h_]=lp(p['hand'+h_],((s*.50,-.24,1.34),(s*.5,.6,-.8),(s*.85,-.45,.35),(s*-.3,-1,.1)),k);p['curl'+h_]=lp(.4,.08,k)
        putarkepala(P_,p,-.45*(1-k)-.15,.02);P_.pose(p);eksp(P_,t,[(0,'datar'),(.62,'senyum')]);A_.eks('kaget');kam((.15,-2.35,1.52),(-.18,.0,1.28),39)
if sh=='D2':   # salaman heboh + tepuk
    def upd(t):
        pas(1.18,-1.15,-.06);n=.075*sn(t*15)*ez((t-.2)/.15);G=(.0,.0,TG+n);p=dasarp(P_);q=dasarp(A_);k=ez(t/.22);salam(P_,p,A_,q,G,k,ez((t-.12)/.15));p['spine']=(.10+.5*n,0,0);q['spine']=(.02+.6*n,0,.4*n);putarkepala(P_,p,-.20,-.03);putarkepala(A_,q,.35,.03+n*1.2);A_.pose(q);tepukpundak(P_,p,A_,t,.55,'.L','.R',k=ez((t-.25)/.25),n=4,d=(-.03,.02,-.10),f=(1,.1,-.2));P_.pose(p);P_.eks('senyum');eksp(A_,t,[(0,'kaget'),(.30,'melotot')]);kam((-.10,-2.55,1.48),(.0,.05,1.24),38)
if sh=='E1':   # mikir
    def upd(t):
        pas(1.2,-.35);e=(V(A_.eyeC[0])+V(A_.eyeC[1]))/2;q=dasarp(A_);k=ez(t/.35);q['hand.R']=lp(q['hand.R'],((-.05,e.y-.10,e.z-.225),(-1,.3,-.7),(.35,.15,.8),(.2,.9,.1)),k);q['curl.R']=(.1,.55,1.2,1.3,1.3);q['hand.L']=((-.06,-.22,1.10),(1,.5,-.5),(-1,-.1,.1),(0,1,0));putarkepala(A_,q,.10+.10*sn(t*2.5),-.06);q['head']=(q['head'][0],.14*k,q['head'][2]);A_.pose(q);p=dasarp(P_);putarkepala(P_,p,-.1);P_.pose(p);eksp(A_,t,[(0,'kaget'),(.25,'mikir')]);P_.eks('datar');kam((.25,-1.60,1.58),(.38,.0,1.43),41)
if sh=='E2':
    def upd(t):
        pas(.95,-1.05,-.02);q=dasarp(A_);s=sn(t*3.2);q['spine']=(.10,0,0);putarkepala(A_,q,.30,.10+.30*s);A_.pose(q);p=dasarp(P_);putarkepala(P_,p,-.25,.02+.10*sn(t*11));k=ez((t-.2)/.35);p['hand.R']=lp(p['hand.R'],((-.10,-.27,1.22),(-1,.4,-.5),(.55,-.2,.75),(.4,.8,0)),k);p['curl.R']=(0,1.2,1.2,1.2,1.2);P_.pose(p);eksp(A_,t,[(0,'kaget')]);eksp(P_,t,[(0,'datar'),(.95,'sok')]);kam((.05,-2.35,1.50),(-.0,.0,1.30),39)
if sh=='E3':
    def upd(t):
        pas(1.2,-.45);q=dasarp(A_);garuk(A_,q,t,ez((t-.15)/.35));putarkepala(A_,q,.22+.08*sn(t*4),.03);A_.pose(q);p=dasarp(P_);putarkepala(P_,p,-.1);P_.pose(p);eksp(A_,t,[(0,'kaget'),(.55,'maksa')]);P_.eks('datar');kam((.20,-1.70,1.60),(.36,.0,1.48),40)
if sh=='E4':   # dipeluk
    def upd(t):
        k=ez((t-.02)/.42);taruh(P_,-.17,.07,1.62);taruh(A_,.66-.51*k,-.06,-1.70);c=ez((t-.45)/.35);p=dasarp(P_);n=.5-.5*cs((t-1.0)*2*pi/.28) if t>1. else 0;p['spine']=(.03,0,0);raih(P_,p,'.R',(.29+.05*n,-.15,1.22),(-.05,1,-.12),(-1,.1,0),c,.10,.07,(-.9,-.3,-.5));raih(P_,p,'.L',(.30,.04,1.08),(.10,-1,.1),(-1,0,0),c,.12,.07);putarkepala(P_,p,-.55,.0);p['head']=(p['head'][0],-.10*k,p['head'][2]);P_.pose(p)
        q=dasarp(A_);q['spine']=(.10*k,0,0);raih(A_,q,'.R',(-.32,.12,1.18),(-.1,-1,.1),(1,0,0),k,.12,.07);raih(A_,q,'.L',(-.32,-.05,1.30),(-.1,1,.1),(1,0,0),k,.12,.07);putarkepala(A_,q,.42*k,.05);q['head']=(q['head'][0],.14*k,q['head'][2]);A_.pose(q);eksp(A_,t,[(0,'kaget'),(.35,'haru')]);eksp(P_,t,[(0,'datar'),(.95,'kaku')]);kam((-1.05,-1.95,1.60),(.0,.0,1.33),40)
if sh=='F1':   # nanya nama
    def upd(t):
        pas(1.15,-.80);k=ez((t-.20)/.35);q=dasarp(A_);q['spine']=(.14*k,0,0);raih(A_,q,'.R',(.0,-.12,1.20),(-1,-.15,.15),(0,.2,1),k,.14);q['hand.L']=lp(q['hand.L'],((.40,-.26,1.12),(.7,.6,-.7),(.6,-.75,.1),(0,.1,1)),k);q['curl.L']=.14;putarkepala(A_,q,.18+.05*sn(t*5),.06);A_.pose(q);p=dasarp(P_);putarkepala(P_,p,.05,.0);P_.pose(p);eksp(A_,t,[(0,'kaget'),(.45,'maksa')]);P_.eks('datar');kam((-.25,-2.10,1.55),(.12,.0,1.34),39)
if sh=='F2':   # masa lupa?
    TF2=WK.get('F2',.74)
    def upd(t):
        pas(.62,-1.35,.10);k=ez((t-TF2+.10)/.14);w=ez((t-TF2-.45)/.2);p=dasarp(P_);p['spine']=(-.10*k,0,.10*k);p['hand.R']=lp(p['hand.R'],((-.04,-.165,1.27),(-1,.4,-.4),(.85,-.05,.35),(0,1,0)),k);p['curl.R']=.08;p['hand.L']=lp(p['hand.L'],((.42,-.22,1.18),(.7,.6,-.7),(.8,-.5,.15),(0,.1,1)),k);p['curl.L']=.1;putarkepala(P_,p,-.35+.14*sn((t-TF2)*13)*w*0,-.06*k);p['head']=(p['head'][0],-.12*k,p['head'][2]);P_.pose(p);q=dasarp(A_);q['spine']=(-.12*k,0,0);putarkepala(A_,q,.3,.0);A_.pose(q);eksp(P_,t,[(0,'datar'),(TF2-.02,'tersinggung')]);eksp(A_,t,[(0,'kaget'),(TF2+.1,'melotot')]);kam((-.30,-1.72,1.56),(-.42,.0,1.38),40)
if sh=='F3':   # dia minta maaf
    def upd(t):
        pas(.72,-1.15,.02);b=(.42+.32*sn(t*6.04-1.2))*ez(t/.25);q=dasarp(A_);s_,c_=sn(b),cs(b);z=(0,-.33-.28*s_,1.30-.34*s_);q['spine']=(b,0,0);q['neck']=(.1*b,0,.10);q['head']=(-.45*b,0,.12);q['hand.L']=((.022,z[1],z[2]),(1,.3,-.5),(-.05,-.35,1),(-1,0,0));q['hand.R']=((-.022,z[1],z[2]),(-1,.3,-.5),(.05,-.35,1),(1,0,0));q['curl.L']=q['curl.R']=.03;A_.pose(q)
        p=dasarp(P_);p['spine']=(-.03,0,0);p['hand.R']=((.10,-.235,1.17),(-1,.3,-.7),(1,.05,.12),(0,1,0));p['hand.L']=((-.10,-.205,1.21),(1,.3,-.7),(-1,.05,.05),(0,1,0));p['curl.R']=p['curl.L']=.25;k=ez((t-.45)/.3);putarkepala(P_,p,-.55*k,-.05);P_.pose(p);A_.eks('melas');eksp(P_,t,[(0,'datar'),(.95,'sok')]);kam((-.05,-2.75,1.48),(.0,.05,1.16),38)
# ---------- G: temen asli ----------
if sh in('G1','G2'):
    jalanan(kosong=(-7,5));P_=mc();A_=asing();M_=temen()
    if sh=='G1':
        def upd(t):
            taruh(P_,.02,-.55,.95);taruh(A_,.80,-.45,-.95);taruh(M_,-.86,.55,.22);q=dasarp(M_);lambaian(M_,q,t,'.R',12,1.3);putarkepala(M_,q,.15,-.02);q['root']=((0,0,.045*abs(sn(t*9))),(0,0,.05*sn(t*9)));M_.pose(q);p=dasarp(P_);putarkepala(P_,p,.05-.9*ez((t-1.25)/.3),.0);P_.pose(p);q=dasarp(A_);putarkepala(A_,q,-.05,.02);A_.pose(q);eksp(M_,t,[(0,'datar'),(.40,'girang')]);P_.eks('datar');A_.eks('kaget');kam((-.10,-3.65,1.60),(-.06,.1,1.24),37)
    else:
        def upd(t):
            taruh(P_,.16,-.55,.0);taruh(A_,1.6,-.3,-1.2);taruh(M_,-.36,.75,.10);k=ez((t-.28)/.28);q=dasarp(M_);lambaian(M_,q,t*(1 if t<.9 else 1),'.R',12,1.3*(1-.8*ez((t-.9)/.3)));putarkepala(M_,q,.12,-.02);M_.pose(q);p=dasarp(P_);putarkepala(P_,p,-.95*(1-k)+.42*k,-.10*k);P_.pose(p);A_.pose(dasarp(A_));eksp(P_,t,[(0,'datar'),(.42,'lirik')]);eksp(M_,t,[(0,'girang'),(.95,'bingung')]);kam((-.10,-2.35,1.60),(-.08,.0,1.42),40)
# ---------- H: bakso ----------
if sh[0]=='H':
    jalanan(sd=11);GR=gerobak(.98,1.0,-.12);MB=mejabakso(-.15,-.05);[bangku(u,.42) for u in(-.55,.22)];P_=mc();A_=asing();L_=penjual();MB.parent.location=W(-.15,-.05);mk1=mangkok(MB,(-.36,-.10,0));mk2=mangkok(MB,(.36,-.10,0));SL=seledri(MB,(-.10,-.06,0),s=1.12);SD_=[emp() for _ in range(2)];kr_=mat('krom',(.80,.81,.83),.14,metal=1);[(cyl('sd',(0,0,.05),.004,.13,kr_,par=e),sph('sd2',(0,0,-.03),.017,kr_,(1,.35,1.4),par=e)) for e in SD_]
    def pegsendok(h,e,mk,w):
        up();g=lambda n:(h.o.matrix_world@h.pm[n+'.R']).translation;s_=(g('finger2-3')+g('finger3-3'))/2;d=(V(mk)-s_).normalized();e.location=s_+d*.06;e.rotation_mode='QUATERNION';e.rotation_quaternion=(-d).to_track_quat('Z','Y')
    def makan(h,t,ph=0.,sd=None,uk=0,k=1.):
        w=(.5-.5*cs(t*2*pi/.95+ph))*k;a=dudukp(h);a['spine']=(.12,0,0);a['hand.L']=((.13,-.36,.90),(1,.5,-.4),(-.6,-.8,0),(0,0,-1));a['curl.L']=.3;a['hand.R']=lp(((-.10,-.36,.96),(-1,.4,-.4),(.5,-.8,-.1),(.3,0,-1)),((-.115,-.255,1.06),(-1,.4,-.5),(.80,.12,.22),(.2,.5,-.8)),w);a['curl.R']=.75;return a,w
    def jual(t):taruh(L_,.98,1.55,-.12);p=dasarp(L_);p['hand.R']=((-.12,-.42,1.12+.03*sn(t*7)),(-1,.4,-.5),(.4,-.9,.0),(0,0,-1));p['curl.R']=.7;putarkepala(L_,p,.35,.05);L_.pose(p);L_.eks('kaget')
    def dud():taruh(P_,-.55,.42,0);taruh(A_,.22,.42,0)
if sh=='H1':
    def upd(t):
        dud();jual(t);p,w=makan(P_,t);putarkepala(P_,p,.10,.10-.06*w);P_.pose(p);pegsendok(P_,SD_[0],P_.o.matrix_world@V((0,-.2,1.10)),w);q,w=makan(A_,t,1.8);putarkepala(A_,q,-.45,.06);A_.pose(q);pegsendok(A_,SD_[1],A_.o.matrix_world@V((0,-.2,1.10)),w);eksp(P_,t,[(0,'datar'),(1.15,'girang')]);A_.eks('kaget');SL.location=(-.10,-.06,0);kam((-.10,-3.3,1.58),(.12,.3,1.14),36)
if sh=='H2':
    def upd(t):
        dud();jual(t);p=dudukp(P_);p['hand.R']=((-.16,-.33,.80),(-1,.5,-.3),(.1,-1,0),(0,0,-1));P_.pose(p);A_.pose(dudukp(A_));P_.eks('datar');A_.eks('kaget');[setattr(e,'location',(0,0,-9)) for e in SD_];SL.location=(-.10,-.06,0);kam((-.42,-.80,1.42),(-.37,-.08,.80),38)
if sh=='H3':   # seledri digeser jauh-jauh, jari goyang
    T3=WK.get('H3',1.5)
    def upd(t):
        dud();jual(t);[setattr(e,'location',(0,0,-9)) for e in SD_];k=ez((t-T3+.05)/.55);a=ez((t-T3+.55)/.40);SL.location=(-.10+.60*k,-.06-.02*k,0);G=W(-.15,-.05,.75)+V((0,0,0));u=-.15+SL.location.x;q=dudukp(A_);q['spine']=(.12,0,-.25*a*(1-k));raih(A_,q,'.R',(u+.065,-.13,.83),(-.55,-.75,.05),(-1,.3,0),a,.45,.09)
        w=.045*sn(t*15);f=ez((t-.25)/.3);q['hand.L']=lp(q['hand.L'],((.30+w,-.33,1.13),(1,.4,-.7),(w*3,-.15,1),(0,-1,0)),f);q['curl.L']=(.9,.0,1.3,1.3,1.3);putarkepala(A_,q,-.60+.12*sn(t*7),.02);A_.pose(q);p=dudukp(P_);putarkepala(P_,p,.30+.15*k,.12);P_.pose(p);eksp(A_,t,[(0,'kaget'),(.5,'senyum')]);eksp(P_,t,[(0,'datar'),(T3+.15,'kaku')]);kam((-.17,-2.25,1.48),(-.14,.2,1.08),36)
if sh=='H4':
    def upd(t):
        dud();jual(t);[setattr(e,'location',(0,0,-9)) for e in SD_];SL.location=(.02,-.17,0);p=dudukp(P_);k=ez((t-.45)/.6);p['spine']=(.10+.08*k,0,.10*k);putarkepala(P_,p,.32,.20);p['head']=(p['head'][0],.12*k,p['head'][2]);P_.pose(p);q=dudukp(A_);putarkepala(A_,q,.4,0);A_.pose(q);A_.eks('kaget');eksp(P_,t,[(0,'datar'),(.40,'sedih')]);kam((-.30,-1.42,1.26),(-.40,.25,1.10),42)
# ---------- I: ibunya ----------
if sh[0]=='I':
    halaman();dirumah();P_=mc();I_=ibunya();A_=asing()
if sh=='I1':
    def upd(t):
        taruh(I_,.42,-.42,-1.15);taruh(P_,-.42,-.72,1.42);taruh(A_,-.95,.40,.45);u=ez((t-1.00)/.45)*(1-ez((t-2.05)/.4));G=(.0,-.74,1.02+.12*u);p=dasarp(I_);v=kelokal(I_,G);p['hand.R']=lp(p['hand.R'],(v+V((0,.10,0)),(-1,.4,-.7),(-.1,-1,-.12),(.35,0,-1)),ez((t-.45)/.4));p['curl.R']=.18;putarkepala(I_,p,-.05,.10);p['spine']=(.06,0,0);I_.pose(p)
        p=dasarp(P_);v=kelokal(P_,G);b=.92*u;p['spine']=(b,0,0);p['root']=((0,.13*u,-.01*u),(.12*u,0,0));p['neck']=(.10*u,0,0);p['head']=(.10*u,0,0);p['hand.R']=lp(p['hand.R'],(v+V((-.02,.14,-.035)),(-.25,.4,-1),(0,-1,.18),(0,0,1)),ez((t-.6)/.35));p['curl.R']=.45;P_.pose(p);q=dasarp(A_);raih(A_,q,'.R',(-.70,-.10,1.22),(.8,-.6,.0),(0,0,1),ez((t-.1)/.35)*(1-ez((t-1.6)/.4)),.12);putarkepala(A_,q,.15,0);A_.pose(q);P_.eks('datar');I_.eks('lirik');eksp(A_,t,[(0,'kaget'),(.3,'senyum')]);kam((-.25,-3.45,1.45),(-.20,-.25,1.10),37)
if sh=='I2':   # ibu nggak enak
    def upd(t):
        taruh(I_,.22,-.50,-.18);taruh(P_,-.62,-.62,1.3);taruh(A_,.98,.40,-.6);p=dasarp(I_);p['hand.L']=((.10,-.20,1.00),(1,.5,-.5),(-1,-.2,0),(0,1,0));p['hand.R']=((-.10,-.21,.98),(-1,.5,-.5),(1,-.2,0),(0,1,0));k=ez((t-.35)/.3);putarkepala(I_,p,-.18+.15*k,.02);p['head']=(p['head'][0],.12*k,p['head'][2]);I_.pose(p);q=dasarp(P_);putarkepala(P_,q,-.3);P_.pose(q);A_.pose(dasarp(A_));P_.eks('datar');A_.eks('kaget');eksp(I_,t,[(0,'lirik'),(.62,'mikir')]);e=I_.eyeC[0].z;kam((.12,-1.95,e+.05),(.20,-.5,e-.07),42)
if sh=='I3':   # cubit pipi
    T3=WK.get('I3',.26)
    def upd(t):
        taruh(I_,.20,-.60,-1.10);taruh(P_,-.24,-.62,.80);taruh(A_,1.05,.45,-.6);k=ez((t-T3+.18)/.25);w=.022*sn((t-T3)*17)*(t>T3);p=dasarp(P_);putarkepala(P_,p,-.20+w*4,.0);p['head']=(p['head'][0],.12*k+w*5,p['head'][2]);P_.pose(p);up();e=(V(P_.eyeC[0])+V(P_.eyeC[1]))/2;q=dasarp(I_)
        for h_,s,c in(('.L',1,.62),):x=Wi(kepala(P_,(-s*.074,e.y+.030,e.z-.066)));raih(I_,q,h_,tuple(x+V((.0,-.012,0))),(-.80,.25,.45),(0,1,.1),k,(.5,.55,.8,1.,1.1),.10)
        raih(I_,q,'.R',(-.02,-.52,1.12),(-.9,-.1,.1),(-.3,-.2,-.8),k,.3,.08);putarkepala(I_,q,.36,-.06);q['spine']=(.08,0,0);I_.pose(q);A_.pose(dasarp(A_));eksp(I_,t,[(0,'lirik'),(T3-.05,'girang')]);eksp(P_,t,[(0,'datar'),(T3,'kaku')]);A_.eks('kaget');kam((-.10,-2.35,1.52),(.02,-.58,1.34),40)
if sh=='I4':   # dimarahin
    T4=WK.get('I4',.63)
    def upd(t):
        taruh(I_,.42,-.45,-.80);taruh(P_,-.42,-.62,.78);taruh(A_,-1.15,.55,.5);k=ez((t-T4+.12)/.18);w=.5-.5*cs((t-T4)*2*pi/.42);q=dasarp(I_);q['spine']=(.14*k+.03*w*k,0,0);z=1.32+.10*w;q['hand.R']=lp(q['hand.R'],((-.10,-.42,z),(-1,.4,-.7),(.05,-1,.35-.5*w),(1,0,0)),k);q['curl.R']=(.9,.0,1.4,1.4,1.4);q['hand.L']=lp(q['hand.L'],((.27,-.05,1.0),(1,.7,-.1),(-.75,-.4,-.3),(0,0,-1)),k);q['curl.L']=.6;putarkepala(I_,q,.12,.04+.05*w*k);I_.pose(q)
        p=dasarp(P_);p['spine']=(.10*k,0,0);p['hand.L']=((.05,-.19,.92),(1,.5,-.5),(-.7,-.3,-.5),(0,1,0));p['hand.R']=((-.04,-.20,.93),(-1,.5,-.5),(.7,-.3,-.5),(0,1,0));putarkepala(P_,p,-.30,.10*k);P_.pose(p);r_=dasarp(A_);r_['hand.L']=((.10,-.20,1.0),(1,.5,-.5),(-1,-.2,0),(0,1,0));putarkepala(A_,r_,.1,.05);A_.pose(r_);eksp(I_,t,[(0,'lirik'),(T4-.03,'marah')]);eksp(P_,t,[(0,'datar'),(T4+.05,'takut')]);eksp(A_,t,[(0,'kaget'),(T4+.5,'melas')]);kam((-.10,-3.15,1.50),(-.08,-.35,1.14),37)
# ---------- J K L: rumah ----------
if sh=='J1':
    ruangtamu(1);sofa(1.62,1.45);P_=mc();I_=ibunya();A_=asing();AL_=album();mejatamu(1.62,.78)
    def upd(t):
        for h,u,r in((A_,.98,.32),(I_,1.62,0),(P_,2.26,-.32)):taruh(h,u,1.30,r)
        k=ez((t-.45)/.45);q=dudukp(I_);q['spine']=(.10,0,0);G=V((1.62,.86,.80));raih(I_,q,'.L',(1.90,.84,.74),(-.35,-.9,.0),(-.6,0,.5),1,.35,.09);raih(I_,q,'.R',(1.36,.84,.74),(.35,-.9,.0),(.6,0,.5),1,.35,.09);putarkepala(I_,q,-.0+.35*ez((t-.9)/.3),.22);I_.pose(q);I_.eks('lirik');p=dudukp(P_);p['spine']=(.10,0,.12);putarkepala(P_,p,-.45,.20);P_.pose(p);r_=dudukp(A_);r_['spine']=(.10,0,-.12);putarkepala(A_,r_,.45,.20);A_.pose(r_);P_.eks('datar');A_.eks('kaget');AL_.location=(1.63,.74,.72);AL_.rotation_euler=(.42,0,0);AL_.scale=(.35+.65*k,1,1);kam((1.62,-1.45,1.78),(1.62,1.05,.98),35)
if sh=='J2':
    ruangtamu(1);sofa(1.62,1.45);I_=ibunya();AL_=album();mejatamu(1.62,.80);T2=WK.get('J2',.8)
    def upd(t):
        taruh(I_,1.62,1.36,0);q=dudukp(I_);q['spine']=(.10,0,0);AL_.location=(1.60,.84,.80);AL_.rotation_euler=(.55,0,0);n=.012*abs(sn((t-T2)*9))*(T2<t<T2+.7);k=ez((t-T2+.38)/.32);up();X_=Wi(AL_.matrix_world@V((.185,-.035,.030+n)));raih(I_,q,'.R',(1.38,.95,.84),(.45,-.8,.1),(.6,0,.5),1,.35,.09);raih(I_,q,'.L',tuple(X_.lerp(V((2.10,.92,1.0)),1-k)),(-.95,-.10,-.22),(0,.35,-1),1,(.9,.0,1.35,1.35,1.35),.165);putarkepala(I_,q,.05,.24);I_.pose(q);I_.eks('lirik');kam((1.66,.02,1.42),(1.655,.86,.865),41)
if sh=='J3':   # foto disandingkan dengan muka kamu
    ruangtamu(1);P_=mc();AF=emp();MV.append(AF);T3=WK.get('J3',.7);_ft=bingkaifoto(AF,.30,.42,RD+'foto_cewek.png');[bpy.data.objects.remove(o) for o in list(_ft.children) if o.name.startswith('pita')];A_=None
    def upd(t):
        taruh(P_,1.86,1.15,-.05);k=ez(t/.30);p=dasarp(P_);G=V((1.39,.98,1.50-.5*(1-k)));AF.location=W(*G);AF.rotation_euler=(0,.03*sn(t*3),.10);raih(P_,p,'.R',(1.44,.97,1.27-.5*(1-k)),(-.35,-.35,.85),(0,-1,0) if 0 else (-.2,1,.2),1,.55,.09);a=ez((t-.35)/.25);b=ez((t-T3-.35)/.25);putarkepala(P_,p,-.55*a*(1-b),.02);P_.pose(p);eksp(P_,t,[(0,'datar'),(T3+.40,'kaku')]);kam((1.62,-.62,1.55),(1.62,1.1,1.47),42)
if sh=='K1':   # garis tinggi badan
    ruangtamu(0);P_=mc();A_=asing();I_=ibunya();TK=WK.get('K1',1.56);YD=1.985;hk=mat('spd',(.05,.08,.35),.6);hm=mat('spm',(.80,.04,.04),.6);UK_=1.62
    CK=UK_-.47;ZG=P_.top+.040
    for z,x_ in((.98,'5 TAHUN'),(1.19,'8 TAHUN'),(1.40,'12 TAHUN')):box('gr',(CK,YD,z),(.42,.006,.016),hk,0);teks(x_,(CK,YD-.006,z+.062),.092,hk)
    teks('TINGGI KAMU',(CK+.02,YD-.006,ZG+.30),.105,hk);GB=box('grb',(0,YD,ZG),(.90,.006,.022),hm,0);TB_=teks('BARUSAN',(CK,YD-.006,ZG+.075),.105,hm);PN=cyl('spdl',(0,0,0),.011,.14,hm,par=None);MV.append(PN)
    def upd(t):
        taruh(P_,UK_,1.80,0);taruh(A_,UK_+.66,1.50,-.75);taruh(I_,UK_-1.15,1.42,.62);p=dasarp(P_);p['root']=((0,0,.0),(0,0,0));putarkepala(P_,p,0,-.02);P_.pose(p);k=ez((t-TK+.35)/.35);s_=ez((t-TK-.05)/.55);z=ZG;u=UK_+.20-.38*s_;q=dasarp(A_);raih(A_,q,'.R',(u+.10,1.86,z+.03),(-.75,.6,.05),(0,.2,-1),k,.75,.09);putarkepala(A_,q,-.15,-.10);A_.pose(q);PN.location=ujungjari(A_) if k>.3 else W(0,0,-5);PN.rotation_euler=(-1.0,-.35,0);i=dasarp(I_);i['hand.L']=((.10,-.20,1.00),(1,.5,-.5),(-1,-.2,0),(0,1,0));i['hand.R']=((-.10,-.21,.98),(-1,.5,-.5),(1,-.2,0),(0,1,0));putarkepala(I_,i,.10,-.02);I_.pose(i);GB.scale.x=max(.001,s_);GB.location.x=UK_+.20-.45*s_;TB_.scale=(ez((t-TK-.55)/.15)+.0001,)*3;I_.eks('lirik');A_.eks('kaget');eksp(P_,t,[(0,'datar'),(TK+.75,'lirik')]);kam((UK_-.08,-1.35,1.45),(UK_-.08,1.8,1.40),42)
if sh in('L1','L2'):
    ruangtamu(1 if sh=='L2' else 0)
if sh=='L1':
    P_=mc();I_=ibunya();Y_=ayahnya();T_=tantenya();US=1.66;KT=emp((US,1.90,2.62));[ketupat(KT,(x,0,-.02*abs(x)),1.) for x in(-1.25,-.80,.80,1.25)];t_=teks('SELAMAT LEBARAN',(US,1.965,2.10),.235,mat('lbr',(.03,.36,.12),.5));t_.data.extrude=.008
    def upd(t):
        for h,u,v,r in((T_,US-.80,1.44,.14),(I_,US-.30,1.36,.06),(P_,US+.17,1.20,.0),(Y_,US+.66,1.44,-.12)):taruh(h,u,v,r)
        for h in(T_,I_,Y_):p=dasarp(h);p['hand.L']=((.09,-.20,1.00),(1,.5,-.5),(-1,-.2,0),(0,1,0));p['hand.R']=((-.09,-.21,.98),(-1,.5,-.5),(1,-.2,0),(0,1,0));putarkepala(h,p,.0,-.01);h.pose(p)
        p=dasarp(P_);k=ez((t-.75)/.3);p['hand.R']=lp(p['hand.R'],((-.20,-.27,1.36),(-1,.4,-.7),(.1,-.15,1),(0,-1,0)),k);p['curl.R']=(1.1,.0,.0,1.35,1.35);putarkepala(P_,p,0,-.02);p['head']=(p['head'][0],.10*k,0);P_.pose(p);T_.eks('lirik');Y_.eks('kaget');eksp(I_,t,[(0,'lirik'),(.85,'girang')]);eksp(P_,t,[(0,'datar'),(.85,'girang')]);kam((US-.08,-1.95,1.50),(US-.06,1.4,1.33),34)
if sh=='L2':   # anak aslinya motoin
    A_=asing();HPE=hape(.9)
    def upd(t):
        taruh(A_,1.55,.95,.0);e=A_.eyeC[0].z;q=dasarp(A_);k=ez((t-.98)/.30);z=e-.10-.22*k
        for h_,s in(('.R',-1),('.L',1)):q['hand'+h_]=((s*.105,-.37+.05*k,z-.02),(s*.8,.4,-.7),(-s*.25,-.1,.9),(-s*.9,.35,0));q['curl'+h_]=(.4,.7,.9,1.,1.)
        putarkepala(A_,q,.0,.04+.16*k);q['head']=(q['head'][0],.10*k,0);A_.pose(q);up();HPE.location=A_.o.matrix_world@V((0,-.43+.05*k,z+.03));HPE.rotation_euler=(0,pi/2,0);eksp(A_,t,[(0,'kaget'),(1.05,'melas')]);kam((1.50,-.95,1.60),(1.55,.95,1.40),40)
# ---------- M Z: temen asli masih nunggu, lalu giliran kamu ----------
def nungguin(t,k=.55,v=4.2):
    q=dasarp(M_);lambaian(M_,q,t,'.R',v,k,-.06);putarkepala(M_,q,.05,.06);q['spine']=(.09,0,0);M_.pose(q);up();c=kepala(M_,(0,float(M_.headP[:,1].mean())+.0,M_.top+.004));BR_[0].location=c;BR_[0].rotation_euler=(0,0,M_.uv[2]+TP['r']+.25);BR_[1].rotation_euler=(.12*(sn(t*9)>.3),0,.9*(1 if sn(t*3.1)>.2 else -.6))
if sh[0] in 'MZ':
    jalanan(sd=5,sore=1 if sh[0]=='M' else 0,orang=0 if sh[0]=='M' else 1,kosong=(-9,9) if sh[0]=='M' else (-4,4));M_=temen();BR_=burung()
if sh=='M1':
    def upd(t):taruh(M_,.0,.25,.12);nungguin(t);eksp(M_,t,[(0,'datar')]);kam((.35,-4.3,1.35),(-.02,.2,1.22),34)
if sh=='M2':
    def upd(t):taruh(M_,.0,.25,.12);nungguin(t,.4,3.4);eksp(M_,t,[(0,'datar'),(.55,'lesu')]);e=M_.top;kam((-.20,-1.45,1.62),(-.03,.2,e-.02),40)
if sh[0]=='Z':
    P_=mc();S_=istri();UZ=.10
    def belakang(t):taruh(M_,-1.02,1.02,.35);nungguin(t,.5,3.6);M_.eks('datar')
if sh=='Z1':
    def upd(t):
        belakang(t);k=min(t,.72)/.72;u=UZ-.55*(1-k);taruh(P_,u,-.05,.55);g=1-ez((t-.60)/.14);p=jalankaki(P_,2*pi*t*1.7,.24*g) if g>.02 else dasarp(P_);w=max(0,1-abs(t-.90)/.12)+max(0,1-abs(t-1.14)/.12);p['spine']=(.03+.05*w,0,0);putarkepala(P_,p,-.05,.0);P_.pose(p);taruh(S_,(u if t<.72 else UZ)-.50,.10,1.30);q=jalankaki(S_,2*pi*t*1.8,.20*g) if g>.02 else dasarp(S_);tepukpundak(S_,q,P_,t,.78,d=(.045,0,-.02),k=ez((t-.42)/.30));putarkepala(S_,q,-.25,.0);S_.pose(q);P_.eks('datar');S_.eks('senyum');kam((.18,-2.75,1.52),(-.06,.0,1.25),38)
if sh in('Z2','Z3'):
    def upd(t):
        belakang(t);taruh(P_,UZ+.06,-.05,-.75);taruh(S_,UZ-.62-(.22 if sh=='Z3' else 0),.12,.95);k=ez((t-.42)/.35) if sh=='Z2' else 1;n=ez(t/.30) if sh=='Z2' else 1;q=dasarp(S_)
        for h_,s in(('.R',-1),('.L',1)):q['hand'+h_]=lp(q['hand'+h_],((s*.48,-.24,1.30),(s*.5,.6,-.8),(s*.85,-.45,.35),(s*-.3,-1,.1)),k);q['curl'+h_]=lp(.4,.08,k)
        putarkepala(S_,q,-.15,-.02);q['head']=(q['head'][0],.10*k,q['head'][2]);S_.pose(q);p=dasarp(P_)
        if sh=='Z2':putarkepala(P_,p,1.0*(1-n)-.10*n,.02);P_.pose(p);P_.eks('datar');eksp(S_,t,[(0,'senyum'),(.62,'girang')]);kam((-.12,-2.45,1.55),(-.20,.0,1.32),38)
        else:
            e=(V(P_.eyeC[0])+V(P_.eyeC[1]))/2;p['hand.R']=lp(p['hand.R'],((-.05,e.y-.10,e.z-.225),(-1,.3,-.7),(.35,.15,.8),(.2,.9,.1)),ez((t-.10)/.35));p['curl.R']=(.1,.55,1.2,1.3,1.3);putarkepala(P_,p,.42,-.04);p['head']=(p['head'][0],.12*ez((t-.2)/.3),p['head'][2]);P_.pose(p);S_.eks('girang');eksp(P_,t,[(0,'datar'),(.28,'mikir')]);kam((.02,-1.55,1.58),(.13,-.05,1.45),41)
if sh=='Z4':
    def upd(t):
        belakang(t);k=ez((t-.12)/.42);taruh(P_,.33-.10*k,.0,-1.48);taruh(S_,-.42+.33*k,.08,1.48);c=ez((t-.42)/.3);q=dasarp(S_);n=.5-.5*cs((t-.95)*2*pi/.28) if .95<t<1.52 else 0;raih(S_,q,'.R',(.36+.05*n,-.04,1.24),(-.05,1,-.05),(-1,.1,0),k,.10,.07,(-.9,-.3,-.5));raih(S_,q,'.L',(.36,.14,1.12),(.1,-1,.1),(-1,0,0),k,.12,.07);q['spine']=(.10*k,0,0);putarkepala(S_,q,-.55*k,.0);S_.pose(q);p=dasarp(P_);p['spine']=(.02,0,0);raih(P_,p,'.L',(-.20,-.04,1.12),(-.1,.9,.1),(1,0,0),c,.12,.07);raih(P_,p,'.R',(-.20,.14,1.05),(-.1,-1,.1),(1,0,0),c,.12,.07);putarkepala(P_,p,.72,.02);P_.pose(p);S_.eks('girang');eksp(P_,t,[(0,'mikir'),(.55,'kaku')]);kam((-.05,-2.75,1.55),(-.10,.05,1.30),38)
