_mul=mulut
def mulut(*L):   # suara yang belum datang: gerak mulut per suku kata sementara
    A=[q for q in L if q[0] in _VO];B_=[q for q in L if q[0] not in _VO];f=_mul(*A) if A else (lambda t:0);DT=json.load(open(RD+'durasi.json')) if B_ else {}
    return lambda t:max([f(t)]+[(.25+.65*abs(sn((t-t0)*16)))*(0<t-t0<DT[k]) for k,t0 in B_])
CEPAT.update({'F2':[(int(24*WK['F2s'])-12,int(24*WK['F2s'])+6)],'A2':[(0,99)],'A3':[(0,99)],'A5':[(0,99)],'B1':[(0,18)],'B3':[(0,18)],'B4':[(0,99)],'B5':[(0,99)],'C2':[(0,99)],'D1':[(0,99)],'D3':[(0,99)],'D4':[(0,99)],'D5':[(0,99)],'E2a':[(0,99)],'F3d':[(0,99)],'E5':[(int(24*WK['E5'])-2,int(24*WK['E5'])+30)]})
SD=(.62,.06,.045);DL=lambda P,w:P.h.o.matrix_basis.inverted()@V(w)
def lihat(P,w,lens=25,dof=None,f=5.6,d=(0,0,0),roll=0):up();P.kam(DL(P,w),lens,dof,f,d,roll)
def taruh(P,x,y,yaw,z=0):P.h.o.location=(x,y,z);P.h.o.rotation_euler=(0,0,yaw);up()
PEG=((-.050,-.33,0),(.88,-.42,.30),(-.05,.55,.85))
def pegang(P,x=-.05,y=-.33,dz=-.30,**kw):z=P.E.z;P.pose((V((x,y,z+dz)),PEG[1],PEG[2]),**kw)
def popv(x,y,yaw,lay='18:59',**k):P=Pov(x,y,yaw,layar=lay,**k);nyala_biru(P.r,.55);return P
def ayun(P,w,am=1.):
    s=sn(w);z=P.E.z;P.pose((V((-.13-.02*s,-.30-.07*s*am,z-.36+.09*s*am)),(.80,-.50,.45),(-.05,.55,.85)),kiri=((.20-.03*s,-.24+.10*s*am,z-.42-.10*s*am),(-.45,-.65,.60),(-.85,.1,-.2)),**{'curl.L':(.55,.8,.86,.9,.95)})
def lampumuka(p,t,e=9,c=(1,.86,.68),s=.8):return light('AREA',p,t,e,s,c)
MKIR={'hand.L':((.17,-.30,1.02),(1,.4,-.6),(-.2,-.9,-.2),(-.3,-.1,-1)),'curl.L':.4}
REM=((-.17,-.33,1.12),(.62,-.55,.42),(-.10,.42,.88))   # Mamah menggenggam remote
KKNG=lambda:((.17,1.08,1.0))
def gasdapur(k=1.):return [(asap(int(30*k),(.40,.90,.45),3,(.55,.80,.45),.13,.10),0),(asap(int(26*k),(.62,1.0,.25),9,(.60,.82,.45),.12,.12),1)]
def temenraih(T_,k=1.,m=.2,**q):   # temen menjulurkan tangan ke Oyen dari kiri; k=1 persis di depan api
    T_.o.location=(-.46,.02,0);T_.o.rotation_euler=(0,0,pi-.35);t=loc_(T_,V((-.30,.36,1.24)).lerp(V((-.075,.600,1.175)),k));f=arah_(T_,(.62,1,.0));p=arah_(T_,(.45,-.1,-1))
    b=dict(spine=(.24,0,-.10),neck=(.0,0,0),head=(-.02,0,-.05),jaw=.05+.8*m,naik=.8,cemas=.4,lid=-.2,**{'hand.L':((.24,-.10,.98),(1,.6,-.4),(.2,-.9,.2),(-.6,0,-.6)),'curl.L':.5,'hand.R':(tuple(t),(-1,.3,-.7),tuple(f),tuple(p)),'curl.R':.16,'foot.R':((-.11,-.16,T_.H['foot.R'].z),(-.12,-1,0)),'foot.L':((.11,.18,T_.H['foot.L'].z+.02),(.12,-1,0),(.3,0,0))});b.update(q);diri(T_,**b)
def oyendi(K,x=.385,y=.83,z=1.097,rx=0,ry=0,rz=0):K.location=(x,y,z);K.rotation_euler=(rx,ry,rz)
def beku3(api=1,gas=1,temen=1,kc=1):   # keadaan dapur saat waktu berhenti
    N1['full']=1;G=dapur(0,(18,59));G['jam'](18,59,50);R_=type('B',(),{})();R_.G=G;R_.gb=gasdapur() if gas else [];[a(1.7+j) for a,j in R_.gb];R_.api=api_();R_.api(api);R_.K=oyen(1) if kc else None
    if kc:oyendi(R_.K)
    if temen:R_.T=teman(0);temenraih(R_.T,1,.55)
    debu(46,(-.9,-.3,.9),(1.1,1.1,1.7));return R_
def halaman3(jam=(18,59),pintu=2.0,gas=1):
    N1['full']=1;G=rumah('malam',jam=jam,pintu=pintu);R=random.Random(3);bt=NS('btg',(.85,.9,1),2.2);[sph('bt',(R.uniform(-22,22),23.6,R.uniform(4,21)),R.uniform(.02,.055),bt) for _ in range(110)];return G
def ibus(I,TI,t,m=0,**k):
    n=hal(4,t,1.3);b=dict(spine=(.04,0,.03*n),neck=(.02,0,.03*n),head=(.02+.03*m,.05*n,.04*n),jaw=.05+.62*m,naik=.5,cemas=.1,senyum=.3,lid=kedip(1.1,t),**MKIR);w=k.pop('rem',REM);b.update(k);TI(b,*w)
def gendong(h,K,buai=0,**k):   # Oyen dipeluk di dada
    b={'hand.L':((.06,-.31,1.03+buai),(1,.5,-.5),(-1,-.10,.05),(0,.35,1)),'hand.R':((-.12,-.29,1.10+buai),(-1,.5,-.4),(.95,-.25,.05),(0,1,.15)),'curl.L':.30,'curl.R':.28};b.update(k);return b
def oyenpeluk(h,K,buai=0,miring=0):K.parent=h.o;K.location=(.02,-.235,1.155+buai);K.rotation_euler=(.12,-.10+miring,0)
if shot=='A0':   # lanjutan Part 2: Mamah mau nyalain kompor
    N1['full']=1;G=dapur(0,(18,59));gb=gasdapur();I=ibu();I.o.location=(-.30,.50,0);I.o.rotation_euler=(0,0,pi-.12);ks=kresek();ks.location=(-1.18,.98,1.37);P=popv(-.42,-1.75,pi);kb=V((.17,.86,.955));light('AREA',(.9,-.6,2.0),(-.2,.6,1.3),9,.6,(1,.86,.66))
    def upd(t):
        [a(t+1.2+j) for a,j in gb];k=.50+.45*ez(t/6.9);n=hal(3,t,1.);w=V((-.20,-.26,1.10)).lerp(loc_(I,kb)+V((-.01,.165,.045)),k);diri(I,spine=(.12+.04*k,0,-.12*k+.02*n),neck=(.10,0,-.05),head=(.10,.04*n,-.10),jaw=.05,senyum=.5,lid=kedip(1.2,t),**{**MKIR,'hand.R':(tuple(w),(-1,.3,-.7),(.05,-.95,-.15),(.55,0,-.85)),'curl.R':(.35,.30,.35,.45,.5)});G['jam'](18,59,16+int(t));taruh(P,-.40,-1.75+.34*ez(t/7.2),pi,.008*abs(sn(t*4)));pegang(P,x=-.14,dz=-.33);P.kam((-.02+.02*sn(t*5),-1.7,P.E.z-.20),22)
elif shot=='A1':   # kamu teriak
    N1['full']=1;G=rumah('malam',jam=(18,59),pintu=2.0);h=kamu();ML=mulut(('K1',WK['A1']));light('AREA',(.5,-1.6,2.0),(0,0,1.5),24,.7,(1,.88,.70));gb=[(asap(18,(.5,-.6,.7),5,(.55,.80,.45),.10,.12),0)]
    def upd(t):
        [a(t+1+j) for a,j in gb];m=ML(t);k=ez(t/.45);g=sn(t*10)*.5;q=ez((t-1.55)/.25);h.o.location=(-.05,.95-.75*k,.02*abs(sn(t*9))*(1-k));z=1.20
        diri(h,spine=(.14,0,.05*g),neck=(.02,0,.03*g),head=(-.06-.05*m,.04*g,.04*g),jaw=.12+.95*m,naik=1.0,cemas=1.0,lid=max(-.35,kedip(1.7,t)),**{'hand.L':((.24+.03*g,-.40,1.30+.04*g),(1,.4,-.6),(.05,-.45,.9),(-.1,-1,-.3)),'curl.L':.10,'hand.R':tuple(tuple(V(a).lerp(V(b),q)) for a,b in zip(((-.24,-.38,1.28-.04*g),(-1,.4,-.6),(-.05,-.45,.9),(.1,-1,-.3)),((-.10,-.17,1.395),(-1,.3,-.6),(.45,-.15,.88),(.2,1,0)))),'curl.R':.10+.45*q});cam((.12-.05*t,-1.42+.05*t,1.50),(-.02,.25,1.36),31,None)
elif shot=='A2':   # ditarik
    N1['full']=1;G=dapur(0,(18,59));gb=gasdapur();h=kamu();I=ibu();light('AREA',(-.3,-2.2,2.2),(-.1,0,1.3),22,.9,(1,.90,.76))
    def upd(t):
        [a(2+t+j) for a,j in gb];d=.62*ez((t-.15)/1.35);v=V((.81,-.58,0))*d;w=t*11;s=sn(w)*ez((t-.2)/.2);h.o.location=V((.30,-.36,.012*abs(s)))+v;h.o.rotation_euler=(0,0,.95);I.o.location=V((-.42,.01,.012*abs(s)))+v;I.o.rotation_euler=(0,0,.85)
        diri(I,spine=(.16+.05*s,0,.05*s),head=(-.05,.08+.06*s,0),jaw=.5+.15*s,naik=1.2,cemas=.7,lid=-.3,**{'hand.R':((-.08,-.50,1.08),(-1,.4,-.7),(.1,-.98,.05),(.3,0,-1)),'curl.R':.3,'hand.L':((.36,-.16+.05*s,1.30+.06*s),(1,.3,-.4),(.5,-.3,.8),(.2,-1,0)),'curl.L':.12,'foot.R':((-.10,-.12*s,I.H['foot.R'].z+.03*max(0,s)),(-.12,-1,0)),'foot.L':((.10,.12*s,I.H['foot.L'].z+.03*max(0,-s)),(.12,-1,0))});up();q=loc_(h,I.o.matrix_world@I.pm['wrist.R'].translation)
        diri(h,spine=(.18,0,-.15),neck=(0,0,-.25),head=(-.05,0,-.35+.08*s),jaw=.45,naik=.9,cemas=.8,lid=-.2,**{'hand.R':((q.x,q.y-.07,q.z+.045),(-1,.2,-.5),(0,.95,-.05),(0,0,-1)),'curl.R':.68,'hand.L':((.30,-.28+.06*s,1.16),(1,.4,-.5),(-.1,-.7,.7),(-.7,.2,-.2)),'curl.L':.7,'foot.R':((-.12,-.18-.16*s,h.H['foot.R'].z+.05*max(0,s)),(-.12,-1,0)),'foot.L':((.10,.06+.18*s,h.H['foot.L'].z+.05*max(0,-s)),(.12,-1,0))});cam((.25+.25*d,-2.45,1.40),(.05+.55*d,-.25*(1+d),1.12),28,None)
elif shot=='A3':   # lari keluar bareng, Mamah protes
    halaman3();h=kamu();I=ibu();rm_=nyala_biru(Remote('18:59'));TI=Tangan(I,rm_);ML=mulut(('M1',WK['A3']));lp=lampumuka((.3,4,2.2),(-.4,2,1.3),40,s=1.0)
    def upd(t):
        m=ML(t);y=.55+1.35*t;w=t*2*pi*1.55;s=sn(w);h.o.rotation_euler=(0,0,pi);I.o.rotation_euler=(0,0,pi);h.o.location=(-.62,y,.02*abs(s));I.o.location=(-.22,y-.72,.02*abs(sn(w+.6)))
        lari2(h,w,.8,jaw=.30,naik=.9,**{'hand.R':((-.24,.26,1.02),(-1,.5,-.2),(-.05,1,.02),(.3,0,-1)),'curl.R':.65});s2=sn(w+.7)
        TI(dict(root=((0,0,-.02),(.10,0,.04*s2)),spine=(.08,0,.08*s2),head=(-.05-.05*m,.06*s2,.10),jaw=.10+.8*m,naik=1.2,cemas=.8,lid=max(-.35,kedip(1.3,t)),**{'hand.L':((.16,-.46,1.03),(1,.4,-.6),(-.05,-1,.0),(0,0,-1)),'curl.L':.35,'foot.L':((.09,-.16*s2,I.H['foot.L'].z+.05*max(0,s2)),(.1,-1,0)),'foot.R':((-.09,.16*s2,I.H['foot.R'].z+.05*max(0,-s2)),(-.1,-1,0))}),(-.24,-.26-.04*s2,1.16+.03*s2),REM[1],REM[2])
        cam((-.05,y+2.35,1.48+.02*abs(s)),(-.38,y-.4,1.26),29,None);lp.location=(.4,y+2.0,2.2);lp.rotation_euler=(V((-.4,y-.3,1.3))-lp.location).to_track_quat('-Z','Y').to_euler()
elif shot=='A4':   # dapur penuh gas
    N1['full']=1;G=dapur(0,(18,59));gb=gasdapur(1.5)+[(asap(26,(.2,.7,.2),21,(.55,.80,.45),.12,.14),.5)]
    def upd(t):[a(t*1.2+1.4+j) for a,j in gb];G['jam'](18,59,30+int(t));k=t/1.7;cam((.95-.30*k,-.55+.10*k,.95+.15*k),(.22,.95,.72+.06*k),29,None)
elif shot=='A5':   # lari menembus pintu
    halaman3();P=popv(-.26,-1.2,pi);gb=[(asap(16,(.1,.2,.8),5,(.55,.80,.45),.09,.12),0)]
    def upd(t):
        [a(t+1+j) for a,j in gb];u=t/1.9;y=-1.55+6.2*(u*u*.35+u*.65);x=float(np.interp(y,[-1.55,2.3,4.6],[-.26,-.50,-.45]));w=t*2*pi*1.6;taruh(P,x,y,pi,.030*abs(sn(w)));ayun(P,w);P.kam((.03*sn(w),-1.7,P.E.z-.16),21,roll=.014*sn(w))
elif shot in('A6','B0'):   # di halaman, ngos-ngosan
    halaman3();h=kamu();I=ibu();rm_=nyala_biru(Remote('18:59'));TI=Tangan(I,rm_);h.o.location=(-.80,4.25,0);h.o.rotation_euler=(0,0,pi+.12);I.o.location=(.02,4.15,0);I.o.rotation_euler=(0,0,pi-.10);lampumuka((.5,6.0,2.1),(-.4,4.2,1.3),36,s=.9);ML=mulut(('K2',WK.get('B0',0)))
    def upd(t):
        n=sn(t*5.2);m=ML(t) if shot=='B0' else 0;ibus(I,TI,t,0,spine=(.10+.03*n,0,0),jaw=.22+.06*n,cemas=.5,naik=.6,senyum=0,head=(.0,.06 if shot=='B0' else 0,.25 if shot=='B0' else .10))
        if shot=='A6':diri(h,spine=(.42+.05*n,0,0),neck=(-.10,0,0),head=(-.22,0,-.05),jaw=.35+.10*n,naik=.5,cemas=.5,lid=.15,**{'hand.L':((.17,-.36,.66),(1,.3,.2),(-.1,-.5,-.9),(-.2,1,-.4)),'hand.R':((-.17,-.36,.66),(-1,.3,.2),(.1,-.5,-.9),(.2,1,-.4)),'curl.L':.3,'curl.R':.3});cam((-.38,6.95-.08*t,1.46),(-.38,4.2,1.18),36,None)
        else:
            k=ez((t-WK['B0']+.35)/.25);lk=ez((t-.35)/.4)*(1-ez((t-1.2)/.3));diri(h,spine=(.05,0,.10*k),neck=(.0,0,.10*k),head=(-.03-.04*m,.10*lk,-.40*lk+.10*k),jaw=.10+.95*m+.10*k,naik=.3+1.0*k,cemas=.9*k,lid=-.55*k,look=(.12*lk,0),**{'hand.L':((.135,-.09,1.50-.30*(1-k)),(1,.1,-.9),(-.35,.25,.9),(-.7,.5,-.2)),'hand.R':((-.135,-.09,1.50-.30*(1-k)),(-1,.1,-.9),(.35,.25,.9),(.7,.5,-.2)),'curl.L':.3,'curl.R':.3} if k>.5 else {});cam((-.55,5.62-.15*t,1.50),(-.78,4.25,1.45),36,None)
elif shot=='B1':   # Oyen lompat ke kompor
    N1['full']=1;G=dapur(0,(18,59));gb=gasdapur();K=oyen(0)
    def upd(t):
        [a(t+1.5+j) for a,j in gb];u=min(1,t/.42);q=t-.42;y=.62+.21*u;x=1.15-.70*u;z=.80+.297*u+.42*u*(1-u)*1.2;b=.03*math.exp(-9*q)*abs(sn(q*18)) if q>0 else 0;s=ez((q-.15)/.45);oyendi(K,x-.065*s,y,(z if q<0 else 1.097+b)+.006*abs(sn(q*14))*(0<s<1),0,(-.45*(1-2*u)*(u<1)) if q<0 else .05*sn(q*3),.03*sn(t*5));cam((-.62,-.05,1.42),(.32,.86,1.10),31,None)
elif shot=='B2':   # kaki di atas tombol
    N1['full']=1;G=dapur(0,(18,59));gb=gasdapur(.7);K=oyen(1);light('AREA',(-.5,.1,1.5),(.2,.85,1.0),5,.4,(1,.86,.66))
    def upd(t):[a(t+1.5+j) for a,j in gb];oyendi(K,.385,.835,1.100+.012*sn(t*4.2),0,.035*sn(t*4.2+.4),.02*sn(t*2));cam((-.22+.03*t,.10,1.10),(.22,.87,1.05),33,None)
elif shot=='B3':   # temen dateng naik motor
    halaman3();T_=teman(0);mt=motor((-.62,6.95,-.05),.10,kd=False);lampumuka((1.0,5.6,2.3),(-.6,6.9,1.3),34,c=(1,.82,.58));light('AREA',(-2.4,8.2,2.2),(-.6,6.9,1.2),22,.6,(.45,.6,1));ML=mulut(('T1',WK['B3']))
    def upd(t):
        u=min(1,t/.85);d=2.7*(1-u)**2;m=ML(t);k=ez((t-.95)/.3);n=hal(2,t,.9);mt.location=(-.62+.1*d,6.95+d,-.05);mt.rotation_euler=(.05*sn(t*9)*math.exp(-3*max(0,t-.8))*(u>=1),0,.10);T_.o.location=mt.location;T_.o.rotation_euler=mt.rotation_euler
        dudukmotor(T_,spine=(.06-.10*k,0,-.12*k),neck=(-.03,0,-.10*k),head=(-.05*m,.10*n,-.15*k),jaw=.10+.85*m,naik=.4+.8*k,cemas=.6*k,lid=max(-.4*k,kedip(1.6,t)));c=.35-.10*t;cam((c,4.75,1.45),(-.60,6.9+.3*d,1.18),31,None)
elif shot=='B4':   # "Biar gua yang ambil!"
    halaman3();T_=teman(0);ML=mulut(('T2',WK['B4']));mt=motor((-.62,7.2,-.05),.10,kd=False);lp=lampumuka((.4,3.2,2.1),(-.2,5,1.3),36,s=.9)
    def upd(t):
        m=ML(t);y=5.75-1.15*t;w=t*2*pi*1.55+.5;s=sn(w);T_.o.location=(.12-.18*t,y,.015*abs(s));T_.o.rotation_euler=(0,0,-.12);lari2(T_,w,.75,jaw=.12+.9*m,cemas=.2,naik=.7,lid=max(-.2,kedip(1.2,t)),head=(-.12,0,.04*s));cam((-.12,y-1.75,1.50+.02*abs(s)),(-.02,y,1.36),31,None);lp.location=(.5,y-1.9,2.1);lp.rotation_euler=(V((0,y,1.35))-lp.location).to_track_quat('-Z','Y').to_euler()
elif shot=='B5':   # "Jangan masuk!"
    halaman3();T_=teman(0);P=popv(.12,5.2,0);lampumuka((.6,4.9,2.3),(-.4,3.2,1.2),30,s=.9);gb=[(asap(12,(-.45,2.2,.6),5,(.55,.80,.45),.09,.12),0)]
    def upd(t):
        [a(t+1+j) for a,j in gb];w=t*2*pi*1.5;y=3.95-1.95*t if t<2 else .05;T_.o.location=(-.42-.06*t,y,.015*abs(sn(w)));T_.o.rotation_euler=(0,0,0);lari2(T_,w,.9);k=ez((t-WK['B5']+.15)/.25);z=P.E.z;g=.03*sn(t*13)*k;P.pose((V((-.20,-.32,z-.42)),PEG[1],PEG[2]),kiri=((.17,-.18-.36*k,z-.50+.34*k+g),(-.10,-.80,.55),(-.15,-.85,-.35)),**{'curl.L':.10});taruh(P,.12,5.2-.45*ez(t/1.8),0,.02*abs(sn(t*7)));lihat(P,(-.36,2.4,1.10),24)
elif shot=='C1':   # tangan tinggal sedikit lagi
    N1['full']=1;G=dapur(0,(18,59));gb=gasdapur();K=oyen(1);T_=teman(0);oyendi(K);light('AREA',(-.8,.0,1.8),(.4,.7,1.1),7,.5,(1,.86,.66))
    def upd(t):[a(t*.6+1.5+j) for a,j in gb];oyendi(K,.385,.83,1.099+.006*sn(t*3),0,.02*sn(t*3));temenraih(T_,-.15+.95*ez(t/2.2),.15,cemas=.7);cam((.42-.05*t,-.42,1.46),(.03,.80,1.13),31,None)
elif shot in('C2','C4','C5'):   # ctek, lalu berhenti
    B_=beku3(api=0 if shot=='C2' else 1);tc=WK['C2'];light('AREA',(-.8,.0,1.8),(.4,.7,1.1),6,.5,(1,.86,.66))
    def upd(t):
        if shot=='C2':
            [a(t+1.7+j) for a,j in B_.gb];p=ez((t-tc+.10)/.10);k=0 if t<tc+.08 else min(1,.25+(t-tc-.08)/.55);oyendi(B_.K,.385,.83,1.108-.011*p,0,-.05*p);B_.api(k,t,0);temenraih(B_.T,.80+.20*ez(t/1.2),.3+.4*ez((t-tc)/.2),lid=-.5*ez((t-tc)/.2));f=ez((t-tc)/.4);cam(V((.12,.21,1.09)).lerp(V((.40,-.36,1.45)),f),V((.20,.87,1.02)).lerp(V((.02,.82,1.14)),f),36-5*f,None)
        elif shot=='C4':a=.72-.36*t;cam((-.05+1.62*sn(a),.80-1.62*cs(a),1.58),(-.24,.62,1.24),23,None)
        else:k=ez(t/4.4);cam((.36-.16*k,-.10+.06*k,1.36),(.0,.78,1.15),36+7*k,None)
elif shot=='C3':   # KLIK!
    halaman3();I=ibu();rm_=nyala_biru(Remote('18:59'));TI=Tangan(I,rm_);I.o.location=(.02,4.4,0);I.o.rotation_euler=(0,0,pi-.05);lampumuka((.7,6.0,2.1),(0,4.4,1.3),30,s=.8);debu(24,(-.6,4.7,1.0),(.6,5.6,1.8),k=1.0)
    def upd(t):
        k=ez((t-.17)/.10)*(1-.5*ez((t-.45)/.2));biru(rm_,1+3.5*k);rm_.tekan('play',k);TI(dict(spine=(.06,0,.08),neck=(.02,0,0),head=(.02,0,-.02),jaw=.10,naik=.2,cemas=.1,lid=.12,senyum=-.2,**MKIR),(-.08,-.42,1.24+.02*(1-k)),(.62,-.55,.42),(-.10,.42,.88),(('play' if k>.4 else 'play^',1),));cam((-.02,5.62-.10*t,1.36),(.03,4.35,1.36),36,None)
elif shot in('D0','D0c'):   # "Minggir. Biar Mamah aja."
    N1['full']=1;G=dapur(0,(18,59));tutupdapur();I=ibu();rm_=nyala_biru(Remote('18:59'));TI=Tangan(I,rm_);[a(1.7+j) for a,j in gasdapur(.6)];light('AREA',(.6,.7,1.9),(-.1,-.9,1.3),16,.7,(1,.88,.70));ML=mulut(('M2',WK['D0'])) if shot=='D0' else mulut(('M3',WK['D0c']));debu(30,(-.8,-1.2,.9),(.7,.2,1.8))
    def upd(t):
        m=ML(t)
        if shot=='D0':u=ez(t/1.0);w=t*9;I.o.location=(-.10,-2.25+1.05*u,.015*abs(sn(w))*(1-u));I.o.rotation_euler=(0,0,pi);ibus(I,TI,t,m,senyum=.7,naik=.9,cemas=-.5,lid=.10,head=(-.05,.0,.08*sn(t*3)),**{'hand.L':((.25,-.02,.98),(1,.35,-.1),(-.75,-.5,-.35),(-.2,-.2,-1)),'curl.L':.35});cam((.10,.42,1.46),(-.06,-1.1,1.30),35,None)
        else:s=sn(t*11);I.o.location=(-.06,-.95,0);I.o.rotation_euler=(0,0,pi);ibus(I,TI,t,m,senyum=-.2,naik=1.2,cemas=.8,lid=-.35,spine=(.10,0,.04*s),head=(-.02-.05*m,.05*s,0),**{'hand.L':((.17,-.38,1.10+.05*s),(1,.2,-.9),(-.25,-.9,.2+.3*s),(-.6,.2,-.6)),'curl.L':.2});cam((.10,.38,1.46),(-.05,-.95,1.38),40,None)
elif shot in('D0b','D6'):   # layar remote Mamah
    N1['full']=1;G=dapur(0,(18,59));tutupdapur();I=ibu();rm_=nyala_biru(Remote('10'));TI=Tangan(I,rm_);I.o.location=(-.05,-.60,0);I.o.rotation_euler=(0,0,pi);light('AREA',(.5,.3,2.2),(0,-.5,1.2),12,.6,(1,.88,.70))
    def upd(t):
        z=I.eyeC[0].z
        if shot=='D0b':rm_.layar('10' if t<1.7 else '09','DETIK',1 if (t*4)%1<.72 or t<.9 else .02,1 if (t*4)%1<.6 else 0);k=0
        else:rm_.layar(str(3-sum(t>=WK[q] for q in('cN25','cN26'))),'DETIK',1,0 if (t*5)%1>.5 else 1);k=ez((t-WK['D6']+.06)/.08)
        biru(rm_,.5+2.5*k);rm_.tekan('play',k);TI(dict(spine=(.05,0,0),head=(.35,0,0),neck=(.15,0,0),**MKIR),(-.055,-.34,1.20+.004*sn(t*3)),(.80,-.45,.35),(-.05,.62,.78),(('play' if k>.4 else 'play^',1),));p=rm_.e.matrix_world.translation;n=rm_.e.matrix_world.to_3x3()@V((0,0,1));u=rm_.e.matrix_world.to_3x3()@V((0,1,0));q=p+n*(.30-.012*t)-u*.05;cam(q,p+u*.012,39,None);S.camera.rotation_euler=(q-p-u*.012).to_track_quat('Z','Y').to_euler();R_=M((u.cross((q-p).normalized()).normalized(),(q-p).normalized().cross(u.cross((q-p).normalized()).normalized()),(q-p).normalized())).transposed();S.camera.rotation_euler=R_.to_euler()
elif shot=='D1':   # selang gas dicabut
    N1['full']=1;G=dapur(0,(18,59));I=ibu();gs=asap(26,(.36,.92,.50),3,(.55,.80,.45),.14,.10);debu(30,(-.4,.1,.4),(1.0,.8,1.2));light('AREA',(1.0,.0,1.3),(.3,.8,.6),9,.5,(1,.88,.70));sl=bpy.data.objects['sl'];sp=sl.data.splines[0];P0=[V(p.co[:3]) for p in sp.points];kl=mat('kuningan',(.72,.48,.16),.25,metal=1);rg=cyl('rgl',(.34,.93,.515),.028,.05,mat('rglm',(.75,.05,.03),.4,coat=.4),bev=.004)
    def upd(t):
        gs(1.7);k=ez((t-.55)/.22);g=.012*sn(t*42)*(t<.55)*ez(t/.2);h_=V((.32,.885,.545))+V((g,-.26*k,.12*k));rg.location=h_+V((.012,.03,-.015));sp.points[0].co=(*(h_+V((0,.02,.0))),1);sp.points[1].co=(*(P0[1].lerp(h_+V((-.05,-.10,.05)),.7*k)),1);I.o.location=(-.06,.42-.05*k,0);I.o.rotation_euler=(0,0,pi-.35)
        w=loc_(I,h_);f=arah_(I,(.25,1,-.45)).normalized();diri(I,root=((0,.10,-.16),(.10,0,0)),spine=(.72-.10*k,0,-.12),neck=(-.05,0,0),head=(-.10,0,-.15),jaw=.25,naik=.6,cemas=.6,lid=-.1,**{'hand.R':(tuple(w-f*.115),(-1,.2,-.5),tuple(f),tuple(arah_(I,(.7,-.3,-.7)))),'curl.R':.62,'hand.L':((.20,-.42,.84),(1,.4,-.4),(-.2,-.9,-.3),(-.2,0,-1)),'curl.L':.3});cam((1.42,-.42,1.12),(.10,.55,.84),29,None)
elif shot=='D2':   # api ditutup
    B_=beku3();P=popv(-.12,.02,pi,'18:59');tp=emp();st=mat('stl2',(.75,.76,.78),.2,metal=1);bub('ttp',[(.165,0),(.160,.012),(.12,.034),(.05,.050),(0,.053)],st,tp,48);cyl('ttk',(0,0,.075),.017,.045,mat('hitam',(.02,.02,.022),.45),par=tp);MV.append(tp);light('AREA',(-.8,.0,1.8),(.2,.7,1.1),5,.5,(1,.86,.66))
    def upd(t):
        k=ez((t-.35)/.70);w=V((-.10,.72,1.45)).lerp(V((.185,.985,1.135)),k)+V((0,0,.05*sn(pi*k)));tp.location=w;tp.rotation_euler=(.35*(1-k),.25*(1-k),0);B_.api(1-ez((t-.88)/.16));z=P.E.z;f=V((.25,.85,-.52));hw=w+V((0,0,.085))-f.normalized()*.115;P.pose((V((-.24,-.30,z-.46)),PEG[1],PEG[2]),kiri=(tuple(loc_(P.h,hw)),tuple(arah_(P.h,f)),tuple(arah_(P.h,(.2,-.45,-.88)))),**{'spine':(.12,0,0),'curl.L':.52});lihat(P,(.18,.86,1.08),25)
elif shot=='D3':   # jendela dibuka
    N1['full']=1;dd=mat('ddp',(.80,.70,.50),.9,noise=.06,scale=2,bump=.3,bscale=30);k_=WOOD()
    for a in(((-1.6,0,1.5),(2.0,.12,3)),((1.6,0,1.5),(2.0,.12,3)),((0,0,.50),(1.3,.12,1.0)),((0,0,2.55),(1.3,.12,.9))):box('d',*a,dd,0)
    [box('ks',(s*.60,-.02,1.55),(.07,.16,1.14),k_,.006) for s in(-1,1)];[box('ks',(0,-.02,z),(1.27,.16,.07),k_,.006) for z in(1.0,2.10)];lg=box('langit',(0,9,3),(40,.02,24),mat('lgt',(1,1,1),1,emit=1),0);B=bsdf(lg.data.materials[0]);B.inputs['Emission Color'].default_value=(.05,.09,.27,1);sph('bln',(1.0,8.6,4.0),.42,NS('blnm',(1,.95,.80),2.4));bt=NS('btg',(.85,.9,1),2.2);RR=random.Random(2);[sph('bt',(RR.uniform(-5,5),8.7,RR.uniform(1.5,6)),RR.uniform(.012,.03),bt) for _ in range(60)];[pohon(-2.4+1.1*i,5.5,.8,.7+.2*(i%2),60+i,(.03,.10,.03)) for i in range(6)];DN=[]
    for s in(-1,1):
        e=emp((s*.565,.02,1.55));[box('jn',(-s*.28,0,z),(.55,.035,.07),k_,.004,par=e) for z in(-.48,0,.48)];[box('jn',(-s*x,0,0),(.06,.035,1.02),k_,.004,par=e) for x in(.03,.53)];kc=box('jk',(-s*.28,0,0),(.46,.006,.94),mat('jkc',(.10,.16,.30),.08,coat=1),0,par=e);DN.append((s,e))
    dunia((.10,.14,.34),.35);light('AREA',(-.4,-1.6,2.4),(0,0,1.5),34,1.0,(1,.80,.55));light('AREA',(0,3.2,3.2),(0,0,1.4),60,1.6,(.40,.55,1));box('rmt',(0,6,.55),(30,11,.05),mat('rmtm',(.02,.06,.02),1),0);P=popv(.0,-1.02,pi);gs=asap(26,(0,-.35,1.2),4,(.55,.80,.45),.12,.13);debu(20,(-.6,-.7,1.1),(.6,-.2,2.0))
    def upd(t):
        k=ez((t-.28)/.34);gs(1.6);z=P.E.z;ps=.10*(1-ez(t/.25))
        for s,e in DN:e.rotation_euler=(0,0,-s*1.75*k)
        taruh(P,0,-1.02+.17*ez((t-.1)/.5),pi);w=lambda s:loc_(P.h,(s*(.17+.18*k),-.36-ps+.24*k,1.50));P.pose((V((-.15-.17*k,-.38-.12*k+ps,z-.24)),(.55,-.75,.35),(-.05,.45,.88)),kiri=(tuple(w(-1)),(-.10,-.75,.62),(.0,-.75,-.60)),**{'curl.L':.08});lihat(P,(0,.6,1.50),17)
elif shot=='D4':   # Oyen digendong
    halaman3();h=kamu();K=oyen(1);oyenpeluk(h,K);lp=lampumuka((.4,4,2.1),(-.4,2,1.2),40,s=.9);debu(30,(-1.2,2.8,.6),(.5,5.0,1.9))
    def upd(t):
        y=2.15+1.7*t;w=t*2*pi*1.6;s=sn(w);h.o.rotation_euler=(0,0,pi);h.o.location=(-.50+.05*t,y,.02*abs(s));lari2(h,w,.8,jaw=.45,naik=1.0,cemas=.8,lid=-.3,spine=(.02,0,-.06*s),**gendong(h,K,.012*s));oyenpeluk(h,K,.015*s,.03*s);cam((-.18,y+1.95,1.42),(-.45,y,1.16),30,None);lp.location=(.3,y+1.9,2.1);lp.rotation_euler=(V((-.45,y,1.2))-lp.location).to_track_quat('-Z','Y').to_euler()
elif shot=='D5':   # temen didorong seperti patung
    halaman3();h=kamu();T_=teman(0);lampumuka((.7,6.2,2.2),(-.4,3.6,1.2),44,s=1.0);debu(30,(-1.2,3.4,.6),(.7,5.4,1.9))
    def upd(t):
        s=sn(t*9.5);y=2.75+.62*t+.035*sn(t*9.5*1);T_.o.location=(-.42+.02*sn(t*5),y,0);T_.o.rotation_euler=(.03*s,.02*sn(t*7),pi+.18);diri(T_,spine=(.16,0,.08),head=(-.02,0,.05),jaw=.62,naik=1.1,cemas=.5,lid=-.4,**{'hand.L':((.16,-.56,1.24),(1,.3,-.7),(-.05,-1,.05),(-.2,0,-1)),'curl.L':.14,'hand.R':((-.26,-.05,.98),(-1,.6,-.4),(-.2,-.9,.2),(.6,0,-.6)),'curl.R':.5,'foot.L':((.11,-.16,T_.H['foot.L'].z),(.12,-1,0)),'foot.R':((-.11,.20,T_.H['foot.R'].z+.02),(-.12,-1,0),(.3,0,0))})
        h.o.location=(-.52,y-.60,0);h.o.rotation_euler=(0,0,pi-.12);diri(h,root=((0,0,-.06),(.12,0,0)),spine=(.34,0,.04*s),neck=(-.15,0,.10),head=(-.20,.08,.28),jaw=.30+.08*s,naik=.2,cemas=1.0,lid=.35,senyum=-.4,**{'hand.L':((.13,-.43,1.24),(1,.25,-.6),(.0,-.45,.88),(0,-1,-.2)),'hand.R':((-.13,-.43,1.24),(-1,.25,-.6),(.0,-.45,.88),(0,-1,-.2)),'curl.L':.06,'curl.R':.06,'foot.L':((.10,.22+.14*s,h.H['foot.L'].z+.03*max(0,s)),(.12,-1,0),(.35,0,0)),'foot.R':((-.10,.22-.14*s,h.H['foot.R'].z+.03*max(0,-s)),(-.12,-1,0),(.35,0,0))});cam((1.25,y+.95,1.40),(-.40,y-.28,1.02),25,None)
elif shot in('E0','F1'):   # jam
    pg=shot=='F1';N1['full']=1;box('dd',(0,.05,0),(4,.1,4),mat('dtg',(.42,.56,.47),.9,noise=.06,scale=2,bump=.3,bscale=30),0);J_=(9,0) if pg else (19,0);JM_=jamdinding((0,0,0),*J_,r=.30);cam((.10,-1.42,-.10),(0,0,0),46,None)
    if pg:dunia((.75,.85,1),.6);l=light('SPOT',(-1.6,-1.8,1.5),(0,0,0),260,.12,(1,.84,.55));l.data.spot_size=.7;light('AREA',(1.1,-1.3,.5),(0,0,0),6,.8,(.8,.9,1))
    else:dunia((.10,.13,.28),.4);light('AREA',(-.9,-1.2,1.1),(0,0,0),16,.6,(1,.80,.52));light('AREA',(1.1,-1.3,-.5),(0,0,0),4,.8,(.4,.55,1))
    def upd(t):s=int(t+.7);f=(t+.7)%1;JM_(*J_,-1+s+(.25*math.exp(-14*f)*cs(40*f) if s else 0))
elif shot=='E1':   # kamu merem
    halaman3((19,0));h=kamu();K=oyen(0);oyenpeluk(h,K);h.o.location=(-.70,4.45,0);h.o.rotation_euler=(0,0,pi);I=ibu();rm_=nyala_biru(Remote('19:00'));TI=Tangan(I,rm_);I.o.location=(-.05,4.25,0);I.o.rotation_euler=(0,0,pi+.10);lampumuka((.4,6.1,2.1),(-.6,4.4,1.4),30,s=.9)
    def upd(t):
        s=.012*sn(t*31);diri(h,root=((0,0,-.03),(0,0,0)),spine=(.12+s,0,s),neck=(.10,0,0),head=(.02,0,.06+s),jaw=.02,naik=-.6,cemas=.8,lid=1.0,senyum=-.6,**gendong(h,K));oyenpeluk(h,K,s*.4);ibus(I,TI,t,0,lid=1.0,naik=-.4,cemas=.7,senyum=-.5,head=(.08+s,0,-.05),spine=(.10,0,0));cam((-.40,6.35-.12*t,1.50),(-.41,4.4,1.34),36,None)
elif shot=='E2a':   # GUBRAK
    halaman3((19,0));T_=teman(0);pt=pot(.55,4.9,3,1.1);lampumuka((1.0,6.4,2.2),(-.3,4.8,.9),40,s=1.0);gb=debu
    def upd(t):
        g=t-.10;q=max(0,min(1,g/.52));a=1.42*q**2.2;b=.10*math.exp(-9*(g-.52))*abs(sn((g-.52)*16)) if g>.52 else 0;x0=.30*ez(q);fz=T_.H['foot.L'].z;y=4.15+x0;T_.o.location=(-.45,y,.13*q);T_.o.rotation_euler=(-(a-b) if 0 else (a-b),0,pi);k=ez(q*1.3)
        diri(T_,spine=(.16-.12*k,0,.0),neck=(-.1*k,0,0),head=(-.02-.35*k,0,.05),jaw=.62+.25*k,naik=1.1,cemas=.8,lid=-.4+(.9 if g>.52 else 0),**{'hand.L':((.24+.06*k,-.56+.10*k,1.24+.26*k),(1,.3,-.3),(.1,-.9,.4),(0,-.5,-1)),'curl.L':.14,'hand.R':((-.28,-.05-.40*k,.98+.50*k),(-1,.5,-.3),(-.1,-.9,.4),(0,-.5,-1)),'curl.R':.4-.25*k,'foot.L':((.11,-.16+.14*k,fz),(.12,-1,0)),'foot.R':((-.11,.20-.14*k,fz+.02+.10*k),(-.12,-1,0),(.3,0,0))});cam((.20,7.45,.95),(-.42,4.95-.1*q,.78-.30*q),31,None)
elif shot=='E2b':   # "Lah, kok gua di luar?!"
    halaman3((19,0));T_=teman(0);ML=mulut(('T3',WK['E2']));lampumuka((.4,7.0,1.3),(-.45,5.6,.5),42,s=.8);h=kamu();I=ibu();h.o.location=(-1.05,3.45,0);h.o.rotation_euler=(0,0,pi+.10);I.o.location=(.12,3.35,0);I.o.rotation_euler=(0,0,pi-.12);K=oyen(0);oyenpeluk(h,K);rm_=nyala_biru(Remote('19:00'));TI=Tangan(I,rm_)
    def upd(t):
        m=ML(t);n=hal(2,t,1.1);k=ez((t-.05)/.35);lk=sn((t-1.0)*3.2)*ez((t-.9)/.2)*(1-ez((t-2.3)/.3));T_.o.location=(-.42,4.35,.13);T_.o.rotation_euler=(1.42-.02*k,0,pi)
        diri(T_,spine=(-.38*k,0,.05*n),neck=(-.30*k,0,.15*lk),head=(-.50*k-.05*m,.10*n,.40*lk),jaw=.12+.9*m,naik=1.0,cemas=.8,lid=max(-.35,kedip(1.1,t)),look=(.10*lk,0),**{'hand.L':((.36,-.30,1.22),(1,.8,-.2),(-.25,-.15,1),(0,-1,.0)),'curl.L':.12,'hand.R':((-.36,-.30,1.22),(-1,.8,-.2),(.25,-.15,1),(0,-1,.0)),'curl.R':.12})
        c=ez((t-3.0)/.5);diri(h,spine=(.05,0,0),head=(.12,.0,-.15),jaw=.10+.35*c+.1*sn(t*12)*c,senyum=.3+.9*c,naik=.8,lid=kedip(1.4,t),**gendong(h,K));oyenpeluk(h,K);ibus(I,TI,t,0,head=(.12,0,.15),senyum=.3+.8*c,jaw=.08+.25*c);cam((.10-.05*t,7.35,.62),(-.42,5.2,.62),36,None)
elif shot in('E3a','E3c'):   # Mamah / kamu selamat
    halaman3((19,0));lampumuka((.6,6.0,2.0),(-.3,4.4,1.4),26,s=.9);debu(0,(0,0,0),(1,1,1))
    if shot=='E3a':
        I=ibu();rm_=nyala_biru(Remote('19:00'));TI=Tangan(I,rm_);I.o.location=(-.30,4.3,0);I.o.rotation_euler=(0,0,pi)
        def upd(t):k=ez((t-.2)/.5);n=sn(t*2.4);ibus(I,TI,t,0,spine=(.05-.05*k,0,0),head=(.06-.10*k,.10*k,.04*n),lid=max(kedip(1.3,t),.6*k*(1-ez((t-.9)/.3))),senyum=.2+1.0*k,naik=.6,cemas=.5*(1-k),jaw=.06+.12*k,**{'hand.L':((.10,-.20,1.12),(1,.3,-.7),(-.85,-.05,.45),(-.1,1,.1)),'curl.L':.2});cam((-.20,5.72,1.50),(-.30,4.3,1.38),40,None)
    else:
        h=kamu();K=oyen(0);h.o.location=(-.30,4.3,0);h.o.rotation_euler=(0,0,pi)
        def upd(t):k=ez((t-.25)/.45);n=sn(t*2.2);diri(h,spine=(.05,0,.02*n),neck=(.02,0,0),head=(.02-.08*k,.10*k,.05*n),jaw=.10+.35*k,senyum=1.3*k,naik=.7,cemas=.5*(1-k),lid=max(kedip(1.1,t),.35*k),**gendong(h,K,.008*n));oyenpeluk(h,K,.008*n);cam((-.22,5.75,1.46),(-.30,4.3,1.30),38,None)
elif shot=='E3b':   # Oyen
    halaman3((19,0));K=oyen(0);K.location=(-.22,4.75,.147);K.rotation_euler=(0,0,-pi/2-.35);lampumuka((.5,6.4,1.2),(-.25,4.7,.2),12,s=.6)
    def upd(t):K.location=(-.22,4.75,.147+.004*sn(t*5));K.rotation_euler=(.02*sn(t*3),.03*sn(t*4),-pi/2-.35+.06*sn(t*2.2));cam((-.02,6.05,.42),(-.22,4.85,.25),38,None)
elif shot=='E4':   # dua remote menyala & terangkat
    halaman3((19,0));h=kamu();I=ibu();r1=nyala_biru(Remote('19:00'),.6);r2=nyala_biru(Remote('19:00'),.6);TK_=Tangan(h,r1);TI=Tangan(I,r2);h.o.location=(-.64,4.35,0);h.o.rotation_euler=(0,0,pi-.25);I.o.location=(.02,4.35,0);I.o.rotation_euler=(0,0,pi+.25);lampumuka((.5,6.2,2.2),(-.3,4.4,1.3),22,s=.9)
    def upd(t):
        g=ez((t-.45)/.6);q=max(0,t-1.0);d=.16*ez(q/.5)+.42*max(0,q-.25)**1.5;n=sn(t*2);bk=ez((t-1.0)/.3)
        b=dict(spine=(.04,0,0),head=(.16-.34*ez(q/1.0),0,.12),jaw=.10+.35*g,naik=.6+.7*g,cemas=.2,lid=-.3*g,senyum=.5*g,look=(0,.0),**{'hand.L':((.24,-.16,1.0),(1,.4,-.6),(-.1,-.7,.6),(-.5,-.3,.7)),'curl.L':.35})
        TK_(b,(-.10,-.38,1.17),REM[1],REM[2]);ibus(I,TI,t,0,rem=((-.10,-.38,1.17),REM[1],REM[2]),spine=(.04,0,0),head=(.16-.34*ez(q/1.0),0,-.12),jaw=.10+.3*g,naik=.6+.7*g,senyum=.6*g,lid=-.25*g)
        for rm_,s in((r1,1),(r2,-1)):
            biru(rm_,.6+3.2*g+.5*n*g)
            if q>0:up();W_=rm_.e.matrix_world.copy();p_,q_,_s=W_.decompose();q_=q_.slerp((M.Rotation(pi+s*.25*sn(q*2),4,'Z')@M.Rotation(pi/2,4,'X')).to_quaternion(),ez(q/.8));rm_.e.matrix_world=M.Translation(p_+V((s*.06*ez(q/1.2),.05*q,d)))@q_.to_matrix().to_4x4()
        cam((-.31,6.85-.10*t,1.40+.08*q),(-.31,4.4,1.30+.14*q),36,None)
elif shot=='E5':   # terbang lalu jadi cahaya
    halaman3((19,0));bpy.data.objects['langit'].scale=(3,1,3.2);bpy.data.objects['langit'].location.z+=14;h=kamu();I=ibu();T_=teman(0);K=oyen(0);r1=nyala_biru(Remote('19:00'),2.2);r2=nyala_biru(Remote('19:00'),2.2)
    for o,x,y,ry in((h,-.42,5.95,pi),(I,.17,6.0,pi-.05),(T_,-1.0,6.0,pi+.08)):o.o.location=(x,y,-.05);o.o.rotation_euler=(0,0,ry)
    K.location=(-.12,5.45,.147);K.rotation_euler=(0,-.12,-pi/2);oy=K;te=WK['E5'];PU=V((-.38,11.5,6.1));R=random.Random(6);sph('bln',(6.5,23,12.5),1.0,NS('blnm',(1,.95,.80),2.2));kl=light('POINT',tuple(PU),(0,0,0),60,.4,(.25,.60,1));PT=[]
    ms=[NS('pt%d'%i,c,k) for i,(c,k) in enumerate((((.05,.30,1),4.5),((.25,.65,1),4),((1,.55,.12),4)))]
    for i in range(420):
        a=R.uniform(0,2*pi);b=math.acos(R.uniform(-1,1));d=V((sn(b)*cs(a),.5*sn(b)*sn(a),cs(b)));PT.append((sph('pt',(0,0,-9),R.uniform(.018,.055),ms[i%3]),d,R.uniform(1.2,6.0),R.uniform(0,6.28),R.uniform(.6,1.5)))
    rim=light('AREA',(-.4,8.6,3.6),(-.4,6.0,1.3),30,1.6,(.45,.70,1));lampumuka((-.4,3.6,2.4),(-.4,6.0,1.2),30,(1,.80,.55),1.0)
    def upd(t):
        n=sn(t*1.6);u=min(1,t/te);e=t-te
        for o,s in((h,1),(I,-1),(T_,1)):
            b=dict(spine=(-.04,0,.02*n*s),neck=(-.16,0,0),head=(-.24-.03*n,.03*s,0),jaw=.35,naik=.9,senyum=.6,lid=-.1);
            if o is h and e>.4:b.update({'hand.L':((.27,-.06,.92),(.5,1,0))})
            diri(o,**b)
        for rm_,s in((r1,1),(r2,-1)):
            a=2.2*t+(0 if s>0 else pi);R_=.34*(1-.75*u)+.02;c=V((-.38,7.3,2.1)).lerp(PU,ez(u));rm_.e.location=c+V((R_*cs(a),0,R_*sn(a)));rm_.e.rotation_euler=(1.1+1.4*t,.6*s*t,2*t*s);rm_.e.scale=(2.4,)*3 if e<0 else (.001,)*3;biru(rm_,2.2+3*u)
        kl.location=PU if e>0 else V((-.38,7.3,2.1)).lerp(PU,ez(u));kl.data.energy=60+300*u if e<0 else 1500*math.exp(-1.8*e)+140*math.exp(-.35*e);rim.data.energy=30+70*u if e<0 else 60+260*math.exp(-1.6*e)
        for o,d,v,p,j in PT:
            if e<=0:o.location=(0,0,-9);continue
            g=v*(1-math.exp(-2.3*e));o.location=PU+d*g+V((.12*sn(e*1.4+p),0,.10*cs(e*1.1+p)-.16*e*e*.35*j));k=max(.02,min(1,1.25-.17*e*j))*(.75+.25*sn(e*7+p));o.scale=(k,)*3
        q=ez(t/3.0);cam((-.40,3.35-.10*q,.62),(-.40,6.2,1.50+.45*q),21,None)
elif shot=='F1b':   # dapur utuh
    N1['full']=1;G=dapur(0,(9,0));G['jam'](9,0,5)
    for o in S.objects:
        if o.type=='LIGHT':o.data.color=(1,.95,.86);o.data.energy*=1.25
    dunia((.75,.85,1),.75);l=light('SPOT',(-1.2,-2.4,2.6),(.2,1.2,1.0),420,.10,(1,.86,.60));l.data.spot_size=.62;K=oyen(0);K.location=(.98,.85,1.097);K.rotation_euler=(0,0,.25)
    def upd(t):K.location=(.98,.85,1.097+.003*sn(t*4));cam((-.10+.12*t,-1.55+.12*t,1.52),(.04,1.2,1.22),25,None)
elif shot=='F2':   # makasih & tos
    N1['full']=1;G=rumah('sore',jam=(9,0),pintu=2.0);pagi();h=kamu();T_=teman(0);h.o.location=(-.42,1.15,0);h.o.rotation_euler=(0,0,pi/2-.72);T_.o.location=(.38,1.15,0);T_.o.rotation_euler=(0,0,-pi/2+.72);MK=mulut(('K4',WK['F2k']));MT=mulut(('T4',WK['F2t']));ts=WK['F2s'];light('AREA',(0,-1.4,2.2),(0,1.1,1.3),26,1.0,(1,.95,.88))
    def upd(t):
        mk,mt=MK(t),MT(t);n=hal(1,t,1.);n2=hal(2,t,1.);sh=ez((t-.35)/.3)*(1-ez((t-1.75)/.3));a=ez((t-ts+.42)/.30);p=ez((t-ts+.10)/.09)*(1-.30*ez((t-ts-.12)/.25));d=ez((t-ts-.35)/.35);C_=V((-.02,.90,1.45))
        def tg(o,s):
            w=C_+V((s*(.055+.16*(1-p)),-.0,-.115));return (tuple(loc_(o,w)),(-1,.35,-.5),tuple(arah_(o,(0,0,1))),tuple(arah_(o,(-s,0,0))))
        L=lambda A,B,q:tuple(tuple(V(x).lerp(V(y),q)) for x,y in zip(A,B))
        D0=((-.27,-.06,.86),(-.5,1,0),(0,-.1,-1),(1,0,0));SHW=((-.18,-.40,1.24+.02*sn(t*7)),(-1,.4,-.6),(.05,-.2,1),(.25,-1,0));k=a*(1-d)
        bT=L(D0,SHW,sh) if t<ts-.45 else L(D0,tg(T_,1),k);bK=L(D0,tg(h,-1),k)
        diri(h,spine=(.04,0,.03*n),head=(.02+.04*mk,.05*n,.06*n),jaw=.05+.75*mk+.15*d,senyum=.9,naik=.5,cemas=.4*(1-a),lid=kedip(1.3,t),**{'hand.R':bK,'curl.R':.4-.34*k});diri(T_,spine=(.03,0,.03*n2),head=(.02+.10*sh-.03*mt,.06*n2,.0),jaw=.05+.8*mt+.15*d,senyum=1.1,naik=.6,lid=kedip(2.1,t),**{'hand.R':bT,'curl.R':.4-.34*max(k,sh)});cam((-.02,-.98+.05*t,1.46),(-.02,1.15,1.33),31,None)
elif shot in('F3a','F3c','F3e'):   # Mamah
    N1['full']=1;G=rumah('sore',jam=(9,2),pintu=2.0);pagi();I=ibu();rm_=Remote('09:02');I.o.location=(.0,.75,0);light('AREA',(.5,-1.4,2.1),(0,.7,1.4),24,.9,(1,.95,.88));ML=mulut(('M4',WK['F3a'])) if shot=='F3a' else mulut(('M5',WK['F3c']),('M6',WK['F3d'])) if shot=='F3c' else mulut(('M7',WK['F3e']));TI=Tangan(I,rm_)
    tvremote(rm_);PG={'hand.L':((.25,-.02,.98),(1,.35,-.1),(-.75,-.5,-.35),(-.2,-.2,-1)),'curl.L':.35}
    def upd(t):
        m=ML(t);n=hal(3,t,1.1)
        if shot=='F3a':rm_.e.hide_render=True;b=dict(spine=(.05,0,.04*n),head=(.03+.03*m,.10+.05*n,.05*n),jaw=.05+.65*m,naik=.9,cemas=-.5,lid=max(.18,kedip(1.7,t)),senyum=.2,**PG);TI(b,(-.26,.16,.95),(.3,-.9,-.2),(-.6,.2,.8));cam((.14,-.72,1.50),(.0,.75,1.38),38,None)
        elif shot=='F3c':q=ez((t-WK['F3d']+.35)/.55);b=dict(spine=(.05,0,.04*n),head=(.02+.05*m,.10-.06*q,.05*n),jaw=.05+.65*m,naik=.8+.5*q,cemas=-.6,senyum=.2+.7*q,lid=max(.25*q,kedip(1.7,t)),**PG);w=V((-.26,.14,.92)).lerp(V((-.15,-.36,1.33+.012*sn(t*5))),q);TI(b,w,V((.3,-.9,-.2)).lerp(V((.85,-.10,.50)),q),V((-.6,.2,.8)).lerp(V((-.05,-.95,.15)),q));cam((.16-.05*q,-.95+.12*q,1.50),(-.03,.75,1.34),36,None)
        else:
            g=ez((t-1.0)/.4);h_=sn(t*13)*.5*ez((t-.25)/.2);b=dict(spine=(.06+.02*h_,0,.0),head=(.02-.08*g+.03*h_,.08,.0),jaw=.12+.7*m,naik=.7,senyum=1.3,cemas=-.1,lid=max(.45,kedip(1.7,t)),**{'hand.L':((.115,-.205,1.255),(1,.3,-.9),(-.78,-.05,.55),(-.2,1,.1)),'curl.L':.25});TI(b,(-.17,-.36,1.27+.006*h_),(.85,-.10,.50),(-.05,-.95,.15));k=ez((t-.95)/.45);cam(V((.10,-.85,1.48)).lerp(V((.04,-.42,1.46)),k),V((.0,.72,1.36)).lerp(V((-.03,.42,1.32)),k),36,None)
elif shot=='F3b':   # "Udah, Mah."
    N1['full']=1;G=rumah('sore',jam=(9,2),pintu=2.0);pagi();h=kamu();h.o.location=(-.1,.9,0);ML=mulut(('K5',WK['F3b']));light('AREA',(.5,-1.2,2.0),(0,.8,1.4),22,.8,(1,.95,.88));kr=mat('krgt',(.6,.8,1),.05,coat=1);kd_=sph('kr',(0,0,-5),.009,kr,(.8,.8,1.35))
    def upd(t):m=ML(t);n=sn(t*5);lk=ez((t-.75)/.15);diri(h,spine=(.03,0,.02*n),neck=(.02,0,0),head=(.02,.05,-.12-.05*n),jaw=.06+.6*m,senyum=1.0,naik=.8,cemas=.8,lid=max(-.2,kedip(1.0,t)),look=(-.22*lk,0),**{'hand.R':((-.10,.05,1.60),(-1,.4,.1),(.55,.20,.8),(.6,.6,-.5)),'curl.R':.35+.12*sn(t*14)});up();p=h.headP;kd_.location=h.o.matrix_world@V((.062,float(p[:,1].min())+.050,h.eyeC[0].z+.03-.05*t));cam((.05,-.42,1.50),(-.1,.9,1.43),42,None)
elif shot=='F3d':   # kabur mandi
    N1['full']=1;G=rumah('sore',jam=(9,2),pintu=2.0);pagi();h=kamu();I=ibu();rm_=Remote('09:02');TI=Tangan(I,rm_);tvremote(rm_);I.o.location=(-.95,1.25,0);I.o.rotation_euler=(0,0,.55);ML=mulut(('K6',WK['F3k']));light('AREA',(.5,-1.6,2.2),(0,.7,1.3),30,1.0,(1,.95,.88))
    def upd(t):
        m=ML(t);k=ez((t-.42)/.22);g=max(0,t-.45);w=g*2*pi*1.8;s=sn(w);x=.10+1.9*g*g*.55+.9*g;h.o.location=(x,.75-.35*g,.02*abs(s));h.o.rotation_euler=(0,0,.15+1.25*k);TI(dict(spine=(.05,0,0),head=(.0,.08,.12),senyum=1.1,jaw=.25,naik=.7,**{'hand.L':((.25,-.02,.98),(1,.35,-.1),(-.75,-.5,-.35),(-.2,-.2,-1)),'curl.L':.35}),(-.15,-.36,1.30),(.45,-.15,.88),(-.10,.20,.95))
        if k<.5:diri(h,spine=(-.04,0,0),head=(-.05-.05*m,0,.0),jaw=.10+.9*m,naik=1.1,cemas=1.0,lid=-.4,**{'hand.L':((.24,-.36,1.30),(1,.4,-.6),(.05,-.35,.95),(-.1,-1,-.3)),'curl.L':.10,'hand.R':((-.24,-.36,1.30),(-1,.4,-.6),(-.05,-.35,.95),(.1,-1,-.3)),'curl.R':.10})
        else:lari2(h,w,1.,jaw=.10+.9*m,naik=1.1,cemas=1.0,lid=-.3)
        cam((.10+.15*g,-2.15,1.42),(-.10+.30*g,.9,1.12),27,None)
elif shot=='G1':   # foto keluarga penutup
    N1['full']=1;G=rumah('sore',jam=(9,0),pintu=2.0);pagi();h=kamu();I=ibu();T_=teman(0);K=oyen(0);oyenpeluk(h,K);light('AREA',(.2,7.6,3.0),(-.4,4.4,1.2),70,1.6,(1,.95,.86))
    for o,x,y,ry in((h,-.42,4.5,pi),(I,.32,4.4,pi-.10),(T_,-1.18,4.4,pi+.10)):o.o.location=(x,y,0);o.o.rotation_euler=(0,0,ry)
    def upd(t):
        a=2*pi*t/(47/24*2);s=sn(a*3+1.57);n=cs(a);diri(h,spine=(.02,0,.03*n),head=(-.02,.06*n,.03*n),jaw=.35,senyum=1.3,naik=.6,lid=kedip(1.2,t),**gendong(h,K,.006*n));oyenpeluk(h,K,.006*n);diri(T_,spine=(.02,0,.04*n),head=(-.02,-.06*n,0),jaw=.40,senyum=1.3,naik=.6,**{'hand.R':((-.34-.06*s,-.20,1.52),(-1,.2,-.5),(-.25*s,-.1,1),(.05,-1,0)),'curl.R':.10});diri(I,spine=(.02,0,-.03*n),head=(-.02,.05*n,0),jaw=.20,senyum=1.3,naik=.5,**{'hand.L':((.32+.06*s,-.20,1.44),(1,.2,-.5),(.25*s,-.1,1),(-.05,-1,0)),'curl.L':.10});cam((-.40,7.75,1.36),(-.40,4.45,1.02),33,None)
