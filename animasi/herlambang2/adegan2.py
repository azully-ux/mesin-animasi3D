"""Part 2: Yang Makan"""
if shot in('M1','M2','M3','M4','M5','M6','M7','M8'):   # meja makan, posisi sama persis dengan akhir Part 1
    SPT[0]=0;G=ruang(wc=0,foto=0);x,y=MJ;H=herlambang(1,0,(.035,.085,.095));B=bimo();I=tante();LL=[(B,x-.50,y+.58,.45),(H,x,y+.70,0),(I,x+.50,y+.58,-.45)];D=[]
    for h,a,b,r in LL:taruhs(h,a,b,r);kursi(a,b,r);D.append(duduk(h,-.40))
    TG=lambda s:((s*.17,-.38,.835),(s,.35,-.5),(-s*.3,-1,0),(0,0,-1));light('AREA',(x,y-1.4,1.9),(x,y+.6,1.2),12,.9,(1,.90,.78));DS={'hand.L':TG(1),'hand.R':TG(-1),'curl.L':.3,'curl.R':.3}
    KY=lambda t,s=7.:abs(sn(t*s))   # kunyah
    def rB(t,**k):diri(B,**D[0],**hdp(3,t,**{**dict(spine=(.13,0,.10),neck=(.05,0,.12),head=(.03,0,.36),look=(.10,0),lid=.12,naik=.4,senyum=.8),**DS,**k}))
    def rH(t,**k):diri(H,**D[1],**hdp(1,t,**{**dict(spine=(.12,0,0),neck=(.06,0,0),head=(.04,0,0),lid=.0,naik=.8,cemas=1.2,senyum=-.6),**DS,**k}))
    def rI(t,**k):diri(I,**D[2],**hdp(6,t,**{**dict(spine=(.12,0,0),neck=(.05,0,-.1),head=(.04,0,-.30),look=(-.06,0),lid=.05,naik=.6,senyum=1.0),**DS,**k}))
    if shot=='M1':   # merem, tangan di mulut... kosong
        kg=keringat(H);up();b0=dict(D[1],spine=(.12,0,0),neck=(.06,0,0),head=(.04,0,0));HK=kemulut(H,b0)
        def upd(t):
            a=ez((t-.62)/.22);b=ez((t-1.05)/.35);g=.003*sn(t*41)*(1-a);h_=((HK[0][0]+g-.045*b,HK[0][1]-.04-.07*b,HK[0][2]-.02-.015*b),)+HK[1:];rH(t,spine=(.12-.03*b,0,0),head=(.04+.05*b,0,-.10*b),look=(-.06*b,-.07*b),lid=1-1.35*a,naik=.3+1.0*a,cemas=1.5,senyum=-.8,jaw=.26-.16*a+.12*b,**{'hand.R':h_,'curl.R':(.30,.40,.6,.75,.85),'curl.L':.75});kg(t,1.);rB(t,senyum=1.3,head=(.03,0,.42+.35*b),look=(.12*(1-b),0));rI(t);kamera(V((x,y-.18,1.20)).lerp(V((x+.02,y-.12,1.19)),ez(t/2.2)),V((x,y+.66,1.155)).lerp(V((x,y+.66,1.10)),ez(t/1.2)),34+3*ez(t/2.2))
    elif shot in('M2','M4'):   # Sekar ngunyah; keceplosan
        ml=Mu('SK1') if shot=='M2' else Mu('SK2','SK3');pm=permen(.014,3);b0=dict(D[2],spine=(.12,0,0),neck=(.05,0,-.1),head=(.04,0,-.30));HK=kemulut(I,b0);TT=tutupmulut(I,'.L');TK=W1('SK1',1.6);TC=W1('M4t',2.3);TS=W1('SK3',2.8)
        def upd(t):
            if shot=='M2':d=ez((t-TK+.25)/.3);c=0;p=0;q=.07+.16*KY(t,8.5)*(1-d);nk=.6+.5*d
            else:c=ez((t-TC)/.13)*(1-ez((t-TS+.12)/.16));p=ez((t-TS+.10)/.22);q=.04;d=0;nk=.55+.9*c+.4*p
            h_=((HK[0][0]-.015,HK[0][1]-.035,HK[0][2]-.045),)+HK[1:];o=dict(head=(.04-.05*d-.04*c+.03*sn(t*8.5)*(shot=='M2')*(1-d),.05*sn(t*2)+.06*p,-.30-.30*p),look=(-.06-.08*p+.10*sn(t*11)*c,0),lid=.05+.28*d*(t<TK+.8)-.42*c,naik=nk,cemas=1.0*c,senyum=1.0-.9*c,jaw=q+.44*ml(t)*(1-c))
            if shot=='M2':o.update({'hand.R':h_,'curl.R':(.35,.45,.6,.75,.85)})
            else:o.update({'hand.L':lh(lh(TG(1),((.24,-.34,1.10),(1,.3,-.5),(.1,-.6,.8),(0,.3,-1)),ez(t/.3)*(1-c)),TT,c),'curl.L':.25,'hand.R':lh(TG(-1),((-.26,-.34,1.05),(-1,.3,-.5),(-.75,-.45,.35),(0,.1,-1)),p),'curl.R':(.75,.05,.85,.9,.9) if p>.3 else .3})
            rI(t,**o);up()
            if shot=='M2':jepit(I,pm)
            rH(t,head=(.04,0,.35),look=(.12,0),lid=-.3,jaw=.18);rB(t);e=(x+.50,y+.52,1.16);kamera(V((x+.13,y-.16,1.22)).lerp(V((x+.19,y-.04,1.20)),ez(t/4)),(x+.455,y+.55,1.075),40)
    elif shot=='M3':   # bertiga, lalu kamera nyamperin Heri: polisi
        TG_=W1('M3g',2.4)
        def upd(t):
            q=ez((t-TG_)/.75);rI(t,jaw=.05+.13*KY(t,8),head=(.02+.03*sn(t*8),.05*sn(t*3),-.10),lid=.25);rH(t,head=(.02,0,.34*(1-q)-.42*q),look=(.12-.24*q,0),lid=-.25,naik=1.1,cemas=1.6,jaw=.10);rB(t,jaw=.04+.12*KY(t,7),head=(.05-.05*q,.03*sn(t*2),.30-.22*q),look=(.06,-.03),senyum=.9);kamera(V((x+.02,y-1.12,1.36)).lerp(V((x-.33,y-.28,1.20)),q),V((x,y+.62,1.10)).lerp(V((x-.475,y+.56,1.075)),q),32+5*q)
    elif shot=='M5':   # Heri berhenti ngunyah, megang rambut, lalu curiga
        ml=Mu('HE1');T4=W1('SK4',.95);T1=W1('HE1',3.2);RB=((-.150,-.15,B.top+D[0]['root'][0][2]-.050),(-1,-.35,-.75),(.55,.45,.35),(.75,.1,-.45))
        def upd(t):
            a=ez((t-.25)/.25)*(1-ez((t-T4-.35)/.3));c=ez((t-T4-1.05)/.25);l=ez((t-T1+.2)/.3);rB(t,spine=(.13+.05*l,0,.10+.10*c),jaw=.05+.12*KY(t,7)*(t<.12)+.44*ml(t),head=(.03+.03*l,.10*a,.30+.22*c),look=(.08+.05*c,.10*a*(1-c)),lid=-.10*a+.20*l,naik=.3+.8*a*(1-c)+.3*c,cemas=.9*a-1.1*c,senyum=-.8*max(a,c),**{'hand.R':lh(TG(-1),RB,a),'curl.R':.3});rH(t,look=(-.12,0),head=(.02,0,-.4));rI(t);kamera(V((x-.24,y-.30,1.20)).lerp(V((x-.27,y-.16,1.19)),ez(t/4)),(x-.475,y+.56,1.07),40)
    elif shot=='M6':   # mulutnya disumpel: tempe, bakwan, kerupuk
        ml=Mu('H1');ms=Mu('SK5');T=[W1('M6p',.95),W1('M6b',2.6),W1('M6c',3.8)];F=[tempe(),bakwan(),kerupuk()];kg=keringat(H)
        def upd(t):
            n=sum(t>=q for q in T);rI(t,spine=(.12-.05*(n>0),0,0),head=(-.02-.05*(n>0),.04*sn(t*3),-.12),look=(-.10,0),lid=.05-.35*(n>0),naik=.6+.6*(n>0),cemas=.8*(n>0),senyum=.6*(n==0),jaw=(.05+.44*ms(t)) if t<T[0]-.06 else (.42 if n<1 else .30+.05*KY(t,6)));up();mw=kpl_w(I,MLT0(I)+V((0,-.012,-.004)))
            i=min(range(3),key=lambda j:abs(t-T[j]) if t<T[j]+.25 else 9);u=0
            for j,q in enumerate(T):u=max(u,ez((t-q+.34)/.30)*(1-ez((t-q-.10)/.35)))
            m=lokal(H,mw);tj_=(tuple(m+V((-.150,.010,-.020))),(.55,.75,-.75),(1,.0,.10),(-.1,.25,-1));ist=((.24,-.36,.92),(1,.3,-.5),(.3,-1,.1),(0,0,-1))
            rH(t,spine=(.12,0,.10*u),head=(.03,.05*sn(t*2.5),-.30+.05*sn(t*5)),look=(-.12,0),lid=-.05,naik=1.0,cemas=1.4,senyum=.9,jaw=.03+.42*ml(t),**{'hand.L':lh(ist,tj_,u),'curl.L':(.35,.30,.35,.45,.5)});kg(t,1.)
            for j,(o,q) in enumerate(zip(F,T)):
                if t>=q-.02:
                    M_=I.o.matrix_world@I.pm['head']@I.rest['head'].inverted()@MX.Translation(MLT0(I)+V(((-.012,-.012,.004),(.016,-.016,-.004),(0,-.034,.0))[j]))@MX.Rotation((.1,.3,1.35)[j],4,'X');o.matrix_world=M_
                elif t>q-.75 and (j==0 or t>T[j-1]+.42):jepit(H,o,'.L');o.rotation_euler=(1.2 if j==2 else .2,0,.4)
                else:o.location=(0,0,-5)
            rB(t,senyum=-.6,naik=.2,cemas=-.8,head=(.03,0,.5),look=(.14,0),lid=.18);kamera(V((x+.12,y-.62,1.27)).lerp(V((x+.17,y-.50,1.25)),ez(t/5)),(x+.25,y+.62,1.05),36)
    elif shot=='M7':   # Heri mencondong
        ml=Mu('HE2')
        def upd(t):l=ez(t/.6);rB(t,spine=(.13+.16*l,0,.12),head=(-.02,.06*l,.36),look=(.10,.03),lid=.30,naik=-.1+.35*l,cemas=-1.1,senyum=-.5,jaw=.03+.44*ml(t));rH(t,look=(-.12,0),head=(.02,0,-.4));rI(t);kamera(V((x-.16,y-.24,1.05)).lerp(V((x-.20,y-.12,1.05)),ez(t/1.6)),(x-.46,y+.50,1.07),40)
    else:   # M8: senyum maksa, keringetan; Sekar di samping dengan kerupuk di mulut
        ml=Mu('H2');kg=keringat(H);kr=kerupuk();FT=[tempe(),bakwan()];TE=W1('H2',.2)+2.5
        def upd(t):
            e=ez((t-TE)/.3);rH(t,head=(.03-.02*e,.07*sn(t*2.2),-.22),look=(-.10,.0),lid=-.08+.25*e,naik=1.0,cemas=1.5,senyum=1.2+.5*e,jaw=.03+.42*ml(t));kg(t,1.);rI(t,head=(.02,.05*sn(t*2),.16),look=(.02,.02),lid=-.32,naik=1.2,cemas=.7,senyum=.1,jaw=.30+.06*KY(t,6))
            for o,d,r in((kr,(0,-.034,0),1.35),(FT[0],(-.012,-.012,.004),.1),(FT[1],(.016,-.016,-.004),.3)):up();o.matrix_world=I.o.matrix_world@I.pm['head']@I.rest['head'].inverted()@MX.Translation(MLT0(I)+V(d))@MX.Rotation(r+.05*sn(t*12),4,'X')
            rB(t);kamera(V((x+.10,y-.55,1.25)).lerp(V((x+.13,y-.46,1.24)),ez(t/3)),(x+.21,y+.64,1.06),33)
    _u2=upd
    def upd(t):_u2(t);namabimo(B)
elif shot=='M9':   # jam dinding ngebut satu jam
    N1['full']=1;box('db',(0,1.0,1.8),(4,.1,3),mat('dtg',(.80,.60,.34),.9,noise=.06,scale=2,bump=.3,bscale=30),0);k=WOOD();cyl('jl',(0,.93,1.8),.36,.07,k,rot=(pi/2,0,0),bev=.02,N=64);cyl('jm',(0,.888,1.8),.315,.02,mat('jmk',(.93,.91,.84),.5),rot=(pi/2,0,0),N=64);hm=HT();dunia((.6,.55,.5),.35);light('AREA',(-.9,-1.0,2.7),(0,1,1.8),46,.6,(1,.86,.66))
    for i in range(60):a=i*pi/30;box('tk',(.285*sn(a),.874,1.8+.285*cs(a)),(.010 if i%5==0 else .004,.006,.040 if i%5==0 else .016),hm,0,rot=(0,a,0))
    for i in range(1,13):a=i*pi/6;teks(str(i),(.222*sn(a),.872,1.8+.222*cs(a)-.021),.058,hm)
    J1=emp((0,.862,1.8));box('j1',(0,0,.065),(.020,.006,.17),hm,.003,par=J1);J2=emp((0,.852,1.8));box('j2',(0,0,.105),(.013,.006,.25),hm,.003,par=J2);cyl('js',(0,.848,1.8),.016,.02,mat('emas',(.80,.55,.14),.2,metal=1),rot=(pi/2,0,0))
    def upd(t):u=ez((t-.05)/1.5);J2.rotation_euler=(0,2*pi*u+.02*sn(t*40)*(0<u<1),0);J1.rotation_euler=(0,(7+u)*pi/6,0);kamera(V((.10,-.55,1.86)).lerp(V((.02,-.25,1.81)),ez(t/2.2)),(0,1,1.80),36)
elif shot=='M10':   # Heri pamit; begitu lewat, senyumnya hilang
    pv=teras();pv.rotation_euler.z=1.45;H=taruhs(herlambang(1,0,(.035,.085,.095)),.0,1.62,0);I=taruhs(tante(),.44,1.78,-.12);B=taruhs(bimo(),-.30,.55,0);ml=Mu('HE3');kr=kerupuk();TP_=W1('M10p',1.8)
    def upd(t):
        s=ez((t-TP_)/.3);f=max(0,t-.05)*1.55;B.o.location=(-.27-.01*t,.62-.40*f,getattr(B,'sol',0));tl=1-ez((t-W1('HE3',.3)-1.0)/.4);diri(B,**jalan2(B,f,.40,head=(.0,.05*tl,.75*tl),neck=(.02,0,.35*tl),look=(.10*tl,0),lid=.10+.18*(1-tl),naik=.5*tl-.2,cemas=-.9*(1-tl),senyum=1.1*tl-.5*(1-tl),jaw=.03+.44*ml(t)));namabimo(B)
        w=.30*sn(t*11)*(1-s);diri(H,**hdp(1,t,spine=(.03+.16*s,0,0),neck=(.03,0,0),head=(.02+.12*s,0,-.10),look=(-.05,0),lid=.9*s,naik=.8,cemas=1.2,senyum=1.0-.7*s,jaw=.04+.22*s,**{'hand.R':((-.30-.05*w,-.14,1.36-.35*s),(-1,.3,-.5),(w,-.1,1),(0,-1,0)),'curl.R':.12,'hand.L':SMP('.L')}));diri(I,**hdp(6,t,head=(.02,.05*sn(t*2),-.1),lid=-.25,naik=1.,senyum=.2,jaw=.28,**{'hand.L':SMP('.L'),'hand.R':((-.26,-.16,1.30),(-1,.3,-.5),(w,-.1,1),(0,-1,0)),'curl.R':.12}));up();kr.matrix_world=I.o.matrix_world@I.pm['head']@I.rest['head'].inverted()@MX.Translation(MLT0(I)+V((0,-.034,0)))@MX.Rotation(1.35,4,'X');light_=0;kamera(V((.22,-1.42,1.46)).lerp(V((.16,-1.20,1.44)),ez((t-TP_)/1.2)),V((-.06,1.2,1.20)).lerp(V((.02,1.5,1.24)),ez((t-TP_)/1.)),36)
elif shot=='M11':   # dari dalam lemari: dudukan topinya kosong
    lab(.12);H=taruhs(herlambang(1,0,(.035,.085,.095)),.02,1.02,0);kg=keringat(H);k=mat('lmr',(.10,.055,.028),.6,noise=.4,scale=12);k2=mat('lmr2',(.22,.12,.06),.7,noise=.3,scale=14)
    for s in(-1,1):box('ld',(s*.47,.0,1.45),(.04,.70,1.5),k2,0)
    box('la',(0,.0,2.06),(1.0,.70,.04),k2,0);box('lr',(0,.05,1.10),(.94,.60,.035),k2,.004);PV=[]
    for s in(-1,1):e=emp((s*.46,.36,1.45));box('pl',(-s*.228,0,0),(.45,.03,1.25),k,.006,par=e);sph('pg',(-s*.40,.03,0),.016,mat('emas',(.80,.55,.14),.2,metal=1),par=e);PV.append((e,s))
    cyl('dkn',(0,.10,1.13),.075,.022,k,.004);cyl('dkn',(0,.10,1.21),.014,.16,k);sph('dkn',(0,.10,1.30),.055,mat('dkk',(.45,.36,.26),.9),(1,1,.75));pl=box('lb',(0,-.02,1.155),(.13,.008,.05),mat('emas',(.80,.55,.14),.2,metal=1),.002);[tabungr((-.32+.05*i,.12,1.118),(.02,.25,.9),.7) for i in range(3)];kristal((.30,.08,1.118),9,.014,3,.035);light('AREA',(.12,-.45,1.80),(0,1.0,1.42),15,.35,(.80,.88,1));teks('TOPI',(0,-.026,1.140),.042,HT());light('AREA',(.0,.35,2.3),(0,1.0,1.4),20,.5,(1,.86,.66))
    def upd(t):
        o=ez((t-.10)/.45);b=ez((t-.80)/.18);l=.16*sn((t-1.1)*6.5)*ez((t-1.15)/.2)*(1-ez((t-2.4)/.2))
        for e,s in PV:e.rotation_euler=(0,0,-s*1.95*o)
        diri(H,**hdp(1,t,spine=(.10+.14*b,0,0),neck=(.04,0,0),head=(.05-.03*b,0,l*.9),look=(l,-.05*(1-b)-.10*b*(t<1.2)),lid=.12-.42*b,naik=.3+1.0*b,cemas=1.7*b,senyum=.5-1.4*b,jaw=.03+.26*b,**{'hand.R':((-.33+.06*b,-.42,1.28),(-1,.3,-.4),(.1,-1,.3),(0,0,-1)),'hand.L':((.33-.06*b,-.42,1.28),(1,.3,-.4),(-.1,-1,.3),(0,0,-1)),'curl.L':.45,'curl.R':.45}));kg(t,b);kamera(V((.10,-.78,1.50)).lerp(V((.05,-.64,1.47)),ez(t/2.8)),(0,.9,1.40),38)
elif shot=='M12':   # di luar: Heri ngeluarin topi hitam dari jaket
    gang();light('AREA',(-.5,-1.9,1.9),(0,.6,1.4),30,.6,(1,.84,.62));light('AREA',(.9,2.6,2.4),(0,.8,1.4),46,.6,(.45,.62,1));B=taruhs(bimo(),0,1.4,0);T=topimeja((0,0,-5));ml=Mu('HE4');TH=W1('M12h',1.35);DJ=((-.02,-.17,1.16),(-1,.35,-.45),(.75,-.1,-.2),(0,1,.2));KL_=((-.10,-.40,1.22),(-1,.35,-.6),(.35,-1,.15),(0,-.1,-1))
    def upd(t):
        f=min(t,TH-.15)*1.6;B.o.location=(0,1.45-.50*f,getattr(B,'sol',0));q=ez((t-TH+.30)/.30);o=ez((t-TH-.10)/.45);s=ez((t-W1('HE4',2.3)-.55)/.3);b=jalan2(B,f if q<1 else round(f),.50*(1-.0*q),lid=.18+.10*o,naik=.0+.3*s,cemas=-1.0*q,senyum=-.4+.9*s,head=(.03+.14*o*(1-s),0,0),look=(-.02*o,-.10*o*(1-s)),jaw=.03+.44*ml(t))
        if q>0:
            fz=B.H['foot.L'].z;b['hand.R']=lh(lh(b['hand.R'],DJ,q),KL_,o);b['curl.R']=.45
            for a,s_ in(('foot.L',1),('foot.R',-1)):p0=b[a][0];b[a]=(tuple(V(p0).lerp(V((s_*.09,-.02*s_,fz)),q)),b[a][1])
        diri(B,**b);namabimo(B)
        if o>.04:topitangan(T,B,'.R',(.11,-.035,-.015),(-.25-.5*(1-o),.15,.2));T.scale=(ez(o*3)*.98+.02,)*3
        else:T.location=(0,0,-5)
        y=B.o.location.y;kamera(V((.16,y-1.75,1.30)).lerp(V((.05,y-1.16,1.36)),ez((t-TH+.2)/1.6)),V((0,y,1.28)).lerp(V((.03,y,1.36)),ez((t-TH)/1.4)),36)
