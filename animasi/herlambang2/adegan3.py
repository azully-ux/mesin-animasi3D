"""Part 3: Topi Siapa?"""
def satpam():
    h=orang('stp',[('head/head-round',.8),('head/head-fat-incr',.7),('nose/nose-scale-horiz-incr',.35),('mouth/mouth-scale-horiz-incr',.2)],1.0,.55,(.56,.40,.30),'short01',(.70,.72,.76),(.03,.035,.07),1,.15);return h
def tangan2(z,w=.15,y=-.40,j=0):return {'hand.L':((w,y,z),(1,.35,-.6),(-.45,-1,.10),(-1,0,-.2)),'hand.R':((-w,y,z),(-1,.35,-.6),(.45,-1,.10),(1,0,-.2)),'curl.L':.40+j,'curl.R':.40+j}
if shot=='S1':   # Heri dari belakang, topi disembunyiin di punggung
    F=sekolah();box('pv',(0,-1,.0),(26,24,.012),tile('pav',(.47,.45,.42),(.42,.40,.38),(.27,.26,.24),.6,.75),0);B=taruhs(bimo(),0,.2,pi);T=topimeja((0,0,0));BR=[Baris(n,x,y,r,('diri','tengok','tengokR')) for n,x,y,r in (('mr1',-1.55,4.0,pi/2),('sw0',-1.15,4.6,2.2),('mr3',1.7,5.0,-pi/2),('sw1',1.25,5.6,-2.4),('mr0',-2.3,6.3,2.0),('mr2',2.4,3.6,-1.9))]
    def upd(t):
        berkibar(F,t);f=t*1.75;y=.0+.52*f;B.o.location.y=y;b=jalan2(B,f,.52,head=(.0,.0,.12*sn(t*2)),lid=.1);b['hand.R']=((-.075,.24,.99),(-1,.75,-.15),(.35,.1,-1),(0,1,0));b['curl.R']=.6;diri(B,**b);topitangan(T,B,'.R',(.09,-.12,-.05),(1.35,0,.1));namabimo(B)
        for i,q in enumerate(BR):d=y-q.b[1];q.pose('diri' if d<-3.1 else ('tengokR' if q.b[0]*1>0 else 'tengok'))
        kamera(V((.55,y-2.0,1.05)).lerp(V((.35,y-1.75,1.12)),ez(t/2.4)),(.02,y+2.2,1.55),32)
elif shot in('S2','S4','S5','S6'):   # berjajar di halaman: siapa yang topinya pas
    F=sekolah();box('pv',(0,-1,.0),(26,24,.012),tile('pav',(.47,.45,.42),(.42,.40,.38),(.27,.26,.24),.6,.75),0);H=taruhs(herlambang(1,0),.95,4.9,-.12);B=taruhs(bimo(),.04 if shot=='S2' else -.02,3.7,0);T=topimeja((0,0,0));light('AREA',(-1.6,1.2,2.6),(.4,4.4,1.4),70,1.6,(1,.94,.86))
    if shot=='S2':
        G2=[taruhs(satpam(),-1.0,5.0,.10),taruhs(ibu2(1),-.32,5.15,.04),taruhs(bapak2(3),.34,5.1,-.04)];ml=Mu('HE5')
        def upd(t):
            berkibar(F,t);u=ez((t-.05)/.4);q=ez((t-W1('HE5')-1.6)/.3);diri(B,**hdp(3,t,spine=(.03,0,.05*q),head=(-.02,.03*sn(t*3),.30*sn(t*1.5)),look=(.05*sn(t*1.5),0),lid=.14,naik=.2,cemas=-.9,senyum=-.1+.4*q,jaw=.03+.44*ml(t),**{'hand.R':lh(SMP('.R'),((-.36,-.26,1.50),(-1,.3,-.6),(-.10,-.3,1),(.9,-.5,0)),u),'curl.R':.45,'hand.L':lh(SMP('.L'),((.20,-.40,1.18),(1,.3,-.5),(-.2,-1,.35),(-.2,0,1)),q),'curl.L':(.8,.1,.8,.85,.9)}));namabimo(B);topitangan(T,B,'.R',(.02,-.01,.03),(.10,.10,.15+.1*sn(t*2)))
            for i,h in enumerate(G2):diri(h,**hdp(i+7,t,head=(.02,.0,(-.25,.0,.2)[i]),look=((-.05,0,.05)[i],.02),lid=-.15,naik=.9,cemas=1.1,senyum=-.5,jaw=.04))
            diri(H,**hdp(1,t,head=(.03,0,.25),look=(.10,-.02),lid=-.2,naik=1.,cemas=1.6,senyum=-.8,jaw=.05));kamera(V((.02,1.45,1.52)).lerp(V((.02,1.75,1.50)),ez(t/2.9)),(.02,4.6,1.24),33)
    elif shot=='S4':   # tinggal Herlambang; topinya makin dekat
        ml=Mu('HE6');TT_=W1('S4t',.8);kg=keringat(H);B.o.rotation_euler=(0,0,pi-.10);B.o.location=(.84,4.34,getattr(B,'sol',0));HL_=H.o.location.copy()
        def upd(t):
            berkibar(F,t);u=ez((t-TT_)/1.5);n=ez((t-TT_-.2)/.12)*(1-ez((t-TT_-.42)/.2));diri(H,**hdp(1,t,spine=(.03-.03*u,0,0),neck=(.02,0,0),head=(.02-.05*n+.03*u,.02*sn(t*21)*u,0),look=(.05*sn(t*3)*(1-u),.02+.20*u),lid=-.28,naik=1.15,cemas=1.8,senyum=-.9,jaw=.04+.05*n));kg(t,1.);p=V((.95,4.86,1.79)).lerp(V((.945,4.88,1.69)),u)+V((0,-.20*(1-u),.03*(1-u)));T.location=p;T.rotation_euler=(.18*(1-u),0,0);T.scale=(1.02,)*3
            m=lokal(B,p+V((0,-.02,.0)));diri(B,**hdp(3,t,spine=(.04,0,0),head=(-.02,0,.05),jaw=.03+.44*ml(t),**{'hand.L':((m.x+.13,m.y+.06,m.z+.005),(1,.2,-.6),(-.30,-1,.25),(-1,.1,0)),'hand.R':SMP('.R'),'curl.L':.4,'curl.R':.4}));namabimo(B);kamera(V((1.86,4.02,1.62)).lerp(V((1.74,4.10,1.60)),ez(t/2.7)),V((.90,4.84,1.50)),37)
    else:   # Rendi nyelonong, topinya nutupin mata
        R=taruhs(rendi(),2.2,4.0,-pi/2);shot=='S6' and kempis(R);ml=Mu('RE1');T5_=W1('RE1',.28);kg=keringat(H);diri(R)
        def upd(t):
            berkibar(F,t)
            if shot=='S5':
                f=min(1,t/.38);X=2.05-1.35*(1-(1-f)**1.6);R.o.location=(X,4.05,getattr(R,'sol',0));R.o.rotation_euler=(0,0,-pi/2+.95*ez((t-.26)/.25));b=jalan2(R,f*2.4,.55,spine=(.16*(1-f)+.02,0,0)) if f<1 else dict(spine=(.05,0,0));a=ez((t-.22)/.2);b.update(head=(-.04,0,.45*a),look=(.10,0),naik=1.1,cemas=.8,lid=-.3,senyum=.1,jaw=.05+.50*ml(t));b['hand.R']=lh(SMP('.R'),((-.23,-.16,1.62),(-1,.2,-.4),(0,-.1,1),(0,-1,0)),a);b['curl.R']=(.8,.05,.85,.9,.9);b['hand.L']=lh(SMP('.L'),((.05,-.17,1.16),(1,.3,-.4),(-.7,.1,.2),(0,1,0)),a);b['curl.L']=.3;diri(R,**b);T.location=(.42,4.32,1.30);T.rotation_euler=(.1,.1,0)
                m=lokal(B,V((.40,4.30,1.30)));B.o.location=(-.05,4.05,getattr(B,'sol',0));B.o.rotation_euler=(0,0,.95);m=lokal(B,V((.42,4.32,1.30)));diri(B,**hdp(3,t,head=(-.02,0,.35*a),look=(.10*a,0),lid=-.25*a,naik=.9*a,cemas=.2,senyum=-.3,jaw=.03+.10*a,**{'hand.L':((m.x+.15,m.y+.10,m.z),(1,.2,-.6),(-.35,-1,.1),(-1,.1,0)),'hand.R':((m.x-.15,m.y+.10,m.z),(-1,.2,-.6),(.35,-1,.1),(1,.1,0))}))
                diri(H,**hdp(1,t,head=(.0,0,-.10-.2*a),look=(-.08*a,0),lid=-.35*a,naik=1.1,cemas=1.4,senyum=-.5,jaw=.05+.14*a));kamera(V((.42,2.05,1.52)).lerp(V((.46,2.42,1.52)),ez(t/1.4)),(.46,4.3,1.40),34)
            else:
                R.o.location=(.40,4.05,getattr(R,'sol',0));R.o.rotation_euler=(0,0,.0);d=ez((t-.10)/.28);j=ez((t-.42)/.10);w=.03*sn((t-.42)*24)*math.exp(-5*max(0,t-.42));s2=ez((t-.95)/.4);diri(R,**hdp(5,t,spine=(.02,0,0),head=(-.10*s2+.03,.10*sn((t-1.)*3.2)*s2,.16*sn((t-1.)*2.4)*s2),lid=-.1,naik=1.,senyum=1.5,jaw=.05+.05*j,**{'hand.R':lh(((-.17,-.12,1.72),(-1,.2,-.4),(.45,.1,.8),(1,.1,0)),SMP('.R'),ez((t-.5)/.3)),'hand.L':lh(((.17,-.12,1.72),(1,.2,-.4),(-.45,.1,.8),(-1,.1,0)),SMP('.L'),ez((t-.5)/.3)),'curl.R':.35,'curl.L':.35}))
                topikepala(T,R,.22*(1-d)-.070*j+w*.4,1.17,.05*sn(t*9)*(1-ez((t-.9)/.4)),-.004);l=ez((t-.95)/.5);B.o.location=(-.16,4.05,getattr(B,'sol',0));B.o.rotation_euler=(0,0,1.05);diri(B,**hdp(3,t,spine=(.10+.14*l,0,0),head=(.0,.10*l,.10),look=(.02,.02),lid=.22,naik=-.1+.7*l,cemas=-.9,senyum=-.5,jaw=.03));H.o.location=(1.02,4.75,getattr(H,'sol',0));H.o.rotation_euler=(0,0,-.65);diri(H,**hdp(1,t,head=(.02,0,.0),lid=-.3+.2*l,naik=1.1,cemas=1.2,senyum=-.3+.5*l,jaw=.06));kamera(V((.24,2.45,1.58)).lerp(V((.24,2.72,1.57)),ez(t/2.1)),(.22,4.2,1.42),33)
            namabimo(B);kg(t,1.)
elif shot in('S3','S3b'):   # Bu Guru: kegedean. Satpam: kesempitan
    F=sekolah();T=topimeja((0,0,0));b_=shot=='S3b';O=taruhs(satpam() if b_ else ibu2(1),0,4.6,0);ml=Mu('SP1');light('AREA',(-1.2,1.8,2.5),(0,4.5,1.5),46,1.2,(1,.94,.86));B=taruhs(bimo(),.10,3.92,pi-.05)
    def upd(t):
        berkibar(F,t);d=ez((t-.02)/.17);w=math.exp(-7*max(0,t-.2))*sn((t-.2)*30)*(t>.2);s2=ez((t-.45)/.2)
        if b_:diri(O,**hdp(8,t,spine=(.02-.02*w,0,0),head=(.05*w-.02,.05*sn(t*6),0),look=(0,.16*(1-ml(t))),lid=-.15,naik=1.,cemas=.9,senyum=-.4,jaw=.03+.44*ml(t)));topikepala(T,O,.068+.20*(1-d)-.010*w,.62,.10+.05*w)
        else:diri(O,**hdp(7,t,spine=(.02,0,0),head=(-.12*s2+.03,.09*sn(t*8)*s2,.20*sn(t*6)*s2),naik=1.,cemas=.8,senyum=-.2,jaw=.05+.25*s2,**{'hand.L':lh(SMP('.L'),((.26,-.32,1.30),(1,.3,-.5),(.1,-.7,.7),(0,-.6,-.6)),s2),'hand.R':lh(SMP('.R'),((-.26,-.32,1.26+.04*sn(t*14)),(-1,.3,-.5),(-.1,-.7,.7),(0,-.6,-.6)),s2),'curl.L':.1,'curl.R':.1}));topikepala(T,O,.20*(1-d)-.075+.012*w,1.34,.06*w)
        up();p=T.matrix_world.translation;z=ez((t-.24)/.2);m=lokal(B,p+V((0,.0,.02)));diri(B,**hdp(3,t,spine=(.03,0,0),**{'hand.L':((m.x+.16,m.y+.07+.18*z,m.z-.03-.25*z),(1,.2,-.6),(-.30,-1,.25),(-1,.1,0)),'hand.R':((m.x-.16,m.y+.07+.18*z,m.z-.03-.25*z),(-1,.2,-.6),(.30,-1,.25),(1,.1,0)),'curl.L':.4,'curl.R':.4}));B.o.location=(.34+.25*z,3.96-.1*z,getattr(B,'sol',0));e=O.eyeC[0].z;kamera(V((-.26,3.44,e+.06)).lerp(V((-.22,3.54,e+.05)),ez(t/1.5)),(0,4.6,e-.03),40)
elif shot in('S7','S8','S9','S10'):   # lab: murid pertama
    lab(.16);H=taruhs(herlambang(1,0),-.33,.88,.10);R=taruhs(rendi(),.36,.86,-.12);kempis(R);T=topimeja((0,0,0));labu((-.02,-.02,.885),.085,(.02,.20,.9),.6,.9);kristal((-.40,-.10,.885),24,.016,3,.075);labu((.52,-.02,.885),.07,(.25,.18,.08),.35,.02);labu((.70,.05,.885),.055,(.22,.20,.10),.25,.02);[tabungr((.36+.05*i,-.10,.885),(.24,.20,.10),.02) for i in range(3)];light('AREA',(-.9,-1.1,2.1),(0,.8,1.4),46,.8,(1,.86,.68));light('AREA',(.9,-.9,1.9),(.2,.8,1.4),30,.8,(.80,.88,1));light('POINT',(-.02,-.14,1.08),(0,0,0),1.6,.05,(.10,.42,1))
    ml=Mu(*{'S7':('N8',),'S8':('H3',),'S9':('RE2','RE3'),'S10':('H4',)}[shot]) if shot!='S7' else (lambda t:0)
    M1_=((.18,-.60,.925),(1,.3,-.2),(-.3,-1,0),(0,0,-1));M2_=((-.18,-.60,.925),(-1,.3,-.2),(.3,-1,0),(0,0,-1))
    LP=ob('lap',[V(((i/9-.5)*.30,(j/9-.5)*.26,0)) for i in range(10) for j in range(10)],[(i*10+j,i*10+j+1,i*10+j+11,i*10+j+10) for i in range(9) for j in range(9)],mat('lapm',(.62,.60,.55),.95,noise=.25,scale=30,sheen=.3));LP0=[v.co.copy() for v in LP.data.vertices];mods=LP.modifiers.new('s','SOLIDIFY');mods.thickness=.004
    def kain_(t,muka_=0,g=1.):   # kain lap: kibar, atau nempel di muka
        for i,v in enumerate(LP.data.vertices):
            c=LP0[i]
            if muka_:v.co=(c.x*.80,c.y*.95,-(1.6*c.x*c.x+.9*max(0,-c.y)**2)*1.1+.006*sn(c.x*40+c.y*25))
            else:v.co=(c.x,c.y,.030*g*sn(c.x*18+t*19)+.022*g*sn(c.y*22-t*15))
        LP.data.update()
    LP.location=(0,0,-5)
    def upd(t):
        rh=dict(spine=(.10,0,0),head=(.03,0,.34),look=(.08,0),lid=.08,naik=.4,cemas=.3,senyum=.3,**{'hand.L':M1_,'hand.R':M2_});rr=dict(spine=(.08,0,0),head=(.02,0,-.36),look=(-.08,0),lid=0,naik=.8,cemas=.3,senyum=.8,**{'hand.L':M1_,'hand.R':M2_});tp_=.006
        if shot=='S7':a=ez((t-.7)/.4)*(1-ez((t-2.2)/.4));rr.update(head=(.02+.10*sn(t*1.8)**2,0,-.36+.3*sn(t*1.4)),look=(-.08+.1*sn(t*1.4),-.05),senyum=1.3,naik=1.1,jaw=.12*a);rh.update(head=(.03,0,.34-.1*sn(t)),senyum=.6)
        if shot=='S8':rh.update(head=(.03+.03*ez((t-.2)/.4),.03*sn(t*2),.30),lid=.12,naik=.5,cemas=.9,senyum=.25,jaw=.03+.42*ml(t))
        if shot=='S9':a=ez((t-W1('RE3',3.)+.1)/.3);rr.update(head=(.10-.12*a,.03*sn(t*2),-.22),look=(-.06*a,-.14*(1-a)),lid=.12*(1-a)-.12*a,naik=.6+.5*a,cemas=1.0-.3*a,senyum=.2+.9*a,jaw=.03+.42*ml(t))
        if shot=='S10':
            TL=W1('S10l',2.4);w=ez((t-TL+.28)/.2)*(1-ez((t-TL)/.10));p=ez((t-TL)/.12);kc=min(1,max(0,(t-TL-.02)/.32));hit=kc>=1;tw=max(0,-ml(t)+.5);rh.update(head=(-.05*abs(sn(t*14))*(t<W1('H4')+.7),0,.34),senyum=1.5-.5*ez((t-1.)/.4),naik=.6,cemas=.1,lid=.22,jaw=.05+.42*ml(t));rh['hand.L']=lh(((.22,-.40,1.10),(1,.3,-.5),(.1,-1,.4),(0,0,-1)),((.42,-.36,1.36),(1,.3,-.5),(.8,-.6,.4),(0,0,-1)),p*(1-w)+0*w);rh['curl.L']=.6-.45*p
            rr.update(senyum=1.1-1.3*ez((t-TL-.3)/.08),naik=1.1,lid=-.1,head=(.02-.22*math.exp(-6*max(0,t-TL-.34))*(t>TL+.34),0,-.36))
        diri(H,**hdp(1,t,**rh));diri(R,**hdp(5,t,**rr));topikepala(T,R,tp_,1.10,.05,.012)
        if shot=='S10':
            up();w0=H.o.matrix_world@H.pm['finger2-2.L'].translation;mk=kpl_w(R,V((0,R.headP[:,1].min()-.012,R.eyeC[0].z-.030)))
            if t<TL:kain_(t,0,.7);LP.location=w0+V((.02,-.03,-.09));LP.rotation_euler=(1.4,.2,.3)
            elif not hit:kain_(t);LP.location=w0.lerp(mk,kc)+V((0,-.02,.20*4*kc*(1-kc)*.5));LP.rotation_euler=(1.3,3*kc,1.2*kc)
            else:kain_(t,1);LP.matrix_world=R.o.matrix_world@R.pm['head']@R.rest['head'].inverted()@MX.Translation(V((0,R.headP[:,1].min()-.030,R.eyeC[0].z-.085-.02*ez((t-TL-.5)/.6))))@MX.Rotation(pi/2,4,'X')@MX.Rotation(.12,4,'Z')
        q=ez(t/D_)
        if shot=='S7':kamera(V((.0,-1.55,1.56)).lerp(V((.0,-1.12,1.46)),q),(.0,.8,1.25),35)
        elif shot=='S8':kamera(V((-.10,-.22,1.52)).lerp(V((-.13,-.10,1.51)),q),(-.32,.88,1.475),42)
        elif shot=='S9':kamera(V((.12,-.22,1.46)).lerp(V((.16,-.08,1.46)),q),(.355,.88,1.445),42)
        else:kamera(V((.02,-1.05,1.50)).lerp(V((.03,-.90,1.49)),q),(.02,.82,1.32),37)
    D_=json.load(open(RD+'jumlah.json')).get(shot,60)/24
elif shot=='S11':   # Kepala Sekolah ngintip dari celah pintu, lalu nelepon
    N1['full']=1;D=mat('dl',(.055,.075,.085),.85,noise=.25,scale=3,bump=.15,bscale=30);k=mat('rk',(.09,.055,.03),.55,noise=.4,scale=12);box('db',(0,2.6,1.6),(6,.1,3.6),D,0);box('lt',(0,0,-.05),(7,8,.1),mat('ltl',(.05,.055,.06),.25,coat=.3),0);box('pt',(.62,.86,1.1),(.92,.05,2.2),k,.008);box('pt',(-1.06,.86,1.6),(1.6,.12,3.4),D,0);K=taruhs(kepsek(),-.03,1.28,.0);HP=emp((0,0,-5));box('hb',(0,0,0),(.074,.155,.009),mat('hpn',(.03,.03,.035),.12,coat=1,metal=.4),.010,par=HP);box('hl',(0,0,.0052),(.068,.146,.0006),NS('hpl3',(.45,.65,1),1.1),0,par=HP);dunia((.06,.10,.20),.5);S1_=light('AREA',(.02,-.7,1.6),(-.03,1.28,1.5),26,.14,(.40,.64,1));light('AREA',(-1.0,2.1,2.3),(0,1.3,1.5),26,.5,(.40,.60,1));light('AREA',(-.5,.35,1.9),(-.03,1.3,1.5),24,.5,(1,.84,.66));ml=Mu('KS1');TK_=W1('S11k',1.4)
    def upd(t):
        a=ez((t-TK_)/.35);g=ez((t-W1('KS1',2.)-1.1)/.3);HK=((-.115,-.075,K.eyeC[0].z-.085),(-1,.1,-.7),(.12,.25,1),(1,.2,0));diri(K,**hdp(4,t,spine=(.10-.05*a,0,0),neck=(.04,0,0),head=(.03+.04*g,.13*(1-a)-.10*a,.02+.10*a),look=(.10*sn(t*4)*(1-a)-.04*a,-.02),lid=.28-.10*a,naik=.7*(1-a)-.3*a,cemas=-.7,senyum=.2+1.2*g,jaw=.03+.42*ml(t),**{'hand.R':lh(SMP('.R'),HK,a),'curl.R':(.35,.55,.6,.65,.7),'hand.L':lh(((.20,-.36,1.42),(1,.3,-.5),(0,-.3,1),(0,-1,0)),((.08,-.17,1.30),(1,.3,-.4),(-.55,.1,.8),(0,1,0)),a),'curl.L':.25}));up()
        w=K.o.matrix_world@K.pm['finger3-1.R'].translation;HP.location=w+V((.028,-.018,.012)) if a>.15 else V((0,0,-5));HP.rotation_euler=(1.35,0,1.35) if a>.5 else (1.2,0,.4);kamera(V((-.02,.10,1.52)).lerp(V((-.04,.32,1.50)),ez(t/5)),(-.03,1.28,1.475),36)
elif shot=='S12':   # malam: topinya dipasang. Pas.
    pv=teras();pv.rotation_euler.z=.9;H=taruhs(herlambang(1,0),.0,1.25,0);B=taruhs(bimo(),.46,.56,pi-.0);T=topimeja((0,0,0));ml=Mu('HE7','HE8');TT_=W1('S12t',1.4);light('AREA',(-.8,-.2,1.9),(0,1.2,1.5),24,.5,(1,.90,.78))
    def upd(t):
        u=ez((t-TT_)/.95);v=ez((t-TT_-1.0)/.3);diri(H,**hdp(1,t,spine=(.03,0,0),neck=(.02,0,0),head=(.02+.10*v,0,.0),look=(-.05*(1-u),.10*u*(1-v)-.0*v),lid=.05+.95*ez((t-TT_-.35)/.4)*(1-ez((t-TT_-1.35)/.25))+.12*v,naik=.9-.9*v,cemas=1.4*(1-v)-.4*v,senyum=-.6,jaw=.02));topikepala(T,H,.26*(1-u)+.0,1.0,.0,-.22*(1-u)**2);up();p=T.matrix_world.translation;m=lokal(B,p+V((.085,-.02,.005)));z=ez((t-TT_-1.05)/.35);diri(B,**hdp(3,t,spine=(.03,0,0),head=(.05,.0,.45),look=(.08,0),lid=.15,naik=.8,cemas=1.6,senyum=-.9,jaw=.03+.42*ml(t),**{'hand.L':SMP('.L'),'hand.R':lh(((m.x-.05,m.y+.135,m.z-.02),(-1,.2,-.6),(.35,-1,.15),(.6,.1,-1)),SMP('.R'),z),'curl.R':(.30,.25,.3,.35,.4),'curl.L':.35}));namabimo(B);kamera(V((-.40,-.02,1.56)).lerp(V((-.20,.40,1.55)),ez((t-TT_+.5)/1.8)),V((.06,1.15,1.50)).lerp(V((.0,1.25,1.555)),ez((t-TT_)/1.3)),36+6*ez((t-TT_)/1.5))
