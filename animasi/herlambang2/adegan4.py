"""Part 4: Yang Lengkap. Panggung z=.40; Kepala Sekolah di mikrofon, murid di y<3.4"""
ZP=.414
def naik(h,x,y,r):h.o.location=(x,y,ZP+getattr(h,'sol',0));h.o.rotation_euler=(0,0,r);return h
TB={'hand.L':((.075,.205,.985),(1,.7,-.1),(-.35,.05,-1),(0,1,0)),'hand.R':((-.075,.205,.965),(-1,.7,-.1),(.35,.05,-1),(0,1,0)),'curl.L':.55,'curl.R':.5}   # diborgol di belakang
TD={'hand.L':((.070,-.225,.90),(1,.35,-.5),(-.40,-.35,-1),(0,1,-.3)),'hand.R':((-.070,-.225,.90),(-1,.35,-.5),(.40,-.35,-1),(0,1,-.3)),'curl.L':.45,'curl.R':.45}   # diborgol di depan
def lidahbiru(h):   # lidah & noda permen biru, ikut rahang
    m=mat('ldh',(.015,.16,.85),.18,coat=1,emit=.06);o=sph('ldh',(0,0,-5),.0125,m,(1.25,1.9,.30));p=MLT0(h)
    def f(maju=0.,turun=0.):up();o.matrix_world=h.o.matrix_world@h.pm['jaw']@h.rest['jaw'].inverted()@MX.Translation(p+V((0,.022-.022*maju,-.0045-.007*turun)))@MX.Rotation(.30+.5*maju,4,'X')@MX.Diagonal((1.3,1.9,.32,1))
    return f
if shot=='V1':   # kantor: permen sitaan, dimakan diam-diam
    kantor();K=taruhs(kepsek(),.32,1.22,0);dd=duduk(K,-.36,.47);kristal((.16,.52,.778),26,.017,3,.060);pm=permen(.014,3);ml=Mu('KS2');TM_=W1('V1m',2.8);b0=dict(dd,spine=(.10,0,0),neck=(.05,0,0),head=(.03,0,0));HK=kemulut(K,b0);kt=box('plk',(.16,.54,.80),(.21,.17,.045),mat('plk',(.75,.88,1),.08,coat=1),.02);bsdf(bpy.data.materials['plk']).inputs['Alpha'].default_value=.16;ld=lidahbiru(K);teks('SITAAN',(.16,.447,.80),.030,mat('sit',(.75,.03,.03),.5))
    def upd(t):
        l=.34*sn((t-.05)*5.2)*(t<1.25)*ez(t/.15)*(1-ez((t-1.05)/.2));a=ez((t-.35)/.35);d=ez((t-TM_)/.30);k=t>TM_+.32;b=ez((t-TM_-.42)/.3);s=ez((t-TM_-.75)/.3);h_=((-.17,-.36,.985),(-1,.3,-.5),(.45,-.5,.8),(.5,.5,.1));diri(K,**dd,**hdp(4,t,spine=(.10-.04*b,0,0),neck=(.05,0,0),head=(.10-.10*d-.06*b,0,l*.9-.08*(1-d)),look=(l*.5-.05*(1-d),-.10*(1-d)*(t>1.2)),lid=.12+.45*b*(1-s)-.2*s,naik=.3+.5*ml(t)+.8*s,cemas=-.3+.2*s,senyum=.7+.5*b,jaw=.03+.42*ml(t)+.24*d*(1-ez((t-TM_-.30)/.08))+.13*abs(sn(t*9))*b,**{'hand.R':lh(lh(((-.14,-.50,.90),(-1,.3,-.4),(.2,-1,0),(0,0,-1)),h_,a),HK if not k else ((-.13,-.48,.92),(-1,.3,-.4),(.2,-1,0),(0,0,-1)),d if not k else ez((t-TM_-.34)/.3)) if not k else lh(HK,((-.13,-.48,.92),(-1,.3,-.4),(.2,-1,0),(0,0,-1)),ez((t-TM_-.36)/.35)),'curl.R':(.35,.45,.6,.75,.85),'hand.L':((.24,-.48,.90),(1,.3,-.4),(-.2,-1,0),(0,0,-1)),'curl.L':.35}))
        if .30<t<TM_+.32:jepit(K,pm)
        else:pm.location=(0,0,-5)
        if k:ld(.55*s*abs(sn(t*4)),0)
        else:ld(-1.5)
        kamera(V((.02,-.50,1.40)).lerp(V((.16,.02,1.30)),ez((t-.3)/3.2)),V((.26,1.1,1.03)).lerp(V((.29,1.2,1.11)),ez((t-.6)/2.)),35+3*ez(t/3.6))
elif shot in('V3','V6','V7','V8','V9','V10','V11','V12','V13','V14','V15','V18'):   # di panggung
    G=lapangan2(**({'mikada':0} if shot=='V8' else {}));F=G['F'];K=naik(kepsek(),0,6.30,0);ld=lidahbiru(K);LAIN=shot in('V7','V9','V12','V13','V15','V18');H=naik(herlambang(1,0),.78,6.22,-pi/2+.12) if LAIN else None;bg=borgolan(H) if LAIN and shot!='V18' else None;light('AREA',(-1.4,3.6,3.0),(.2,6.2,1.9),70,1.4,(1,.94,.86));SK=[box('lgt3',(s*28,0,10),(.02,170,160),NS('langit3',(.30,.56,.98),1.05),0) for s in(-1,1)] if shot in('V12','V13','V14','V15') else [];[(setattr(o_,'visible_shadow',False),setattr(o_,'visible_diffuse',False)) for o_ in SK];BL=barisan(P=('diri',),y0=3.0,ny=9,nx=6) if shot in('V12',) else [];kg=keringat(K);NG=[]
    ml=Mu(*{'V3':('KS3',),'V7':('H5',),'V8':('KS4',),'V9':('H6',),'V10':('KS5','KS6'),'V11':('KS7',),'V12':('KS8',),'V13':('H7',),'V14':('KS9',),'V15':('H8',),'V18':('H9',)}[shot]) if shot!='V6' else (lambda t:0);D_=json.load(open(RD+'jumlah.json')).get(shot,60)/24;TT=tutupmulut(K,'.R');TK_=W1('V10k',2.1)
    if shot in('V12','V13','V14','V15'):K.o.rotation_euler=(0,0,pi/2-.25)
    def upd(t):
        berkibar(F,t);q=ez(t/D_)
        if shot=='V3':a=ez((t-.12)/.18);g=.02*sn(t*30)*ml(t);diri(K,**hdp(4,t,spine=(.08+.05*a,0,.10*a),head=(.02,0,.05),look=(0,-.04),lid=-.2,naik=-.4,cemas=-1.8,senyum=-.9,jaw=.05+.55*ml(t),**{'hand.R':lh(((-.20,-.40,1.20),(-1,.3,-.5),(.2,-1,.2),(0,0,-1)),((-.36,-.44+g,1.30+g),(-1,.3,-.5),(-.62,-1,-.10),(0,0,-1)),a),'curl.R':(.8,.03,.85,.9,.9),'hand.L':SMP('.L')}));ld(-.4);kamera(V((.62,4.55,1.55)).lerp(V((.50,4.85,1.58)),q),(-.24,6.25,1.76),32)
        elif shot=='V6':l=ez((t-.35)/.3)*(1-ez((t-1.5)/.25));diri(K,**hdp(4,t,spine=(.05,0,0),head=(-.05,.03*sn(t*2),-.10),look=(.08*sn(t*1.3),0),lid=.22,naik=.4,cemas=-.9,senyum=.6+.5*sn(t*2)**2,jaw=.05+.20*l,**{'hand.L':SMP('.L'),'hand.R':SMP('.R')}));ld(-.6+1.55*l,.5);kamera(V((.16,5.42,1.93)).lerp(V((.08,5.66,1.92)),q),(-.0,6.28,1.905),44)
        elif shot=='V7':
            f=min(1.0,t/.95);X=1.95-1.15*f;H.o.location.x=X;b=jalan2(H,f*2.2,.52,ay=0) if f<1 else {};b.update(TD);s=ez((t-1.0)/.3);diri(H,**hdp(1,t,**{**b,**dict(spine=(.03+.07*s,0,0),head=(.03,.05*s,.02),look=(.0,-.0),lid=.22,naik=.1+.6*s,cemas=-.2,senyum=.1+.4*s,jaw=.03+.42*ml(t))}));bg();a=ez((t-.35)/.4);K.o.rotation_euler=(0,0,ez((t-.3)/.5)*(pi/2-.55));diri(K,**hdp(4,t,spine=(.02-.06*s,0,0),head=(-.03,0,.25*a),look=(.06,0),lid=.05-.2*s,naik=.3+.7*s,cemas=-.9+1.2*s,senyum=-.3,jaw=.04+.05*s,**{'hand.L':SMP('.L'),'hand.R':SMP('.R')}));ld(-.9);kamera(V((.42,3.95,1.70)).lerp(V((.38,4.35,1.76)),q),(.36,6.2,1.70),33)
        elif shot=='V8':s=ez((t-.12)/.3);w=ez((t-.95)/.2);diri(K,**hdp(4,t,spine=(.03-.04*w,0,0),head=(.10*s-.14*w,0,.04),look=(0,-.17*s*(1-w)),lid=.12*s*(1-w)-.35*w,naik=.7+.5*w,cemas=1.0*s+.5*w,senyum=-.5,jaw=.12+.12*s+.30*ml(t)+.10*w,**{'hand.R':lh(SMP('.R'),((-.125,-.22,K.eyeC[0].z-.27),(-1,.3,-.5),(.62,.12,.78),(.1,.9,.2)),s),'curl.R':(.5,.12,.8,.85,.9),'hand.L':SMP('.L')}));kg(t,w);ld(.95*s-.35*ml(t),1.);kamera(V((.42,5.52,1.93)).lerp(V((.36,5.70,1.92)),q),(-.0,6.28,1.905),46)
        elif shot=='V9':
            s=ez((t-.15)/.5);mk=V((.20,5.78,1.86));m=lokal(H,V((.10,5.86,1.60)));b=dict(TD);b['hand.R']=lh(TD['hand.R'],((-.10,-.36,1.02),(-1,.3,-.5),(.1,-1,.1),(0,0,1)),s);b['hand.L']=lh(TD['hand.L'],((.06,-.36,1.02),(1,.3,-.5),(-.1,-1,.1),(0,0,1)),s);b['curl.L']=b['curl.R']=.45-.25*s;H.o.rotation_euler=(0,0,-pi/2+.42);diri(H,**hdp(1,t,**{**b,**dict(spine=(.05+.05*s,0,0),head=(.02+.05*s,.05*s,-.12),look=(-.04,0),lid=.24,naik=.2+.4*s,cemas=.0,senyum=.6,jaw=.03+.42*ml(t))}));bg();diri(K,**{'hand.L':SMP('.L'),'hand.R':SMP('.R')});K.o.location.x=-.35;ld(-1);kamera(V((.24,3.35,1.70)).lerp(V((.28,3.65,1.72)),q),(.24,6.2,1.66),34)
        elif shot in('V10','V11'):
            c=ez((t-TK_)/.14)*(1-ez((t-TK_-.42)/.2)) if shot=='V10' else 0;w=.5+.5*sn(t*6);rh=((-.15,-.30,1.38),(-1,.3,-.5),(.2,-.3,1),(.3,.9,0));kg(t,1.)
            if shot=='V10':o=dict(head=(-.02-.05*c,.06*sn(t*3.1),.12*sn(t*2.3)),look=(.10*sn(t*4.2),0));a=ez(t/.3);o['hand.R']=lh(lh(((-.17,-.36,1.20),(-1,.3,-.5),(.3,-.8,.6),(0,.3,1)),rh,ml(t)*.5),TT,max(c,.0));o['hand.L']=((.24,-.36,1.16+.03*sn(t*7)),(1,.3,-.5),(.1,-1,.4),(0,-.2,1));o['curl.L']=o['curl.R']=.2
            else:s=ez((t-W1('KS7')-1.1)/.4);o=dict(head=(.06-.12*s,-.05,-.05),look=(0,-.08*(1-s)));o['hand.R']=((-.150,-.12,K.eyeC[0].z-.13),(-1,.1,-.6),(.30,.30,1),(1,.1,-.2));o['hand.L']=((.150,-.12,K.eyeC[0].z-.13),(1,.1,-.6),(-.30,.30,1),(-1,.1,-.2));o['curl.L']=o['curl.R']=.25
            diri(K,**hdp(4,t,**{**dict(spine=(.05,0,0),lid=-.32+.2*c,naik=1.2,cemas=1.9,senyum=-1.0,jaw=.05+.48*ml(t)*(1-.7*c)),**o}));ld(-.25);p0,p1,qz,ln=((V((.55,4.85,1.78)),V((.40,5.10,1.82)),V((-.0,6.25,1.80)),36) if shot=='V10' else (V((-.42,5.05,1.62)),V((-.28,5.30,1.68)),V((-.02,6.25,1.86)),38));kamera(p0.lerp(p1,q),qz,ln)
        elif shot=='V12':   # Kepala Sekolah menciut, dilihat dari mata Herlambang
            s=ez(t/.5);b={**TD};diri(H,**hdp(1,t,**b));bg();K.o.location.x=.06;diri(K,root=((0,.10*s,-.20*s),(0,0,0)),**hdp(4,t,spine=(-.10*s,0,.04*sn(t*18)),neck=(-.06,0,0),head=(-.20*s,.03*sn(t*22),0),look=(0,.12),lid=-.35,naik=1.3,cemas=2.,senyum=-1.1,jaw=.06+.42*ml(t),**{'hand.R':((-.13,-.24,1.28+.01*sn(t*30)),(-1,.3,-.5),(.3,-.2,1),(.4,-.8,.2)),'hand.L':((.13,-.24,1.28+.01*sn(t*27)),(1,.3,-.5),(-.3,-.2,1),(-.4,-.8,.2)),'curl.L':.3,'curl.R':.3}));kg(t,1.);ld(-.5);H.o.location=(1.05,6.16,ZP);kamera(V((.90,6.52,2.14)).lerp(V((.80,6.46,2.10)),q),(.06,6.33,1.62),33)
        elif shot in('V13','V15'):   # dari bawah: tenang, nggak kedip
            s=shot=='V15';K.o.location.x=-.30;diri(K,**{'hand.L':SMP('.L'),'hand.R':SMP('.R')});ld(-1);H.o.rotation_euler=(0,0,-pi/2+(.30 if not s else .24));diri(H,**hdp(1,t*.5,**{**TD,**dict(spine=(.06+.03*q,0,0),neck=(.05,0,0),head=(.10+.02*q,0,-.02),look=(0,-.02),lid=.26+.06*s,naik=-.7,cemas=-1.5,senyum=-.35+.45*s*q,jaw=.02+.36*ml(t))}));bg();kamera(*((V((.10,5.62,1.40)).lerp(V((.16,5.70,1.44)),q),V((.76,6.20,1.83)),36) if not s else (V((.14,5.80,1.78)).lerp(V((.24,5.86,1.80)),q),V((.75,6.20,1.925)),44)))
        elif shot=='V14':diri(K,root=((0,.06,-.10),(0,0,0)),**hdp(4,t,spine=(-.04,0,0),head=(-.14,.02*sn(t*26),0),look=(.02,.10),lid=-.30,naik=1.3,cemas=2.,senyum=-1.1,jaw=.05+.36*ml(t),**{'hand.L':((.13,-.24,1.20),(1,.3,-.5),(-.3,-.2,1),(-.4,-.8,.2)),'hand.R':((-.13,-.24,1.20),(-1,.3,-.5),(.3,-.2,1),(.4,-.8,.2)),'curl.L':.3,'curl.R':.3}));kg(t,1.);ld(-.4);kamera(V((.62,5.80,1.95)).lerp(V((.52,5.86,1.93)),q),(.02,6.28,1.80),42)
        else:   # V18: ditepuk pundaknya, sabar
            K.o.rotation_euler=(0,0,.55);K.o.location=(-.10,6.26,ZP);H.o.location=(.46,6.30,ZP+getattr(H,'sol',0));H.o.rotation_euler=(0,0,-.80);p=abs(sn((t-.15)*5.2))*(t<1.6)*.05;diri(K,**hdp(4,t,**{**TB,**dict(spine=(.13,0,0),neck=(.08,0,0),head=(.26,.05,.10),look=(.05,-.08),lid=.25,naik=.9,cemas=2.,senyum=-1.4,jaw=.03)}));w=lokal(H,K.o.matrix_world@(K.pm['shoulder01.L' if 'shoulder01.L' in K.pm else 'upperarm01.L'].translation)+V((.02,-.02,.09)));diri(H,**hdp(1,t,spine=(.03,0,0),head=(.05,.07,-.10),look=(-.06,-.02),lid=.20,naik=.5,cemas=.6,senyum=1.0+.5*ez((t-2.4)/.4),jaw=.03+.42*ml(t),**{'hand.R':((w.x-.02,w.y+.13,w.z+.0+p),(-1,.3,-.5),(-.35,-1,-.1),(0,0,-1)),'curl.R':.15,'hand.L':SMP('.L')}));ld(-1);kamera(V((-.34,4.50,1.80)).lerp(V((-.30,4.80,1.83)),q),(.18,6.25,1.78),36)
elif shot in('V4','V16'):   # murid: kaget / teriak satu sekolah
    G=lapangan2();PS=('kaget','tengok','tengokR','diri') if shot=='V4' else ('teriak0','teriak1');BL=barisan(P=PS,y0=3.6,ny=11,nx=6);light('AREA',(0,7.5,4.0),(0,2,1.2),120,3,(1,.95,.88))
    r=random.Random(5);RN=[(r.random(),r.random()) for _ in BL];D_=2.35
    def upd(t):
        for b,(u,v) in zip(BL,RN):
            if shot=='V4':b.pose('diri' if t<.06+.12*u else ('kaget' if v<.55 else ('tengok' if v<.78 else 'tengokR')));b.o.location.z=.03*max(0,sn((t-.06-.12*u)*14))*(t<.45)
            else:k=(t*2.6+u*.5)%1;b.pose('teriak0' if k<.55 else 'teriak1');b.o.location.z=.09*max(0,sn(k*2*pi))*(v<.6)
        q=ez(t/D_);kamera(*((V((-.30,6.0,1.95)).lerp(V((-.2,5.6,1.85)),q),(-1.0,2.8,1.35),36) if shot=='V4' else (V((0,8.0,2.9)).lerp(V((0,6.6,2.35)),q),(0,1.0,1.10),29)))
elif shot=='V5':   # Herlambang diborgol, tenang banget
    G=lapangan2();BL=barisan(y0=3.2,ny=9,nx=6,lorong=1.15);H=taruhs(herlambang(1,0),.05,4.35,pi);B=taruhs(bimo(),-.62,4.15,pi+.12);bg=borgolan(H);light('AREA',(1.6,7.0,3.0),(0,4.4,1.5),80,1.4,(1,.94,.86))
    def upd(t):diri(H,**hdp(1,t*.6,**{**TD,**dict(spine=(.02,0,0),head=(.0,.0,.06),look=(-.02,.05),lid=.20,naik=.0,cemas=-.2,senyum=.25+.35*ez((t-1.2)/.6),jaw=.02)}));bg();diri(B,**hdp(3,t,head=(.10,0,-.10),look=(.05,-.05),lid=.15,naik=.8,cemas=1.5,senyum=-.9,**{'hand.L':SMP('.L'),'hand.R':SMP('.R')}));namabimo(B);kamera(V((.10,6.05,1.45)).lerp(V((.07,5.40,1.50)),ez(t/2.5)),(.0,4.3,1.36),37)
elif shot in('V21','V22','V23'):   # jalan pelan di tengah barisan, asap biru di belakang
    G=lapangan2();BL=barisan(y0=3.4,ny=15,nx=4,lorong=1.10);H=herlambang(1,1);H.o.rotation_euler=(0,0,pi);kb=kabutbiru();light('AREA',(-1.4,3.0,2.8),(0,-1.5,1.4),60,1.4,(1,.93,.84))
    for b in BL:b.o.rotation_euler=(0,0,(pi/2+.55 if b.b[0]<0 else -pi/2-.55)+random.uniform(-.08,.08))
    Y0={'V21':-5.2,'V22':-2.6,'V23':-.9}[shot];FS=1.42;DL=.60;pp=penghapus() if shot=='V23' else None;TC_=W1('V23c',.42);db=debu(40,(0,0,0),6,.45) if pp else None
    def upd(t):
        f=t*FS;y=Y0+DL*f;H.o.location=(0,y,getattr(H,'sol',0));b=jalan2(H,f,DL,ay=.13,head=(.05,0,.02*sn(t)),look=(0,-.02),lid=.30,naik=-.7,cemas=-1.4,senyum=-.15,jaw=.02)
        if pp:
            c=ez((t-TC_+.16)/.15);dn=ez((t-TC_-1.35)/.5);im=t-TC_;j=.03*math.exp(-9*max(0,im))*sn(im*38)*(im>0);b['hand.R']=lh(b['hand.R'],lh(((-.285,-.10+j,1.475),(-1,.3,-.5),(-.10,-.30,1),(-.95,-.30,.1)),b['hand.R'],dn),c);b['curl.R']=(.30,.50*ez(im/.05)+.05,.5*ez(im/.05)+.05,.55*ez(im/.05)+.05,.6*ez(im/.05)+.05) if im<1.4 else .6;b['senyum']=-.15+.55*ez((im-.45)/.4)
        diri(H,**b);kb(t+3,(0,y,0),-1);up()
        if pp:
            w=H.o.matrix_world@(H.pm['finger3-1.R'].translation);s=V((2.1,y+1.35,1.75));tg=w+V((.045,.015,.02))
            if im<0:u=max(0,1+im/.40);pp.location=s.lerp(tg,u)+V((0,0,.10*4*u*(1-u)));pp.rotation_euler=(6*u,4*u,2*u+1.57)
            else:pp.location=tg;pp.rotation_euler=(.25,1.45,1.57)
            db(im,tg)
        q=ez(t/3.4)
        if shot=='V21':kamera(V((.42,y+1.55,.22)).lerp(V((.30,y+2.05,.42)),q),V((.0,y,.26)).lerp(V((0,y,1.02)),ez((t-.9)/1.9)),30)
        elif shot=='V22':kamera((.0,y+2.15-.35*q,1.18),(0,y,1.30),35)
        else:kamera((.02,y+1.42-.22*q,1.50),(.035,y,1.50),36)
elif shot=='V24':   # Pak, mau ke mana? Ngajar.
    G=lapangan2();BL=[b for b in barisan(y0=4.6,ny=8,nx=4,lorong=1.10)];H=herlambang(1,1);H.o.rotation_euler=(0,0,pi);R=taruhs(rendi(),-.78,2.05,pi-.45);kb=kabutbiru(30,al=.10);ml=Mu('H10');mr=Mu('RE4');TN_=W1('V24n',1.5);TJ_=W1('V24j',2.6);light('AREA',(1.8,.2,2.8),(0,3.4,1.5),60,1.4,(1,.93,.84))
    for b in BL:
        b.o.rotation_euler=(0,0,(pi/2+.55 if b.b[0]<0 else -pi/2-.55))
        if (b.o.location-R.o.location).length<.75 or b.b[1]<1.2:b.o.location.z=-9
    def upd(t):
        T0=TN_-.10;f1=min(t,T0)*1.42;f2=max(0,t-TJ_)*1.42;f=f1+f2;y=2.05+.58*f;H.o.location=(.05,y,getattr(H,'sol',0));st=ez((t-T0)/.25)*(1-ez((t-TJ_)/.25));b=jalan2(H,f,.58,lid=.28,naik=-.4,cemas=-1.,senyum=-.1)
        fz=H.H['foot.L'].z
        for a,s in(('foot.L',1),('foot.R',-1)):p=V(b[a][0]);b[a]=(tuple(p.lerp(V((s*.09,p.y*.45,fz)),st)),b[a][1])
        n=ez((t-TN_)/.30)*(1-ez((t-TJ_+.05)/.35));b.update(spine=(.02,0,.22*n),neck=(.02,0,.38*n),head=(.03,0,.62*n),look=(.12*n,0),jaw=.02+.42*ml(t),senyum=-.1+1.0*n);diri(H,**b);a=ez(t/.3);diri(R,**hdp(5,t,spine=(.03,0,-.05),head=(-.06,0,-.25),look=(-.06,.03),naik=1.,lid=-.1,senyum=.8,jaw=.04+.44*mr(t),**{'hand.R':SMP('.R'),'hand.L':lh(SMP('.L'),((.20,-.42,1.30),(1,.3,-.5),(-.1,-1,.5),(-.2,.2,1)),a*(1-ez((t-1.4)/.3))),'curl.L':.25}));kb(t+3,(.05,y,0),-1);kamera(V((.52,-.02,1.50)).lerp(V((.42,.42,1.52)),ez(t/3.8)),V((-.12,3.6,1.40)).lerp(V((.0,3.9,1.44)),ez((t-1.2)/1.)),34)
elif shot=='V25':   # pintu kelas ditutup
    N1['full']=1;w=mat('dsk',(.86,.80,.62),.9,noise=.05,scale=2);w2=mat('dsk2',(.08,.30,.26),.8);k=KY_();dunia((.60,.74,.95),.55);light('SUN',(-4,-5,6),(0,0,0),2.0,1,(1,.90,.74)).data.angle=.10;[(box('dd',(s*2.0,2.05,1.7),(2.9,.12,3.4),w,0),box('dd2',(s*2.0,1.98,.5),(2.9,.04,1.0),w2,0)) for s in(-1,1)];box('dd',(0,2.05,2.9),(1.10,.12,1.5),w,0);box('lt',(0,-.6,-.03),(8,6,.06),tile('pav',(.47,.45,.42),(.42,.40,.38),(.27,.26,.24),.6,.75),0);[box('ks',(s*.55,1.97,1.06),(.09,.14,2.12),k,.006) for s in(-1,1)];box('ks',(0,1.97,2.14),(1.19,.14,.09),k,.006);box('dlm',(0,3.2,1.3),(3,.05,3),NS('dlmb',(.05,.20,.70),.55),0);light('AREA',(0,2.9,1.6),(0,1,1),50,.9,(.15,.42,1))
    pv=emp((-.50,1.99,0));box('pt',(.50,0,1.05),(1.0,.045,2.08),k,.008,par=pv);[box('pt2',(.50,-.028,z),(.72,.016,.74),mat('rk2',(.12,.075,.04),.55,noise=.4,scale=12),.012,par=pv) for z in(.58,1.60)];box('pl',(0,1.90,2.42),(.62,.03,.20),mat('pnn',(.05,.15,.40),.5),.01);teks('KELAS',(0,1.875,2.385),.12,mat('pnt',(.95,.92,.82),.5));cyl('gg',(.90,-.05,1.05),.012,.09,mat('emas',(.80,.55,.14),.2,metal=1),rot=(pi/2,0,0),par=pv);kb=kabutbiru(22,al=.05)
    def upd(t):pv.rotation_euler=(0,0,1.0*(1-ez((t-.02)/.46))+.02*math.exp(-9*max(0,t-.48))*sn((t-.48)*40)*(t>.48));kb(t+2,(0,1.75-.0*t,-.1),-.30,1.8);kamera((0,-.75+.10*t,1.50),(0,2,1.42),32)
