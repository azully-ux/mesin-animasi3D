"""Adegan Balon Pulang, dari mata anak (tinggi 1,2 m). Badut diam; geraknya cuma kepala dan posisi."""
DU=WK.get('_d',{}).get(shot,5.);EVS=.0;W_=lambda k,d=1.:WK.get(k,d);EZ=lambda a,b,t:ez(max(0,min(1,(t-a)/(b-a))))
fk=lambda c,t,k=1.:V(c)+V((nz.noise(V((t*.7,1,0))),nz.noise(V((t*.7,5,0))),nz.noise(V((t*.7,9,0)))))*.010*k   # tangan & napas
MJ=lambda A,B,u:V(A).lerp(V(B),u)
def melayang(b,p,t,sag=.05,k=1.,x=.05,y=.12,z=.80):b.e.location=V(p)+V((x+.035*k*sn(t*1.1),y+.03*k*sn(t*.8+1),z+.02*k*sn(t*1.6)));b.e.rotation_euler=(.06*sn(t*.9),.08*k*sn(t*1.1+.4),.3*sn(t*.35));b.tali(p,sag)
def jalan(P,b,x,y,z,t,w=1.62,rz=0,hx=.062,hy=.38,hz=-.165,amp=1.,lens=27,ty=5.,tz=-.05,tx=0.,balonz=.60,by=.42,bx=.0):   # POV berjalan ke +Y sambil pegang balon
    a=t*2*pi*w/2;bz=.020*amp*abs(sn(a))-.012*amp;bx_=.016*amp*sn(a);c=V((x+bx_,y,z+bz));pindah(P,x,y,z+bz*.6,pi)
    h=(x+hx+.012*sn(a+.6),y+hy+.02*sn(a),z+hz+bz*1.4);diri(P,spine=(.04,0,.03*sn(a)),**pegangtali(P,h,'.R'),**{'hand.L':((.21,.0+.16*sn(a),.62),(.4,1,0)),'curl.L':.4});p=kepal(P);melayang(b,p,t,.05,1.,bx,by,balonz);cam(c,(x+tx+bx_*.4,y+ty,z+tz+bz*.3),lens,None)
    # ekor tali di bawah kepalan
if nama[0]=='X' and nama in('X','X2'):
    box('lt',(0,0,-.03),(8,8,.06),mat('a',(.10,.10,.10),.8),0);box('dn',(0,2.6,2),(8,.1,5),mat('b',(.05,.055,.06),.9),0);dunia((.3,.34,.42),.12);light('AREA',(-1.2,-1.6,3.2),(0,0,1.6),70,.7,(1,.80,.58));light('AREA',(1.8,.9,2.6),(0,0,1.5),45,.6,(.5,.7,1))
    if shot=='X2':A=anak();b=Balon();A.o.scale=(.86,)*3
    else:A=badut()
    def upd(t):
        A.o.rotation_euler=(0,0,0 if t<1.5 else .8 if t<2.5 else pi)
        if shot=='X2':diri(A);c=mata_(A);b.e.location=(.4,0,1.6);b.tali((.3,-.1,.9))
        else:berdiri(A,t);c=(A.o.matrix_world@A.pm['head']@A.rest['head'].inverted()@A.C0)
        if t<.9 or t>1.9:cam((0,-5.2,1.25),(0,0,1.10),42)
        else:cam((0,c.y-1.25,c.z-.12),c-V((0,0,.10)),45)
elif shot in('A1','A3'):
    G=pasar(sd=0 if shot=='A1' else 3);P=POV(1.2,0,0,pi);EVS=.12;gl=emp();N_=mat('gula',(.80,.36,.48),.95,sheen=.8,bump=1.,bscale=40);sph('gu',(0,0,.125),.058,N_,(1,1,1.18),par=gl,noise=.30,seed=3);cyl('gt',(0,0,-.02),.006,.32,mat('gtk',(.75,.68,.52),.7),par=gl,bev=0)
    def upd(t):
        G['bg'](t);G['km'](t);G['kk'](t);[w(t) for w in G['w']];y=(-1.6+.62*t) if shot=='A1' else (2.6+.75*t);a=t*2*pi*.8;bz=.016*abs(sn(a));x=.10 if shot=='A1' else -.35;pan=.0 if shot=='A1' else 1.1*sn(min(1,t/DU)*pi)*.0
        pindah(P,x,y,1.2+bz,pi);h=(x-.075+.01*sn(a),y+.38,1.0+bz*1.5);diri(P,**pegangtali(P,h,'.L'),**{'hand.R':((-.21,.0,.62),(-.4,1,0))});k=kepal(P,'.L');gl.location=k+V((0,0,.10));gl.rotation_euler=(-.10,.10+.03*sn(a),0)
        u=EZ(0,DU,t);cam((x+.013*sn(a),y,1.2+bz),(x+.25+(.5*sn(t*.7) if shot=='A3' else .25*u),y+5,1.42+.34*u*(shot=='A1')),25,None)
elif shot=='A2':   # abang komidi putar: dadah, senyumnya kelamaan
    tanahpasar();km=komidi(0,3.6,2.5);bg=bianglala(5.0,24);langitmalam(1.,cerah=1);dunia((.42,.36,.46),.42);EVS=.25;talilampu((-3,1.2,3.4),(3,1.2,3.4),.4,15,1);light('AREA',(-1.0,-1.0,2.6),(0,.3,1.4),95,.6,(1,.80,.58));light('AREA',(0,3.6,2.5),(0,0,.8),150,2.2,(1,.66,.36));Ab=tm1() if 0 else tm2();Ab.o.location=(.12,.55,0);cekung(Ab,.62,1.2);kp_=Kembang(-5,62,30,.9,(1,.62,.20),7);b_=[kp_,Warga('tw2',-1.55,1.15,.5),Warga('bocahp',-1.15,.95,2.6,.86,'dadah'),Warga('tm3',1.75,1.3,-.4,1.,'ngobrol'),Warga('bocah',1.30,1.05,2.9,.86),Warga('tw4',-3.4,7.,2.4),Warga('tw3',3.6,7.2,-2.,1.,'ngobrol'),Warga('tm0',2.9,7.6,.8),Warga('bocahk',-2.9,7.4,-1,.86,'dadah'),Pejalan('tm1',-6,8.6,pi/2,1.,.8),Pejalan('tw3',5.5,9.3,-pi/2,1.,.75)]
    for yy in(-.4,1.6):talilampu((-3,yy+.6,3.1),(3,yy+.2,3.1),.4,17,None,.045,5)
    def upd(t):
        km(t);bg(t);[w(t) for w in b_];k=EZ(.2,.9,t);stop=EZ(DU-2.3,DU-1.6,t);s=k*(1-stop*.0);g=sn(t*7.5)*(1-stop)
        diri(Ab,spine=(.05,0,0),neck=(.03,0,0),head=(.10,.10+.10*stop,0),senyum=1.5+1.3*stop,naik=.7+.5*stop,jaw=.04,lid=kedip(.4,t)*(1-stop)-.45*stop,look=(0,-.12),**{'hand.R':((-.30+.05*g,-.22,Ab.H['neck01'].z+.02),(-1,.4,-.8),(-.05+.42*g,-.1,1),(0,-1,.1)),'curl.R':.08});cam(fk((0,-1.55,1.24),t),(.05,.55,1.52),40,2.05,2.4)
elif shot in('A4','B1','B2','B3','B4','B5','TH'):
    G=gerbang({'A4':.70,'B1':.48,'B2':.42,'B3':.34,'B4':.28,'B5':.20,'TH':.62}[shot]);EVS=.10;B=badut();YB={'A4':8.2}.get(shot,8.2);B.o.location=(0,YB,0);L_=lampubadut(0,YB,520);b=Balon();bh=B.o.scale[0]
    if shot!='A4' and shot!='B5':light('AREA',(-1.4,YB-2.8,2.3),(0,YB,1.8),16,.5,(1,.66,.40));light('AREA',(1.7,YB+1.2,2.5),(0,YB,1.7),20,.4,(.48,.64,1))
    def balonbadut(t,tg='.L',dt=0,sodor=0.):   # badut memegang tali balon
        u=sodor;z0=B.H['upperleg01.L'].z;s=1 if tg=='.L' else -1;A_=V((.30,-.10,z0+.12));C_=V((.10,-.52,z0+.05));p=A_.lerp(C_,u);kw={'hand'+tg:(tuple(p),(1,.6,-.5),(-.25,-.9,-.10) if u>.3 else (-.10,-.8,.2),(-1,0,-.1)),'curl'+tg:(.5,.75,.8,.85,.85)};return kw
    if shot=='A4':
        def upd(t):
            G['bg'](t);y=-2.6+.42*t;a=t*2*pi*.7;berdiri(B,t,**balonbadut(t));k=kepal(B,'.L');melayang(b,k,t,.03,.5,.02,.0,.95);cam((.0+.010*sn(a),y,1.2+.012*abs(sn(a))),(0,8.2,1.62),40,None)
    elif shot=='B1':   # lima lonceng dari dekat
        def upd(t):
            berdiri(B,t,**balonbadut(t));k=kepal(B,'.L');melayang(b,k,t,.03,.5,.02,.0,.95);q=(B.o.matrix_world@B.pm['spine01']@B.rest['spine01'].inverted()@(B.C0+V((0,-.30,-.20))));u=EZ(0,DU,t);cam(fk((-.10+.20*u,YB-1.85,1.28),t),(-.14+.28*u,q.y,q.z-.02),52,None)
    elif shot=='B2':   # diam, menatap
        def upd(t):
            berdiri(B,t,**balonbadut(t));k=kepal(B,'.L');melayang(b,k,t,.03,.5,.02,.0,.95);cam(fk((0,YB-2.5,1.20),t),(0,YB,1.75),35,None)
    elif shot=='B3':   # muka dekat; kepala makin miring pelan
        def upd(t):
            berdiri(B,t,miring=.30+.16*EZ(.3,DU-.4,t),tunduk=.18,**balonbadut(t));k=kepal(B,'.L');melayang(b,k,t,.03,.5,.02,.0,.95);c=(B.o.matrix_world@B.pm['head']@B.rest['head'].inverted()@B.C0);cam(fk((0,YB-1.75,1.25),t,.6),c+V((0,0,.02)),62,1.75,3.2)
    elif shot=='B4':   # menyodorkan balon
        SK=YB-1.42;P=POV(1.2,0,SK,pi);TS=W_('sodor',3.)
        def upd(t):
            u=EZ(TS-.6,TS+1.5,t);berdiri(B,t,miring=.34,tunduk=.10+.10*u,spine=(.05+.14*u,0,0),**balonbadut(t,sodor=u));k=kepal(B,'.L');melayang(b,k,t,.03,.5,.02+.03*u,.0-.05*u,.95-.10*u)
            v=EZ(TS+1.2,TS+2.3,t);w=EZ(TS+2.3,TS+2.9,t);n=EZ(TS+3.0,TS+4.2,t);p=MJ((.10,SK+.30,.85),(k.x-.02,min(k.y-.10,SK+.42),k.z-.07),v)+V((0,-.03,-.03))*n;pindah(P,0,SK,1.2,pi);c_=.10+.82*w;diri(P,**tgn(P,'.R',p,(1,-.2,-.9),(-.25,.95,.20),(-1,0,.25)),**{'curl.R':(c_*.8,c_,c_,c_,c_)})
            if w>0:melayang(b,k.lerp(kepal(P),w),t,.03,.5,.05,-.05+.05*w,.85)
            cam(fk((0,SK,1.24),t),(.02,YB,1.60-.20*u),24,None)
    elif shot=='TH':   # gambar thumbnail: muka badut + balon di tangan kamu
        SK=YB-1.22;P=POV(1.45,0,SK,pi);light('AREA',(-.75,YB-1.0,1.35),(0,YB,1.75),4.5,.35,(1,.74,.46));light('AREA',(.3,SK-.1,1.9),(.2,YB-.6,1.6),1.6,.4,(1,.86,.7))
        def upd(t):
            berdiri(B,t,miring=.42,tunduk=.20);pindah(P,0,SK,1.45,pi);diri(P,**pegangtali(P,(.045,SK+.40,1.40),'.R'));p=kepal(P);b.e.scale=(.50,)*3;b.e.location=(.142,YB-.66,1.64);b.e.rotation_euler=(.05,.10,0);b.tali(p,.03);cam((0,SK,1.46),(.045,YB,1.83),31,None)
    else:   # B5: menoleh ke belakang; badut kecil di bawah lampu, gerbang di belakangnya
        P=POV(1.2,0,18,0);b2=b;light('AREA',(-.5,17.9,2.1),(-.05,16.8,1.2),5,.5,(.60,.70,1))
        def upd(t):
            G['bg'](t);B.o.rotation_euler=(0,0,pi);berdiri(B,t);pindah(P,0,17.2,1.2,0);h=(-.062,17.2-.38,1.045);diri(P,**{**tgn(P,'.R',h,(-1,.2,-.9),(.36,-.92,.38),(1,.3,0)),'curl.R':(1.05,.88,.92,.95,.98)});p=kepal(P);melayang(b,p,t,.05,1.,-.06,-.42,.62);cam(fk((0,17.2,1.22),t),(0,8.2,1.62),32,None)
elif shot in('C1','F2'):
    gangm(LMP if shot=='C1' else LMP,pas=0);b=Balon();P=POV(1.2,0,0,pi);EVS=.95;light('AREA',(0,-2,2.6),(0,2,1.4),7,1.,(.50,.62,1))
    def upd(t):
        if shot=='C1':jalan(P,b,.0,-4.+.95*t,1.2,t)
        else:
            y=13.+3.6*t;x=.25*sn(t*1.3);jalan(P,b,x,y,1.2,t*1.0,3.1,amp=3.2,lens=22,tz=-.12+.10*sn(t*5.2),tx=.35*sn(t*2.1),balonz=.52,by=.40,hx=.075+.025*sn(t*9.7),hy=.36+.04*sn(t*9.7),hz=-.19+.03*sn(t*9.7))
elif shot=='C2':   # rumah Dinda: jendela gelap, balon merah kempes di teralis
    gangm(pas=0);EVS=.75;X=XG-.42;yc=2.2;w=mat('dnd',(.20,.19,.16),.95,noise=.25,scale=2.5,bump=.6,bscale=20);box('d',(X,yc,1.5),(.1,4.2,3.0),w,0);k=wood('kdd',(.09,.055,.035),(.17,.11,.07));g=mat('gld',(.006,.007,.010),.12,coat=1);box('jl',(X-.055,yc,1.52),(.02,1.30,1.16),g,0)
    for y in(-.68,0,.68):box('kj',(X-.07,yc+y,1.52),(.07,.06,1.26),k)
    for z in(.91,2.13):box('kj',(X-.07,yc,z),(.08,1.46,.07),k)
    [cyl('tr',(X-.11,yc-.60+.15*i,1.52),.008,1.16,mat('krt2',(.12,.07,.05),.8,noise=.5,scale=60),bev=0,N=8) for i in range(9)];e=balonkempes((X-.19,yc-.15,1.50),2.1);kabel((X-.13,yc-.15,1.98),(X-.19,yc-.15,1.65),.02,mat('talim',(.80,.76,.68),.7),.0022,8)
    sr=mat('sprd',(.30,.05,.10),.5,noise=.4,scale=20);e2=emp((X-.85,yc+.42,.0));[bub('rd',[(.19+.012*cs(q*.785),.012*sn(q*.785)) for q in range(9)],HTM(),e2,36) for _ in range(2)];R_=[o for o in e2.children]
    for o,y in zip(R_,(-.36,.36)):o.rotation_euler=(0,pi/2-.22,0);o.location=(.0,y,.20)
    for a_,b_ in(((0,-.36,.20),(.05,-.05,.50)),((.05,-.05,.50),(.05,.25,.52)),((.05,.25,.52),(0,.36,.20)),((.05,-.05,.50),(0,.05,.20)),((0,.05,.20),(0,.36,.20)),((.05,-.10,.55),(.03,-.05,.45))):d=V(b_)-V(a_);o=cyl('rk',(V(a_)+V(b_))/2,.014,d.length,sr,bev=0,N=10,par=e2);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    box('sd',(.05,-.10,.58),(.10,.20,.04),HTM(),.015,par=e2);b=Balon();P=POV(1.2,0,0,-pi/2);light('AREA',(-.4,yc-1.8,3.1),(X,yc,1.4),42,.3,(1,.68,.38));light('AREA',(.4,yc+2.,2.8),(X,yc,1.5),34,.5,(.46,.60,1))
    def upd(t):
        pindah(P,.05,yc-.10,1.2,pi/2);h=(.05+.38,yc-.10-.065,1.045);diri(P,**{**tgn(P,'.R',h,(-.2,-1,-.9),(.92,.36,.38),(.1,1,0)),'curl.R':(1.05,.88,.92,.95,.98)});p=kepal(P);melayang(b,p,t,.05,.8,.42,-.10,.62);cam(fk((.05,yc-.10,1.24),t),(X,yc-.05,1.42),27,None)
elif shot=='D1':   # nengok ke belakang: kosong
    G=gangm();EVS=.95;b=Balon();P=POV(1.2,0,0,0);TN=W_('nengok',3.);LB_=light('AREA',(0,1.5,2.6),(0,-2,1.4),6,1.,(.50,.62,1))
    def upd(t):
        G(t);u=EZ(TN,TN+.55,t);y=-1.+.55*min(t,TN-1.);th=pi*(u-1)   # menghadap +Y lalu berputar lewat kanan ke -Y
        a=pi/2-pi*u;d=V((cs(a),sn(a),0));rz=math.atan2(d.y,d.x)+pi/2;pindah(P,0,y,1.2,rz);r=V((d.y,-d.x,0));h=V((0,y,1.045))+d*.38+r*.065;diri(P,**{**tgn(P,'.R',h,r+V((0,0,-.9)),d*.92-r*.38+V((0,0,.38)),-r-d*.3),'curl.R':(1.05,.88,.92,.95,.98)});p=kepal(P);melayang(b,p,t,.05,1.,0,0,.80);b.e.location=p+d*.42+V((.02*sn(t),0,.60+.015*sn(t*1.4)));b.tali(p,.05);c=fk((0,y,1.22),t);cam(c,c+d*5+V((0,0,.12)),28,None)
elif shot in('D2','D3'):   # kaca warung: badut di ujung jalan, cuma di pantulan
    G=gangm(e=300);EVS=.85;b=Balon();P=POV(1.2,0,0,0);C0_=V((1.15,9.75,1.24));PB=V((-1.25,2.45,0));GL=V((XG+.05,8.15,1.40))
    if shot=='D2':
        B=badut();B.o.location=PB;hanyakaca(B);l=light('SPOT',(PB.x,PB.y+1.2,4.3),(PB.x,PB.y+.1,.9),190,.06,(1,.70,.38));l.data.spot_size=.75;l.data.spot_blend=.8;light('AREA',(PB.x+1.3,PB.y+.9,1.7),(PB.x,PB.y,1.72),5,.35,(1,.74,.46))
    TL=W_('lihat2',1.5)
    def upd(t):
        if shot=='D2':
            d=GL-C0_;u=EZ(TL-.55,TL+.1,t);dd=(V((0,-1,0))*0+V((0,1,0))).lerp(d.normalized(),u) if 0 else d.normalized();B.o.rotation_euler=(0,0,math.atan2((2*XG-1.15)-PB.x+0,-(9.75-PB.y))+0);berdiri(B,t);y=C0_.y+.45*(1-EZ(0,TL,t));c=fk((C0_.x,y,C0_.z),t,.7);cam(c,GL+V((0,y-C0_.y,0)),36,None);rz=math.atan2(d.y,d.x)+pi/2;pindah(P,C0_.x,y,1.2,rz);dn=V((d.x,d.y,0)).normalized();r=V((dn.y,-dn.x,0));h=V((C0_.x,y,1.035))+dn*.38+r*.065;diri(P,**{**tgn(P,'.R',h,r+V((0,0,-.9)),dn*.92-r*.38+V((0,0,.38)),-r-dn*.3),'curl.R':(1.05,.88,.92,.95,.98)});p=kepal(P);b.e.location=p+dn*.40+r*.03+V((.0,.0,.62+.015*sn(t*1.3)));b.tali(p,.05)
        else:
            d=(PB+V((0,0,1.45))-C0_).normalized();u=EZ(0,.35,t);G(t);c=fk(C0_,t);cam(c,c+d*5+V((.9*(1-u),0,0)),34,None);rz=math.atan2(d.y,d.x)+pi/2;pindah(P,C0_.x,C0_.y,1.2,rz);dn=V((d.x,d.y,0)).normalized();r=V((dn.y,-dn.x,0));h=V((C0_.x,C0_.y,1.045))+dn*.38+r*.065;diri(P,**{**tgn(P,'.R',h,r+V((0,0,-.9)),dn*.92-r*.38+V((0,0,.38)),-r-dn*.3),'curl.R':(1.05,.88,.92,.95,.98)});p=kepal(P);b.e.location=p+dn*.42-r*.02+V((.0,.0,.60+.015*sn(t*1.3)));b.tali(p,.05)
elif shot in('E1','E3','E5'):   # kaca mobil: makin dekat
    gangm(warungkaca=0,e=300);EVS=.80;XM=-1.45;mobilparkir(XM,16.97);C0_=V((-.45,17.6,1.10));GL=V((XM,16.40,1.27));PB=V((.75,13.6,0));B=badut();B.o.location=PB;hanyakaca(B);b=Balon();l=light('SPOT',(PB.x,PB.y+1.3,4.2),(PB.x,PB.y+.05,1.2),120,.06,(1,.70,.38));l.data.spot_size=.9;l.data.spot_blend=.8;light('AREA',(-.2,19.,2.6),(XM,16.6,1.0),6,.6,(.5,.64,1))
    CV=V((2*XM-C0_.x,C0_.y,C0_.z));muka=math.atan2(CV.x-0-(2*XM-PB.x),-(CV.y-PB.y))   # arah hadap di dunia cermin
    _d=(CV-V((PB.x,PB.y,1.2))).normalized();light('AREA',(PB.x+_d.x*1.1+.35,PB.y+_d.y*1.1,1.62),(PB.x,PB.y,1.72),2.6,.3,(1,.74,.46));TT=W_('tatap',.6)
    def upd(t):
        d=V((CV.x-PB.x,CV.y-PB.y,0));B.o.rotation_euler=(0,0,math.atan2(d.y,d.x)+pi/2)
        if shot=='E1':berdiri(B,t);
        elif shot=='E3':   # celingukan patah-patah: kehilangan jejak
            K_=[(0,.0),(.35,.95),(1.25,-.75),(2.05,.55),(2.9,-1.05),(3.8,.80),(4.7,-.35),(5.6,.7),(9,.7)];q=0
            for (a,v0),(c,v1) in zip(K_,K_[1:]):
                if a<=t<c:q=v0+(v1-v0)*EZ(a,a+.16,t) if a>0 else v0+(v1-v0)*EZ(c-.16,c,t)
            for i,(a,v) in enumerate(K_[1:],1):
                if t>=a:q=K_[i-1][1]+(v-K_[i-1][1])*EZ(a,a+.16,t)
            berdiri(B,t,miring=.30,toleh=q,g=(.10,)*5)
        else:q=.7*(1-EZ(TT,TT+.09,t));berdiri(B,t,miring=.30+.10*EZ(TT,TT+.09,t),toleh=q,tunduk=.10+.10*EZ(TT,TT+.09,t))
        if shot in('E1','E5'):p=V((-.62,17.25,1.02));b.e.location=p+V((-.10,-.05,.62+.012*sn(t*1.3)));b.tali(p,.04);b.e.scale=(1,)*3;hanya(b.e,1,1,1)
        else:b.e.location=(0,0,30)
        cam(fk(C0_,t,.6),GL,50,None)
elif shot in('E2','E4'):   # balon lepas / tertangkap lagi
    gangm(warungkaca=0);EVS=.85;b=Balon();P=POV(1.2,0,16.,pi);TL=W_('lepas',.25);TR=W_('raih',1.5);light('AREA',(-.8,15.2,2.6),(.1,16.5,1.7),9,.5,(1,.70,.42));light('AREA',(1.2,17.5,3.),(.1,16.5,1.9),5,.5,(.5,.64,1))
    def upd(t):
        pindah(P,0,16.,1.2,pi);k0=V((.10,16.46,1.12))
        if shot=='E2':
            u=max(0,t-TL);r=EZ(TL+.25,TL+.75,t);op=EZ(TL-.12,TL+.05,t);h=k0+V((.0,.02,.20))*r+V((0,0,-.05*(1-r)));c=.92*(1-op)+.08*op;diri(P,**{**tgn(P,'.R',h,(1,.1,-.9),(-.30,.80,.60+.5*r),(-1,-.3,0)),'curl.R':(c*.7,c,c,c,c)});z=.58*u**1.25;q=kepal(P) if t<TL else k0+V((.03*sn(t*5),.03,.02+z));b.e.location=V((.10+.05*sn(t*2),16.62+.05*u,1.92+z));b.e.rotation_euler=(.1,.12*sn(t*3),0);b.tali(q,.03+.02*u,ph=t*2);cam(fk((0,16.,1.22),t,1.6),(.06,17.2,1.55+.42*EZ(TL,TL+1.,t)),25,None)
        else:   # tali hampir hilang; diraih
            g=EZ(TR-.35,TR,t);n=EZ(TR+.05,TR+.6,t);z=.30+.10*min(t,TR);q0=V((.05+.02*sn(t*3),16.44,1.52+.05*sn(t*2)-.0));h=MJ((.13,16.34,.98),tuple(q0+V((.0,-.07,-.04))),g)+V((0,-.03,-.26))*n;c=.05+.90*EZ(TR-.08,TR+.04,t);diri(P,**{**tgn(P,'.R',h,(1,.1,-.9),(-.25,.62,.85-.4*n),(-1,-.3,0)),'curl.R':(c*.7,c,c,c,c)});p=kepal(P)
            q=q0.lerp(p,1. if t>=TR else 0.);b.e.location=V((.08+.03*sn(t*2),16.64,2.22-.22*n+.02*sn(t*1.5)));b.e.rotation_euler=(.1,.12*sn(t*3),0);b.tali(q,.03,ph=t);cam(fk((0,16.,1.22),t,1.6),(.05,17.2,1.72-.14*n),25,None)
elif shot=='F1':   # cermin tikungan: dia persis di belakang
    gangm(warungkaca=0,e=300);EVS=.45;CM=V((.62,24.3,2.45));C0_=V((-.10,21.9,1.24));cermintikungan(*CM,(C0_.x-.02,C0_.y-.35,1.15));A=anak('anak');A.o.scale=(.86,)*3;A.o.location=(C0_.x,C0_.y,0);A.o.rotation_euler=(0,0,pi);hanya(A.o,0,1,0);B=badut();B.o.location=(C0_.x-.35,C0_.y-1.05,0);B.o.rotation_euler=(0,0,pi-.1);hanyakaca(B);b=Balon();l=light('AREA',(.9,23.4,3.3),(-.2,21.2,1.2),75,.35,(1,.70,.40));light('AREA',(-1.5,23.,2.4),(CM.x,CM.y,CM.z),5,.5,(1,.72,.45));light('SPOT',(-.3,20.4,4.4),(-.45,20.8,1.4),190,.08,(1,.68,.36)).data.spot_size=1.0
    def upd(t):
        diri(A,head=(-.18,0,0),jaw=.12,naik=.8,cemas=1.4,lid=-.3,**{'hand.R':((-.17,-.22,.98),(-1,.2,-.9),(.3,-.85,.4),(1,.2,0)),'curl.R':.9});p=kepal(A);melayang(b,p,t,.05,1.,.16,.02,.62);berdiri(B,t,miring=.32,tunduk=.22);cam(fk(C0_,t,.5),CM+V((.0,0,-.02)),62,None)
elif shot=='G1':   # pintu dibanting & dikunci
    G=rumah('malam',isi=0,jam=(21,40),pintu=1.0);recolor('dtg',(.34,.31,.24));recolor('dtg2',(.14,.10,.07));EVS=.05
    for o in list(S.objects):
        if o.type=='LIGHT':o.data.energy*=.36 if o.location.y<2.4 else .5
    P=POV(1.2,-.5,1.55,pi);kn=mat('kuningan',(.72,.48,.16),.25,metal=1);pt=G['pintu'];gr=box('sl',(.70,-.050,1.17),(.13,.022,.028),kn,.005,par=pt);box('sl2',(.72,-.036,1.17),(.17,.012,.055),kn,.004,par=pt);TK=W_('kunci',1.1);b=Balon();light('AREA',(.2,.9,2.4),(-.5,2.5,1.2),9,.5,(1,.72,.42))
    def upd(t):
        u=1-(1-min(1,t/.34))**.6 if t<.34 else 1;pt.rotation_euler=(0,0,-1.05*(1-u));k=EZ(TK-.05,TK+.14,t);gr.location.x=.70+.075*k;y=1.35+.56*EZ(.35,TK-.15,t)-1.05*EZ(TK+.45,TK+2.6,t);xc=-.17;pindah(P,xc,y,1.2,pi);n=EZ(TK-.45,TK-.1,t);m=EZ(TK+.35,TK+.9,t);q=V((-.235+.075*k,min(2.5-.13,y+.43),1.175));h=MJ((xc+.08,y+.30,1.03),q,n)+V((0,-.10,-.55))*m;sh=.004*sn(t*31)*(1-m)
        kw=tgn(P,'.R',h+V((sh+.02,-.10,-.03+sh)),(1,-.1,-.9),(-.20,.93,.25),(-.6,.1,-.75));kl=pegangtali(P,(xc-.09,y+.36,1.03),'.L');diri(P,**kw,**kl,**{'curl.R':(.35,.30+.25*n,.45+.2*n,.6,.65)});p=kepal(P,'.L');melayang(b,p,t,.05,1.+2*math.exp(-2*t),-.10,.25,.60);sk=.025*math.exp(-6*max(0,t-.33))*sn(t*70)*(t>.33);cam(fk((xc,y,1.24+.012*sn(t*5.5)*(1-m*.7)),t,1.4)+V((0,0,sk)),(-.17-.14*m,2.5,1.12+.12*m),24,None)
elif shot=='G2':   # Mamah cuci piring, tidak menoleh
    dapur(0,(21,45));EVS=-.10
    for o in list(S.objects):
        if o.type=='LIGHT':o.data.energy*=.055
    m=mamahh();m.o.location=(-.42,.50,0);m.o.rotation_euler=(0,0,pi);st=mat('stl',(.72,.73,.75),.22,metal=1);bub('bs',[(0,0),(.17,.0),(.21,.075),(.222,.075),(.18,-.012),(0,-.012)],st,emp((-.42,.98,.920)),48);pr=emp();bub('pg',[(0,0),(.07,0),(.115,.018),(.118,.016),(.07,-.006),(0,-.006)],mat('pir',(.75,.74,.70),.15,coat=.7),pr,40);cyl('kr',(-.42,1.34,1.05),.014,.26,st,bev=0);cyl('kr2',(-.42,1.24,1.18),.012,.22,st,rot=(pi/2,0,0),bev=0);air_=cyl('ar',(-.42,1.135,1.06),.006,.24,mat('airk',(.75,.85,.95),.05,trans=.6),bev=0);light('AREA',(-.35,.95,2.35),(-.42,.75,1.0),13,.22,(1,.76,.46));light('AREA',(1.1,-.6,2.2),(-.4,.5,1.2),4.5,.5,(.46,.58,1));TB=W_('berhenti',5.)
    def upd(t):
        s=1-EZ(TB,TB+.12,t);a=t*6.2;g=s;x0=.03;sp=dict(spine=(.13+.008*g*sn(a),0,0),neck=(.12,0,0),head=(.16-.10*(1-s),0,.02*sn(t*.9)*s))
        diri(m,**sp,**{'hand.L':((.10,-.42,1.07),(1,.4,-.6),(-.5,-.75,-.1),(-.5,0,-.7)),'hand.R':((-.10+.045*g*cs(a),-.44,1.10+.035*g*sn(a)),(-1,.4,-.6),(.5,-.75,-.1),(.4,0,-.8)),'curl.L':.45,'curl.R':.5});p=kepal(m,'.L');pr.location=p+V((.06,.08,.02));pr.rotation_euler=(.9,.2,0);cam(fk((.28,-1.45,1.24),t),(-.30,.75,1.36),30,None)
elif shot in('T0','H1','H2','H3','H4','H5'):
    yb=kamaranak({'T0':.55,'H3':.75,'H4':.75,'H5':.75}.get(shot,1.));EVS={'T0':.55,'H1':.6}.get(shot,.75);b=Balon();SP=V((-.04,.50,.985));TK_=W_({'T0':'T0_tarik'}.get(shot,'tarik'),1.);UJ=V((.62,-.28,1.16))
    e=emp((-.04,.50,.90));[bub('smp',[(.031+.003*cs(q*.785),.003*sn(q*.785)+.008*k) for q in range(9)],bpy.data.materials['talim'],e,24) for k in range(3)]
    dl=bpy.data.curves.new('ekor','CURVE');dl.dimensions='3D';dl.bevel_depth=.0019;s2=dl.splines.new('POLY');s2.points.add(23);dl.materials.append(bpy.data.materials['talim']);S.collection.objects.link(bpy.data.objects.new('ekor',dl))
    def ekor(u,t):   # ujung tali: menjuntai -> terangkat -> tegang ke samping, tak ada yang memegang
        a=V((-.01,.47,.91));q=V((.03,.43,.42)).lerp(UJ,u)
        for i in range(24):v=i/23;c=a.lerp(q,v)+V((.02*sn(v*7+t*.6)*(1-u),.012*sn(v*9)*(1-u),-.10*sn(pi*v)*(u*(1-u)*3)));s2.points[i].co=(*c,1)
    def bal(t,u):   # balon ikut tertarik
        b.e.location=SP+V((.02,-.02,.78))+V((.18,-.17,-.10))*u+V((.02*sn(t*.9),.02*sn(t*.7),.012*sn(t*1.3)));b.e.rotation_euler=(.10*u,.16*u+.03*sn(t*.9),0);b.tali(SP,.05*(1-u)+.004)
    if shot in('H4','H5'):
        B=badut();B.o.location=(.92,-.62,0);hanyakaca(B);A=anak('anak');A.o.scale=(.86,)*3;hanya(A.o,0,1,0);light('AREA',(1.55,.75,2.35),(.85,-.55,1.5),9 if shot=='H4' else 11,.25,(.52,.66,1));lh=light('AREA',(-.3,-.2,1.1),(.9,-.6,1.55),3.2,.3,(1,.62,.32));VC=V((0,0,0))
    if shot=='H1':P=POV(1.2,0,0,pi)
    def upd(t):
        if shot=='H1':
            bal(t,0);ekor(0,t);k=EZ(DU-1.6,DU-.6,t);g=sn(t*9)*(1-EZ(DU-2.0,DU-1.7,t));c=V((.20,.02,1.28)).lerp(V((.32,-.14,1.28)),k);pindah(P,c.x,c.y,1.2,pi+.35);kr=V((-.10,.40,.90))+V((.10,-.20,-.35))*k;kn_=V((.05,.42,.91))+V((.14,-.20,-.35))*k;diri(P,**tgn(P,'.L',kr+V((-.05,-.03,.012*g)),(-1,-.3,-.5),(.6,.75,-.05),(.6,-.2,-.6)),**tgn(P,'.R',kn_+V((.06,-.03,-.012*g)),(1,-.3,-.5),(-.75,.62,-.05),(-.6,-.2,-.6)),**{'curl.L':(.4,.55,.65,.7,.75),'curl.R':(.4,.55,.65,.7,.75)});cam(fk(c,t),(-.10,.72,.98+.36*k),23,None)
        elif shot=='H2':bal(t,0);ekor(0,t);cam(fk((-.50,-1.28,1.08),t,.7),(-.22,.9,1.36),27,None)
        elif shot in('T0','H3'):u=EZ(TK_,TK_+1.35,t);bal(t,u);ekor(u,t);cam(fk((-.62,-.72,1.08) if shot=='H3' else (-.70,-.62,1.12),t,.6),(.13,.52,1.22 if shot=='H3' else 1.30),27 if shot=='H3' else 27,None)
        else:
            bal(t,1);ekor(1,t);c=V((-.50,-1.28,1.10));vb=V((B.o.location.x,2*(yb+.03)-B.o.location.y,1.62));mk=math.atan2(c.y*-1+0,1)*0
            dx=c.x-B.o.location.x;dy=(2*(yb+.03)-c.y)-B.o.location.y;B.o.rotation_euler=(0,0,math.atan2(dy,dx)+pi/2);R_=B.o.matrix_basis.inverted();hp=R_@UJ;mi=W_('miring',.7);q=EZ(mi,mi+1.9,t) if shot=='H5' else 0
            berdiri(B,t,miring=.28+.24*q,tunduk=.08,**{'hand.R':(tuple(hp+V((.0,.03,.0))),(-1,.5,-.6),tuple((R_.to_3x3()@V((-.3,.6,-.1))).normalized()),(1,0,-.2)),'curl.R':(.55,.8,.85,.9,.9)})
            A.o.location=(-.52,-1.02,.52-.45);A.o.rotation_euler=(0,0,pi);diri(A,root=((0,0,.0),(0,0,0)),jaw=.05,lid=-.3,naik=.9,cemas=1.2,**{'foot.L':((.09,-.65,.55),(.1,-.3,1)),'foot.R':((-.09,-.65,.55),(-.1,-.3,1)),'hand.L':((.10,-.28,.85),(1,.4,-.4),(-.5,-.6,.3),(-.4,.6,-.3)),'hand.R':((-.10,-.28,.85),(-1,.4,-.4),(.5,-.6,.3),(.4,.6,-.3))})
            if shot=='H4':
                g=EZ(W_('geser',.4),W_('geser',.4)+3.0,t);cam(fk(c,t,.6),V((.30,.60,1.30)).lerp(V((.02,yb,1.42)),g),lens=27+9*g)
            else:cam(fk(c,t,.5),V((.24,yb,1.50)),66)
