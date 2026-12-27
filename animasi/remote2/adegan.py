CEPAT.update({'A1':[(0,99)],'A2':[(0,24)],'A3':[(0,99)],'A4':[(0,99)],'A6':[(0,99)],'D1':[(8,40)],'E3':[(0,99)],'E2':[(0,22)],'C3':[(0,99)]})
SD=(.62,.06,.045);DL=lambda P,w:P.h.o.matrix_basis.inverted()@V(w)
def lihat(P,w,lens=25,dof=None,f=5.6,d=(0,0,0),roll=0):up();P.kam(DL(P,w),lens,dof,f,d,roll)
def taruh(P,x,y,yaw,z=0):P.h.o.location=(x,y,z);P.h.o.rotation_euler=(0,0,yaw);up()
PEG=((-.050,-.33,0),(.88,-.42,.30),(-.05,.55,.85))   # genggam wajar
def pegang(P,x=-.05,y=-.33,dz=-.30,k=0,**kw):z=P.E.z;P.pose((V((x,y,z+dz)),PEG[1],PEG[2]),**kw)
def mati(P):P.r.layar('--:--','',0.);bsdf(P.r.led).inputs['Emission Strength'].default_value=0
def popv(x,y,yaw,on=0,**k):
    P=Pov(x,y,yaw,layar='18:55',**k);nyala_biru(P.r,.55);P.sd=[sandal(SD),sandal(SD)];[setattr(q,'location',(0,0,-9)) for q in P.sd];on or mati(P);return P
def ayun(P,w,am=1.):   # tangan memompa saat lari
    s=sn(w);z=P.E.z;P.pose((V((-.13-.02*s,-.30-.07*s*am,z-.36+.09*s*am)),(.80,-.50,.45),(-.05,.55,.85)),kiri=((.20-.03*s,-.24+.10*s*am,z-.42-.10*s*am),(-.45,-.65,.60),(-.85,.1,-.2)),**{'curl.L':(.55,.8,.86,.9,.95)})
def lampumuka(p,t,e=9,c=(1,.86,.68),s=.8):return light('AREA',p,t,e,s,c)
def jalanibu(I,w):s=sn(w*6.5)*(w>0);return s
TKB=(-.32,3.75);SBK=(-.27,1.75,1.70)   # letak truk & sandal saat beku
def beku(P=None,sb=1):
    T=truk();T.location=(*TKB,0);T.f(0)
    if sb:s=sandal(SD);s.location=SBK;s.rotation_euler=(1.1,.7,.5);T.sd=s
    dm=NS('dbm',(1,.92,.75),1.2);R=random.Random(8)
    for i in range(46):sph('db',(R.uniform(-1.4,1.0),R.uniform(2.0,3.5),R.uniform(.4,1.7)),R.uniform(.002,.0045),dm)
    return T
if shot in('A0','A1'):   # di dalam rumah menghadap pintu, temen di motor
    N1['full']=1;G=rumah('malam',jam=(18,55),pintu=2.0);T_=teman(0);mt=motor((-.62,6.95,-.05),.10,kd=False);T_.o.location=mt.location;T_.o.rotation_euler=mt.rotation_euler;light('AREA',(-1.4,4.9,2.4),(-.6,6.8,1.1),46,.9,(1,.80,.54));light('AREA',(.75,-1.7,1.9),(.2,-1.2,1.2),4,.4,(1,.88,.70))
    P=popv(-.26,-1.55,pi)
    def upd(t):
        a=t if shot=='A0' else 3+t;s=sn(a*9);w=1. if shot=='A0' else 1-ez((t-.3)/.3);k=ez((t-.45)/.4) if shot=='A1' else 0;dudukmotor(T_,spine=(.05,.03*s*w,.05*w),neck=(0,0,.25*k),head=(-.02,.05*s*w,.35*k),jaw=.10+.35*k+.2*w*(.5+.5*sn(a*11)),senyum=1.1*(1-k),naik=.7+.5*k,lid=kedip(1.4,a),**({'hand.R':((-.30-.05*s,-.24,1.30+.22*w),(-1,.2,-.6),(-.10-.30*s,-.15,1),(.05,-1,0)),'curl.R':.12} if w>.05 else {}))
        if shot=='A0':z=P.E.z;pegang(P,dz=-.33+.003*sn(t*2));P.kam((0,-1.7,z-.16),24)
        else:
            u=t/1.45;y=-1.55+7.6*(u*u*.45+u*.55);x=float(np.interp(y,[-1.55,2.3,3.2,6.0],[-.26,-.50,-.42,.42]));w_=t*2*pi*1.6;taruh(P,x,y,pi,.028*abs(sn(w_)));ayun(P,w_);P.kam((.02*sn(w_)-.10*u,-1.7,P.E.z-.18),21,roll=.012*sn(w_))
elif shot=='A2':   # temen melongo
    N1['full']=1;G=rumah('malam',jam=(18,55),pintu=2.0);T_=teman(0);mt=motor((-.62,6.95,-.05),.10,kd=False);T_.o.location=mt.location;T_.o.rotation_euler=mt.rotation_euler;light('AREA',(1.0,5.6,2.3),(-.6,6.9,1.3),34,.8,(1,.82,.58));light('AREA',(-2.4,8.2,2.2),(-.6,6.9,1.2),22,.6,(.45,.6,1));ML=mulut(('T1',WK['A2']));box('tbs',(-6.2,9.5,1.1),(.15,12,2.2),mat('tb1',(.52,.30,.22),.95,noise=.12,scale=2,bump=.4,bscale=25),0);box('rms',(-8.6,8.6,2.3),(3.6,7,4.6),mat('tb2',(.40,.42,.34),.9),0);[box('jds',(-6.78,y,3.1),(.05,.9,.95),NS('jd0',(1,.70,.32),2.4),0) for y in(6.4,8.3,10.4)];[pohon(-7.6+.3*i,4.6+i*2.4,1.1,3.0+.3*(i%2),50+i,(.035,.12,.03)) for i in range(4)];lampujalan(-4.6,8.0,1,420)
    def upd(t):
        k=ez((t+.05)/.30);m=ML(t);g=ez((t-.95)/.25);n=hal(2,t,.8);up_=sn(t*7)*.02
        dudukmotor(T_,spine=(.03,0,.42*k),neck=(-.03,0,.26*k),head=(-.05*m,.10*n,.50*k+.05*n),jaw=.14+.75*m,naik=1.2,cemas=.5,lid=max(-.35*k,kedip(2.2,t)),look=(.05,0),senyum=-.1,**({'hand.L':((.44+.05*n,-.10,1.20+up_),(1,.35,-.5),(.65,-.25,.45),(-.2,-.45,.85)),'curl.L':.16} if g>.98 else {'hand.L':(tuple(V((.29,-.36,1.09)).lerp(V((.44,-.10,1.20)),g)),(1,.4,-.5),tuple(V((0,-1,-.1)).lerp(V((.65,-.25,.45)),g)),tuple(V((0,0,-1)).lerp(V((-.2,-.45,.85)),g))),'curl.L':.75-.59*g}))
        c=.72+.42*t;cam((c,7.22+.012*sn(t*19),1.50+.020*abs(sn(t*10))),(-.50,6.98,1.36),27,None)
elif shot=='A3':   # lari di jalan
    jalanraya();P=popv(.15,-11,pi)
    def upd(t):
        w=t*2*pi*1.6;taruh(P,3.22+.04*sn(t*2),-12.5+4.6*t,pi,.07+.032*abs(sn(w)));ayun(P,w);P.kam((.03*sn(w)+.10*sn(t*1.6),-1.7,P.E.z-.14),22,roll=.014*sn(w))
elif shot=='A3d':   # jam: lima menit lagi
    N1['full']=1;box('dd',(0,.05,0),(4,.1,4),mat('dtg',(.42,.56,.47),.9,noise=.06,scale=2,bump=.3,bscale=30),0);JM_=jamdinding((0,0,0),18,55,r=.30);cam((.10,-1.42,-.10),(0,0,0),46,None);dunia((.10,.13,.28),.4);light('AREA',(-.9,-1.2,1.1),(0,0,0),16,.6,(1,.80,.52));light('AREA',(1.1,-1.3,-.5),(0,0,0),4,.8,(.4,.55,1));up();[setattr(o,'location',o.location) for o in []]
    rm=mat('rmj',(.95,.05,.03),.4,emit=.7);cr=bpy.ops.mesh.primitive_torus_add(major_radius=.050,minor_radius=.0045,major_segments=48,minor_segments=8,rotation=(pi/2,0,0));o=bpy.context.object;o.data.materials.append(rm);a=pi/6*7;o.location=(.30*.72*sn(a),-.03,.30*.72*cs(a))
    def upd(t):
        s=int(t*1.0+.25);f=(t+.25)%1;JM_(18,55,12+s+(.25*math.exp(-14*f)*cs(40*f) if s else 0));k=1+.10*sn(t*8);o.scale=(k,k,1)
elif shot=='A4':   # kaki lari, sandal copot
    jalanraya(warung=0);h=kamu();sL,sR=sandal(SD),sandal(SD);rm_=nyala_biru(Remote('18:56'),.5);h.o.rotation_euler=(0,0,pi);tc=WK['A4'];LM=light('AREA',(1.2,-.6,1.6),(0,-1.5,.3),40,.9,(1,.84,.62));st={};GR_=Genggaman(h,rm_)
    def upd(t):
        v=3.7;w=lambda q:q*2*pi*1.65+.4;y=-5.2+v*t
        def ps(q):h.o.location=(3.38,-5.2+v*q,.07);lari2(h,w(q));up()
        if 'M' not in st:
            ps(tc);pasangsandal(h,'.R',sR);st['M']=sR.matrix_world.copy()
        ps(t);pasangsandal(h,'.L',sL);GR_.pasang((('play',1),))
        if t<tc:pasangsandal(h,'.R',sR)
        else:
            u=t-tc;p0=st['M'].translation;vz=2.3;T1=(vz+math.sqrt(vz*vz+19.6*p0.z))/9.8;q=min(1,u/T1);b=.05*abs(sn((u-T1)*14))*math.exp(-9*(u-T1)) if u>T1 else 0;e0=st['M'].to_euler();sR.location=(p0.x+(.45-p0.x)*(.88*q+.12*ez((u-T1)/.25)),p0.y+1.0*q,max(0,p0.z+vz*u-4.9*u*u) if u<T1 else b);sR.rotation_euler=((e0.x+11*u) if u<T1 else 6.283*round((e0.x+11*T1)/6.283),0,e0.z+2.6*min(u,T1+.05))
        yc=min(y,-5.2+v*(tc+.06));f_=ez((t-tc)/.35);tg=V((3.30,yc+.12,.66));t2=V(sR.location)+V((.35,0,.10)) if t>=tc else tg;cam((2.30-.25*f_,yc+2.15,.42+.25*f_),tg.lerp(t2,f_),23+2*f_,None);LM.location=(1.7,yc+1.9,2.0);LM.rotation_euler=(V((3.2-1.6*f_,yc,.8-.6*f_))-LM.location).to_track_quat('-Z','Y').to_euler()
elif shot=='A5':   # balik ngambil sandal
    jalanraya(warung=0);P=popv(0,2.1,0);s=sandal(SD);s.location=(.06,-.02,.001);s.rotation_euler=(0,0,.6);light('AREA',(.9,1.0,2.4),(0,0,0),16,.8,(1,.84,.62))
    def upd(t):
        k=ez(t/1.35);j=ez((t-1.05)/.70);w=t*7.;zc=-.60*j;y=2.1-1.36*k;taruh(P,2.3*(1-k),y,-.95*(1-ez((t-.5)/.8)),zc+.012*abs(sn(w))*(1-j));z=P.E.z;fz=P.h.H['foot.L'].z;g=DL(P,(.06,.02,.05));kr=V((.25,-.24,z-.52)).lerp(V((g.x-.01,g.y+.045,g.z+.065)),ez((t-1.15)/.65))
        P.pose((V((-.18,-.28-.32*j,z-.46+.02*sn(w)*(1-j)-.02*j)),(.88,-.42,.30),(-.05,.55,.85)),kiri=(tuple(kr),(-.12,-.72,-.62),(-.25,.55,-.8)),**{'spine':(.80*j,0,0),'curl.L':.22+.42*ez((t-1.80)/.22),'foot.L':((.11,-.02,fz-zc),(.3,-1,.1)),'foot.R':((-.11,.05,fz-zc),(-.3,-1,.1))})
        pasangsandal(P.h,'.R',P.sd[0]);P.sd[1].location=(0,0,-9);lihat(P,(.03,V((0,-1.5,.25)).lerp(V((0,-.10,.02)),k).y,.25-.23*k),24,roll=.015*sn(w)*(1-j),d=(0,-.40*j,-.12*j))
elif shot in('A6','A7'):   # truk! -> beku
    jalanraya();P=popv(0,.55,pi);T=beku();z=P.E.z;P.sd[1].location=(0,0,-9);HL=lampumuka((-.2,2.4,1.2),(0,.6,1.3),8,(1,.92,.75),1.)
    def tangan2(a,sh=0):   # a: seberapa tinggi tangan melindungi muka
        P.pose((V((-.20,-.40,z-.46+.16*a+.004*sn(sh*50))),(.72,-.35,.62),(-.05,.60,.80)),kiri=((.17,-.40,z-.46+.26*a+.004*sn(sh*47)),(-.18,-.25,.95),(.05,-1,.05)),**{'curl.L':(.1,.12,.10,.14,.2)})
    def upd(t):
        if shot=='A7':
            a=1-ez((t-.25)/.8);tangan2(a);lihat(P,V((-.30,3.7,1.55)).lerp(V((.38,3.0,1.50)),ez((t-.25)/.95)),23);return
        k=ez((t-.16)/.42);zc=-.62*(1-ez((t-.12)/.45));fz=P.h.H['foot.L'].z;bk=1-ez((t-.12)/.40);taruh(P,0,.74-.19*k,pi*k,zc);T.location=(TKB[0]-.25*(1-ez(t/1.2)),TKB[1]+13.5*max(0,(1.30-t))**1.15,0);T.f(t,ez((t-.55)/.3))
        a=ez((t-.62)/.30);P.pose((V((-.20,-.40,z-.50+.20*a)),(.72,-.35,.62),(-.05,.60,.80)),kiri=(tuple(V((.10,-.36-.34*bk,z-.50)).lerp(V((.17,-.40,z-.20)),a)),tuple(V((-.12,-.72,-.62)).lerp(V((-.18,-.25,.95)),a)),tuple(V((-.25,.55,-.8)).lerp(V((.05,-1,.05)),a))),**{'spine':(.80*bk,0,0),'curl.L':.64*(1-a)+.10*a,'foot.L':((.11,-.02,fz-zc),(.3,-1,.1)),'foot.R':((-.11,.05,fz-zc),(-.3,-1,.1))})
        g=ez((t-.60)/.70);p0=P.h.o.matrix_basis@V((.06,-.86,z-.62));T.sd.location=p0.lerp(V(SBK),g);T.sd.location.z+=.18*sn(pi*g);T.sd.rotation_euler=V((-5.183*g,.7*g,.6-.1*g))
        d=(1-k);lihat(P,P.h.o.matrix_basis@V((0,-1.7,z-.12-1.25*d)),23,roll=.03*sn(t*30)*a*(1-g),d=(0,-.40*bk,-.12*bk))
elif shot=='A7b':   # supir melotot, diam
    jalanraya(warung=0);T=beku(sb=0);[setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('kc')];HL=light('AREA',(.55,3.3,2.25),(.13,4.6,1.95),9,.4,(1,.90,.74))
    def upd(t):T.f(.3);up();m=mata_(T.h);cam(m+V((.14,-1.60,.02)),m+V((-.0,0,-.06)),52,None)
elif shot=='A8':   # remote mati
    jalanraya();P=popv(0,.55,pi);T=beku();z=P.E.z;lampumuka((.5,.7,1.9),(.1,1.0,1.25),3.5,(1,.90,.75),.4)
    def upd(t):
        n=ez((t-2.15)/.6);kp=max(ez((t-.75-.27*i)/.05)*(1-ez((t-.83-.27*i)/.05)) for i in range(3));w=V((-.045,-.30,z-.262+.003*sn(t*2.1)-.10*n));P.r.tekan('play',kp);P.pose((w,(.90,-.36,.30),(-.05,.62,.78)),jp=(('play^',1-kp),('play',kp)));q=V((-.030,-.60,z-.225)).lerp(V((.02+.16*sn((t-2.4)*1.7)*n,-1.0,z-.12)),n);P.kam(q,29-5*n)
elif shot in('B1','B2','B3','C1b'):   # Mamah datang & ngomel
    jalanraya();P=popv(0,.55,pi);T=beku();z=P.E.z;I,rm_,TI,ks=ibuku();lampumuka((-.1,.7,2.0),(.8,2.3,1.35),34,(1,.91,.80),.9);light('AREA',(1.9,3.4,2.5),(.85,2.3,1.4),20,.5,(.42,.60,1))
    ML=mulut(('M1',WK['B2a']),('M2',WK['B2b']),('M3',WK['B2c'])) if shot=='B2' else mulut(('M4',WK['B3'])) if shot=='B3' else (lambda t:0);M_=V((.80,2.12,0));rz=math.atan2(-(0-M_.x),(.55-M_.y))
    rz=math.atan2(0-M_.x,-(.55-M_.y))
    def bdn(t,m,**k):
        s1,s2=hal(3,t,1.6),hal(8,t,1.9);b=dict(spine=(.05+.02*s1,0,.03*s2),neck=(.03+.04*m,0,.04*s1),head=(.02+.05*s2-.03*m,.05*s1,.05*s2),look=(0,.02),jaw=.05+.62*m,lid=kedip(1.3,t),naik=.5,cemas=-.4,senyum=.2);b['hand.L']=JJG();b['curl.L']=JJC;b.update(k);return b
    PG=((-.18,-.33,1.12),(.62,-.55,.42),(-.10,.42,.88))
    if shot=='B1':
        def upd(t):
            w=t;k=min(1,t/2.15);k=k*(1.12-.12*k) if k<1 else 1;I.o.location=V((1.75,6.6,0)).lerp(M_,k)+V((.012*sn(t*6.5)*(k<1),0,.012*abs(sn(t*6.5))*(k<1)));I.o.rotation_euler=(0,0,V((1,0)).to_2d().angle_signed(V((1,0)).to_2d()) if 0 else math.atan2(M_.x-1.75,-(M_.y-6.6))*(1-k*k)+rz*k*k)
            TI(bdn(t,0,cemas=-.9,naik=.2,senyum=-.3,spine=(.05,.02*sn(t*6.5),.05*sn(t*6.5)*(k<1))),V(PG[0])+V((0,.03*sn(t*6.5)*(k<1),0)),PG[1],PG[2]);jinjing(I,ks);pegang(P,x=-.17,dz=-.44+.004*sn(t*2));lihat(P,V((-.05,3.6,1.42)).lerp(V((.72,2.4,1.28)),ez((t-.15)/.8)),24)
    else:
        I.o.location=M_;I.o.rotation_euler=(0,0,rz)
        def upd(t):
            m=ML(t)
            if shot=='B2':
                b2,b3=ez((t-WK['B2b']+.15)/.3),ez((t-WK['B2c']+.15)/.3);gs=sn(t*9)*(1-b2);w=V((-.25,-.36,1.24+.05*gs)).lerp(V((-.10,-.40,1.24)),b2).lerp(V((-.20,-.44,1.20+.03*sn(t*8))),b3)
                TI(bdn(t,m,cemas=-1.1*(1-b2)+.5*b2,naik=.2+.9*b2+.3*b3,senyum=-.4+.3*b2,spine=(.05+.09*(1-b2)+.05*b3,0,.05*sn(t*2)),lid=max(-.2*b3,kedip(1.3,t))),w,(.62,-.55,.42),(-.10,.42,.88));tg=V((.78,2.12,1.33));ln=30
            elif shot=='B3':
                q=ez((t-1.95)/.4);TI(bdn(t,m,naik=.7,cemas=0,senyum=.75,head=(-.02,.12*q,.08*sn(t*1.6)),neck=(.02,0,0)),(-.21,-.32,1.20+.012*sn(t*3)),(.62,-.40,.62),(-.12,.25,.95));tg=V((.78,2.12,1.40));ln=40
            else:
                q=ez((t-1.1)/.35);TI(bdn(t,0,naik=.4+1.0*q,cemas=-.2,senyum=.9,head=(.03,.10+.06*sn(t*1.8),.05),lid=max(.28,kedip(1.3,t)),look=(0,.0)),(-.235,-.25,1.27+.012*sn(t*7)*q),(.45,-.15,.88),(-.10,.20,.95));tg=V((.78,2.12,1.43));ln=46
            jinjing(I,ks);pegang(P,x=-.20,dz=-.60);lihat(P,tg+V((.01*sn(t*1.1),0,0)),ln)
elif shot=='C1':   # dua remote berhadapan
    jalanraya();P=popv(0,.55,pi);T=beku(sb=0);z=P.E.z;I,rm_,TI,ks=ibuku();I.o.location=(.10,1.62,0);I.o.rotation_euler=(0,0,.0);lampumuka((.4,.8,2.0),(.05,1.05,1.2),14,(1,.92,.80),.7);rm_.layar('18:57','HARI INI')
    def upd(t):
        a=ez((t-.55)/.55);TI(dict(spine=(.10,0,0),head=(.18,0,0),lid=kedip(1,t),jaw=.05,senyum=.6,**{'hand.L':JJG(),'curl.L':JJC}),V((-.24,-.10,.95)).lerp(V((-.135,-.47,1.135)),a)+V((0,0,.004*sn(t*2.4))),(.92,-.28,.12),(-.02,.22,.97));jinjing(I,ks);P.pose((V((-.045,-.29,z-.33+.003*sn(t*2))),(.92,-.34,.18),(-.03,.40,.90)));P.kam((.02,-.60,z-.40),27)
elif shot in('C2','C3'):   # dulu: ngaku udah mandi
    N1['full']=1;G=rumah('sore',jam=(17,12));hd=(.10,.42,.62)
    def handuk(p,L=.52,W=.34,r=.045,sd=0,par=None,kc=1.):   # handuk tersampir di atas lengan (arah x)
        n,k=40,46;vs=[];fs=[];tot=2*L+pi*r
        for j in range(k+1):
            u=j/k*tot
            if u<L:y,zz=-r,-(L-u)
            elif u<L+pi*r:a=(u-L)/r;y,zz=-r*cs(a),r*sn(a)
            else:y,zz=r,-(u-L-pi*r)
            for i in range(n+1):x=(i/n-.5)*W*kc;f=min(1,abs(min(0,zz))/.12);vs.append(V((x*(1-.10*f),y+(.016*sn(x*42+sd)+.008*sn(x*95))*f*(1 if y>0 else -1)-.03*f*(1 if y<0 else 0),zz-.02*f*cs(x*30+sd))))
            if j:fs+=[((j-1)*(n+1)+i,(j-1)*(n+1)+i+1,j*(n+1)+i+1,j*(n+1)+i) for i in range(n)]
        m=mat('hdk',hd,.98,bump=1.,bscale=900,sheen=.8);e=emp(p);e.parent=par;o=ob('hdk',vs,fs,m,e);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.007
        for q in(-L+.05,-L+.075):box('grs',(0,-r-.036,q),(W*.88,.004,.010),mat('hdg',(.92,.88,.78),.95,sheen=.5),0,par=e)
        MV.append(e);return e
    if shot=='C2':
        h=kamu();h.o.location=(-.05,.35,0);H_=handuk((0,0,0));light('AREA',(.5,-1.3,2.2),(0,.3,1.4),24,.8,(1,.94,.86));ML=mulut(('K2',WK['C2']))
        def upd(t):
            m=ML(t);n=hal(4,t,1.2);g=ez((t-.05)/.3);diri(h,spine=(-.02,0,.03*n),neck=(0,0,.03*n),head=(-.03,.10*g+.03*n,.06*n),jaw=.05+.55*m,senyum=1.0*g*(1-.4*m),naik=.9*g,look=(-.22*ez((t-1.25)/.12)+.22*ez((t-1.6)/.12),0),lid=kedip(2.1,t+.4),cemas=.2,**{'hand.L':((.12,-.33,1.13+.006*n),(1,.3,-.7),(-1,-.15,.05),(0,.1,-1)),'curl.L':.45,'hand.R':((-.20,-.20,1.47+.012*sn(t*9)),(-1,.2,-.6),(.35,.35,.85),(.8,.5,-.2)),'curl.R':.45});up()
            w=h.o.matrix_world@h.pm['wrist.L'].translation;e=h.o.matrix_world@h.pm['lowerarm01.L'].translation;d=(w-e);H_.location=(w+e)*.5+V((0,0,.012));H_.rotation_euler=(0,0,math.atan2(d.y,d.x));cam((.12,-1.45,1.50),(-.02,.35,1.30),31,None)
    else:
        P=Pov(-.05,.35,0,remote=0);z=P.E.z;I=ibu();rm_=nyala_biru(Remote('17:12'));TI=Tangan(I,rm_);I.o.location=(-.02,-.98,0);I.o.rotation_euler=(0,0,pi+.04);H_=handuk((0,0,0),L=.42,W=.22,r=.028);light('AREA',(-.7,.4,2.3),(.1,-.9,1.4),20,.8,(1,.94,.86));ML=mulut(('M5',WK['C3a']),('M6',WK['C3b']))
        def upd(t):
            m=ML(t);k=ez((t-WK['C3b']+.2)/.3);tp=k*max(0,sn((t-WK['C3b'])*13))*(t<WK['C3b']+1.2);n=hal(5,t,1.5);TI(dict(spine=(.07,0,.04*n),neck=(.04+.04*m,0,.03*n),head=(.02-.03*m,.08*n,.05*n+.05*k),jaw=.05+.62*m,naik=.3+.6*k,cemas=-1.0+.3*k,senyum=-.3,lid=kedip(1.2,t+.5),look=(.05*k,-.10*k),**{'hand.L':((.30,-.26,1.20+.02*tp),(1,.4,-.8),(-.25,-.95,.15),(-.1,.1,-1)),'curl.L':.62}),(-.22,-.32,1.20+.03*tp),(.62,-.55,.42),(-.10,.42,.88));up();H_.location=tng_(I,'.L')+V((0,0,.02));H_.rotation_euler=(.10*sn(t*9)*k*math.exp(-1.2*max(0,t-WK['C3b'])),0,I.o.rotation_euler.z+.25);P.kam((-.04,-1.3,z-.13),31)
elif shot=='D1':   # Mamah pencet play, truk lewat
    jalanraya();T=beku(sb=0);P=popv(3.0,-1.15,pi);z=P.E.z;I,rm_,TI,ks=ibuku();I.o.location=(2.35,.75,.07);I.o.rotation_euler=(0,0,-1.42);lampumuka((3.4,-.6,2.3),(2.3,.8,1.3),32,(1,.91,.80),.9);rm_.layar('18:57','HARI INI');P.sd[1].location=(0,0,-9)
    def upd(t):
        k=ez((t-WK['D1'])/.07)*(1-ez((t-WK['D1']-.14)/.1));u=max(0,t-WK['D1']-.08);y=TKB[1]-(3*u+22*u*u if u<.35 else 3.745+18.4*(u-.35));T.location=(TKB[0],y,0);T.f(t,1 if u<.1 else 1);rm_.tekan('play',k);n=hal(3,t,1.2);gw=math.exp(-((y+1.5)/2.2)**2)
        TI(dict(spine=(.04,0,.04*n),neck=(0,0,-.05),head=(.02,.03*n,.25*ez((t-1.35)/.4)),jaw=.06,naik=.3,cemas=-.2,senyum=.3,lid=max(kedip(1,t),.6*gw),**{'hand.L':JJG(),'curl.L':JJC}),(-.14,-.48,1.27-.08*ez((t-1.3)/.5)),(.60,-.62,.28),(-.05,.35,.93),jp=(('play^',1-k),('play',k)));jinjing(I,ks);ks.rotation_euler.x=.35*gw;pegang(P,x=-.20,dz=-.62);lihat(P,V((.75,2.6,1.22)).lerp(V((1.3,1.8,1.20)),ez((t-.9)/.9)),21)
elif shot in('D1b','D2','E2'):   # menghadap pulang
    jalanraya(warung=0,lampu=((-3.0,-2.6,800),(3.0,-13.5,800)));P=popv(2.75,-.2,0,on=1);z=P.E.z;P.r.layar('18:57','HARI INI')
    if shot!='E2':
        I,rm_,TI,ks=ibuku();I.o.location=(2.90,-1.85,.07);I.o.rotation_euler=(0,0,pi);lampumuka((2.45,-.35,1.75),(2.9,-1.8,1.4),30,(1,.91,.80),.9);tl=NS('tll',(1,.04,.02),14);ML=mulut(('M7',WK['D2'])) if shot=='D2' else (lambda t:0)
        if shot=='D1b':T=truk(orangnya=0);T.rotation_euler=(0,0,0);[box('blk',(s*.8,5.90,.75),(.24,.03,.12),tl,.01,par=T.o) for s in(-1,1)]
    def upd(t):
        pegang(P,x=-.19,dz=-.50+.004*sn(t*2))
        if shot=='E2':
            k=ez(t/.32);a=.16*sn(2.6*(t-.35))*ez((t-.35)/.3);P.kam((.5*(1-k)+a,-1.7,z-.12-1.0*(1-k)),23,roll=.02*(1-k));P.r.layar('18:58','HARI INI');return
        n=hal(4,t,1.3);b=dict(spine=(.04,0,.03*n),neck=(.02,0,.03*n),head=(.02,.06*n,.04*n),jaw=.05,naik=.5,cemas=.1,senyum=.7,lid=kedip(1.1,t),**{'hand.L':JJG(),'curl.L':JJC})
        if shot=='D1b':
            T.location=(-.3,-15-17*t-8,0);h_=ez((t-.35)/.4)*(1-ez((t-1.3)/.5));b['spine']=(.04-.05*h_,0,.03*n);b['head']=(.02+.10*sn((t-.6)*7)*ez((t-.5)/.2)*(1-ez((t-1.4)/.3)),.10,.0);b['lid']=max(kedip(1.1,t),.75*h_);TI(b,(-.17,-.33,1.12),(.62,-.55,.42),(-.10,.42,.88))
        else:
            m=ML(t);q=ez((t-WK['D2']-1.15)/.3)*(1-ez((t-WK['D2e']-.15)/.35));k=ez((t-WK['D2e']-.05)/.5);w=max(0,t-WK['D2e']-.25);d=.6*w*w if w<.8 else .384+.96*(w-.8);sw=sn(w*7)*(w>0);I.o.location=(2.90-.15*w,-1.85-d*1.35,.07+.012*abs(sw));I.o.rotation_euler=(0,0,pi*(1+k));b['jaw']=.05+.6*m;b['naik']=.6+.4*m;b['spine']=(.04,.02*sw,.03*n+.05*sw);h0=JJG();b['hand.L']=tuple(tuple(V(u).lerp(V(v),q)) for u,v in zip(h0,((.24,-.30,1.10),(1,.5,-.7),(-.12,-.95,.10),(-.25,.05,-1))));TI(b,(-.18,-.30+.05*sw,1.08),(.62,-.55,.42),(-.10,.42,.88))
        jinjing(I,ks);lihat(P,(2.86,-1.9,1.28),27)
elif shot=='E1':   # sandal dipakai lagi
    jalanraya(warung=0,lampu=((3.0,-1.2,700),));P=popv(1.7,0,0,on=1);z=P.E.z;s=sandal(SD);fz=P.h.H['foot.L'].z;light('AREA',(2.6,-.9,2.2),(1.7,-.4,0),12,.8,(1,.86,.66));P.sd[1].location=(0,0,-9);te=WK['E1'];st={}
    def upd(t):
        k=ez((t-.10)/.75);up_=.13*sn(pi*k);e=ez((t-te)/.16)
        def ps(k,u):P.pose((V((-.17,-.30,z-.40)),PEG[1],PEG[2]),**{'foot.L':((.10,-.02-.36*k,fz+.018+u),(.12,-1,0)),'foot.R':((-.10,.01,fz+.018),(-.12,-1,0))})
        if not st:ps(1,0);pasangsandal(P.h,'.L',s);st['M']=s.matrix_world.copy()
        ps(k,up_);s.matrix_world=st['M'];pasangsandal(P.h,'.R',P.sd[0]);P.r.layar('18:58','HARI INI');P.kam((.04,-.80-.45*e,.05+.62*e),25,d=(0,-.26,.02))
elif shot=='E3':   # lari pulang
    N1['full']=1;G=rumah('malam',jam=(18,58),pintu=2.0);light('AREA',(-.3,-.6,2.6),(-.3,-1.2,.4),38,.9,(1,.80,.52));P=popv(-.35,9.4,0,on=1);P.r.layar('18:58','HARI INI')
    def upd(t):
        w=t*2*pi*1.6;u=t/1.42;taruh(P,-.35-.15*ez(u),9.5-6.9*(u*.7+.3*u*u),0,.030*abs(sn(w)));ayun(P,w);P.kam((.02*sn(w),-1.7,P.E.z-.16),22,roll=.014*sn(w))
elif shot in('E4','E5','E6','PA'):   # dapur bau gas
    N1['full']=1;G=dapur(0,(18,59));G['jam'](18,59,40);gb=[] if shot=='E5' else [(asap(26,(.40,.90,.45),3,(.55,.80,.45),.13,.10),0),(asap(22,(.62,1.0,.25),9,(.60,.82,.45),.12,.12),1)]
    if shot=='E5':
        cam((-.93,.02,1.98),(-.98,1.4,2.05),40,None)
        def upd(t):s=int(t+.3);f=(t+.3)%1;G['jam'](18,59,50+s+(.25*math.exp(-14*f)*cs(40*f) if s else 0))
    else:
        I=ibu();I.o.location=(-.30,.50,0);I.o.rotation_euler=(0,0,pi-.12);ks=kresek();ks.location=(-1.18,.98,1.37);rm_=nyala_biru(Remote('18:59'));rm_.e.location=(1.02,.92,.922);rm_.e.rotation_euler=(0,0,.4);kb=V((.17,.86,.955));P=popv(-.42,-1.75,pi,on=1) if shot=='E4' else None;light('AREA',(.9,-.6,2.0),(-.2,.6,1.3),9,.6,(1,.86,.66));tk=WK['E4']
        P and P.r.layar('18:59','HARI INI')
        def ibum(t,k,pt=0):   # k: tangan ke kenop
            n=hal(3,t,1.);b=dict(spine=(.12+.04*k,0,-.12*k+.02*n),neck=(.10,0,-.05),head=(.10,.04*n,-.10+.02*n),jaw=.05,senyum=.5,naik=.3,lid=kedip(1.2,t),**{'hand.L':((.17,-.30,1.02),(1,.4,-.6),(-.2,-.9,-.2),(-.3,-.1,-1)),'curl.L':.4})
            b['hand.R']=[(-.20,-.26,1.08),(-1,.3,-.7),(.05,-.95,-.15+.1*pt),(.55,.0,-.85)];b['curl.R']=(.35,.30,.35,.45,.5);d=I.o.matrix_basis.inverted()@kb;g=b['hand.R'];w=V((-.20,-.26,1.10)).lerp(d+V((-.01,.165,.045)),k);g[0]=tuple(w);b['hand.R']=tuple(g);diri(I,**b)
        def upd(t):
            [as_(t*1.0+1.2+j) for as_,j in gb]
            if shot=='E4':u=ez(t/1.2);ibum(t,ez((t-tk+.45)/.5));taruh(P,-.42+.05*u,-2.05+.42*u,pi,.012*abs(sn(t*7))*(1-u));G['jam'](18,59,40+int(t));pegang(P,x=-.17,dz=-.41);P.kam((-.02,-1.7,P.E.z-.20),21)
            elif shot=='E6':G['jam'](18,59,55+int(t));ibum(t,1,.4*sn(t*2));cam((.82,.02,1.30),(.03,.93,.99),36,None)
            else:
                pass
        if shot=='PA':   # pilihan A: ditarik keluar
            h=kamu();h.o.location=(.36,-.42,0);h.o.rotation_euler=(0,0,.95);I.o.location=(-.36,-.05,0);I.o.rotation_euler=(0,0,.85);light('AREA',(-.3,-2.2,2.2),(-.1,0,1.3),22,.9,(1,.90,.76))
            def upd(t):
                [as_(2+j) for as_,j in gb];diri(I,spine=(.16,0,0),head=(-.05,.08,0),jaw=.55,naik=1.2,cemas=.7,lid=-.3,**{'hand.R':((-.08,-.50,1.08),(-1,.4,-.7),(.1,-.98,.05),(.3,0,-1)),'curl.R':.3,'hand.L':((.36,-.16,1.30),(1,.3,-.4),(.5,-.3,.8),(.2,-1,0)),'curl.L':.12});up();p=I.o.matrix_world@I.pm['wrist.R'].translation;q=h.o.matrix_basis.inverted()@p
                diri(h,spine=(.14,0,-.15),neck=(0,0,-.25),head=(-.05,0,-.35),jaw=.45,naik=.9,cemas=.8,lid=-.2,**{'hand.R':((q.x-.0,q.y-.07,q.z+.045),(-1,.2,-.5),(0,.95,-.05),(0,0,-1)),'curl.R':.68,'hand.L':((.30,-.28,1.16),(1,.4,-.5),(-.1,-.7,.7),(-.7,.2,-.2)),'curl.L':.7,'foot.R':((-.12,-.30,h.H['foot.R'].z),(-.12,-1,0)),'foot.L':((.10,.22,h.H['foot.L'].z+.03),(.12,-1,0),(.35,0,0))});cam((.12,-2.35,1.40),(.02,-.2,1.12),29,None)
elif shot=='PB':   # pilihan B: teriak
    N1['full']=1;G=rumah('malam',jam=(18,59),pintu=2.0);h=kamu();h.o.location=(0,.3,0);light('AREA',(.5,-1.2,2.0),(0,.3,1.5),26,.7,(1,.88,.70))
    def upd(t):diri(h,spine=(.10,0,.0),neck=(.02,0,0),head=(-.10,0,0),jaw=1.05,naik=.9,cemas=1.0,lid=.25,**{'hand.L':((.115,-.20,1.285),(1,.3,-.7),(-.12,-.20,1),(-.8,.6,0)),'curl.L':.18,'hand.R':((-.115,-.20,1.285),(-1,.3,-.7),(.12,-.20,1),(.8,.6,0)),'curl.R':.18});cam((.10,-1.15,1.50),(0,.3,1.42),34,None)
elif shot=='PC':   # pilihan C: kabur
    jalanraya(warung=0);h=kamu();h.o.location=(3.38,0,.07);h.o.rotation_euler=(0,0,-.05);a_,b_=sandal(SD),sandal(SD);light('AREA',(2.6,-2.4,2.0),(3.38,0,1.0),40,.8,(1,.88,.68))
    def upd(t):lari2(h,1.35,naik=1.0,jaw=.7);up();pasangsandal(h,'.L',a_);pasangsandal(h,'.R',b_);cam((2.95,-3.1,1.12),(3.30,0,1.02),31,None)
