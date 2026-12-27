if shot=='UR':   # uji remote
    dunia((.8,.85,1),.5);r=Remote();r.e.rotation_euler=(.9,0,.25);light('AREA',(-.3,-.3,.5),(0,0,0),6,.3);light('AREA',(.4,-.1,.3),(0,0,0),3,.2,(1,.8,.6));box('m',(0,.2,-.12),(2,2,.02),WOOD(),0);cam((0,-.42,.10),(0,0,.01),52,None)
    def upd(t):pass
elif shot=='UK':
    dunia((.8,.85,1),.5);k=kucing();light('AREA',(-1,-1.5,1.2),(0,0,0),50,.8);light('AREA',(-1.5,.6,.8),(0,0,0),25,.6,(1,.8,.6));k.rotation_euler=(0,.12,-.25);cam((-.75,-1.25,.25),(0,0,.03),34,None)
    def upd(t):pass
elif shot in('US','UB','UM'):
    G=rumah({'US':'sore','UB':'besok','UM':'malam'}[shot]);cam((.25,-2.0,1.5),(-.10,2.5,1.30),24,None)
    def upd(t):pass
elif shot=='UF':
    G=rumah('besok');cam((.6,9.3,1.6),(-.2,3,1.35),26,None);bendera((-1.05,6.3,0))
    def upd(t):pass
elif shot in('UD','UG'):
    dapur(shot=='UG');cam((.0,-1.25,1.55),(0,1.4,1.22),26,None)
    def upd(t):pass
elif shot=='FT':   # pasfoto kamu
    K=kamu();diri(K,senyum=1.1,naik=.35,cemas=-.9,head=(.0,.02,.0));e_=mata_(K);dunia((.8,.85,1),.45);bg=box('bg',(0,1.0,1.4),(5,.02,5),mat('bgf',(.05,.16,.42),.9),0);light('AREA',(-.8,-1.4,2.1),e_,26,.8,(1,.95,.88));light('AREA',(1.0,-1.0,1.6),e_,10,.8);light('AREA',(0,.6,2.2),(0,1,1.4),20,.8);cam(e_+V((0,-1.25,.0)),e_+V((0,0,-.030)),78,None)
    def upd(t):pass
elif shot=='A1':   # pasar loak: remote diangkat dari lapak barang bekas
    g=pasar();P=Pov(0,-.45,layar='--:--');z=P.E.z;P.kam((.02,-1.0,z-.40),23)
    def upd(t):
        u=out3((t-.05)/.75);m=ez((t-2.2)/.6)*(1-ez((t-3.6)/.6));w=V((-.03,-.40,.90)).lerp(V((-.045,-.35,z-.315)),u)+V((0,0,.004*sn(t*1.9)))
        k=ez((t-1.12)/.08)*(1-ez((t-1.30)/.12));P.r.tekan('play',k);P.pose((w,(.86-.12*m,-.42,.32+.20*m),(-.06+.25*m,.60,.80)),jp=(('play^',1-k),('play',k)))
        P.r.layar('--:--','SIAP',1. if t>1.2 and (t>1.5 or int(t*20)%2) else 0.)
        for i,h in enumerate(g):
            if i==0:
                tj=ez((t-3.5)/.45)*(1-ez((t-8.6)/.5));ng=.5+.5*sn(t*7.5+1.4*sn(t*2.3));kw={'hand.R':(tuple(V((-.27,-.03,.82)).lerp(V((-.17+.02*sn(t*3.1),-.38,1.06+.03*sn(t*4.3))),tj)),(-1,.35,-.6),tuple(V((-.05,-.1,-1)).lerp(V((.10,-1,-.10)),tj)),tuple(V((1,0,0)).lerp(V((.35,.1,-1)),tj))),'curl.R':(.35,.25-.18*tj,.35+.45*tj,.38+.45*tj,.4+.45*tj)} if tj>.001 else {}
                tamu(h,None,t,3,.05,None,.06,.10,look=(-.05,-.10),senyum=.9,naik=.3+.4*tj,cemas=-.3,**kw,**({'jaw':.04+.20*tj*ng} if tj>.001 else {}))
            else:tamu(h,None,t,i+4,.08,None,.14,.22,look=(0,-.12),senyum=.2)
elif shot=='A2':   # kucing melompat -> pause -> "hah?"
    N1['full']=1;G=rumah('sore');P=Pov(.42,-1.25,layar='17:10');z=P.E.z;kc=kucing();kc.scale=(1.18,)*3;TP=1.02
    def upd(t):
        v=min(t,TP)/TP;u=.05+.50*v;p0=V((-1.75,.42,.74));p1=V((1.95,.62,.70));q=p0.lerp(p1,u);q.z+=.80*4*u*(1-u);kc.location=q;kc.rotation_euler=(0,.42-.95*u,pi+.06)
        klik=ez((t-TP+.12)/.08)*(1-ez((t-TP-.10)/.12));P.r.tekan('pause',klik)
        a=ez((t-1.55)/.35);b_=ez((t-2.05)/.30)*(1-ez((t-2.70)/.30));c=ez((t-2.80)/.35)*(1-ez((t-4.25)/.35));lk=ez((t+.02)/.02)
        # tangan: remote terangkat, dilihat lagi, lalu tangan kiri melambai di depan kucing
        w=V((-.050,-.33,z-.27))+V((0,.0,.055*b_));P.pose((w,(.88,-.42,.30),(-.05,.55-.0*b_,.85)),((.035+.050*sn((t-2.8)*11)*c,-.50,z-.46+.345*c),(.05+.35*cs((t-2.8)*11)*c,-.35,1),(-.1,-1,-.1)) if c>.01 else None,jp=(('pause^',1-klik),('pause',klik)),**{'curl.L':.10})
        tg=V((.10,-1.7,z-.17)).lerp(V((.0,-1.7,z-.10)),a);tg=tg.lerp(V((-.03,-1.05,z-.62)),b_);tg+=V((.10*c,0,.0))
        P.kam(tg,24,roll=.20*a*(1-b_)*(1-.5*c)-.10*c,d=(.02*a,-.02*a-.10*c,0));P.r.layar('17:10','JEDA' if t>TP else 'HARI INI',1. if t<TP or int((t-TP)*3)%2==0 else .0)
elif shot=='A3':   # Mamah ngomel, suaranya dikecilkan
    G=rumah('sore',jam=(17,25));P=Pov(.30,-1.20,layar='17:25');z=P.E.z;I=ibu();I.o.location=(.06,.02,0);I.o.rotation_euler=(0,0,.10);sp=sapu();P.kam((.16,-1.7,z-.21),25);ML=mulut(('M1',.10));light('AREA',(.5,-1.3,2.3),(0,.4,1.3),26,.9,(1,.94,.86));L_=_VO['M1'][2]-_VO['M1'][1]
    def upd(t):
        m=ML(t) if t<L_ else ML(.3+(t-L_)%max(.5,L_-.6));s1=nz.noise(V((t*2.1,3,1)))*1.5;s2=nz.noise(V((t*2.6,8,2)))*1.5;gs=sn(t*8.2+1.2*sn(t*1.7))*(.6+.4*sn(t*1.3));f=I.H['foot.L'].z
        T4=(V((-.27,-.17,1.02+.012*gs)));diri(I,spine=(.12+.035*s1,0,.05*s2),neck=(.08+.05*m,0,.07*s1),head=(.04+.07*s2+.04*gs,.06*s1,.08*s2),look=(-.03,-.02),jaw=.06+.50*m,cemas=-1.1,naik=.1+.4*max(0,s1),lid=max(.0,kedip(1.3,t)),senyum=-.35,**{'hand.R':(tuple(T4),(-1,.3,-.3),(.75,-.55,.15),(.4,.8,-.1)),'curl.R':(.5,.80,.82,.85,.9),'hand.L':((.17+.03*s2,-.33-.03*gs,1.13+.055*gs),(1,.3,-.6),(-.15,-.75,.75+.35*gs),(-.8,-.3,-.3)),'curl.L':(.5,.02,.85,.95,1.)});up()
        sp.location=tng_(I)+V((0,0,-.80));sp.rotation_euler=(.04*s1,.05+.03*gs,.3)
        q=ez((t-TK3+.45)/.35);k=max(ez((t-TK3-o)/.06)*(1-ez((t-TK3-o-.09)/.06)) for o in(0,.35,.75,1.2));P.r.tekan('volk',k);w=V((-.050,-.31,z-.40)).lerp(V((-.060,-.37,z-.300)),q)+V((0,-.004*k,-.003*k));P.pose((w,(.88,-.42,.30-.10*q),(-.05,.52-.12*q,.85)),jp=(('play^',1-q),('volk^',q*(1-k)),('volk',q*k)));P.r.layar('17:25','VOLUME' if t>TK3-.1 else 'HARI INI')
elif shot=='A4':   # bakwan jatuh lalu waktu dimundurkan
    G=rumah('sore',jam=(17,40));P=Pov(.55,-.95,layar='17:40');z=P.E.z;bk=bakwan(3);bk.scale=(1.35,)*3;MV.append(bk);P.kam((.02,-.60,z-.62),25);TA,TB,TC=.62,1.12,TK4
    lt=P.h.o.matrix_basis
    def upd(t):
        def jalur(s):   # s = detik sejak lepas
            g=max(0,s);h0=z-.36;fl=.030;T0=math.sqrt(2*(h0-fl)/9.8);
            if g<T0:q=V((.050+.10*g,-.47-.75*g,h0-4.9*g*g))
            else:v=min(.32,g-T0);q=V((.050+.10*T0+.12*v,-.47-.75*T0-.35*v,fl+max(0,1.15*v-4.9*v*v*1.0 if v<.235 else 0)))
            return q,(5.*min(g,T0+.30),2.6*min(g,T0+.30),1.2*min(g,T0+.3))
        r_=ez((t-TC-.05)/.75);s=(t-TA) if t<TC+.05 else (TC+.05-TA)*(1-r_);s=min(s,.90) if t<TC+.05 else min(s,.90*(1-r_)) ;q,ro=jalur(s);bk.location=lt@q;bk.rotation_euler=(ro[0],ro[1],ro[2]+.4)
        lp_=ez((s-.0)/.12);kg=ez((t-TA-.12)/.10)*(1-ez((t-TC-.6)/.3));k=ez((t-TC+.06)/.07)*(1-ez((t-TC-.35)/.1));P.r.tekan('mundur',k);n=.003*sn(t*7)
        w=V((-.135,-.24,z-.48)).lerp(V((-.168,-.30,z-.405)),ez((t-TC+.55)/.3));P.pose((w,(.86,-.45,.28),(-.05,.62,.78)),jp=(('mundur^',1-k),('mundur',k)),kiri=((.105,-.365+.0*kg,z-.335+n+.030*kg),(-.35,-.85,-.10+.25*kg),(-.15,-.1,-1)),**{'curl.L':(.45-.30*lp_,.62-.42*lp_,.66-.44*lp_,.70-.45*lp_,.75-.45*lp_)});P.r.layar('17:40' if t<TC or t>TC+.9 else '17:39','MUNDUR' if TC<t<TC+.95 else 'HARI INI')
elif shot=='A5':   # penasaran: pencet percepat
    G=rumah('malam',jam=(18,55));P=Pov(.30,-1.35);z=P.E.z;P.kam((-.030,-.60,z-.235),29,.42,5.6);light('AREA',(.75,-1.5,1.9),(.3,-1.0,1.3),5,.4,(1,.88,.70))
    def upd(t):
        k=ez((t-TK5+.05)/.07);a=ez((t-TK5+.95)/.45);hv=.012*sn((t-1.)*2.3)*(1-k);w=V((-.045,-.30,z-.265))+V((0,0,.003*sn(t*2.1)-.003*k));P.pose((w,(.90,-.36,.30),(-.05,.62,.78)),jp=(('play^',1-a),('cepat^',a*(1-k)*(1-.35*abs(hv)/.012)),('play^',a*(1-k)*.35*abs(hv)/.012),('cepat',a*k)));P.r.tekan('cepat',k);S.camera.data.dof.focus_distance=(P.r.e.matrix_world.translation-S.camera.location).length
        v=max(0,t-TK5);mn=int(18*60+55+ (845*ez(v/.62)))%1440;P.r.layar(f'{mn//60:02d}:{mn%60:02d}','HARI INI' if v<.30 else 'BESOK')
elif shot=='B1':   # besok jam 9: rumah ramai, bendera kuning
    G=rumah('besok',jam=(9,0));bd=bendera((-1.10,6.32,0),2.25);cam((-.10,9.2,1.56),(-.42,3,1.46),27,None);[kursiplastik(x,y,r) for x,y,r in((1.35,4.0,-.9),(1.95,3.75,-1.3),(-2.0,3.9,1.1),(1.25,5.0,-2.2))];g=[]
    for i,(n,x,y,r) in enumerate((('tm1',-1.35,4.35,2.6),('tw1',.42,3.95,.35),('tm3',.95,4.35,-1.2),('tw3',.02,3.35,.0),('tm0',-1.75,4.9,1.9),('tw0',-.72,3.05,.15))):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);g.append(h)
    for i in range(9):s=sandal([(.05,.18,.45),(.45,.06,.05),(.06,.06,.07),(.55,.35,.10)][i%4]);s.location=(-.95+.24*(i%5)+.03*i,3.0+.33*(i//5),-.015);s.rotation_euler=(0,0,.5*sn(i*7))
    def upd(t):
        bd(t+1)
        for i,h in enumerate(g):tamu(h,None,t,i+3,.06,None,.10,.14+.06*(i%2),look=(0,-.12),cemas=.9,senyum=-.4,**({'hand.L':((.05,-.21,.90),(1,.4,-.2),(-1,-.1,-.1),(0,1,0)),'hand.R':((-.04,-.23,.92),(-1,.4,-.2),(1,-.1,-.1),(0,1,0))}))
elif shot in('B2','B3'):   # orang berdoa di depan foto
    N1['full']=1 if shot=='B2' else 0;G=rumah('besok',jam=(9,0));kp=pattern(mat('tkr',(.4,.1,.08),.98,sheen=.4),(.10,.28,.24),(.72,.62,.40),2.6);box('tkr',(-.30,-.20,.008),(3.6,3.7,.016),kp,.006);tpl=mat('tpl',(.86,.85,.81),.9,sheen=.3,bump=.2,bscale=30);box('mj',(-.35,-2.12,.42),(1.15,.50,.84),tpl,.02);f=bingkaifoto();f.location=(-.35,-2.17,1.17);f.rotation_euler=(-.10,0,pi)
    bunga((-.86,-2.02,.84),44,.19,seed=2);bunga((.16,-2.02,.84),44,.19,seed=5);[bunga((-.35+.13*i,-1.93,.79),9,.07,seed=8+i,tb=.05) for i in(-1,0,1)];light('AREA',(-.35,-1.2,2.7),(-.35,-2.1,1.1),30,.7,(1,.93,.82));g=[]
    if shot=='B2':
        for i,(n,x,y,r) in enumerate((('tm1',-1.05,-.55,.1),('tm0',.35,-.62,-.1),('pakrt',-1.62,-.75,.75),('tw1',1.05,-.45,-.35),('tm3',-.98,.42,.0),('tw3',.55,.38,.0),('tw2',1.35,.55,-.2))):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);g.append(h)
        for h in g:h.ph=0;h.yaw=0;h.r=0;h.kind='f'
    def upd(t):
        if shot=='B3':cam((-.35,-1.02,1.22),(-.35,-2.17,1.155),46,1.12,4);return
        u=ez(t/3.6);b=.010*abs(sn(t*4.2));cam(V((-.42,2.15,1.52+b)).lerp(V((-.36,.55,1.42+b)),u)+V((.012*sn(t*2.1),0,0)),V((-.32,-2.1,1.02)).lerp(V((-.35,-2.15,1.10)),u),26,None)
        for i,h in enumerate(g):
            hz=h.H['upperleg01.L'].z;s=hal(i,t,.5);diri(h,root=((0,.05,.13-hz),(-.08,0,0)),spine=(.30+.02*s,0,.02*hal(i+9,t,.4)),neck=(.16,0,0),head=(.24+.03*hal(i+4,t,.6),0,.04*s),cemas=1.,senyum=-.4,lid=.45,jaw=.05+.06*max(0,hal(i+2,t,2.5)),**{'foot.L':((-.12,-.30,.07),(1,-.35,.25),(.3,0,-1.2)),'foot.R':((.12,-.24,.07),(-1,-.35,.25),(.3,0,1.2)),'hand.L':((.085,-.30,.50),(1,.35,-.5),(-.15,-.75,.65),(-.35,.55,.75)),'hand.R':((-.085,-.30,.50),(-1,.35,-.5),(.15,-.75,.65),(.35,.55,.75)),'curl.L':.25,'curl.R':.25})
elif shot=='B4':   # bapak berbisik
    G=rumah('besok',jam=(9,0));A_=buat('tm3');B_=buat('tm1');A_.o.location=(.42,1.35,0);A_.o.rotation_euler=(0,0,.35);B_.o.location=(.98,1.45,0);B_.o.rotation_euler=(0,0,-.62);cam((.62,-.62,1.46),(.68,1.40,1.38),40,2.0,4.5);light('AREA',(.2,-.6,2.3),(.7,1.4,1.4),24,1.0,(.95,.97,1));ML=mulut(('B1',.25))
    def upd(t):
        q=ez((t+.2)/.5);m=ML(t);diri(B_,spine=(.10*q,.09*q,-.14*q),neck=(.08,.05*q,-.18*q),head=(.08+.04*m,.12*q+.02*hal(2,t),-.18*q+.03*hal(4,t)),look=(-.16+.24*ez((t-1.3)/.14)*(1-ez((t-1.9)/.14)),0),jaw=.02+.36*m,cemas=1.,naik=.4,lid=max(.05,kedip(.9,t)),senyum=-.4,**{'hand.L':((.115,-.215,B_.H['jaw'].z-.215),(1,.3,-.7),(-.25,-.30,1),(-1,.55,-.1)),'curl.L':.06})
        n=ez((t-1.9)/.3);diri(A_,spine=(.05,0,.05),neck=(.06+.05*n,0,.10),head=(.08+.12*n*(1+.4*sn(t*5)),.05*hal(5,t),.14),look=(.14*(1-n),-.08*n),cemas=1.1,naik=.5,senyum=-.6,lid=max(.08+.2*n,kedip(2.1,t)),**{'hand.L':((.05,-.23,.92),(1,.4,-.2),(-1,-.1,-.1),(0,1,0)),'hand.R':((-.04,-.25,.94),(-1,.4,-.2),(1,-.1,-.1),(0,1,0))})
elif shot in('B5','C2'):   # dapur: gosong / masih utuh
    G=dapur(shot=='B5',(9,2) if shot=='B5' else (18,55));cam((-.06,-1.30,1.55),(-.06,1.4,1.30),24,None)
    if shot=='C2':bx=emp((-.98,1.37,2.05));sph('bt',(0,0,0),.12,mat('hitam',(.02,.02,.022),.45),(1,.01,1),par=bx);MV.append(bx)
    def upd(t):
        if shot=='C2':s=int(t*1.0+.25);f=(t+.25)%1;G['jam'](18,55,52+s+(.25*math.exp(-14*f)*cs(40*f) if s else 0))
elif shot=='B6':   # tangan teman diperban
    G=rumah('besok',jam=(9,0));kursiplastik(.62,1.62,0,(.45,.06,.05));T_=teman(1);T_.o.location=(.62,1.56,0);cam((.42,.02,1.32),(.60,1.35,.90),42,1.25,3.6);light('AREA',(-.3,.2,2.0),(.6,1.4,.9),18,.8,(.95,.97,1));hz=T_.H['upperleg01.L'].z;fz=T_.H['foot.L'].z
    def upd(t):
        s=hal(2,t,.5);b=.006*sn(t*2.2);q=ez((t-.7)/.7);diri(T_,root=((0,.04,.53-hz),(0,0,0)),spine=(.30+b,0,.04*s),neck=(.22,0,0),head=(.30+.02*s,.03,-.06-.05*q),look=(-.05,-.16),cemas=1.4,naik=.5,senyum=-.8,lid=max(.30,kedip(1.1,t)),jaw=.02,**{'foot.L':((.14,-.40,fz),(.15,-1,.4)),'foot.R':((-.14,-.42,fz),(-.15,-1,.4)),'hand.R':((-.035,-.31,.80+b),(-1,.4,-.4),(.55,-.62,.42),(.1,.62,.75)),'curl.R':.38+.05*sn(t*2.4),'hand.L':((.150,-.33,.725+b),(1,.4,-.4),(-.85,-.35,.10),(-.1,.2,1)),'curl.L':.30})
elif shot=='B7':   # sandal di pinggir jalan
    G=rumah('besok',isi=0);s=sandal((.62,.06,.045),True);s.location=(.05,8.05,-.068);s.rotation_euler=(0,0,.75);s2=mat('rem',(.012,.012,.013),.95);rg=np.random.default_rng(4)
    for x in(-.10,.42):
        vs=[];fs=[]
        for i in range(60):u=i/59;w=.075;xx=x+.10*u*u;yy=8.6+.0*u;vs+=[V((-3.2+4.6*u,8.62+x+.05*sn(u*3)-w,-.0685)),V((-3.2+4.6*u,8.62+x+.05*sn(u*3)+w,-.0685))];i and fs.append((2*i-2,2*i,2*i+1,2*i-1))
        ob('rem',vs,fs,s2)
    for i in range(40):sph('kr',(rg.uniform(-1.2,1.4),rg.uniform(7.8,8.6),-.064),rg.uniform(.004,.013),mat('krk',(.30,.29,.27),.95),noise=.5,seed=i)
    for i in range(5):o=ob('dn',[V((0,-.03,0)),V((.016,0,.004)),V((0,.035,.008)),V((-.016,0,.004))],[(0,1,2,3)],mat('dnk',(.42,.22,.04),.8));o.location=(rg.uniform(-.7,.7),rg.uniform(7.75,8.5),-.062);o.rotation_euler=(0,0,rg.uniform(0,6))
    cam((-.42,7.32,.62),(.10,8.16,-.02),36,1.05,3.2)
    def upd(t):pass
elif shot=='C1':   # kembali; layar remote mati
    G=rumah('malam',jam=(18,55));P=Pov(.30,-1.35,layar='09:00');z=P.E.z;P.kam((-.030,-.60,z-.235),29,.42,5.6);light('AREA',(.75,-1.5,1.9),(.3,-1.0,1.3),5,.4,(1,.88,.70))
    def upd(t):
        v=ez(t/.55);mn=int(18*60+55+845*(1-v))%1440;of=t>TK1 and not(TK1+.12<t<TK1+.20 or TK1+.34<t<TK1+.38);pk=sum(math.exp(-((t-TK1-.95-.26*i)/.05)**2) for i in range(3));sh=.012*pk;w=V((-.045,-.30,z-.265))+V((.010*sn(t*47)*pk*.3,0,.003*sn(t*2.1)+sh));P.r.tekan('mundur',max(1-ez((t-.5)/.1),0));kp=max(ez((t-TK1-.45-.2*i)/.05)*(1-ez((t-TK1-.53-.2*i)/.05)) for i in range(2));P.r.tekan('play',kp);gm=max(1-ez((t-.5)/.1),0);pi_=ez((t-.8)/.35);P.pose((w,(.90,-.36,.30-.10*pk),(-.05,.62,.78)),jp=(('mundur',gm),('mundur^',(1-gm)*(1-pi_)),('play^',pi_*(1-kp)),('play',pi_*kp)))
        S.camera.data.dof.focus_distance=(P.r.e.matrix_world.translation-S.camera.location).length
        P.r.layar(f'{mn//60:02d}:{mn%60:02d}','BESOK' if v<.7 else 'HARI INI',0. if of else 1.,1);bsdf(P.r.led).inputs['Emission Strength'].default_value=0 if of else 3
elif shot in('C3','C4','F3'):   # teman datang / tiga pilihan
    G=rumah('malam',jam=(18,55),pintu=2.0);T_=teman(0);mt=motor((-.42,6.75,-.05),.10,kd=False);T_.o.location=mt.location;T_.o.rotation_euler=mt.rotation_euler;light('AREA',(-1.4,4.9,2.4),(-.4,6.6,1.1),46,.9,(1,.80,.54));sl=light('SPOT',(-.36,6.1,.98),(-.35,2.5,.2),60,.1,(1,.94,.80));sl.data.spot_size=.9
    if shot in('C3','F3'):cam((-.46,1.55,1.50),(-.47,6.7,1.22),46,None)
    else:P=Pov(-.26,-1.55);z=P.E.z;P.kam((.0,-1.7,z-.16),24);light('AREA',(.75,-1.7,1.9),(.2,-1.2,1.2),4,.4,(1,.88,.70))
    ML=mulut(('T1',.62)) if shot in('C3','F3') else (lambda t:0)
    def upd(t):
        w=ez(t/.25)*(1-ez((t-1.75)/.4)) if shot in('C3','F3') else ez((t-3.0)/.25)*(1-ez((t-4.4)/.4));s=sn(t*10.5);nd=hal(3,t,.5);dudukmotor(T_,spine=(.05+.02*nd,.05*w*s*.3,.05*w),neck=(.0,0,.04*nd),head=(-.02+.03*nd-.05*ML(t),.06*w,.06*nd),jaw=.03+.6*ML(t),senyum=1.1*(1-.4*ML(t)),naik=.7,lid=kedip(1.4,t),**({'hand.R':((-.30-.05*s*w,-.24,1.30+.22*w),(-1,.2,-.6),(-.10-.30*s,-.15,1),(.05,-1,0)),'curl.R':.12} if w>.02 else {}))
        G['jam'](18,55 if shot in('C3','F3') or t<4.5 else 56,(30 if shot in('C3','F3') else (57+t)%60 if t<3 else t-3))
        if shot=='C4':q_=ez((t-TK2-.1)/.45);P.pose((V((-.050,-.33,z-.300+.003*sn(t*2))).lerp(V((-.075,-.33,z-.262+.003*sn(t*2))),q_),(.88,-.42,.30),(-.05,.55,.85)));ny=t>TK2 and (t>TK2+.4 or int((t-TK2)*16)%2==0);P.r.layar('PART 2?','',1. if ny else 0.,1);P.r.t.data.size=.0088;bsdf(P.r.led).inputs['Emission Strength'].default_value=3 if ny else 0
    if shot=='F3':   # temen: lambai, manggil, ngajak pakai tangan, pegang setang, lihat jalan, balik lihat kamu (48 gambar/detik)
        def upd(t):
            t=t/2;m=ML(t);lb=ez((t+.05)/.25)*(1-ez((t-1.45)/.40));aj=ez((t-1.55)/.40)*(1-ez((t-3.05)/.45));tl=ez((t-3.25)/.40)*(1-ez((t-4.05)/.40));s=sn(t*10.5);g_=sn((t-1.55)*8.2);nd=hal(3,t,.5);ak=lb+aj;w=min(1,ak);q=aj/max(ak,1e-4);mix=lambda x,y:tuple(V(x).lerp(V(y),q));ag=max(0,sn((t-1.55)*8.2))*aj
            kw={'hand.R':(mix((-.30-.05*s*lb,-.24,1.30+.22*lb),(-.27,-.40,1.44+.035*g_)),(-1,.2,-.6),mix((-.10-.30*s,-.15,1),(-.10,-1,.18+.62*g_)),mix((.05,-1,0),(.05,-.25,-1))),'curl.R':.12+.22*aj*(.5-.5*g_)} if w>.02 else {}
            dudukmotor(T_,spine=(.05+.02*nd+.03*aj,.05*lb*s*.3,.05*w-.10*tl),neck=(.05*ag,0,.04*nd-.22*tl),head=(-.02+.03*nd-.05*m+.10*ag,.06*w,.06*nd-.36*tl),jaw=.03+.6*m,senyum=1.1*(1-.4*m),naik=.7+.3*aj,look=(-.25*tl,0),lid=max(kedip(1.4,t),kedip(3.2,t)),**kw);G['jam'](18,55,(30+t)%60)
elif shot in('G1','G2','G3','G4'):   # uji genggaman
    G=rumah('sore');P=Pov(.35,-1.5);z=P.E.z;jn={'G1':'pause','G2':'cepat','G3':'volk^','G4':'mundur'}[shot];P.pose((V((-.045,-.30,z-.265)),(.90,-.36,.30),(-.05,.62,.78)),jp=((jn,1),))
    if shot in('G1','G2'):P.kam((-.030,-.60,z-.235),29)
    else:c_=P.r.e.matrix_world.translation;cam(c_+(V((-.40,.10,.10)) if shot=='G3' else V((.05,.35,-.25))),c_,42,None);light('AREA',c_+V((-.5,.4,.5)),c_,6,.4)
    def upd(t):pass
elif shot=='GS':
    import time;h=kamu();r=Remote();rg=np.random.default_rng(int(os.environ['BENIH']));t0=time.time();B=[];c0=None
    while time.time()-t0<62:
        v=np.array([rg.uniform(.1,.9),rg.uniform(.0,.030),rg.uniform(-.045,.012),rg.uniform(.010,.019)]) if c0 is None or len(B)<10 else np.array(min(B,key=lambda q:q[0])[1])+rg.normal(size=4)*np.array([.10,.004,.005,.0015]);v[3]=max(.0105,v[3])
        g=Genggaman(h,r,miring=float(v[0]),geser=[float(x) for x in v[1:]],cari=1);B.append((g.C,list(v)));c0=1
    B.sort(key=lambda q:q[0]);print('HASIL',len(B),[(round(c,3),[round(float(x),4) for x in v]) for c,v in B[:3]],flush=True);os._exit(0)
elif shot=='G5':   # uji kuku
    G=rumah('sore');P=Pov(.35,-1.5);z=P.E.z;P.pose((V((-.045,-.30,z-.265)),(.90,-.36,.30),(-.05,.62,.78)),((.06,-.34,z-.20),(-.5,-.8,.3),(-.1,.1,-1)),jp=(('cepat',1),),**{'curl.L':.2});P.kam((.0,-.60,z-.235),40)
    def upd(t):pass
elif shot=='D1':   # pulang: masuk lewat teras sambil pegang remote
    N1['full']=1;G=rumah('sore',jam=(17,8),pintu=.15);P=Pov(-.5,5.6,yaw=0,layar='17:08');z=P.E.z;light('AREA',(.6,.2,2.4),(-.3,-.6,.6),30,1.2,(1,.92,.80))
    def upd(t):
        u=min(1,t/3.2);y=5.55-2.35*ez(u*.92+.04);b=.012*abs(sn(t*4.6));P.h.o.location=(-.5+.012*sn(t*4.6),y,b);up();G['pintu'].rotation_euler.z=PZ_(ez((t-.95)/1.1))
        P.pose((V((-.055,-.33,z-.285+.006*sn(t*9.2))),(.88,-.42,.30),(-.05,.55,.85)));P.kam((.02+.02*sn(t*1.7),-1.7,z-.13),24);P.r.layar('17:08','HARI INI')
    r0_=G['pintu'].rotation_euler.z;PZ_=lambda k:r0_*(1-k)+(r0_/.15*2.0)*k
elif shot=='D2':   # Mamah pamit ke warung
    G=rumah('malam',jam=(18,50),pintu=2.0);I=ibu();cam((.12,-1.45,1.52),(-.22,2.4,1.16),27,None);light('AREA',(-.1,.1,2.4),(-.45,1.4,1.2),22,.9,(1,.90,.76));dp=emp();box('dpt',(0,0,0),(.17,.035,.10),mat('dpk',(.42,.05,.10),.35,coat=.4),.012,par=dp);box('dpr',(0,-.019,.028),(.15,.003,.006),mat('dpz',(.72,.5,.2),.25,metal=1),.001,par=dp);MV.append(dp)
    def upd(t):
        k=ez((t-1.55)/.65);w=max(0,t-1.95);d=min(3.9,.55*w*w if w<.8 else .352+.88*(w-.8));I.o.location=(-.48+.012*sn(w*6.5)*(w>0),1.45+d,.010*abs(sn(w*6.5))*(w>0));I.o.rotation_euler=(0,0,.18-k*(pi+.18));wv=ez((t-.15)/.3)*(1-ez((t-1.45)/.35));s=sn(t*10)
        diri(I,spine=(.03,.03*wv*s*.3,.03*sn(w*6.5)*(w>0)),neck=(.0,0,.04*s*wv),head=(-.02,.06*wv,.05*wv),jaw=.05+.3*wv*(.5+.5*sn(t*13)),senyum=.7,naik=.5,cemas=-.3,lid=kedip(1.2,t),**{'hand.R':(tuple(V((-.27,-.02+.05*sn(w*6.5),.84)).lerp(V((-.29-.04*s,-.22,1.30)),wv)),(-1,.2,-.6),tuple(V((-.05,-.1,-1)).lerp(V((-.10-.28*s,-.15,1)),wv)),tuple(V((1,0,0)).lerp(V((.05,-1,0)),wv))),'curl.R':.30-.18*wv,'hand.L':((.13,-.24,1.0),(1,.3,-.5),(-.95,-.25,.05),(-.1,.95,.2)),'curl.L':(.4,.6,.65,.7,.75)});up();dp.location=tng_(I,'.L')+I.o.matrix_world.to_3x3()@V((-.03,-.03,.02));dp.rotation_euler=(0,0,I.o.rotation_euler.z+.1)
elif shot=='D3':   # bendera kuning dari dekat
    G=rumah('besok',jam=(9,0));bd=bendera((-1.10,6.32,0),2.25);cam((-.10,8.05,1.62),(-.98,6.0,1.70),40,2.05,2.2);[kursiplastik(x,y,r) for x,y,r in((-2.0,3.9,1.1),(-1.4,3.3,.4))]
    for n,x,y,r in(('tm1',-1.35,4.35,2.6),('tm0',-1.95,4.9,1.9),('tw0',-2.4,3.6,.6)):
        h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);tamu(h,None,1.,len(n)+int(x*3),.06,None,.10,.14,look=(0,-.12),cemas=.9,senyum=-.4,**{'hand.L':((.05,-.21,.90),(1,.4,-.2),(-1,-.1,-.1),(0,1,0)),'hand.R':((-.04,-.23,.92),(-1,.4,-.2),(1,-.1,-.1),(0,1,0))});h in HM and HM.remove(h)
    def upd(t):bd(t+1)
elif shot=='E1':   # kucing jongkok di sofa, ancang-ancang, lalu lompat (nyambung ke A2 gambar 24)
    N1['full']=1;G=rumah('sore');P=Pov(.42,-1.25,layar='17:10');z=P.E.z;kc=kucing();kc.scale=(1.18,)*3;TP=1.02;KM=[]
    for o_ in kc.children:
        if o_.type=='MESH':q=np.empty(len(o_.data.vertices)*3,np.float32);o_.data.vertices.foreach_get('co',q);KM.append((o_,q.reshape(-1,3).copy()))
    def lipat(k,ek):   # k=1 jongkok: kaki depan & belakang turun di bawah badan; ek: ayunan ujung ekor
        s_=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
        for o_,q in KM:
            r=q.copy();x,y_,z_=q.T
            wd=s_((-.115-x)/.05)*(1-s_((z_-.030)/.014))*k;wb=s_((x-.115)/.05)*(1-s_((z_-(-.030+.0))/.03))*k;we=s_((x-.19)/.16)*(1-wb)*(z_>-.02)
            for w,px,pz,an,sk in((wd,-.125,.0,1.45,.62),(wb,.125,-.005,.98,.55)):
                dx,dz=x-px,z_-pz;f=1-(1-sk)*w;A=an*w*(1 if px<0 else -1);A=-A;c_,s1=np.cos(A),np.sin(A);nx=px+(dx*c_+dz*s1)*f;nz_=pz+(-dx*s1+dz*c_)*f;r[:,0]=np.where(w>0,nx,r[:,0]);r[:,2]=np.where(w>0,nz_,r[:,2])
            r[:,1]+=we*ek*.10;o_.data.vertices.foreach_set('co',r.ravel());o_.data.update()
    def upd(t):
        te=t-3.;v=max(0,min(te,TP)/TP);u=.05+.50*v;p0=V((-1.75,.42,.74));p1=V((1.95,.62,.70));q=p0.lerp(p1,u);q.z+=.80*4*u*(1-u)
        m=ez((te+.10)/.36);sd=V((-1.42,.45,DUD+.004*sn(t*2.4)+.006*abs(sn(t*15))*ez((t-1.9)/.3)));kc.location=sd.lerp(q,m) if m<1 else q;gy=.05*sn(t*15)*ez((t-1.9)/.3)*(1-m)
        kc.rotation_euler=(0,(.10-.12*ez((t-1.9)/.4))*(1-m)+(.42-.95*u)*m,pi+.06+gy-.30*(1-m));lipat(1-ez((te+.04)/.30),sn(t*3.4)*(1-m))
        klik=ez((te-TP+.12)/.08);P.r.tekan('pause',klik);w=V((-.050,-.33,z-.27));P.pose((w,(.88,-.42,.30),(-.05,.55,.85)),None,jp=(('pause^',1-klik),('pause',klik)),**{'curl.L':.10})
        k=1-ez((te+.15)/.95);tg=V((.10,-1.7,z-.17)).lerp(V((1.02,-1.7,z-.60)),k);P.kam(tg,24);P.r.layar('17:10','HARI INI',1.)
    DUD=.56
elif shot=='F2':   # kucing berhenti di udara (48 gambar/detik): hah? -> lihat remote -> lambai -> mendekat -> colek pipi -> angkat remote
    N1['full']=1;G=rumah('sore');P=Pov(.42,-1.25,layar='17:10');z=P.E.z;kc=kucing();kc.scale=(1.18,)*3;TP=1.02;u=.05+.50*(1/TP);p0=V((-1.75,.42,.74));p1=V((1.95,.62,.70));q=p0.lerp(p1,u);q.z+=.80*4*u*(1-u);kc.location=q;kc.rotation_euler=(0,.42-.95*u,pi+.06);up();PIPI=kc.matrix_world@V((-.262,.058,.098));KPL=kc.matrix_world@V((-.17,.0,.07));AWAL=V((.42,-1.25,0));AKHIR=V((PIPI.x-.03,PIPI.y-.74,0))
    def upd(t):
        t=t/2;te=t+1.;m=ez((t-2.85)/2.35);jl=(t-2.85)/2.35;bob=.011*abs(sn(jl*pi*4))*(0<jl<1);fi=1.02*m;v0=AWAL-V((KPL.x,KPL.y,0));r0=v0.length;a0=math.atan2(v0.x,-v0.y);ra=r0+(1.02-r0)*m;an_=a0+(fi-a0)*m;P.h.o.location=V((KPL.x+ra*sn(an_),KPL.y-ra*cs(an_),bob));P.h.o.rotation_euler=(0,0,pi+an_*m);up();lt=P.h.o.matrix_basis.inverted()
        klik=1-ez((te-TP-.10)/.12);P.r.tekan('pause',klik);a=ez((te-1.55)/.35);b_=ez((te-2.05)/.30)*(1-ez((te-2.70)/.30));c=ez((te-2.80)/.35)*(1-ez((te-3.95)/.35))
        rk=ez((t-5.45)/.50);sw=V((.004*sn(t*2.1),.0,.005*sn(t*2.7+1)));w=V((-.050,-.33,z-.27))+V((0,0,.055*b_))+sw*m;w=w.lerp(V((-.020,-.36,z-.165)),rk)+V((0,0,.010*sn((t-6.0)*9)*ez((t-6.0)/.2)*(1-ez((t-6.7)/.3))))
        kn=(w,(.88,-.42,.30),(-.05,.55,.85));jp_=(('pause^',1-klik),('pause',klik));
        P.pose(kn,((.035+.050*sn((te-2.8)*11)*c,-.50,z-.46+.345*c),(.05+.35*cs((te-2.8)*11)*c,-.35,1),(-.1,-1,-.1)) if c>.01 else None,jp=jp_,**{'curl.L':.10})
        tg=V((.10,-1.7,z-.17)).lerp(V((.0,-1.7,z-.10)),a);tg=tg.lerp(V((-.03,-1.05,z-.62)),b_);tg+=V((.10*c,0,.0));dk=lt@KPL;dk=dk+V((0,0,-.10));tg=tg.lerp(dk,m);tg=tg.lerp(dk+V((-.02,0,-.10)),rk);P.kam(tg+V((.004*sn(t*1.9),0,.004*sn(t*2.6))),24,roll=.20*a*(1-b_)*(1-.5*c)*(1-.8*m)-.10*c+.07*m*sn((t-4.3)*1.6),d=(.02*a*(1-m),(-.02*a-.10*c)*(1-m),0));P.r.layar('17:10','JEDA',1. if int((te-TP)*3)%2==0 else .0)
elif shot=='F4':   # gorengan lepas dari jepitan, jatuh, waktu dimundurkan, balik ke jari (48 gambar/detik)
    N1['full']=1;G=rumah('sore',jam=(17,40));P=Pov(.55,-.95,layar='17:40');z=P.E.z;bk=bakwan(3);bk.scale=(1.35,)*3;MV.append(bk);JT=Jepit(P.h,bk,(.057,.047,.0225));TA,TC,LM=1.42,4.45,.86;fl=.024
    SF=M.Scale(1.35,4);W0=(V((.075,-.355,z-.30)),V((-.42,-.80,-.42)),V((-.50,.30,-.80)));_h={}
    def tgn(w,fd,pd,t,buka,kn,jp_):P.pose(kn,jp=jp_,kiri=(tuple(w),tuple(fd),tuple(pd)));return JT.pasang(buka)
    def jalur(s):   # letak benda s detik sejak lepas
        X0=_h['X0'];p=X0.translation;T0=math.sqrt(2*(p.z-fl)/9.8);v=.42;hx=V((.03,.62,0))
        if s<=T0:q=p+hx*s+V((0,0,-4.9*s*s))
        else:
            b=s-T0;zz=0;v0=1.15
            for _ in range(2):
                Tb=2*v0/9.8
                if b<Tb:zz=v0*b-4.9*b*b;break
                b-=Tb;v0*=.45
            q=p+hx*T0+hx*.45*min(s-T0,.38)+V((0,0,fl-p.z+zz))
        k=min(1,s/T0);r0=X0.to_quaternion();r1=Euler((0,0,.7)).to_quaternion();return M.Translation(q)@(M.Rotation(6.283*k,4,V((1,.3,0)).normalized())@r0.slerp(r1,ez(k)).to_matrix().to_4x4())
    def upd(t):
        t=t/2;kl=ez((t-TC+.06)/.07)*(1-ez((t-TC-.35)/.1));P.r.tekan('mundur',kl);jp_=(('mundur^',1-kl),('mundur',kl));an=ez((t-3.00)/.60)*(1-ez((t-5.45)/.6));w=V((-.150,-.24,z-.50)).lerp(V((-.206,-.30,z-.385)),an)+V((.003*sn(t*1.9),0,.004*sn(t*2.5)));kn=(w,(.86,-.45,.28),(-.05,.62,.78))
        if not _h:_h['X0']=tgn(*W0,0,0,kn,jp_).copy()
        s=max(0,t-TA) if t<TC+.08 else LM*(1-ez((t-TC-.08)/.80)) ;s=min(s,LM);lepas=t>TA and t<TC+.88
        bk_=ez((t-TA+.03)/.09)*(1-ez((t-TC-.70)/.17));nk=ez((t-.10)/.95)*(1-0) if t<TA else 1;mk=ez((t-5.45)/.75)
        kj=ez((t-TA-.10)/.16)*(1-ez((t-TA-.75)/.45));w0,fd,pd=W0;wl=w0+V((.05,.07,-.11))*(1-nk)+V((-.01,-.05,-.13))*kj+V((.004*sn(t*2.2),0,.004*sn(t*3.)))*(ez((t-TA-.2)/.3)*(1-ez((t-TC)/.3)))+V((-.035,.055,.105+.008*sn((t-6.1)*8)*ez((t-6.1)/.2)))*mk
        X=tgn(wl,fd+V((0,0,-.25))*kj,pd,t,bk_,kn,jp_);X=X if not lepas else jalur(s);bk.matrix_world=X@SF
        lh=ez((t-TA-.08)/.32)*(1-ez((t-TC-.10)/.70));tg=V((.015,-.60,z-.52)).lerp(V((.02,-.58,z-.76)),lh*(1-.45*an)).lerp(V((.02,-.62,z-.36)),mk);P.kam(tg+V((.004*sn(t*1.7),0,.004*sn(t*2.3))),25,roll=.04*sn(t*.9));P.r.layar('17:39' if TC<t<TC+.9 else '17:40','MUNDUR' if TC<t<TC+.95 else 'HARI INI')
elif shot in('H1','H2'):sys.exit()
elif shot in('H3','H4'):   # di depan pintu, tempat temen nanti manggil. H3: masih BESOK, pelayat & bendera kuning, pencet mundur. H4: sudut sama, HARI INI, kosong, lalu menoleh ke dalam rumah (48 gambar/detik)
    N1['full']=1;bs=shot=='H3';TM_=1.05;g=[]
    if bs:
        G=rumah('besok',jam=(9,0),pintu=2.0);bd=bendera((-1.05,6.25,0),2.25);kp=pattern(mat('tkr',(.4,.1,.08),.98,sheen=.4),(.10,.28,.24),(.72,.62,.40),2.6);box('tkr',(-.30,-.20,.008),(3.6,3.7,.016),kp,.006)
        for n,x,y,r in(('tm1',-1.04,.85,1.9),('tw0',-1.30,1.45,1.3),('tm0',.50,1.0,-1.9),('tw1',.95,1.55,-1.2),('pakrt',-.05,3.7,-2.7)):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);g.append((h,x))
    else:G=rumah('malam',jam=(18,55),pintu=2.0);light('AREA',(-.3,-.6,2.6),(-.3,-1.2,.4),38,.9,(1,.80,.52))
    P=Pov(-.26,-1.55,layar='09:00' if bs else '18:55');z=P.E.z;light('AREA',(.75,-1.7,1.9),(.2,-1.2,1.2),6,.4,(1,.93,.84) if bs else (1,.86,.66))
    def upd(t):
        t=t/2;sw=V((.004*sn(t*2.1),0,.005*sn(t*2.6)))
        if bs:
            k=ez((t-TM_+.07)/.08);an=ez((t-.05)/.55);w=V((-.060,-.31,z-.34)).lerp(V((-.050,-.33,z-.265)),an);P.r.tekan('mundur',k);P.pose((w,(.88,-.42,.30),(-.05,.55,.85)),jp=(('mundur^',1-k),('mundur',k)));P.kam((.0,-1.7,z-.20),24);v=ez((t-TM_)/.8);mn=int(18*60+55+845*(1-v))%1440;P.r.layar(f'{mn//60:02d}:{mn%60:02d}','BESOK' if t<TM_ else 'MUNDUR');bd(t+1)
            for i,(h,x) in enumerate(g):tamu(h,None,t,i*3+2,.07,None,.12,.15,look=(0,-.12),cemas=.9,senyum=-.4,**{'hand.L':((.05,-.21,.90),(1,.4,-.2),(-1,-.1,-.1),(0,1,0)),'hand.R':((-.04,-.23,.92),(-1,.4,-.2),(1,-.1,-.1),(0,1,0))})
        else:
            k=1-ez((t-.10)/.15);tr=ez((t-.95)/.7);P.r.tekan('mundur',k);w=V((-.050,-.33,z-.265)).lerp(V((-.070,-.31,z-.35)),tr)+sw*ez(t/.4);P.h.o.rotation_euler=(0,0,pi+.62*ez((t-1.05)/1.15)-.95*ez((t-2.45)/1.35)+.33*ez((t-3.85)/.75));P.pose((w,(.88,-.42,.30),(-.05,.55,.85)),jp=(('mundur^',1-k),('mundur',k)));P.kam((0,-1.7,z-.20),24,roll=.02*sn(t*1.4));P.r.layar('18:55','HARI INI')
