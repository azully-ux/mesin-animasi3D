RT=lambda u:u-math.floor(u)
def nyamuk():
    e=emp();hk=mat('nym',(.025,.02,.02),.5);sph('b',(0,0,.0042),.0021,hk,(.75,2.2,.8),par=e);sph('k',(0,-.0050,.0050),.0015,hk,par=e);cyl('p',(0,-.0072,.0030),.00028,.0055,hk,rot=(.5,0,0),bev=0,N=8,par=e)
    for s in(-1,1):
        for k in range(3):
            y=-.002+.002*k
            for p,q in(((s*.001,y,.0042),(s*.0055,y*1.6,.0068)),((s*.0055,y*1.6,.0068),(s*.0080,y*2.4,0))):
                p,q=V(p),V(q);d=q-p;o=cyl('kk',(0,0,0),.00026,d.length,hk,bev=0,N=6,par=e);o.location=(p+q)/2;o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    sy=mat('sayap',(.75,.85,.95),.2);bsdf(sy).inputs['Alpha'].default_value=.20;S_=[ob('sy',[V((0,0,0)),V((s*.004,.0012,0)),V((s*.0095,.004,0)),V((s*.0085,.0075,0)),V((s*.003,.005,0))],[(0,1,2,3,4)],sy,e) for s in(-1,1)] if 0 else [ob('sy',[V((0,0,0)),V((s*.004,.0012,0)),V((s*.0095,.004,0)),V((s*.0085,.0075,0)),V((s*.003,.005,0))],[(0,1,2,3,4)],sy,e) for s in(-1,1)]
    for o in S_:o.location=(0,-.001,.0062)
    return e,S_
def keringat(h,n=7):
    m=mat('air',(.80,.62,.50),.03,coat=1);bsdf(m).inputs['Alpha'].default_value=.30;bsdf(m).inputs['Specular IOR Level'].default_value=1.;D=[sph('kr',(0,0,0),.0027,m,(1,.75,1.35)) for _ in range(n)]
    def f(t,k):
        up()
        for i,o in enumerate(D):
            x=[-.050,.048,-.030,.034,.058,-.060,.008][i];z=h.eyeC[0].z+[.046,.050,.056,.052,.010,.006,.050][i]-.010*RT(t*.4+i*.23);r=h.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];o.location=kpl(h,r if r else (x,-.1,z));s=k*(.7+.5*(i%3)/2);o.scale=(s,s*.75,s*1.3)
    return f
if shot=='A1':   # rebahan main hp, pintu diketuk, panik, pura-pura tidur
    e=kam(kursi=1);K=KM();o=hape(1.8);MV.append(o);cam((.98,-1.25,1.72),(-.08,.92,.74),38,2.8,5.6);glw=light('POINT',(0,0,0),(0,0,1),1.2,.05,(.6,.8,1))
    def upd(t):
        kt=sum(math.exp(-((t-q)/.035)**2) for q in(.50,.64,.78));e.rotation_euler=(0,0,.012*kt)
        lk=ez((t-.80)/.10)*(1-ez((t-1.22)/.12));bk=ez((t-1.16)/.14);sm=1-ez((t-.72)/.1);b_=ez((t-1.04)/.12)*(1-ez((t-1.24)/.1))
        hL=V((.05,-.36,1.17)).lerp(V((.13,-.17,1.16)),bk);hR=V((-.05,-.35,1.14)).lerp(V((-.13,-.18,1.13)),bk)
        tidur(K,t,lid=-.45*lk+1.*ez((t-1.30)/.05),head=(.22-.14*bk,-.10*lk,-.75*lk),neck=(.24-.08*bk,0,-.35*lk),look=(-.10*lk,-.05),naik=.5+1.0*lk,cemas=.2+.7*lk,senyum=1.*sm,jaw=.14*sm*abs(sn(t*9))+.30*lk*(1-bk),spine=(.10+.14*b_,0,0),**{'hand.L':(tuple(hL),(1,.3,-.5),(-.35,-.55,.65) if bk<.5 else (-1,-.1,-.1),(-.6,.6,.2) if bk<.5 else (0,1,0)),'hand.R':(tuple(hR),(-1,.3,-.5),(.35,-.55,.65) if bk<.5 else (1,-.1,-.1),(.6,.6,.2) if bk<.5 else (0,1,0)),'curl.L':.45,'curl.R':.45});up()
        g=(tng_(K,'.L')+tng_(K,'.R'))*.5;f=ez((t-1.04)/.22)
        if t<1.04:o.location=g+V((0,.015,.045));o.rotation_euler=((kpl(K,(0,-.1,K.eyeC[0].z))-o.location)).to_track_quat('-Y','Z').to_euler()
        else:q=(t-1.04)/.34;p0=V((BX,.93,1.05));p1=V((BX-.60,.62,.30));o.location=p0.lerp(p1,min(1,q))+V((0,0,.42*sn(min(1,q)*pi)));o.rotation_euler=(1.2+9*min(1,q),.5,2.*min(1,q))
        glw.location=o.location+V((0,.03,-.05));glw.data.energy=1.2 if t<1.04 else 0
elif shot=='W1':   # ngorok pura-pura
    kam();K=KM();atasan(K)
    def upd(t):s=.5-.5*cs(2*pi*t/1.75);tidur(K,0,lid=1.,jaw=.10+.42*s,head=(.10-.05*s,.05,.10),naik=.15+.35*s,cemas=.2)
elif shot=='B1':   # Ibu membuka pintu
    e=kam(tembus=('lorong',));K=KM();I=ibu();I.o.location=(.80,1.86,0);cam((.62,-1.25,1.50),(.26,1.5,1.10),34,2.9,4.5);light('AREA',(.55,.3,2.0),(.8,1.6,1.3),14,.6,(1,.92,.84));MV.append(e)
    def upd(t):
        q=pegas((t-.10)/.55);e.rotation_euler=(0,0,1.25*q);w=ez((t-.35)/.40);tk=(abs(sn((t-.80)*14))*.5+.1) if .80<t<2.35 and not 1.22<t<1.36 else 0;sp=ez((t-1.30)/.25);I.o.location=(.80,1.86-.33*w,0);tidur(K,t,naik=.2)
        st=sn(min(1,w)*pi)*.05;fz=I.H['foot.L'].z;diri(I,**{'foot.L':((.10,-.01,fz+st),(.12,-1,0)),'foot.R':((-.10,.01,fz),(-.12,-1,0))},spine=(.05+.24*w,.0,-.10*w),neck=(.08+.04*sp,0,-.22*w),head=(.08+.05*sp,.16*sp,-.24*w),look=(-.10*w,-.08),jaw=tk,lid=.05+.22*sp,naik=.7-.5*sp,cemas=-.2-.9*sp,senyum=-.1)
elif shot=='B2':   # Ibu menyipit curiga
    kam(buka=1.25,tembus=('lorong',));I=ibu();I.o.location=(.80,1.50,0);diri(I,spine=(.28,0,-.1));e_=mata_(I);light('AREA',(.2,.3,1.7),e_,10,.6,(1,.92,.84));cam((.36,.62,1.30),e_+V((0,0,-.045)),58,.95,4)
    ML=mulut(('I2',.14))
    def upd(t):
        tk=.42*ML(t);q=ez((t-.2)/.5);diri(I,spine=(.28,0,-.1),neck=(.12,0,-.16),head=(.10+.02*hal(1,t),.10+.10*q+.02*hal(2,t),-.18),look=(-.05,-.10),jaw=tk,lid=max(.26+.10*q,kedip(1.2,t)),cemas=-1.1,naik=.05+.5*q,senyum=-.2)
elif shot=='C1':   # Tante menyenter mata
    kam();K=KM();T_=tante();T_.o.location=(.50,.92,0);T_.o.rotation_euler=(0,0,-pi/2);o=hape(.3);MV.append(o);sp=light('SPOT',(0,0,1),(0,0,0),0,.05,(1,.96,.86));sp.data.spot_size=.62;sp.data.spot_blend=.5;sp.data.shadow_soft_size=.012;lens_=sph('ln',(0,0,0),.008,nosamp(mat('lnm',(1,.97,.9),1,emit=40)));MV.append(lens_);cam((-1.45,-.30,1.42),(-.06,1.02,.98),36,1.9,4)
    def upd(t):
        r=ez((t-.05)/.3);on=t>.42;g=sn(2*pi*t/.7)*.03*(t>.6);tidur(K,0,lid=1.,head=(.10,0,.12),naik=.2-.5*ez((t-.45)/.08),cemas=-.6*ez((t-.45)/.08));dp=ez((t-.7)/.5)
        diri(T_,spine=(.42+.14*dp,0,0),neck=(.20,0,.05),head=(.20+.10*dp,.10*sn(2*pi*t/1.4),.10),look=(0,-.2),lid=.16,cemas=-.8,naik=.7,jaw=.08,**{'hand.R':((-.10+g,-.54*r-.2*(1-r),1.02-.06*r),(-1,.3,-.5),(.3,-1,.10),(0,.15,-1)),'curl.R':(.5,.5,.6,.7,.8),'hand.L':((.20,-.16,.92),(1,.6,-.2),(-.5,-.3,-.6),(-.6,.8,0)),'curl.L':.3});up()
        p=tng_(T_)+V((-.02,0,-.030));o.location=p;f=kpl(K,(0,-.10,K.eyeC[0].z));d=(f-p).normalized();o.rotation_euler=d.to_track_quat('Y','Z').to_euler();sp.location=p+d*.035+V((0,0,-.0));sp.rotation_euler=d.to_track_quat('-Z','Y').to_euler();sp.data.energy=34 if on else 0;lens_.location=p+d*.022;lens_.scale=(1,)*3 if on else (.01,)*3
elif shot=='W2':   # disenter, kelopak mata bergetar
    kam();K=KM();atasan(K,.80);h_=cd(K);sp=light('SPOT',h_+V((.30,-.06,.62)),h_+V((0,-.02,0)),26,.05,(1,.96,.86));sp.data.spot_size=.36;sp.data.spot_blend=.25;sp.data.shadow_soft_size=.012;L0=sp.location.copy()
    def upd(t):
        x=.040*sn(2*pi*t/1.);sp.location=L0+V((x*2,0,0));sp.rotation_euler=(h_+V((x,-.02,0))-sp.location).to_track_quat('-Z','Y').to_euler();j=.012*sn(t*2*pi*12);tidur(K,0,lid=.985+j,head=(.10,.004*sn(t*75),.03),cemas=-1.0,naik=-.35+.10*sn(t*2*pi*6),senyum=-.3,jaw=.02)
elif shot=='D1':   # dua belas tamu mengelilingi kasur
    N1['full']=1;kam();K=KM();ps=[(.48,1.08,-pi/2),(.52,.55,-pi/2),(.50,.02,-pi/2-.2),(1.02,.86,-pi/2),(-.35,-.92,pi),(-1.28,1.02,pi/2),(-1.28,.48,pi/2),(-1.28,-.06,pi/2+.2),(-1.02,-.80,pi-.35),(.36,-.80,pi+.35),(1.02,.30,-pi/2),(.95,-.42,pi+.9)];HH=[]
    for i,(n,(x,y,r)) in enumerate(zip(WN,ps)):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);mk={1:-.9,3:.35,5:-1.6,7:.9,8:-.3}.get(i);HH.append((h,cemilan(i+1) if mk is not None else None,mk))
    def upd(t):
        geser((.62,-2.85,2.45),(-.10,-2.70,2.35),(-.20,.30,.66),(-.33,.32,.66),ez(t/2.6),30,3.4,8,t,.004);tidur(K,0,lid=1.,naik=.2)
        for i,(h,o,mk) in enumerate(HH):tamu(h,o,t,i+1,.22 if i!=4 else .05,mk)
elif shot in('P1','P2'):   # dilihat dari bawah: 12 wajah
    N1['full']=1;n0=set(bpy.data.objects);kam();[bpy.data.objects.remove(o) for o in set(bpy.data.objects)-n0 if o.name.split('.')[0] in('dipan','kepala','kasur','bantal')];cyl('lmp',(0,-.95,2.76),.16,.05,nosamp(mat('lmpm',(1,.95,.85),1,emit=5)));light('AREA',(0,-.95,.10),(0,-.95,2),16,1.0,(1,.90,.78));HH=[];C0=V((0,-.95,0));cam((0,-.95,.24),(0,-.949,2),16.5,1.0,8)
    od=[0,1,2,3,4,5,6,7,8,9,10,11]
    for i,k in enumerate(od):
        n=WN[k];h=buat(n);a_=pi/2+2*pi*i/12+.02;tx,ty=.35*cs(a_),.60*sn(a_);h.o.rotation_euler=(0,0,math.atan2(-ty,-tx)+pi/2);ln=.62 if i else .72;diri(h,spine=(ln,0,0),neck=(.35,0,0),head=(.25,0,0));up();q=mata_(h);h.o.location=(tx-q.x+C0.x,ty-q.y+C0.y,0);mk={2:.4,4:-1.2,7:2.3,9:1.5,11:3.4}.get(i);HH.append((h,cemilan(i+1) if mk is not None else None,mk,ln))
    ML=mulut(('T1',.14),('T2',2.20))
    def upd(t):
        T=t+(1.6 if shot=='P2' else 0)   # P1 dan P2 satu pengambilan yang nyambung
        for i,(h,o,mk,ln) in enumerate(HH):
            if i==0:
                gl=(.12*sn(2*pi*(t-.2)/1.25)*ez((t-.2)/.3)*(1-ez((t-1.7)/.5))+.05*hal(3,t)) if shot=='P2' else .05*hal(3,t-1.6);tk=.46*ML(t) if shot=='P2' else .02;q=ez((t-2.1)/.3) if shot=='P2' else 0
                diri(h,spine=(ln+.012*hal(1,T),0,.02),neck=(.35,0,gl*.5),head=(.25+.03*hal(2,T),.10+.05*q,gl),look=(0,-.05),jaw=tk,cemas=.9-.5*q,naik=.5+.3*q,lid=max(.10,kedip(.4,T)),senyum=-.4)
            else:
                g=(ez((T-2.0-.13*(i%3))/.5)*(1-ez((T-3.4-.2*(i%4))/.6)) if i in(1,2,11,10) else 0)*(1 if i<6 else -1);tamu(h,o,T,i+1,ln,mk,.35,.25,-.28*g,(0,-.05),cemas=.7+.2*hal(i,0),naik=.4+.3*hal(i+20,T))
elif shot=='W3':   # alis kedut, nahan
    kam();K=KM();atasan(K,.66,dy=-.14)
    def upd(t):
        tw=max(max(0,1-abs(t-q)/.07) for q in(.55,.74,1.62,2.31,2.44,3.05));j=ez((t-.35)/.3);tidur(K,0,lid=.97+.03*tw,head=(.10,.010*sn(t*90)*j,0),cemas=-1.3-.5*tw,naik=-.3+.9*tw,senyum=-.5*j,jaw=.05*tw*j)
elif shot=='W4':   # nyamuk hinggap di hidung
    kam();K=KM();atasan(K,.62,dy=-.17);nm,sy=nyamuk();MV.append(nm);nm.scale=(1.6,)*3;kr=keringat(K);it=int(K.headP[:,1].argmin());TP=V(K.headP[it])
    def upd(t):
        l=ez((t-.95)/.15);q=min(1,t/.95);w=2*pi*t;hd=ez((t-1.2)/.6);tidur(K,0,lid=1.-.05*(sn(t*80)>.6)*hd,head=(.10,.006*sn(t*70)*hd,0),cemas=.9*hd,naik=.2+.7*hd,senyum=-.5*hd,jaw=.02);up();p=kpl(K,TP);r=.105*(1-q)+.012*(1-l);nm.location=p+V((r*cs(w*2.3),r*.8*sn(w*2.3)+.0*l,.055*(1-q)+.010*(1-l)+.0012));nm.rotation_euler=(0,0,w*2.3+pi if l<.5 else .5+.12*sn(t*22));kr(t,ez((t-1.25)/.5))
        for i,o in enumerate(sy):s=-1 if i==0 else 1;o.rotation_euler=(0,s*(.9*sn(t*24*pi*1.37)-.4)*(1-l)-s*.25*l,s*1.0*l)
elif shot=='H1':   # Pak RT memeriksa nadi
    kam();K=KM();P_=pakrt();P_.o.location=(.40,.52,0);P_.o.rotation_euler=(0,0,-pi/2+.25);G_=[]
    for n,x,y,r in(('tw1',1.12,1.12,-pi/2+.35),('tm0',1.45,.60,-pi/2+.1),('tw3',1.05,.10,-pi/2-.35),('tm1',.55,1.25,-.95)):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);G_.append(h)
    cam((-1.42,-.42,1.02),(.20,.60,1.13),31,1.9,5)
    def upd(tn):
        t=min(tn,.92) if tn<1.35 else tn-.43;up_=ez((t-.02)/.2)*(1-ez((t-1.02)/.10));fl=ez((t-1.02)/.14);W_=V((-.02,.62,.86)).lerp(V((-.02,.60,1.04)),up_);lw=li_(K,W_) if 0 else K.o.matrix_basis.inverted()@W_;h2=V((.13,-.20,1.04))
        p1=lw.lerp(h2,fl);tidur(K,0,lid=1.,naik=.2,head=(.10,.03*fl,-.08),**{'hand.L':(tuple(p1),(1,.6,-.2),(.4,-.3,.5) if fl<.5 else (.3,.1,-1),(0,-1,0) if fl<.5 else (0,1,0)),'curl.L':.35});w2=P_.o.matrix_basis.inverted()@(W_+V((.045,.02,-.01)))
        tr=ez((t-.95)/.22);tk=(abs(sn(tn*11))*.42+.08) if(.26<tn<1.28 or 1.74<tn<2.30) else 0;nod=.10*ez((t-1.55)/.08)*(1-ez((t-1.75)/.15))
        diri(P_,spine=(.36-.24*tr,0,.10*tr),neck=(.16-.10*tr,0,.12*tr),head=(.20-.16*tr+nod,0,.20*tr),look=(.10*tr,0),jaw=tk,cemas=-.7,naik=.1+.7*tr,lid=.08,senyum=-.5,**({'hand.R':(tuple(w2),(-1,.4,-.5),(.15,-1,.05),(.2,.2,-1)),'curl.R':(.5,.75,.8,.85,.9)} if t<1.04 else {'hand.R':((-.14,-.34,1.02),(-1,.3,-.6),(.1,-.7,.6),(.2,-.6,-.9)),'curl.R':.2}))
        s=ez((t-1.62)/.10)
        for i,h in enumerate(G_):
            v=ez((t-1.62-.04*i)/.12);diri(h,spine=(.12-.20*v,0,0),neck=(.05,0,0),head=(.10-.12*v,0,0),jaw=.04+.62*v,naik=.3+1.0*v,lid=-.1-.4*v,cemas=.3+.8*v,**({'hand.R':tuple([(-.02,-.17,h.pm['jaw'].translation.z-.035),(-1,.3,-.6),(.3,-.1,1),(.1,1,-.1)]),'curl.R':.2} if i%2==0 and v>.5 else {}))
elif shot=='I1':   # masuk berita
    kam();K=KM();[setattr(o,'visible_camera',False) for o in bpy.data.objects if o.name.startswith('kanan')];pr=mat('besi2',(.7,.7,.72),.25,metal=1);cyl('tg',(-1.05,1.10,.95),.012,1.9,pr);cyl('tg2',(-1.05,1.10,1.88),.010,.26,pr,rot=(0,pi/2,0));kg=mat('infus',(.80,.90,.95),.08,coat=1);box('inf',(-.96,1.10,1.68),(.11,.035,.20),kg,.016);teks('CAIRAN\nKOPI',(-.96,1.078,1.68),.026,mat('tkp',(.35,.12,.03),.6))
    sl=[V((-.96,1.10,1.58)).lerp(V((-.35,.62,.80)),u/14)+V((0,0,-.20*sn(pi*u/14))) for u in range(15)];d=bpy.data.curves.new('sl','CURVE');d.dimensions='3D';d.bevel_depth=.004;q=d.splines.new('POLY');q.points.add(14);[setattr(q.points[i],'co',(*p,1)) for i,p in enumerate(sl)];d.materials.append(kg);S.collection.objects.link(bpy.data.objects.new('sl',d))
    box('spd',(-1.985,.62,1.82),(.012,2.0,.62),mat('spm',(.90,.88,.82),.7),0);teks('BANGUNLAH, NAK',(-1.972,.62,1.90),.175,mat('spt',(.75,.03,.03),.6),(pi/2,0,pi/2));teks('KAMI BELUM SELESAI NANYA',(-1.972,.62,1.68),.082,mat('spt2',(.05,.05,.06),.6),(pi/2,0,pi/2))
    Wt=buat('wartawan');Wt.o.location=(.60,-.72,0);Wt.o.rotation_euler=(0,0,1.045);mk=emp();cyl('mg',(0,0,-.06),.013,.15,mat('hitam',(.02,.02,.022),.45),par=mk);sph('mb',(0,0,.045),.026,mat('mbm',(.05,.05,.055),.8,bump=.6,bscale=300),par=mk);box('mkb',(0,0,.0),(.05,.05,.036),mat('mkm',(.75,.03,.03),.4),.004,par=mk);G_=[]
    for i,(n,x,y,r) in enumerate((('ibu',.42,1.02,-pi/2+.3),('tw2',-1.26,.36,pi/2-.2),('tm3',-1.30,-.14,pi/2),('tw4',-1.22,.86,pi/2))):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);G_.append(h)
    cam((2.05,-1.55,1.58),(-.42,.42,1.12),31,2.0,6)
    def upd(t):
        tidur(K,0,lid=1.,naik=.2,senyum=.2);s=sn(2*pi*t/2.);tk=abs(sn(t*2*pi*2.5))*(.45+.15*sn(t*2*pi*1.5))+.06;diri(Wt,neck=(.02,0,.05*s),head=(.02+.04*sn(2*pi*t),.04*s,.06*s),jaw=tk,naik=.5+.4*sn(2*pi*t),cemas=.6,lid=0,**{'hand.R':((-.06,-.30,1.27),(-1,.3,-.7),(.35,-.3,1),(.6,-.6,.3)),'curl.R':(.6,.8,.85,.9,.95),'hand.L':((.34,-.20,1.02+.03*s),(1,.4,-.4),(.45,-.8,.3),(-.5,-.2,1)),'curl.L':.15});up();g=tng_(Wt);m=kpl(Wt,(0,Wt.headP[:,1].min(),Wt.eyeC[0].z-.085));dr=(m-g).normalized();mk.location=g+V((0,0,.045));mk.rotation_euler=(V((0,0,1))*.75+dr*.6).to_track_quat('Z','Y').to_euler()
        for i,h in enumerate(G_):q=sn(2*pi*(t/2.+i*.3));diri(h,spine=(.10,0,.02*q),neck=(.10,0,.04*q),head=(.16,.10*q,0),cemas=1.1,naik=.5,senyum=-.5,lid=.12,**({'hand.R':((-.06,-.19,h.pm['jaw'].translation.z-.02),(-1,.3,-.6),(.35,.0,1),(.1,1,0)),'hand.L':((.10,-.26,1.02),(1,.4,-.4),(-1,-.2,.1),(0,.4,1)),'curl.R':.5} if i in(0,1) else {'hand.L':((.05,-.21,.86),(1,.4,-.2),(-1,-.1,-.1),(0,1,0)),'hand.R':((-.04,-.23,.88),(-1,.4,-.2),(1,-.1,-.1),(0,1,0))}))
elif shot in('J1','L1'):
    um=uangm();kd=mat('kdm',(.50,.30,.13),.9,noise=.12,scale=7,bump=.3,bscale=40)
    def kotak(isi,par):
        s=(.34,.26,.24)
        for (x,y,z),q in(((0,0,-.12),(s[0],s[1],.008)),((0,-.13,0),(s[0],.008,s[2])),((0,.13,0),(s[0],.008,s[2])),((-.17,0,0),(.008,s[1],s[2])),((.17,0,0),(.008,s[1],s[2]))):box('ktk',(x,y,z),q,kd,.002,par=par)
        box('ker',(0,-.1355,0),(.29,.003,.16),mat('krt',(.92,.90,.85),.7),0,par=par);teks('DONASI',(0,-.139,.030),.062,mat('dn1',(.75,.03,.03),.6),par=par);teks('KOMA GARA-GARA TAMU',(0,-.139,-.030),.0225,mat('dn2',(.05,.05,.06),.6),par=par)
        for i in range(isi):o=lembaran(um,par,R.uniform(.004,.018));o.location=(R.uniform(-.09,.09),R.uniform(-.07,.07),R.uniform(.02,.145));o.rotation_euler=(R.uniform(.7,2.0),R.uniform(-.6,.6),R.uniform(-1.2,1.2))
    if shot=='J1':   # sumbangan mengalir
        N1['full']=1;kam();[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0] in('dipan','kepala','kasur','bantal')];box('mj',(0,-.75,.70),(.8,.5,.04),WOOD(),.01);[box('mk',(x,-.75+y,.34),(.05,.05,.68),WOOD()) for x in(-.35,.35) for y in(-.2,.2)];kt=emp((0,-.80,.842));kotak(16,kt);G_=[]
        for n,x,y,r in(('tw0',-.62,-.28,.35),('tm3',-.20,-.22,.10),('tw4',.24,-.22,-.08),('tm1',.66,-.28,-.35)):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);G_.append(h)
        DT=[lembaran(um) for _ in range(12)]
        def upd(t):
            geser((.10,-2.55,1.62),(-.05,-1.95,1.42),(0,-.5,1.02),(0,-.6,.98),ez(t/1.5),34,(0,-.8,.95),5,t,.004)
            for i,h in enumerate(G_):
                u=RT(t/1.75+(.0,.55,.27,.80)[i]);q=ez(u/.25)*(1-ez((u-.55)/.35));p=h.o.matrix_basis.inverted()@V((.05*(i-1.5),-.76,1.17));a=V((.13*(-1),-.22,1.04));diri(h,spine=(.06+.20*q,0,0),neck=(.08,0,0),head=(.12,.04*sn(2*pi*u),0),cemas=.9,naik=.5,lid=.12,senyum=.1,**{'hand.R':(tuple(a.lerp(p,q)),(-1,.4,-.4),(.2,-1,-.2),(.1,.1,-1)),'curl.R':(.4,.5,.55,.6,.65)});up()
                for k in range(3):
                    o=DT[3*i+k];v=(u-.28)*1.75-.05*k;g=(h.o.matrix_world@h.pm['finger2-3.R']).translation
                    if v<0:o.location=g+V((.01*k,0,-.02));o.rotation_euler=(pi/2+.3,.2*k,.3*i)
                    else:q0=V((.05*(i-1.5),-.76,1.12));o.location=V((q0.x+.02*(k-1),q0.y-.03+.02*k,max(.93,q0.z-1.6*v*v-.25*v)));o.rotation_euler=(pi/2+4*v+k,3*v,2*v+i)
    else:   # Pak RT berbisik ke Ibu
        kam();I=ibu();P_=pakrt();I.o.location=(-.02,-.55,0);I.o.rotation_euler=(0,0,.42);P_.o.location=(.50,-.40,0);P_.o.rotation_euler=(0,0,-.62);[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0] in('dipan','kepala','kasur','bantal')];kt=emp();kotak(26,kt);MV.append(kt);cam((.22,-2.45,1.36),(.24,-.45,1.20),41,2.0,5)
        ML=mulut(('R3',.16))
        def upd(t):
            q=ez((t+.1)/.4);tk=.02+.34*ML(t);w=ez((t-1.55)/.12);h2=ez((t-2.05)/.25);kt.location=I.o.matrix_basis@V((0,-.36,1.00));kt.rotation_euler=(.10,0,.42)
            diri(I,spine=(.012*hal(1,t),0,.02*hal(2,t)),neck=(.05-.03*w+.01*hal(3,t),0,.12-.10*h2),head=(.10-.05*w+.12*h2+.02*hal(4,t),-.06*q+.03*hal(5,t),.18-.17*h2+.03*hal(6,t)),look=(.16*(1-h2),-.12*h2),naik=.25+1.1*w*(1-.55*h2),lid=max(.05-.40*w*(1-.85*h2),kedip(1.9,t) if t<1.4 else 0),jaw=.02+.22*w*(1-h2),cemas=.2,senyum=-.1+1.0*h2,**{'hand.L':((.185,-.33,.97),(1,.5,-.3),(-.1,-1,.10),(-1,0,.1)),'hand.R':((-.185,-.33,.97),(-1,.5,-.3),(.1,-1,.10),(1,0,.1)),'curl.L':.2,'curl.R':.2})
            diri(P_,spine=(.12*q,.10*q,-.12*q),neck=(.08,.06*q,-.20*q),head=(.08+.03*ML(t)+.02*hal(7,t),.16*q+.03*hal(8,t),-.18*q),look=(-.16+.26*ez((t-.75)/.12)*(1-ez((t-1.15)/.12)),0),jaw=tk,cemas=.3,naik=.6,lid=max(.04,kedip(.9,t)),**{'hand.L':((.115,-.215,P_.H['jaw'].z-.215),(1,.3,-.7),(-.25,-.30,1),(-1,.55,-.1)),'curl.L':.06})
elif shot=='W5':   # mau bangun
    kam();K=KM();atasan(K,.80)
    def upd(t):a_=ez((t-.10)/.12);b_=ez((t-.45)/.30);tidur(K,0,lid=1-1.06*a_*(1-0),head=(.10+.08*b_,0,0),neck=(.16+.10*b_,0,0),spine=(.05+.08*b_,0,0),look=(.10*sn(t*7)*(t<.55),.10*b_),naik=.2+.6*a_,cemas=-.3*b_,senyum=-.2,jaw=.05*b_)
elif shot=='W6':   # dengar 50 juta -> merem lagi
    kam();K=KM();atasan(K,.72)
    def upd(t):
        w=ez((t-.05)/.08);c=ez((t-.62)/.06);b_=1-ez((t-.62)/.20);tidur(K,0,lid=-.55*w*(1-c)+1.*c,head=(.10+.08*b_,0,0),neck=(.16+.10*b_,0,0),spine=(.05+.08*b_,0,0),look=(.14*w*(1-c),0),naik=.3+1.1*w*(1-c),cemas=.2,senyum=1.15*ez((t-.78)/.25),jaw=.22*w*(1-c))
elif shot=='W7':   # malam: mengintip
    kam(malam=1);K=KM();atasan(K,.80);light('AREA',(.5,.3,1.5),(-.35,1.0,.7),13,.5,(1,.62,.28))
    def upd(t):
        a_=ez((t-.35)/.20);l=ez((t-.75)/.18);l2=ez((t-1.30)/.12);tidur(K,0,lid=1-.62*a_-.42*l2,head=(.10,0,-.10*l),look=(.05-.22*l,0),naik=.3+.4*a_+.6*l2,cemas=.5,senyum=.2*(1-l2),jaw=.18*l2)
elif shot=='N1':   # malam: Ibu menghitung uang di pojok
    kam(malam=1);I=ibu();sofa_=mat('krs',(.10,.05,.03),.6);X0,Y0=1.18,.98;I.o.location=(X0,Y0,0);I.o.rotation_euler=(0,0,-.42);rokduduk(I,(.17,.035,.22),.462,-.42);ML=mulut(('I3',1.46),('I4',3.09));e=emp((X0,Y0,0),-.42);box('dk',(0,.06,.43),(.50,.48,.05),WOOD(),.01,par=e);box('sd',(0,.29,.80),(.48,.04,.70),WOOD(),.01,par=e);[box('kk',(x,y,.21),(.045,.045,.42),WOOD(),par=e) for x in(-.21,.21) for y in(-.14,.26)]
    um=uangm();mj=(.50,.62);box('mj',(*mj,.56),(.56,.46,.035),WOOD(),.008);[box('mk',(mj[0]+x,mj[1]+y,.27),(.045,.045,.54),WOOD()) for x in(-.23,.23) for y in(-.18,.18)]
    tb=mat('tpi',(.80,.45,.40),.85);[ (box('tmp',(mj[0]-.08+.17*(i%2),mj[1]-.15+.10*(i//2),.578+.5*hh),(.15,.067,hh),tb,.002),[(lambda o:(setattr(o,'location',(mj[0]-.08+.17*(i%2),mj[1]-.15+.10*(i//2),.580+hh)),setattr(o,'rotation_euler',(pi/2,0,0))))(lembaran(um,None,0))]) for i,hh in enumerate((.05,.035,.08,.06,.11,.045)) ]
    cyl('lt',(mj[0]-.18,mj[1]+.16,.60),.055,.05,mat('kuningan',(.72,.48,.16),.25,metal=1));bub('kp',[(.05,.30),(.12,.12)],nosamp(mat('kpl',(1,.55,.20),.9,emit=3.2))).location=(mj[0]-.18,mj[1]+.16,.60);cyl('lb',(mj[0]-.18,mj[1]+.16,.72),.008,.22,mat('kuningan',(.72,.48,.16),.25,metal=1));light('POINT',(mj[0]-.10,mj[1]+.02,.98),(0,0,0),16,.05,(1,.60,.26)).data.shadow_soft_size=.08
    fan=[lembaran(um,None,.006) for _ in range(7)];jl_=lembaran(um,None,.02);MV.extend(fan+[jl_]);cam((-.42,-1.05,1.28),(.86,.78,.94),41,2.2,5);hz=I.H['upperleg01.L'].z;fz=I.H['foot.L'].z
    def upd(t):
        lk=ez((t-1.05)/.22);u=RT(t/.5);q=sn(pi*u)*(1-lk);s=ez((t-1.30)/.2);tk=.02+.26*ML(t);hn=.02*hal(1,t);hz_=.03*hal(2,t);kd=kedip(2.3,t);hR=V((-.02-.10*q,-.34,.96+.05*q)).lerp(V((-.012,-.235,1.02)),0)
        diri(I,root=((0,.02,.555-hz),(0,0,0)),spine=(.16,0,-.10*lk),neck=(.16-.10*lk,0,-.22*lk),head=(.24-.22*lk+hn,.06*lk+hz_,-.26*lk+hz_),look=(-.10*lk,-.14*(1-lk)),jaw=tk,naik=.3+.5*lk,cemas=-.2,lid=max(.14-.10*lk,kd),senyum=.3+.8*lk,**{'foot.L':((.11,-.42,fz),(.05,-1,.4)),'foot.R':((-.11,-.45,fz),(-.05,-1,.4)),'hand.L':((.09,-.33,.93),(1,.4,-.5),(-.5,-.75,.45),(-.3,.3,1)),'curl.L':(.3,.55,.6,.65,.7),'hand.R':(tuple(hR),(-1,.4,-.5),(.5,-.7,.35),(.2,.2,-1)),'curl.R':(.4,.5,.6,.7,.8)});up()
        if s>.02:mu=I.pm['head']@I.rest['head'].inverted()@V((0,I.headP[:,1].min()-.004,I.eyeC[0].z-.075));p=hR.lerp(mu+V((-.028,-.030,-.105)),s);I_=dict();diri(I,root=((0,.02,.555-hz),(0,0,0)),spine=(.16,0,-.10*lk),neck=(.16-.10*lk,0,-.22*lk),head=(.24-.22*lk+hn,.06*lk+hz_,-.26*lk+hz_),look=(-.10*lk,-.14*(1-lk)),jaw=tk,naik=.3+.5*lk,cemas=-.2,lid=max(.14-.10*lk,kd),senyum=.3+.8*lk,**{'foot.L':((.11,-.42,fz),(.05,-1,.4)),'foot.R':((-.11,-.45,fz),(-.05,-1,.4)),'hand.L':((.09,-.33,.93),(1,.4,-.5),(-.5,-.75,.45),(-.3,.3,1)),'curl.L':(.3,.55,.6,.65,.7),'hand.R':(tuple(p),(-1,.3,-.8),(.22,-.05,1),(.9,.5,0)),'curl.R':(.6,.02,.95,1.,1.)});up()
        g=tng_(I,'.L')
        for i,o in enumerate(fan):o.location=g+V((.012*(i-3),-.004*i,.045));o.rotation_euler=(pi/2-pi/2+1.2,.13*(i-3),-.42)
        w=RT(t/.5);a=tng_(I)+V((0,0,-.01));b_=V((mj[0]+.05,mj[1]+.05,.80));jl_.location=a if w<.5 else a.lerp(b_,ez((w-.5)/.5));jl_.rotation_euler=(1.2,.2,-.42+2*w);
        if t>1.0:jl_.location=(0,0,-5)
