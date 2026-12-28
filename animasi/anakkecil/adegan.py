EVS=.18
W_=lambda k,d=0.:WK.get(k,d)
CEPAT.update({'A1':[(0,12)],'A2':[(int(24*WK.get('buka',0))-1,int(24*WK.get('buka',0))+14)],'B1':[(8,26)],'B2':[(0,8)],'C2':[(5,22)],'D2':[(int(24*WK.get('cabut',0))-10,99)],'D4':[(0,10)],'E1':[(0,99)],'F3':[(14,34)],'G2':[(0,10)],'I2':[(0,20)],'I4':[(0,10)]})
MLT=lambda *k:mulut(*[(q[:2],WK[q]) for q in k])
MRH=dict(naik=1.0,cemas=-1.1,lid=-.45);NANGIS=dict(naik=.9,cemas=1.7,senyum=-1.5,lid=.30)
PING={'hand.L':((.25,-.02,.98),(1,.35,-.1),(-.75,-.5,-.35),(-.2,-.2,-1)),'curl.L':.35};PINGR={'hand.R':((-.25,-.02,.98),(-1,.35,-.1),(.75,-.5,-.35),(.2,-.2,-1)),'curl.R':.35}
TJ=(.55,.03,.9,.95,.95)   # jari menunjuk
GG=(.62,.70,.78,.82,.85)   # menggenggam
LUR=((.27,-.06,.86),(.5,1,0),(0,-.1,-1),(-1,0,0))   # tangan kiri lurus ke bawah
FR_=((.20,-.24,1.44),(1,.4,-.4),(-.25,.10,1.),(-.95,.1,.1))   # tangan kiri memegang kepala
ANG=((.33,-.20,1.52),(1,.3,-.5),(.12,-.12,1.),(-.2,-1,.1))   # tangan kiri terangkat senang
BHU=((.36,-.22,1.10),(1,.4,-.7),(.85,-.35,.25),(0,-.25,1))   # tangan kiri angkat bahu
def anak(h,**k):   # posisi tangan dewasa diperkecil untuk badan Dodo
    q=h.top/1.66
    for n in('hand.L','hand.R'):
        if n in k:k[n]=(tuple(c*q for c in k[n][0]),*k[n][1:])
    if 'hand.L' not in k:k['hand.L']=(tuple(c*q for c in LUR[0]),*LUR[1:])
    if 'hand.R' not in k:k['hand.R']=(tuple(c*q for c in cermin(LUR)[0]),*cermin(LUR)[1:])
    diri(h,**k)
def genggam(h,o,q='.R',miring=0.,lepas=(0,0,0)):   # benda panjang (sumbu Z) masuk kepalan
    up();g=lambda n:(h.o.matrix_world@h.pm[n+q]).translation;t=(g('finger3-1')+g('finger4-1')+g('finger3-3')+g('finger4-3'))/4;d=(g('finger2-1')-g('finger5-1')).normalized();o.location=t+V(lepas);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y')
PEG=lambda s=-1,x=.17,y=-.36,z=1.22:((s*x,y,z),(s*1,.4,-.7),(s*-.35,-.85,.25),(s*-.80,.35,.35))   # memegang benda tegak
def meja_a(): mejakecil(0,.66,.72,1.05,.52)
if shot[0]=='A':
    if shot=='A1':   # robot jadi
        rumahku(jam=(15,0));meja_a();h=kamu();h.o.location=(0,1.16,0);R=robot(1.35);R['e'].location=(0,.70,.72);ML=MLT('K1','N1');ML=MLT('K1');tn=WK['N1'];light('AREA',(.2,-.6,1.9),(0,1.1,1.2),12,.6,(1,.95,.88))
        def upd(t):
            m=ML(t);k=pegas((t+.04)/.30);q=ez((t-tn+.05)/.4);s=sn(t*13)*(1-q);a=P2(ANG,((.155,-.36,.96),(1,.4,-.5),(-.45,-.75,.1),(-.8,.35,.1)),q);a=((a[0][0],a[0][1],a[0][2]-.25*(1-k)+.02*s),*a[1:]);R['e'].location.z=.72+.05*abs(sn(t*9))*(1-q);R['e'].rotation_euler=(0,0,.10*s)
            diri(h,spine=(.02+.16*q,0,.04*s),neck=(.02+.05*q,0,0),head=(-.08-.05*m+.12*q,.05*s+.10*q,.03*sn(t*2)),jaw=.15*(1-q)+.55*m+.08,senyum=1.6,naik=1.1,cemas=.5*q,lid=max(.02+.12*q,kedip(1.1,t)),look=(0,-.06*q),**{'hand.L':a,'hand.R':cermin(a) if 0 else tuple([(-a[0][0],a[0][1],a[0][2])]+[(-v[0],v[1],v[2]) for v in a[1:]]),'curl.L':.15+.1*q,'curl.R':.15+.1*q});cam((.0,-1.35,1.42),(0,.95,1.13),32,None)
    elif shot in('A2','A3'):   # tamu di pintu
        G=rumahku(jam=(15,5),pintu=0 if shot=='A2' else 1.75,krg=0);I=burini();d=dodo();light('AREA',(-.2,.3,2.2),(-.45,2.4,1.1),16,.8,(1,.94,.86))
        if shot=='A2':
            MV.append(G['pintu']);ML=MLT('R1');tb_=WK['buka'];light('AREA',(-.5,4.6,2.4),(-.5,2.9,1.1),40,1.,(1,.93,.80))
            def upd(t):
                m=ML(t);k=out3((t-tb_)/.35);G['pintu'].rotation_euler=(0,0,-1.8*k);g=ez((t-tb_-.1)/.3);w=sn(t*11)*g;I.o.location=(-.32,2.98,0);d.o.location=(-.68,2.84,0)
                diri(I,spine=(.02,0,.03*w),neck=(.02,0,0),head=(-.02-.05*m,.09,.03*w),jaw=.10+.7*m,senyum=1.5,naik=1.1,lid=.08,**{'hand.L':((.24,-.22,1.36),(1,.3,-.5),(.22*w,-.1,1),(-.05,-1,0)),'curl.L':.08,'hand.R':((-.22,-.12,1.0),(-1,.5,-.3),(.3,-.6,-.6),(.8,.2,-.4)),'curl.R':.6});anak(d,spine=(0,0,.05*w),head=(-.05,.10*w,0),jaw=.12,senyum=1.7,naik=.8,lid=.0);cam((-.08,-.30,1.36),(-.42,2.6,1.06),31,None)
        else:
            ts=tasmahal(0);tn=[WK['N3']+mulai('N3',x) if 0 else 0 for x in()];k0=WK['_d']['A3']*.55
            def upd(t):
                k=ez((t-.1)/.25);q=ez((t-k0)/.3);I.o.location=(-.02,1.62,0);d.o.location=(-.60,1.52,0);n=hal(1,t,.8);diri(I,spine=(-.04,0,.12),neck=(0,0,0),head=(-.09,.10+.03*n,-.12),jaw=.05,senyum=1.0,naik=.9,lid=.28,**{**PINGR,'hand.L':((.25,-.10,.99),(1,.5,-.2),(.1,-.6,-.75),(-.95,.1,-.1)),'curl.L':.75});genggam(I,ts,'.L');ts.rotation_mode='XYZ';ts.rotation_euler=(0,0,pi/2-.25)
                anak(d,spine=(0,0,.10*sn(t*4)),head=(-.08-.05*q,.12*sn(t*4),.0),jaw=.10+.15*q,senyum=1.7,naik=.6+.6*q,lid=.02);cam((-.26,-.95,1.12),(-.26,1.6,.98),31,None)
    else:   # Halo Kakak
        rumahku(jam=(15,5),krg=0);d=dodo();d.o.location=(-.2,1.3,0);ML=MLT('T1');light('AREA',(-.3,-.2,1.5),(-.2,1.3,.9),8,.5,(1,.95,.88))
        def upd(t):
            m=ML(t);w=sn(t*14);anak(d,spine=(0,0,.05*w),head=(-.06,.12,.02*w),jaw=.14+.6*m,senyum=1.8,naik=1.,lid=-.05,**{'hand.L':((.30,-.16,1.50),(1,.3,-.5),(.25*w,-.1,1),(-.05,-1,0)),'curl.L':.08});z=d.eyeC[0].z*.74;cam((-.16,.05,z+.02),(-.19,1.3,z-.09),38,None)
elif shot[0]=='B':
    rumahku(jam=(15,20),krg=shot=='B2')
    if shot=='B1':   # krek
        mejakecil(-.02,.72,.44,1.0,.50);d=dodo();d.o.location=(.16,1.14,0);R=robot(1.35);R['e'].location=(-.17,.74,.44);kp_=R['kepala'];ML=MLT('T2');tk=WK['krek'];light('AREA',(.2,-.4,1.7),(0,1.1,.9),9,.5,(1,.95,.88));K0=V((0,0,.222))
        def upd(t):
            m=ML(t);g=ez((t-tk)/.16);k=pegas((t-tk)/.4) if t>tk else 0;tg=sn(t*34)*.02*(t<tk);z=.72+.30*1.35/1.;q=d.top/1.66*.74
            c=V((-.17,.74,.44+.222*1.35+.05)).lerp(V((-.05,.84,1.00)),min(1.1,k));lc=d.o.matrix_basis.inverted()@(c+V((.045,.03,-.055)));lc=lc/(d.top/1.66);bd=d.o.matrix_basis.inverted()@V((.0,.80,.66));bd=bd/(d.top/1.66)
            anak(d,spine=(.06-.05*g,0,0),head=(.08-.06*g,.10*g,-.22*g),look=(-.10*g,0),jaw=.06+.5*m+.16*g,senyum=.5+1.0*ez((t-tk-.45)/.2)*1.-.4*g,naik=.3+1.0*g,cemas=.4*g,lid=max(-.2*g,kedip(2.1,t)),**{'hand.R':(tuple(lc),(-1,.4,-.7),(.55,-.75,.25),(.6,-.4,-.6)),'curl.R':.35,'hand.L':(tuple(bd),(1,.4,-.7),(-.6,-.7,-.1),(-.7,.3,-.4)),'curl.L':.35})
            R['e'].rotation_euler=(0,0,tg*3);up();kp_.matrix_parent_inverse=MX.Identity(4);w=R['e'].matrix_world.inverted();kp_.location=K0 if t<tk else w@(c-V((0,0,.05)));kp_.rotation_euler=(0,0,tg*8) if t<tk else (0,.35*min(1,k),.15);cam((.0,-.62,1.06),(0,1.0,.80),33,None)
    elif shot=='B2':   # robot aku
        meja_a();h=kamu();h.o.location=(0,1.14,0);R=robot(1.35);R['e'].location=(0,.62,.72);R['kepala'].location=(.13,-.05,.0);R['kepala'].rotation_euler=(1.2,.4,.8);ML=MLT('K2');light('AREA',(.2,-.4,1.9),(0,1.1,1.4),10,.5,(1,.95,.88))
        def upd(t):
            m=ML(t);k=pegas((t+.05)/.25);j=sn(t*50)*.008;a=((FR_[0][0]+j,FR_[0][1],FR_[0][2]-.10*(1-k)),*FR_[1:]);diri(h,spine=(-.04*k,0,j*3),neck=(0,0,0),head=(-.10-.04*m,j*4,0),jaw=.30+.75*m,senyum=-1.0,naik=1.5,cemas=1.5,lid=-.6,**{'hand.L':a,'hand.R':cermin(a),'curl.L':.25,'curl.R':.25});cam((0,-.55,1.46),(0,1.1,1.24),32,None)
    else:   # Bu Rini minum teh
        I=burini();I.o.location=(0,1.2,0);ck=cangkir();ML=MLT('R2');light('AREA',(.4,-.5,2.),(0,1.2,1.4),10,.5,(1,.95,.88))
        def upd(t):
            m=ML(t);k=ez((t-.10)/.25);n=hal(1,t,.8);diri(I,spine=(-.02,0,.04),neck=(0,0,.0),head=(-.05-.03*m,.12*k+.03*n,-.10),bahu=.10*k,jaw=.06+.6*m,senyum=1.0,naik=1.0*k,cemas=.2,lid=.30,**{'hand.L':P2(((.25,-.10,1.0),(1,.5,-.2),(.2,-.7,-.4),(-.6,.2,-.6)),BHU,k),'curl.L':.15,'hand.R':PEG(-1,.13,-.31,1.20),'curl.R':(.5,.55,.65,.72,.5)});tempeltangan(I,ck,'.R',(-.035,-.01,-.045));ck.rotation_euler=(0,0,.3);cam((.0,-.62,1.46),(0,1.2,1.30),35,None)
elif shot[0]=='C':
    rumahku(jam=(15,40),krg=0)
    if shot=='C1':   # HP aku mana
        h=kamu();h.o.location=(0,1.2,0);ML=MLT('K3');light('AREA',(.4,-.5,2.),(0,1.2,1.4),10,.5,(1,.95,.88))
        def upd(t):
            m=ML(t);p=sn(t*17);s=sn(t*6.5);a=lambda q,u:((q*(.20+.02*u),-.10-.05*u,.90+.03*u),(q,.6,-.1),(-q*.25,-.35,-.9),(-q*.9,.3,-.1));diri(h,spine=(.05,0,.10*s),neck=(.02,0,.05*s),head=(.04-.05*m,.05*s,.38*s),look=(.15*s,-.03),jaw=.10+.65*m,senyum=-.6,naik=1.1,cemas=1.1,lid=-.35,**{'hand.L':a(1,p),'hand.R':a(-1,-p),'curl.L':.2,'curl.R':.2});cam((0,-1.0,1.40),(0,1.2,1.18),34,None)
    elif shot=='C2':   # HP berenang
        k_=WOOD();box('bf',(0,1.02,.09),(.90,.44,.18),k_,.012);[box('bfp',(a,.795,.09),(.40,.012,.12),wood('pintu',(.25,.10,.035),(.42,.20,.08)),.008) for a in(-.215,.215)];ae,akf=akuarium(0,1.02,.18);d=dodo();d.o.location=(.06,1.44,0);P_h=hp_();ML=MLT('T3');tp=WK['plung'];light('AREA',(.2,-.3,1.7),(0,1.2,.9),9,.5,(1,.95,.88));CP=[sph('cp',(0,0,-9),.010+.004*(i%3),bpy.data.materials['glb'],par=None) for i in range(14)];MV.extend(CP);rgc=np.random.default_rng(4)
        VC=[(rgc.uniform(-.7,.7),rgc.uniform(-.5,.2),rgc.uniform(1.1,1.9)) for _ in CP]
        def upd(t):
            m=ML(t);u=t-tp;akf(t,-.10)
            if u<0:P_h.location=(-.10,.98,1.);P_h.location.z=.58+(1-(1+u/tp)**2)*.45;P_h.rotation_euler=(0,.5*u/tp,.2)
            else:z=max(.325,.58-.42*(1-math.exp(-2.4*u)));P_h.location=(-.10+.02*sn(u*5)*math.exp(-u),.94,z+.006*sn(t*3));P_h.rotation_euler=(-.10,.28*sn(u*3.2)*math.exp(-1.2*u)+.12,.10)
            for o,v in zip(CP,VC):o.location=(-.10+v[0]*u,.96+v[1]*u,.60+v[2]*u-4.9*u*u) if 0<u<.45 else (0,0,-9)
            k=ez((u)/.2);q=ez((t-.62)/.15);a=((.18,-.20,1.36),(1,.4,-.5),(-.3,-.4,.85),(-.6,-.6,-.1));anak(d,spine=(.16,0,0),neck=(.06,0,0),head=(.04-.05*m,.10*sn(t*3),-.05),look=(-.04,-.14),jaw=.10+.55*m+.12*k,senyum=1.7,naik=.8+.4*k,lid=-.1,**{'hand.L':a,'hand.R':P2(((-.20,-.40,1.38),(-1,.4,-.4),(.1,-.9,-.2),(0,-.2,-1)),cermin(a),q),'curl.L':.25,'curl.R':.2});cam((.0,-.62,.92),(0,1.15,.62),33,None)
    else:
        I=burini();d=dodo();I.o.location=(.10,1.25,0);d.o.location=(-.42,1.10,0);ML=MLT('R3');light('AREA',(.4,-.5,2.),(0,1.2,1.3),12,.5,(1,.95,.88))
        def upd(t):
            m=ML(t);s=sn(t*15);k=ez(t/.2);diri(I,spine=(.03+.02*s,0,.05),neck=(.02,0,0),head=(-.02-.04*m,-.10,.12+.02*s),bahu=.06*abs(s),jaw=.08+.55*m,senyum=1.7,naik=.9,cemas=.3,lid=.42,**{'hand.L':((.11,-.27,1.19+.01*s),(1,.4,-.5),(-.55,-.15,.75),(-.3,.95,.1)),'curl.L':.25,'hand.R':((-.34,-.16,.99),(-1,.5,-.2),(-.1,-.7,-.4),(0,-.4,-1)),'curl.R':.12});anak(d,spine=(0,0,.06*sn(t*5)),head=(-.05,.12*sn(t*5),.10),jaw=.18,senyum=1.7,naik=.8,lid=.05);cam((-.10,-1.0,1.36),(-.10,1.2,1.06),34,None)
elif shot[0]=='D':
    if shot in('D1','D3'):   # layar TV dari belakang kamu
        rumahku(jam=(16,10),krg=0);k_=WOOD();box('rk',(0,-2.24,.30),(1.5,.40,.50),k_,.012);[box('rkp',(a,-2.03,.30),(.68,.012,.40),wood('pintu',(.25,.10,.035),(.42,.20,.08)),.008) for a in(-.36,.36)];T=tv(0,-2.22,.92,pi);pot(-1.45,-2.05,3,1.2);pot(1.45,-2.0,5,1.1);h=kamu();h.o.location=(-.02,-.70,0);kursiplastik(-.02,-.70,0,(.75,.10,.08));DD=dudukk(h);st=stik();LT_=light('AREA',(0,-2.0,1.0),(0,-.7,1.1),14,.8,(.75,.60,1))
        def upd(t):
            on=shot=='D1';T[1].default_value=1.5*(1+.04*sn(t*30)) if on else 0.;LT_.data.energy=14 if on else 0;s=sn(t*10)*on;diri(h,**DD,spine=(.10 if on else .0,.05*s,.05*s),neck=(.04,0,0),head=(.02 if on else -.02,.06*s,0),**{'hand.L':((.09,-.33,.98+.012*s+DD['root'][0][2]*1.0+.18),(1,.4,-.5),(-.5,-.8,.2),(-.6,.3,-.6)),'hand.R':((-.09,-.33,.98-.012*s+DD['root'][0][2]*1.0+.18),(-1,.4,-.5),(.5,-.8,.2),(.6,.3,-.6)),'curl.L':.5,'curl.R':.5});up();a=(h.o.matrix_world@h.pm['finger3-1.L']).translation;b=(h.o.matrix_world@h.pm['finger3-1.R']).translation;st.location=(a+b)/2;st.rotation_euler=(.5,0,0);cam((.30,1.05,1.62),(.06,-2.2,.96),36,None)
    elif shot=='D2':   # Dodo mencabut colokan
        rumahku(jam=(16,10),krg=0);h=kamu();h.o.location=(-.27,.95,0);kursiplastik(-.27,.95,0,(.75,.10,.08));DD=dudukk(h);st=stik();sk_=stopkontak(.66,.66);d=dodo();d.o.location=(.60,1.98,0);d.o.rotation_euler=(0,0,pi);kf=kabel([(0,0,0)]*6);tc=WK['cabut'];LT_=light('AREA',(-.2,-.9,1.1),(-.35,1.0,1.1),10,.7,(.75,.60,1));S0_=sk_.location.copy()
        def upd(t):
            u=t-tc;g=ez(u/.10);s=sn(t*11)*(1-g);LT_.data.energy=10*(1-g);dz=DD['root'][0][2]
            diri(h,**DD,spine=(.12-.10*g,.04*s,.06*s),neck=(.04,0,0),head=(.03-.05*g,.07*s,.03*s),jaw=.25+.25*g+.10*abs(s),senyum=1.4*(1-g)-.7*g,naik=1.+.5*g,cemas=.9*g,lid=-.2-.4*g,**{'hand.L':((.08,-.33,1.16+dz+.012*s),(1,.4,-.5),(-.5,-.8,.2),(-.6,.3,-.6)),'hand.R':((-.08,-.33,1.16+dz-.012*s),(-1,.4,-.5),(.5,-.8,.2),(.6,.3,-.6)),'curl.L':.5,'curl.R':.5});up();a=(h.o.matrix_world@h.pm['finger3-1.L']).translation;b=(h.o.matrix_world@h.pm['finger3-1.R']).translation;st.location=(a+b)/2;st.rotation_euler=(-.4,0,pi)
            r=ez((t-tc+.45)/.35);d.o.rotation_euler=(0,0,pi*(1-.62*g));W0=V((.66,2.40,.66));W1=V((.36,1.74,.92));w=W0.lerp(W1,g);inv=d.o.matrix_basis.inverted();L0=inv@w;L0=L0/(d.top/1.66);k0=V((-.20,-.16,.95));L=k0.lerp(L0,max(r,g));anak(d,spine=(.10*(1-g),0,0),head=(-.02,.0,-.35*g),jaw=.12+.15*g,senyum=1.8,naik=1.,lid=0.,**{'hand.R':(tuple(L),(-1,.4,-.4),(0,-1,.1),(1,0,0)),'curl.R':.35+.35*r})
            up();p=(d.o.matrix_world@d.pm['finger3-3.R']).translation if u>=0 else S0_;sk_.location=p;sk_.rotation_euler=(0,0,-1.2*g);q=V(p)+(V((0,-.04,0)) if u<0 else V((.03,0,-.03)));kf([q,q+V((.05,-.03,-.10)),(.95,2.25,.12 if u<0 else .35),(1.15,1.9,.015),(1.25,1.0,.015),(1.35,-.6,.015)]);cam((.12,-1.25,1.34),(.13,1.5,.86),30,None)
    elif shot=='D4':   # Dodooo!
        rumahku(jam=(16,10),krg=0);h=kamu();h.o.location=(0,1.2,0);ML=MLT('K4');light('AREA',(.4,-.5,2.),(0,1.2,1.4),12,.5,(1,.92,.84))
        def upd(t):m=ML(t);k=pegas((t+.05)/.2);j=sn(t*60)*.010;a=((.31,-.26,1.24+j),(1,.5,-.6),(-.12,-.25,.95),(-.85,-.45,.0));diri(h,spine=(.14*k,0,j*3),neck=(.04,0,0),head=(-.14-.05*m,j*3,.05),bahu=.12*k,jaw=.35+.8*m,senyum=-.6,naik=.5,cemas=-1.9,lid=-.3,**{'hand.L':a,'hand.R':cermin(a),'curl.L':.9,'curl.R':.9});cam((.05,-.30,1.36),(0,1.15,1.36),32,None)
    else:
        I=burini();d=dodo();rumahku(jam=(16,10),krg=0);I.o.location=(.12,1.25,0);d.o.location=(-.34,1.08,0);sk_=stopkontak(1.9,.4);kf=kabel([(0,0,0)]*4);ML=MLT('R4');light('AREA',(.4,-.5,2.),(0,1.2,1.3),12,.5,(1,.95,.88))
        def upd(t):
            m=ML(t);s=sn(t*7.5);I.o.rotation_euler=(0,0,0);diri(I,spine=(0,.05*s,.12*s),neck=(0,0,0),head=(-.04-.04*m,.20*s,.0),bahu=.08,jaw=.08+.65*m,senyum=1.6,naik=1.2,lid=.55,**{'hand.L':BHU,'hand.R':cermin(BHU),'curl.L':.1,'curl.R':.1});anak(d,spine=(0,0,.05*s),head=(-.06,.06*s,0),jaw=.16,senyum=1.8,naik=1.,lid=.0,**{'hand.R':PEG(-1,.17,-.32,1.18),'curl.R':GG});up();p=(d.o.matrix_world@d.pm['finger3-3.R']).translation;sk_.location=p;sk_.rotation_euler=(-1.2,0,0);kf([p+V((0,0,-.03)),p+V((-.03,-.05,-.25)),p+V((-.12,-.05,-.75)),(-.9,.8,.01)]);cam((-.06,-1.0,1.36),(-.06,1.2,1.08),34,None)
elif shot=='E1':   # hampir meledak
    rumahku(jam=(16,15),krg=0);h=kamu();I=mamah();h.o.location=(.06,1.0,0);I.o.location=(-.42,1.20,0);I.o.rotation_euler=(0,0,.30);ML=MLT('M1');light('AREA',(.3,-.5,2.),(0,1.2,1.4),12,.5,(1,.90,.82))
    def upd(t):
        m=ML(t);j=sn(t*57)*.006;b=.5+.5*sn(t*3);h.o.location=(.06+j,1.0-.03*b,0);a=((.24,-.30,1.16+j),(1,.5,-.6),(-.15,-.35,.92),(-.85,-.45,.0))
        diri(h,spine=(.12+.04*b,0,j*4),neck=(.04,0,0),head=(-.05,j*4,.03),bahu=.16,jaw=.05,senyum=-1.6,naik=-.5,cemas=-2.,lid=-.25,**{'hand.L':a,'hand.R':cermin(a),'curl.L':.92,'curl.R':.92});diri(I,spine=(.02,0,-.05),neck=(.02,0,0),head=(-.02,-.10,-.12+.02*sn(t*8)),jaw=.02+.22*m,senyum=1.6,naik=1.1,cemas=.9,lid=-.1,look=(.12*sn(t*2.5),0),**{'hand.L':((.25,-.30,1.36+.01*b),(1,.4,-.4),(.45,-.85,-.10),(-.1,.1,-1)),'curl.L':.35,'hand.R':((-.12,-.30,1.12),(-1,.4,-.5),(.3,-.8,.5),(.2,-.3,-.9)),'curl.R':.15});cam((.02,-.62,1.46),(.0,1.1,1.34),33,None)
elif shot[0]=='F':
    if shot in('F1','F2'):   # mau spidol
        rumahku(jam=(17,0),pintu=1.7,krg=0);h=kamu();I=burini();d=dodo();sp_=spidol();h.o.location=(.42,1.22,0);h.o.rotation_euler=(0,0,-.50);d.o.location=(-.04,1.08,0);I.o.location=(-.48,1.40,0);I.o.rotation_euler=(0,0,.55);ML=MLT('T4') if shot=='F1' else MLT('R5');light('AREA',(.1,-.6,2.1),(0,1.2,1.2),15,.7,(1,.94,.86))
        def upd(t):
            m=ML(t);s=sn(t*12);j=sn(t*24)*.02;f1=shot=='F1';d.o.rotation_euler=(0,0,.35);d.o.location.z=.025*abs(s)*f1
            anak(d,spine=(0,0,.05*s*f1),neck=(0,0,.10),head=(-.20-.05*m*f1,.05*s,.30),jaw=.15+(.85*m if f1 else .12),**({**NANGIS,'lid':.55} if f1 else {**NANGIS,'lid':.0}),**{'hand.L':((.24,-.32,1.42+.03*s*f1),(1,.4,-.5),(.0,-.55,.8),(-.3,-.8,-.3)),'hand.R':((-.10,-.36,1.42-.03*s*f1),(-1,.4,-.5),(.0,-.55,.8),(.3,-.8,-.3)),'curl.L':.15,'curl.R':.15})
            diri(h,spine=(-.04,0,0),neck=(0,0,.0),head=(.02,.0,.25 if f1 else -.05),look=(-.10,-.08 if f1 else 0),jaw=.10,senyum=-1.1,naik=.7,cemas=.9 if f1 else .2,lid=-.1,**{'hand.L':((.37,-.17,1.47),(1,.4,-.6),(-.1,-.25,1.),(-.9,-.3,.1)),'curl.L':GG});genggam(h,sp_,'.L')
            diri(I,spine=(.05 if not f1 else 0,0,.0),neck=(.02,0,0),head=(-.02-.06*m*(not f1),.08,.10+j*(not f1)),jaw=.08+(.95*m if not f1 else 0),senyum=-.5,naik=.5,cemas=-1.0,lid=-.15 if not f1 else .25,**{**PINGR,'hand.L':((.24,-.40,1.32+(.04*m if not f1 else 0)),(1,.4,-.6),(.25,-.95,.15),(-.3,-.1,-1)) if not f1 else PING['hand.L'],'curl.L':TJ if not f1 else .35});cam((.04,-1.25,1.44),(.05,1.25,1.12),31,None) if f1 else cam((.10,-.85,1.52),(.03,1.25,1.24),32,None)
    elif shot=='F3':   # pintu ditutup
        G=rumahku(jam=(17,5),pintu=1.7,krg=0);MV.append(G['pintu']);I=burini();d=dodo();h=kamu();sp_=spidol();I.o.location=(-.28,3.05,0);d.o.location=(-.66,2.90,0);h.o.location=(.42,1.55,0);h.o.rotation_euler=(0,0,2.55);tt_=WK['tutup'];light('AREA',(-.5,4.6,2.4),(-.5,2.9,1.1),40,1.,(1,.93,.80));light('AREA',(-.9,.4,1.9),(.3,1.6,1.3),10,.6,(1,.93,.84))
        def upd(t):
            w=sn(t*10);k=ez((t-tt_+.30)/.32);q=ez((t-tt_-.45)/.5);G['pintu'].rotation_euler=(0,0,-1.7*(1-k));ds=k>.97
            for o in [I.o,d.o,sp_]:
                for c in [o]+list(o.children_recursive):c.hide_render=ds
            diri(I,head=(-.08,.10,0),senyum=1.2,jaw=.08,naik=.8,lid=.35,**{**PING,**PINGR});anak(d,head=(-.05,.12*w,0),spine=(0,0,.05*w),senyum=1.8,jaw=.25,naik=1.,lid=.0,**{'hand.R':((-.28,-.22,1.52+.04*w),(-1,.3,-.5),(.1,-.1,1),(1,0,0)),'curl.R':GG});genggam(d,sp_,'.R')
            h.o.rotation_euler=(0,0,2.75-2.55*q);diri(h,spine=(.02,0,0),neck=(.03,0,0),head=(.02+.16*q,0,.15*(1-q)),jaw=.05,senyum=-.4+.2*q,naik=.2+.5*q,cemas=.3,lid=max(.05,kedip(1.4,t)),look=(0,-.08*q),**{'hand.L':P2(LUR,((.10,-.30,1.24),(1,.4,-.5),(-.4,-.6,.6),(-.7,.4,.3)),q),'curl.L':.3+.45*q});cam((.05,-.55,1.44),(-.02,2.0,1.16),30,None)
    elif shot=='F4':
        rumahku(jam=(17,5),krg=0);h=kamu();h.o.location=(0,1.2,0);sp_=spidol();ML=MLT('K5');light('AREA',(.4,-.5,2.),(0,1.2,1.4),10,.5,(1,.92,.84))
        def upd(t):m=ML(t);k=ez(t/.25);diri(h,spine=(.05,0,0),neck=(.04,0,0),head=(.06-.03*m,.06,-.08),look=(-.08,-.10),jaw=.10+.6*m,senyum=-.4,naik=1.3*k,cemas=.8,lid=-.5*k,**{'hand.R':PEG(-1,.10,-.34,1.36),'curl.R':GG});genggam(h,sp_,'.R');cam((.0,-.30,1.46),(0,1.2,1.40),36,None)
    else:   # F5 tulisan PERMANEN
        rumahku(jam=(17,5),krg=0);e=spidolbesar();light('AREA',(-.2,.0,1.8),(0,.95,1.3),5,.5,(1,.96,.90));h=kamu();h.o.location=(0,1.55,0)
        def upd(t):k=pegas((t+.05)/.35);e.location=(0,.50,1.20);e.rotation_euler=(.0,-.10-.25*(1-k)+.01*sn(t*3),.0);ez_=1;diri(h,spine=(.05,0,0),neck=(.03,0,0),head=(.02,.04*sn(t*3),0),jaw=.55,senyum=-.6,naik=1.6,cemas=1.2,lid=-.75,look=(0,-.10));cam((0,-.46,1.34),(0,.9,1.32),32,None)
elif shot[0]=='G':
    if shot in('G1','G2'):   # rumah & mobil Bu Rini
        temboksebelah();sampingan();buangdepan();light('AREA',(-1.5,13.8,4),(0,8.5,.8),260,3,(1,.95,.88))
        if shot=='G1':
            k_=ayam_();k_[0].location=(.55,7.9,.10);k_[0].rotation_euler=(0,0,pi-.6);MV.append(k_[0])
            def upd(t):s=sn(t*7);k_[1].rotation_euler=(.35*max(0,s),0,.3*sn(t*2));k_[0].location.x=.55-.12*t;cam((.9,12.6,1.75),(-.05,4.0,1.95),36,None)
        else:
            mobil(-.35,8.75,pi);I=burini();d=dodo();sp_=spidol(buka=1,s=1.6);I.o.location=(-.95,9.95,-.07);I.o.rotation_euler=(0,0,pi-.35);d.o.location=(.62,10.15,-.07);d.o.rotation_euler=(0,0,pi+.15);ML=MLT('R6');light('AREA',(.4,13.2,1.9),(-.1,10,1.1),60,1.0,(1,.95,.88))
            def upd(t):
                m=ML(t);k=pegas((t+.05)/.25);j=sn(t*50)*.006;w=sn(t*8);a=((FR_[0][0]+j,FR_[0][1],FR_[0][2]-.12*(1-k)),*FR_[1:]);diri(I,spine=(-.05,0,j*3),neck=(0,0,0),head=(-.12-.05*m,j*4,-.05),jaw=.55+.6*m,senyum=-1.2,naik=1.6,cemas=1.5,lid=-.65,**{'hand.L':a,'hand.R':cermin(a),'curl.L':.25,'curl.R':.25})
                anak(d,spine=(-.05,0,.05*w),head=(-.08,.10*w,.0),jaw=.22,senyum=1.9,naik=1.,lid=.0,**{'hand.L':((.30,-.18,1.56+.03*w),(1,.3,-.5),(.05,-.1,1),(-1,0,0)),'curl.L':GG});genggam(d,sp_,'.L');cam((.10,13.30,1.50),(-.10,9.2,.95),28,None)
    else:   # G3 suami berkumis kucing
        N1['full']=1;kam(kursi=1);h=suami();tidurkan(h);d=dodo();d.o.location=(-.02,.42,0);d.o.rotation_euler=(0,0,-.35);sp_=spidol(buka=1,s=1.6);light('AREA',(-.2,-.5,2.2),(-.62,1.0,.7),12,.5,(1,.95,.88))
        def upd(t):
            b=sn(t*2.6);v=max(0,b);k=pegas((t-.45)/.35) if t>.45 else 0;tidur(h,t,jaw=.10+.35*v,head=(.10,.10,.10),neck=(.10,0,0),senyum=.2,naik=.1,lid=1.);d.o.location=(.04,.86,-.62*(1-min(1.05,k)));anak(d,spine=(0,0,.05*sn(t*6)),head=(-.05,.10,-.05),jaw=.22,senyum=1.9,naik=1.,lid=.0,**{'hand.L':((.26,-.20,1.50),(1,.3,-.5),(.05,-.1,1),(-1,0,0)),'curl.L':GG});genggam(d,sp_,'.L');cam((-.20,-.10,1.95),(-.37,1.02,.64),32,None)
elif shot[0]=='H':
    rumahku(jam=(7,30),pintu=1.7 if shot!='H2' else 0,krg=0)
    if shot!='H2':   # Bu Rini nangis
        I=burini();ts=tasmahal();ML=MLT('R7') if shot=='H1' else MLT('R8');I.o.location=(0,1.35,0);light('AREA',(.4,-.5,2.),(0,1.2,1.4),12,.5,(1,.95,.88))
        def upd(t):
            m=ML(t);s=sn(t*16);j=sn(t*34)*.01;diri(I,spine=(.03+.02*s,0,.04*sn(t*4)),neck=(.02,0,0),head=(-.10-.05*m,.12*sn(t*4),j),bahu=.10+.05*s,jaw=.18+.85*m,**NANGIS,**{'hand.R':((-.20,-.40,1.40+.012*s),(-1,.4,-.6),(-.05,-.9,.35),(.95,0,0)),'curl.R':GG,'hand.L':((.20,-.24,1.44),(1,.4,-.4),(-.25,.10,1.),(-.95,.1,.1)) if shot=='H1' else ((.17,-.42,1.20+.03*m),(1,.4,-.6),(-.85,-.35,.2),(0,-.3,1)),'curl.L':.2});genggam(I,ts,'.R');ts.rotation_mode='XYZ';ts.rotation_euler=(0,.05*s,.12);cam((-.03,-.78,1.42),(-.03,1.3,1.22),33,None) if shot=='H1' else cam((-.02,-.52,1.44),(-.05,1.3,1.27),33,None)
    else:   # kompak
        h=kamu();I=mamah();h.o.location=(.30,1.2,0);I.o.location=(-.30,1.24,0);h.o.rotation_euler=(0,0,-.10);I.o.rotation_euler=(0,0,.10);c1=cangkir();c2=cangkir();MK_=MLT('K6');MM_=MLT('M2');tk=WK['kompak'];light('AREA',(.2,-.6,2.1),(0,1.2,1.4),14,.6,(1,.95,.88))
        def upd(t):
            q=ez((t-.05)/.22)*(1-ez((t-tk+.32)/.28));n=hal(2,t,.5)
            for o,c,ml,sg in((h,c1,MK_,1),(I,c2,MM_,-1)):
                m=ml(t)*(t>tk-.1);z=o.eyeC[0].z;a=V((-.13,-.33,z-.30)).lerp(V((-.075,-.225,z-.150)),q);diri(o,spine=(.0-.03*q,0,0),neck=(0,0,0),head=(.0-.10*q-.02*m,.05*sg*(1-q)+.02*n,0),jaw=.04+.55*m+.10*q,senyum=.75*(1-q),naik=.25+.3*m,cemas=.1,lid=max(.38+.35*q,kedip(1.1,t)),**{'hand.R':(tuple(a),(-1,.4,-.7),(.35,-.85,.25),(.80,.35,.35)),'curl.R':(.5,.55,.65,.72,.5),'hand.L':LUR,'curl.L':.3});tempeltangan(o,c,'.R',(-.032,-.01,-.045+.01*q));c.rotation_euler=(-.55*q,0,.3)
            cam((0,-.78,1.46),(0,1.2,1.32),33,None)
elif shot[0]=='I':
    rumahku(jam=(8,0),krg=0)
    if shot=='I3':
        d=dodo();d.o.location=(.0,2.05,0);sp_=spidol(buka=1,s=1.6);ML=MLT('T5');light('AREA',(.1,.6,1.6),(0,2.1,.9),8,.5,(1,.96,.90))
        d.o.location=(.32,1.95,0)
        def upd(t):
            m=ML(t);w=sn(t*4);anak(d,spine=(0,0,.05*w),neck=(.03,0,0),head=(.02-.05*m,.14*w,.0),jaw=.10+.55*m,senyum=1.7,naik=1.2,cemas=.7,lid=-.25,look=(0,.06),**{'hand.R':((-.24,-.30,1.16),(-1,.4,-.6),(.05,-.35,.95),(.95,.1,.1)),'curl.R':GG,'hand.L':((.13,-.20,.98),(1,.4,-.3),(-.85,-.3,.2),(-.1,1,.1)),'curl.L':.4});genggam(d,sp_,'.R');z=d.eyeC[0].z*.74;cam((.28,.72,z+.10),(.31,1.95,z-.09),37,None)
    else:
        h=kamu();h.o.location=(-.18,1.15,0);d=dodo();d.o.location=(.42,2.0,0);sp_=spidol(buka=1,s=1.6);ML=MLT('K7') if shot=='I2' else (lambda t:0);light('AREA',(.2,-.6,2.1),(0,1.2,1.4),14,.6,(1,.95,.88))
        if shot!='I2':
            for o in [d.o,sp_]:
                for c in [o]+list(o.children_recursive):c.hide_render=True
            h.o.location=(0,1.15,0)
        def upd(t):
            m=ML(t);w=sn(t*6)
            if shot=='I1':
                s=abs(sn(t*10));a=((.10,-.23,1.03),(1,.4,-.4),(-.9,-.1,.1),(-.1,1,0));tb(h,1+.010*s,1-.014*s);diri(h,spine=(-.06-.06*s,0,.05*w),neck=(0,0,0),head=(-.12-.06*s,.06*w,0),jaw=.5+.35*s,senyum=1.8,naik=.8,cemas=.5,lid=.72,**{'hand.L':a,'hand.R':cermin(a),'curl.L':.3,'curl.R':.3});cam((0,-.80,1.42),(0,1.15,1.24),34,None)
            elif shot=='I2':
                k=ez((t-.10)/.35);diri(h,spine=(-.02,0,.10*k),neck=(0,0,.30*k),head=(-.02-.03*m,0,.62*k),look=(.22*k,0),jaw=.22*(1-k)+.10+.55*m,senyum=1.4*(1-k)-.5*k,naik=.8+.7*k,cemas=.9*k,lid=-.55*k);anak(d,spine=(0,0,.05*w),head=(-.06,.12*w,.10),jaw=.18,senyum=1.9,naik=1.,lid=.0,**{'hand.R':((-.28,-.20,1.52+.03*w),(-1,.3,-.5),(-.05,-.1,1),(1,0,0)),'curl.R':GG});genggam(d,sp_,'.R');cam((.05,-.72,1.40),(.08,1.4,1.12),32,None)
            else:
                k=pegas((t+.05)/.25);j=sn(t*55)*.007;a=((FR_[0][0]+j,FR_[0][1],FR_[0][2]-.12*(1-k)),*FR_[1:]);diri(h,spine=(-.04,0,j*3),head=(-.10,j*4,0),jaw=1.05,senyum=-1.,naik=1.6,cemas=1.5,lid=-.7,**{'hand.L':a,'hand.R':cermin(a),'curl.L':.25,'curl.R':.25});cam((0,-.42,1.46),(0,1.15,1.36),34,None)
elif shot=='J1':   # penutup
    rumahku(jam=(8,5),krg=1);h=kamu();I=mamah();J=burini();d=dodo();R=robot(1.35);sp_=spidol(buka=1,s=1.6);ts=tasmahal();light('AREA',(.2,-1.6,2.3),(0,1.1,1.2),30,1.,(1,.95,.88))
    for o,x,y,a in((h,-.16,1.35,0),(I,-.66,1.45,.12),(J,.62,1.45,-.12),(d,.24,1.0,-.05)):o.o.location=(x,y,0);o.o.rotation_euler=(0,0,a)
    R['kepala'].rotation_euler=(0,.35,.3);R['kepala'].location=(.012,0,.226)
    def upd(t):
        a=2*pi*t/(47/24*2);n=cs(a);s=sn(a*3+1.57);diri(h,spine=(.02,0,.02*n),head=(-.02,.05*n,.0),jaw=.30,senyum=1.2,naik=.8,lid=.05,**{'hand.R':PEG(-1,.05,-.34,1.10),'hand.L':PEG(1,.13,-.33,1.06),'curl.L':.4,'curl.R':.4});up();g=((h.o.matrix_world@h.pm['finger3-1.L']).translation+(h.o.matrix_world@h.pm['finger3-1.R']).translation)/2;R['e'].location=g+V((0,-.045,-.17))
        diri(I,spine=(.02,0,.02*n),head=(-.02,-.05*n,0),jaw=.18,senyum=1.3,naik=.7,lid=.06,**{'hand.R':((-.32-.05*s,-.20,1.42),(-1,.2,-.5),(-.25*s,-.1,1),(.05,-1,0)),'curl.R':.08});diri(J,spine=(.02,0,-.02*n),head=(-.02,.05*n,.05),jaw=.10,senyum=-1.0,naik=.8,cemas=1.3,lid=.15,**{'hand.L':((.25,-.12,1.02),(1,.5,-.2),(.1,-.6,-.75),(-.95,.1,-.1)),'curl.L':.75});genggam(J,ts,'.L');ts.rotation_mode='XYZ';ts.rotation_euler=(0,0,.1)
        anak(d,spine=(0,0,.04*n),head=(-.05,.08*n,0),jaw=.24,senyum=1.9,naik=1.,lid=.0,**{'hand.L':((.28,-.18,1.52+.02*s),(1,.3,-.5),(.05,-.1,1),(-1,0,0)),'curl.L':GG});genggam(d,sp_,'.L');cam((0,-2.15,1.42),(0,1.2,.98),31,None)
elif shot=='XTN':   # gambar thumbnail
    temboksebelah();sampingan();buangdepan();mobil(-.10,8.9,pi);I=burini();d=dodo();sp_=spidol(buka=1,s=1.9);I.o.location=(-.42,11.15,-.12);I.o.rotation_euler=(0,0,pi-.20);d.o.location=(.24,11.80,.10);d.o.rotation_euler=(0,0,pi+.10);light('AREA',(-1.5,13.8,4),(0,8.5,.8),260,3,(1,.95,.88));light('AREA',(.8,13.4,1.8),(0,10.8,1.1),60,.8,(1,.95,.88))
    def upd(t):
        diri(I,spine=(-.03,0,0),head=(-.06,0,-.05),jaw=1.05,senyum=-1.2,naik=1.6,cemas=1.5,lid=-.65,**{'hand.L':FR_,'hand.R':cermin(FR_),'curl.L':.25,'curl.R':.25});anak(d,spine=(-.03,0,.05),head=(-.06,.10,.0),jaw=.22,senyum=1.9,naik=1.,lid=.0,**{'hand.L':((.30,-.22,1.42),(1,.3,-.5),(-.05,-.2,1),(-1,0,0)),'curl.L':GG});genggam(d,sp_,'.L');cam((.02,13.45,1.20),(-.02,10.2,1.32),33,None)
elif shot=="LM1" or shot=='LM2':
    N1['full']=1;box('lt',(0,0,-.05),(9,9,.1),mat('abu1',(.45,.47,.50),.9),0);box('bk',(0,2,2),(9,.1,5),mat('abu1',(.45,.47,.50),.9),0);dunia((.8,.85,.95),.5);light('AREA',(-1.6,-2.6,2.6),(0,0,1.2),120,1.2,(1,.93,.84));light('AREA',(2.2,-1.6,1.8),(0,0,1.2),40,1.2,(.8,.9,1));light('AREA',(0,1.6,2.6),(0,0,1.4),50,1,(1,.9,.8))
    L_=[burini(),dodo(),suami()];[setattr(h.o,'location',(-.75+.75*i,0,0)) for i,h in enumerate(L_)]
    def upd(t):
        for i,h in enumerate(L_):diri(h,jaw=.2,naik=.4,senyum=.9)
        f=round(t*24)
        if f==0:cam((0,-5.2,1.1),(0,0,.86),36,None)
        elif f==1:cam((-.75,-1.05,1.52),(-.75,0,1.48),50,None)
        elif f==2:z=L_[1].eyeC[0].z*.74;cam((0,-.95,z+.02),(0,0,z),50,None)
        else:cam((.75,-1.05,1.55),(.75,0,1.52),50,None)
elif shot=='LM3':
    rumahku();mejakecil(.0,.9);R=robot(1.3);R["e"].location=(-.25,.8,.72);a,akf=akuarium(.35,1.3,.5);h=hp_();h.location=(.35,1.22,.66);T=tv(-.55,2.3,1.2);T[1].default_value=1.;stopkontak(.9,.45);sofaku(-1.4,.9,pi/2);c=cangkir();c.location=(.15,.75,.72);p=stik();p.location=(.0,.72,.74);p.rotation_euler=(.6,0,0);ts=tasmahal();ts.location=(.38,.72,1.10);q=spidol(buka=1);q.location=(.27,.70,.82)
    def upd(t):akf(t);cam((0,-1.6,1.5),(0,1,.95),32,None)
elif shot=='LM4':
    N1['full']=1;temboksebelah();sampingan();buangdepan();mobil(-.2,8.9,pi);h=burini();h.o.location=(-.9,7.7,0);h.o.rotation_euler=(0,0,pi)
    light('AREA',(-1,14,4),(0,8.5,.8),300,3,(1,.95,.88))
    def upd(t):diri(h);cam((1.6,14.3,1.9),(-.2,8.6,.95),36,None) if t<.01 else cam((-1.8,13.6,1.6),(-.2,8.6,.95),36,None)
elif shot=='LM5':
    N1['full']=1;box('bk',(0,.6,1),(9,.1,5),mat('abu1',(.45,.47,.50),.9),0);dunia((.8,.85,.95),.6);light('AREA',(-.6,-1.2,1.6),(0,0,1),14,.5);e=spidolbesar();e.location=(0,0,1)
    def upd(t):cam((0,-1.1,1.0),(0,0,1),50,None)
