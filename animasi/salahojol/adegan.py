CEPAT.update(dict(A2=[(0,41)],A3=[(0,31)],C2=[(0,45)],D1=[(0,46)],D2=[(0,59)],D3=[(0,35)],E1=[(0,53)],E2=[(0,58)],F1=[(0,84)],G1=[(0,37)],G2=[(0,49)],L1=[(0,51)],L3=[(0,27)]))
VJ=4.2   # laju motor m/detik
sh=shot
def _krup(G):   # kotak jajanan di meja dibuang supaya muka & piring kelihatan
    L=[]
    for e,_,_ in G['brg']:
        k=[o for o in e.children_recursive if o.type=='FONT']
        if k:L+=list(e.children_recursive)
    return L
def putarkepala(h,p,rz,rx=0,nz=.45):p['neck']=(rx*.4,0,rz*nz);p['head']=(rx*.6,0,rz*(1-nz));return p
def lambai(h,p,t,q='.R',v=9,k=1.,y=0,x=0,z=0):
    s=-1 if q=='.R' else 1;w=.075*k*sn(t*v);p['hand'+q]=((s*(.36+x)+s*w,-.10+y,1.60+z-.4*abs(w)),(s*1,.4,-.7),(s*w*5,-.05,1),(0,-1,0));p['curl'+q]=.12;return p
def jajar(h,x,y,rz):h.o.location=(x,y,0);h.o.rotation_euler=(0,0,rz)
def topeng(h,on):   # helm dipakai / belum
    for o in h.helm:o.hide_render=not on
    for o in h.o.children:
        if any(q in o.name for q in RBT):o.hide_render=on
def halaman(c=(.86,.62,.30),sun=(-4,-6,7),sd=4,pagar=0):   # depan rumah bapak, di gang semi kota
    N1['full']=1;langit();isi_();light('SUN',sun,(0,0,0),4.2,col=(1,.93,.80)).data.angle=.03;box('rpt',(0,8,-.12),(90,70,.1),mat('rpt',(.40,.39,.36),.95,noise=.15,scale=1.5,bump=.4,bscale=30),0);box('hl',(0,-1.2,-.045),(9.,6.4,.1),tile('hlk',(.66,.60,.52),(.60,.55,.47),(.40,.36,.30),.7,.5),0);e=emp();rumahs(e,c,sd,pagar=pagar)
    for i,(x,k,l) in enumerate(((-6.1,1,3),(-10.6,3,2),(6.1,7,3),(10.6,2,2))):ruko(emp((x,.4,0)),k,2,4.4,l)
    for i,(x,y,w,h) in enumerate(((-10,24,9,14),(1,34,11,19),(12,26,9,13),(-21,28,10,18),(23,30,10,20))):gedung(x,y,w,8,h,i)
    [pohons(x,y,s_,i) for i,(x,y,s_) in enumerate(((-3.95,1.3,.95),(3.95,1.4,.9)))]
    [kabelan((-14,z*.05+1.2,z),(14,z*.05+1.2,z+.2),.35) for z in(4.9,5.1,5.35)]
    kj=mat('krsj',(.10,.35,.62),.4)   # kursi plastik, jemuran, sangkar burung, motor parkir
    for x in(1.55,2.35):box('kp',(x,1.75,.50),(.42,.40,.04),kj,.015,par=e);box('ks',(x,1.95,.78),(.42,.04,.52),kj,.015,par=e);[box('kk',(x+p,1.75+q,.30),(.04,.04,.38),kj,.005,par=e) for p in(-.17,.17) for q in(-.16,.16)]
    sk=emp((-1.75,1.35,2.25));sk.parent=e;[cyl('jr',(.17*cs(q*pi/8),.17*sn(q*pi/8),0),.005,.38,mat('sgk',(.45,.24,.08),.6),par=sk,bev=0,N=6) for q in range(16)];[cyl('jt',(0,0,z),.18,.02,mat('sgk',(.45,.24,.08),.6),par=sk) for z in(-.19,.19)];cyl('jg',(0,0,.42),.006,.46,mat('sgk',(.45,.24,.08),.6),par=sk,bev=0,N=6);sph('brg',(0,0,-.05),.05,mat('brgm',(.92,.70,.08),.7),(.8,1.3,.9),par=sk)
    if sh!='J1':mp=motors((.10,.20,.50),plat='B 41 TUA');mp.location=(-3.0,.55,.0);mp.rotation_euler=(0,0,-.55);MV.remove(mp)
    pt=mat('potm',(.55,.22,.10),.8);
    for x in(-2.35,3.0):cyl('pot',(x,.75,.17),.17,.34,pt,.22);sph('dnp',(x,.75,.62),.30,mat('dn0',(.10,.34,.05),.85,noise=.4,scale=5,bump=.8,bscale=9),noise=.5,seed=int(9+x))
    return e
def gantung(par,s=1.,loc=(0,-.265,.90)):   # kresek kangkung di cantolan motor
    k=emp(loc);k.parent=par;kresek(k,s*.92)
    for q in(-1,1):o=cyl('tk',(q*.045*s,0,.045*s),.008*s,.13*s,mat('krs2',(.78,.03,.035),.32),par=k,bev=0,N=10);o.rotation_euler=(0,-q*.62,0)
    return k
if sh in('A1','A2','A3','B1','C2','D1','D2','D3','E1','E2','F1','TH'):
    y1_={'A1':14,'B1':34}.get(sh,26);mm={'A1':[('mart',.8,1)],'A2':[('mart',2.0,1)]}.get(sh,[]);jalans(mm,-46 if sh not in('A1','B1') else -16,y1_+8,sd={'B1':9}.get(sh,5),matahari=(-4,-6,8.5),orang=2 if sh not in('A1','B1') else 1,kosong=(-4,3.5) if sh=='B1' else (0,0),lalu={'A1':[('mobil',(.75,.76,.78),-1.75,3.,5.)],'A2':[('mobil',(.85,.60,.08),-1.75,-14.,6.)],'B1':[('angkot',(.05,.32,.62),-1.75,-4.,4.5)],'D2':[('angkot',(.05,.32,.62),-1.75,-14.,6.)],'D3':[('mobil',(.62,.05,.05),-1.75,-9.,6.)],'E1':[('mobil',(.85,.85,.86),-1.75,-10.,6.),('angkot',(.05,.32,.62),1.75,9.,-VJ)],'TH':[('angkot',(.05,.32,.62),-1.9,3.,0.)],'F1':[('angkot',(.05,.32,.62),1.55,7.5,-VJ),('mobil',(.75,.76,.78),-1.75,-16.,6.)]}.get(sh,[]));mt=motors((.03,.03,.035));D_=bapak();P_=mc();helm_(P_,HMC,sembunyi=0);kr=gantung(mt)
    if sh in('A1','A2'):
        O_=ojolasli();mo=motors(HJ2,plat='B 77 OJL');hlo=helmlepas(HJ2)
    if sh=='A1':
        hp=hape(1.2);hlm=helmlepas(HMC);hlm.location=(0,.62,.99);hlm.parent=mt
    if sh=='D3':sp_=None
if sh=='A1':
    def upd(t):
        rombongan(mt,D_,None,0,t,1.75,.5);D_.pose(putarkepala(D_,supir(D_),-.10+.10*sn(t*1.5)))
        u=ez((t-.62)/.75);topeng(P_,u>.62);hlm.scale=(1,1,1) if u<=.62 else (.001,)*3
        if u<=0:   # jalan sambil lihat hape
            q=t/.62;x=3.45-.98*q;P_.o.location=(x,.62,.10*(x>3.15));P_.o.rotation_euler=(0,0,-pi/2);p=jalankaki(P_,2*pi*t*1.55,.22);p['hand.R']=((-.07,-.30,1.23),(-1,.4,-.5),(.25,-.45,.75),(.1,1,.45));p['curl.R']=.45;putarkepala(P_,p,0,.42);P_.pose(p);up();pghp(P_,hp)
        else:   # naik
            hp.location=(0,0,-9);X0=V((2.47,.62,0));X1=mt.location;P_.o.location=X0.lerp(X1,u)+V((0,0,.20*sn(pi*u)));P_.o.rotation_euler=(0,0,-pi/2*(1-u));w=2*pi*.62*1.55;P_.pose(campur(jalankaki(P_,w,.22),boncengan(P_),ez(u*1.1)))
        jajar(O_,2.55,3.55,-.15);mo.location=(1.95,3.8,0);p=dasarp(O_);lihat=.55*sn(t*2.6);putarkepala(O_,p,lihat,-.05);p['hand.R']=((-.22,-.36,1.10),(-1,.4,-.6),(.1,-1,-.1),(0,0,1));p['hand.L']=((.05,-.36,1.10),(1,.4,-.6),(-.1,-1,-.1),(0,0,1));p['curl.L']=p['curl.R']=.25;O_.pose(p);up();hlo.location=V((2.55,3.55,0))+V((-.05,-.44,1.28))
        cam((-.25+.12*t,-3.35+.2*t,1.42),(1.98,.75,1.10),35)
if sh=='A2':
    def upd(t):
        y=-1.6-VJ*1.15*t;rombongan(mt,D_,P_,y,t);topeng(P_,1);D_.pose(putarkepala(D_,supir(D_),0));p=boncengan(P_);putarkepala(P_,p,.0,0);P_.pose(p)
        jajar(O_,2.1,1.2-.9*t,.0);mo.location=(2.3,3.4,0);p=jalankaki(O_,2*pi*t*1.7,.26);p['hand.L']=((.36,-.40+.02*sn(9*t),1.52),(1,.4,-.4),(.1,-1,.3),(0,0,1));p['hand.R']=lambai(O_,{},t,'.R',14,1.4,0,0,.18)['hand.R'];O_.pose(p);up();a=O_.o.matrix_world@V((.36,-.50,1.62));hlo.location=a
        cam((.55,y-2.75,1.62),(1.72,y+.8,1.18),30)
if sh in('A3','C2'):
    def upd(t):
        y=-3-VJ*t;rombongan(mt,D_,P_,y,t);topeng(P_,1);D_.pose(supir(D_));p=boncengan(P_);T_=ez((t-.25)/.45) if sh=='A3' else ez((t-1.45)/.3)*.0;putarkepala(P_,p,-.62*T_,.03)
        if sh=='C2':   # ketok helm sendiri dua kali
            k=ez((t-.45)/.35);n=max(0,1-abs(t-.95)/.12)+max(0,1-abs(t-1.25)/.12);p['hand.R']=lp(p['hand.R'],((-.215+.035*n,.40,1.755),(-1,.2,-.5),(.75,-.1,.62),(.6,0,-.8)),k);p['curl.R']=lp(.25,.85,k);putarkepala(P_,p,-.45*ez(t/.4),0)
        P_.pose(p);e=mata_(P_)
        if sh=='A3':cam((e.x-1.05,y-.62,1.66),(e.x+.02,e.y+.02,e.z-.07),44)
        else:cam((e.x-1.25,y-.80,1.70),(e.x-.03,e.y+.02,e.z-.12),38)
if sh=='B1':   # minta maaf, sudah turun
    def upd(t):
        rombongan(mt,D_,None,0,t,1.9,.4);p=supir(D_);putarkepala(D_,p,.55,.02);D_.pose(p);topeng(P_,0);jajar(P_,2.72,-.42,-1.02);b=ez(t/.35)*(.62+.24*sn(t*6.2-1.2));p=dasarp(P_);p['spine']=(b,0,0);p['neck']=(.15*b,0,0);p['head']=(-.62*b,0,0);s_,c_=sn(b),cs(b);hd=V((0,-.27*c_-.42*s_-.02,1.03+.27*c_-.20*s_));sd_=P_.H['upperarm01.L'];q=V((0,-.33-.30*s_,1.27-.36*s_+.05*c_))
        p['hand.L']=((.022,q.y,q.z),(1,.3,-.5),(-.05,-.35,1),(-1,0,0));p['hand.R']=((-.022,q.y,q.z),(-1,.3,-.5),(.05,-.35,1),(1,0,0));p['curl.L']=p['curl.R']=.03;P_.pose(p);cam((.75,-3.35,1.42),(2.22,-.15,1.08),37)
if sh=='D1':
    J1_=WK.get('D1',.88)
    def upd(t):
        y=-3-VJ*t;rombongan(mt,D_,P_,y,t);topeng(P_,1);D_.pose(putarkepala(D_,supir(D_),-.25*ez((t-J1_-.25)/.3),0));p=boncengan(P_);k=ez((t-J1_+.30)/.32);n=max(0,sn((t-J1_-.12+.15)*2*pi/.30+pi/2-pi*0)) if t>J1_ else 1;n=(.5-.5*cs((t-J1_-.12)*2*pi/.30)) if t>J1_ else 1
        p['spine']=(.10,0,0);p['hand.R']=lp(p['hand.R'],((-.185,.235,1.475+.085*n),(-1,.3,-.4),(.05,-1,-.18),(0,0,-1)),k);p['curl.R']=.15;P_.pose(p);cam((-.05,y+.10-1.5,1.75),(1.62,y+.28,1.30),36)
if sh=='D2':
    def upd(t):
        y=-3-VJ*t;rombongan(mt,D_,P_,y,t);topeng(P_,1);D_.pose(putarkepala(D_,supir(D_),-.06,0));p=boncengan(P_);k=ez(t/.55);p['root']=((-.13*k,.52-.02*k,p['root'][0][2]),(0,0,0));p['spine']=(.05+.26*k,0,.0);p['neck']=(-.10*k,0,.10*k);p['head']=(-.12*k,-.10*k,.14*k+.02*sn(t*8));p['hand.R']=((-.225,.235,1.46),(-1,.3,-.4),(.05,-1,-.18),(0,0,-1));p['curl.R']=.2;P_.pose(p);cam((1.12,y-1.72,1.60),(1.60,y+.15,1.47),42)
if sh in('D3','E1'):
    def upd(t):
        y=-3-VJ*t;rombongan(mt,D_,P_,y,t);topeng(P_,1);p=supir(D_)
        if sh=='D3':k=ez((t-.30)/.40);putarkepala(D_,p,-.55*k,.03);p['head']=(p['head'][0],.16*k,p['head'][2])
        else:putarkepala(D_,p,-.08*sn(t*1.1),.0)
        D_.pose(p);P_.pose(boncengan(P_));e=mata_(D_);cam((e.x-.42,y-1.62,1.55),(e.x+.03,y+.05,1.50),46) if sh=='D3' else cam((e.x+.10,y-1.42+.25*t/2,1.52),(e.x+.03,y+.05,1.47),40)
if sh=='E2':
    def upd(t):
        y=-3-VJ*t;rombongan(mt,D_,P_,y,t,v=1.4);topeng(P_,1);D_.pose(supir(D_));P_.pose(boncengan(P_));kr.rotation_euler=(.10*sn(t*7.3),.07*sn(t*5.1),.12*sn(t*3.));cam((.72,y-.72-.02*t,1.14),(1.70,y-.20,.86),50)
if sh=='F1':
    def upd(t):
        y=-3-VJ*t;rombongan(mt,D_,P_,y,t,v=1.5);topeng(P_,1);p=supir(D_);putarkepala(D_,p,.0,.015*sn(t*19));D_.pose(p);p=boncengan(P_);p['root']=((.0,.55,p['root'][0][2]+.10),(0,0,0));putarkepala(P_,p,.05,.015*sn(t*19+1));p['neck']=(.0,.14,p['neck'][2]);P_.pose(p);cam((1.70+.75,y-2.35,1.62),(1.72,y+.2,1.36),40)
if sh in('G1','G2','G3'):
    jalans([(WR[4],0,1)],-34,24,sd=7,matahari=(-5,-3,8.5),orang=1);M_=ibu();MSG=sapu()
    if sh!='G3':mt=motors((.03,.03,.035));D_=bapak();P_=mc(1);kr=gantung(mt)
    def nyapu(t,henti=0.):
        w=.16*sn(t*6.5)*(1-henti);p=dasarp(M_);p['spine']=(.24*(1-henti)+.03,0,w*.5);p['hand.R']=((-.02+w*.6,-.36,1.13),(-1,.4,-.4),(.55,-.5,-.35),(0,.2,-1));p['hand.L']=((.14+w*.35,-.34,.90),(1,.4,-.4),(-.55,-.5,-.35),(0,.2,-1));p['curl.R']=p['curl.L']=.85;return p,w
    def pasangsapu(kn='.R',kr='.L'):
        up();a=genggam(M_,'.R');b=genggam(M_,'.L');d=(a-b).normalized();MSG.rotation_mode='QUATERNION';MSG.rotation_quaternion=d.to_track_quat('Z','Y');MSG.location=a-d*.92
    def genggam(h,q):g=lambda n:(h.o.matrix_world@h.pm[n+q]).translation;return (g('finger2-1')+g('finger5-1')+g('finger3-3')+g('finger4-3'))/4
if sh=='G1':
    def upd(t):
        y=3.3-VJ*t;rombongan(mt,D_,P_,y,t);D_.pose(supir(D_));p=boncengan(P_);k=ez((t-.35)/.4);putarkepala(P_,p,1.05*k,0);P_.pose(p);jajar(M_,3.95,-.6,-1.35);q,_=nyapu(t);putarkepala(M_,q,.0,.30-.25*ez((t-.7)/.3));M_.pose(q);pasangsapu();cam((-3.0,-1.5,1.55),(2.6,-.9,1.30),35)
if sh=='G2':
    W2=WK.get('G2',1.0)
    def upd(t):
        y=-.2-VJ*.55*t;rombongan(mt,D_,P_,y,t);D_.pose(putarkepala(D_,supir(D_),.30*ez((t-W2-.2)/.4),0));p=boncengan(P_);putarkepala(P_,p,.95,0);k=ez((t-W2+.12)/.25);w=lambai(P_,{},t,'.L',12,1.,.52,.06,.02)
        p['hand.L']=lp(p['hand.L'],w['hand.L'],k);p['curl.L']=.12;P_.pose(p);jajar(M_,3.9,-1.5,-1.35);q,_=nyapu(0,1.);M_.pose(q);pasangsapu();e=mata_(P_);cam((3.35,y-.95,1.66),(1.72,y+.38,1.34),34)
if sh=='G3':
    def upd(t):
        jajar(M_,3.95,-1.5,-1.30+.32*t);q,_=nyapu(0,1.);k=ez((t-.35)/.55);w=.05*sn((t-.6)*5)*(t>.6);q['hand.L']=lp(q['hand.L'],((.33+w,-.20,1.42),(1,.4,-.7),(w*4,-.1,1),(0,-1,0)),k);q['curl.L']=.85*(1-k)+.15*k;q['hand.R']=((-.33,-.30,1.05),(-1,.4,-.4),(.25,-.9,.1),(.5,0,-.8));putarkepala(M_,q,-.10,-.02);q['head']=(q['head'][0],.16*ez((t-.2)/.4),q['head'][2]);q['naik']=.8;q['cemas']=.7;M_.pose(q);up();a=genggam(M_,'.R');MSG.rotation_mode='XYZ';MSG.rotation_euler=(.05,0,0);MSG.location=(a.x,a.y,.26+.14);cam((2.0,-2.9,1.45),(3.95,-1.5,1.12),40)
if sh in('H1','I1'):
    halaman();D_=bapak(sh=='H1');I_=istri();P_=mc();krr=emp();kresek(krr,.92) if sh=='H1' else krr
if sh=='H1':
    def upd(t):
        jajar(I_,.40,-.38,-1.15);jajar(P_,-.42,-.70,1.42);u=ez((t-.45)/.55)*(1-ez((t-2.05)/.4));jajar(D_,-.95,.55,.45);TGN=V((.0,-.72,1.05+.13*u))
        def kelokal(h,v):return h.o.matrix_world.inverted()@v
        up();p=dasarp(I_);v=kelokal(I_,TGN);p['hand.R']=(v+V((0,.10,-.0)),(-1,.4,-.7),(-.1,-1,-.12),(.35,.0,-1));p['curl.R']=.18;putarkepala(I_,p,-.10,.10);p['spine']=(.06,0,0);I_.pose(p)
        p=dasarp(P_);v=kelokal(P_,TGN);b=.92*u;p['spine']=(b,0,0);p['root']=((0,.13*u,-.01),(.12*u,0,0));p['neck']=(.10*u,0,0);p['head']=(.10*u,0,0);p['hand.R']=(v+V((-.02,.14,-.035)),(-.25,.4,-1),(.0,-1,.18),(0,0,1));p['curl.R']=.45;P_.pose(p)
        p=dasarp(D_);putarkepala(D_,p,.15,0);D_.pose(p);up();jinjing(D_,krr,'.R');cam((-.25,-3.25,1.42),(-.16,-.25,1.08),37)
if sh=='I1':
    J2_=WK.get('I1',1.1)
    def upd(t):
        jajar(I_,-.15,1.55,.0);jajar(D_,.36,-.55,-.62);jajar(P_,-.33,-.72,.62);up();p=dasarp(I_);p['hand.L']=((.10,-.20,1.02),(1,.5,-.5),(-1,-.2,0),(0,1,0));p['hand.R']=((-.10,-.21,1.0),(-1,.5,-.5),(1,-.2,0),(0,1,0));putarkepala(I_,p,.08*sn(t),.05);I_.pose(p)
        p=dasarp(D_);putarkepala(D_,p,-.30,.04);D_.pose(p);up();a=(D_.o.matrix_world@D_.pm['upperarm01.R']).translation;k=ez((t-J2_+.35)/.35);n=(.5-.5*cs((t-J2_-.10)*2*pi/.30)) if J2_<t<J2_+.70 else (1 if t<=J2_ else 0);v=P_.o.matrix_world.inverted()@(a+V((-.01,-.02,.100+.07*n)));p=dasarp(P_);r_=P_.o.matrix_world.to_3x3().inverted();d=r_@V((1,.25,-.12));p['hand.L']=lp(p['hand.L'],(v-d.normalized()*.135,(.3,.5,-1),d,(0,0,-1)),k);p['curl.L']=.18;p['spine']=(.05,0,.08*k);putarkepala(P_,p,.25,-.02);P_.pose(p);cam((-.05,-3.05,1.52),(.0,-.4,1.22),41)
if sh=='I2':
    halaman();D_=bapak(0);up();D_.pose(dasarp(D_));air_=sph('airm',(0,0,-5),.0058,airmt(),(.85,.6,1.25))
    def upd(t):
        jajar(D_,0,-.6,-.12);p=dasarp(D_);k=ez((t-1.5)/1.);putarkepala(D_,p,.0,.06-.16*k);p['head']=(p['head'][0],.12*k,0);p['hand.R']=lp(p['hand.R'],((-.02,-.19,1.30),(-1,.3,-.5),(1,-.05,.25),(0,1,0)),ez((t-1.3)/.6));p['curl.R']=lp(.4,.12,k);D_.pose(p);up();e=D_.H['eye.L'] if 'eye.L' in D_.H else V((.03,-.1,1.6));e=V(D_.eyeC[0]) if V(D_.eyeC[0]).x>0 else V(D_.eyeC[1]);q=max(0,(t-2.3)/1.5)
        if q>0:
            z=e.z-.020-.055*min(1,q)**1.2;r=muka_r(D_,e.x+.004,z);air_.location=D_.o.matrix_world@(D_.pm['head']@D_.rest['head'].inverted()@r)
            air_.scale=[s_*min(1,q*6) for s_ in(1,1,1)]
        cam((-.10,-2.02+.10*t,1.56),(0,-.6,1.47),42)
if sh=='J1':
    halaman(pagar=0,sun=(-4,-6,6));mt=motors(HJ2,plat='B 5 TAR');D_=bapak(1,1);I_=istri();mt.rotation_euler=(0,0,-.30)
    def upd(t):
        g=getar(t,.4);mt.location=(.28,-1.7,g.z);mt.rotation_euler=(0,0,-.32);D_.o.location=mt.location;D_.o.rotation_euler=mt.rotation_euler;p=supir(D_);putarkepala(D_,p,.10,-.10);p['spine']=(-.03,0,0);D_.pose(p);jajar(I_,-.78,-.35,.10);p=dasarp(I_);lambai(I_,p,t,'.R',10,1.2,0,0,-.08);putarkepala(I_,p,.25,0);I_.pose(p);cam((-.30,-4.55+.12*t,.72),(-.08,-1.5,1.10),35)
if sh in('K1','L1','L2','L3','L4'):
    jalans([('mart',0,1)],-34,26,sd=5,matahari=(-5,-4,8.5),orang=1);D_=bapak(1,1,1);hlk=helmlepas(HMC);BPX,BPY=3.50,-1.15
    if sh!='L3' or 1:mt=motors(HJ2,plat='B 5 TAR')
    if sh in('L1','L3','L2'):mg=motors((.35,.05,.05),plat='B 19 LTR');Q_=bapakgalon();P_=mc();helm_(P_,(.90,.62,.05));gl=galon(mg);gl.location=(0,-.17,.335)
    def nunggu(t,rz=0,rx=0):   # helm disodorkan
        jajar(D_,BPX,BPY,-1.12);D_.o.location.z=.10;p=dasarp(D_);p['hand.R']=((-.125,-.43,1.13),(-.8,.4,-.6),(.15,-1,-.05),(.75,0,.6));p['hand.L']=((.125,-.43,1.13),(.8,.4,-.6),(-.15,-1,-.05),(-.75,0,.6));p['curl.L']=p['curl.R']=.22;putarkepala(D_,p,rz,rx);D_.pose(p);up();hlk.location=D_.o.matrix_world@V((0,-.50,1.24));hlk.rotation_euler=(0,0,-1.12);mt.location=(2.55,3.1 if sh=='L1' else 1.0,0);mt.rotation_euler=(0,0,.05)
if sh=='K1':
    def upd(t):D_.ganti(0);nunggu(t,.10*sn(t*2.2),0);cam((1.05,-3.05+.06*t,1.45),(3.35,-.85,1.32),41)
if sh=='L1':
    def upd(t):
        D_.ganti(0 if t<1.30 else 1);y=4.35-5.2*(t-.10);rombongan(mg,Q_,P_,y,t,1.45);Q_.pose(kakigalon(Q_));p=boncengan(P_);putarkepala(P_,p,.75*ez((t-.75)/.3),0);P_.pose(p);nunggu(t,(-.55+1.0*ez((t-.95)/.45))*ez((t-.55)/.25),0);cam((-1.05,-5.1,1.56),(2.05,-1.13,1.22),33)
if sh=='L2':
    def upd(t):D_.ganti(1);rombongan(mg,Q_,P_,-12,t,1.45);Q_.pose(kakigalon(Q_));P_.pose(boncengan(P_));nunggu(t,.10+.62*ez(t/.95),0);cam((2.10,-2.35,1.68),(3.44,-1.15,1.52),44)
if sh=='L3':
    def upd(t):
        D_.ganti(1);y=-4.4-2.6*t;rombongan(mg,Q_,P_,y,t,1.45);p=kakigalon(Q_);putarkepala(Q_,p,.20*ez((t-.3)/.4),0);Q_.pose(p);p=boncengan(P_);p['spine']=(.03,0,.22);putarkepala(P_,p,1.0,0);k=ez(t/.25);w=lambai(P_,{},t,'.L',6.,1.,.52,.06,.02);p['hand.L']=lp(p['hand.L'],w['hand.L'],k);p['curl.L']=.12;P_.pose(p);nunggu(t,.8);cam((3.20,y-1.45,1.62),(1.40,y+.22,1.30),33)
if sh=='L4':
    def upd(t):D_.ganti(1);nunggu(t,.62,0);cam((.75,-3.35,1.45),(3.36,-.90,1.34),46)
if sh in('H2','H3'):
    G=ruang(wc=0);[bpy.data.objects.remove(o) for o in _krup(G)];x0,y0_=MJ;D_=bapak(0);I_=istri();P_=mc();KS=[(x0-.42,y0_+.72,0),(x0+.42,y0_+.72,0),(x0-.0,y0_-.74,pi)]
    KS=[(.98,1.46,0),(1.52,1.50,0),(2.28,1.44,0)];[kursi(*k) for k in KS];[h.o.__setattr__('location',(k[0],k[1],0)) for h,k in zip((D_,I_,P_),KS)];PRG=emp();pt_=mat('piring',(.90,.89,.85),.15,coat=.7);bub('pr',[(0,.004),(.063,.004),(.105,.020),(.109,.018),(.063,-.001),(0,-.001)],pt_,PRG,56);SDK=emp();cyl('sd',(0,0,.05),.004,.13,mat('krom',(.80,.81,.83),.14,metal=1),par=SDK);sph('sd2',(0,0,-.03),.017,mat('krom',(.80,.81,.83),.14,metal=1),(1,.35,1.4),par=SDK)
    if sh=='H2':nsk=mat('nasi',(.93,.92,.87),.7);sph('ns',(0,.0,.022),.055,nsk,(1,1,.75),par=PRG,noise=.12,seed=3);sph('kk',(.045,.03,.02),.026,mat('kang',(.05,.20,.03),.5),(1.2,.9,.5),noise=.5,par=PRG,seed=3)
    else:[sph('sisa',(q*.02,.02*q,.007),.004,mat('nasi',(.93,.92,.87),.7),par=PRG) for q in(-1,1,2)]
    def dudukm(h,**k):p=dasarp(h);p.update(duduk(h,-.40,.42,.10));p['hand.L']=((.15,-.34,.80),(1,.5,-.3),(-.3,-1,-.05),(0,0,-1));p['hand.R']=((-.15,-.34,.80),(-1,.5,-.3),(.3,-1,-.05),(0,0,-1));p.update(k);return p
    def upd(t):
        a=dudukm(D_);putarkepala(D_,a,.85+.03*sn(t*2),.05);D_.pose(a);a=dudukm(I_);putarkepala(I_,a,.80,.03);I_.pose(a);a=dudukm(P_)
        if sh=='H2':
            w=.5-.5*cs(t*2*pi/.62);a['spine']=(.10,0,0);a['hand.L']=((.13,-.36,.90),(1,.5,-.4),(-.6,-.8,0),(0,0,1));a['curl.L']=.3;a['hand.R']=lp(((-.10,-.36,.93),(-1,.4,-.4),(.5,-.8,-.1),(.3,0,-1)),((-.115,-.255,1.045),(-1,.4,-.5),(.80,.12,.22),(.2,.5,-.8)),w);a['curl.R']=.75;putarkepala(P_,a,-.08,.16-.06*w);P_.pose(a);up();q=P_.o.matrix_world;PRG.location=q@V((.03,-.47,.925));g=lambda n:(q@P_.pm[n+'.R']).translation;s_=(g('finger2-3')+g('finger3-3'))/2;m_=q@V((-.0,-.20,1.10));d=(m_-s_).normalized();SDK.location=s_+d*.06;SDK.rotation_mode='QUATERNION';SDK.rotation_quaternion=(-d).to_track_quat('Z','Y')
            cam((1.62,-2.0,1.38),(1.60,1.2,1.06),36)
        else:
            k=ez((t-.05)/.30);SDK.location=(0,0,-5);v=V((-.34,-.36,1.07)).lerp(V((-.10,-.40,.95)),1-k);a['spine']=(.10,0,-.35*k);a['hand.R']=(v+V((-.07,.07,-.02)),(-1,.3,-.6),(.35,-1,.05),(.2,0,1));a['hand.L']=(v+V((.10,.05,-.02)),(1,.3,-.6),(-.55,-1,.05),(-.2,0,1));a['curl.L']=a['curl.R']=.28;putarkepala(P_,a,-.75*k,0);P_.pose(a);up();PRG.location=P_.o.matrix_world@(v+V((0,-.05,.022)));PRG.rotation_euler=(.10*k,0,0);cam((2.05,-1.55,1.42),(1.84,1.2,1.10),39)
if sh=='TH':   # gambar thumbnail: dua muka besar, kamu ngasih jempol
    def upd(t):
        v=int(t*24+.01);rombongan(mt,D_,P_,-3,0,1.7,0);topeng(P_,1);p=supir(D_);putarkepala(D_,p,-.10,.0);p['head']=(p['head'][0],.10,p['head'][2]);D_.pose(p);p=boncengan(P_);p['root']=((-.30,.44,p['root'][0][2]+.03),(0,0,0));p['spine']=(.12,-.10,.0);putarkepala(P_,p,.16,-.02);p['hand.R']=((-.40,-.02,1.36),(-1,.5,-.8),(.35,-1,.05),(1,.35,0));p['curl.R']=(.0,1.1,1.1,1.1,1.1);P_.pose(p)
        cam((1.38,-4.68,1.55),(1.515,-2.8,1.555),58)
