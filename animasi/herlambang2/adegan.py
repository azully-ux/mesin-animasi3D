exec(compile(open(RD+'kota.py').read(),'kota','exec'))
"""Adegan Herlambang Part 2-4. T* = teaser (hitam putih, cuma permen yang biru)."""
def polos():pass
if shot.startswith('PG_'):
    panggang(shot[3:]);sys.exit()
elif shot in('LAP','LAP2'):
    G=lapangan();B=barisan()
    def upd(t):
        berkibar(G['F'],t)
        if shot=='LAP':cam((0,-12.5,5.2),(0,6,1.0),26,None)
        else:cam((.4,8.4,2.6),(0,-3,1.0),26,None)
elif shot=='T1':   # lapangan dari atas: ratusan murid diam
    G=lapangan();B=barisan()
    def upd(t):
        berkibar(G['F'],t);q=t/2.6;cam(V((0,-13.2,7.4)).lerp(V((0,-11.6,6.2)),q),V((0,1.0,.4)).lerp(V((0,2.4,.7)),q),30,None);S.camera.data.dof.use_dof=False
elif shot=='T2':   # mikrofon tergeletak, masih nyala
    G=lapangan(0);B=barisan(y0=3.4,ny=4,nx=4);M=mik();M.location=(.02,4.62,.027);kabel([V((.02,4.62,.02))+V(p) for p in((-.030,.0,.0),(-.09,.005,-.004),(-.22,.10,-.008),(-.45,.02,-.008),(-.62,.30,-.008),(-1.1,.25,-.008),(-1.5,.6,-.008))]);led=sph('ld',(0,0,0),.0022,NS('ledm',(.2,1,.35),6))
    def upd(t):
        a=.10*sn(t*2.6)*math.exp(-1.2*t);M.rotation_euler=(a,pi/2,.42);M.location=(.02+.006*a,4.62,.0265);up();led.location=M.matrix_world@V((0,-.0175,.052));q=t/1.6;cam(V((.40,4.90,.10)).lerp(V((.35,4.87,.088)),q),V((.085,4.62,.050)),52,.40,5.)
elif shot=='T3':   # HP baru jatuh, layar retak
    G=lapangan(0);B=barisan(y0=3.4,ny=3,nx=3);H,L,K=hape();TI=.62;db=pecahan()
    def upd(t):
        im=t-TI;g=4.9;K.hide_render=im<0;C0=V((0,4.6,.012))
        if im<0:H.location=C0+V((.05*im,.08*im,-1.15*im*(1-im*1.0)*1.0));H.rotation_euler=(-1.5*im,2.1*im,.5+1.2*im)
        else:h=.55*im-g*im*im;b=im<.55/g;H.location=C0+V((.10*min(im,.35),-.05*min(im,.35),max(0,h)));H.rotation_euler=(.35*max(0,h)*9*(1 if b else 0),-.25*max(0,h)*8,.5+.7*min(im,.22))
        db(im,C0);s=math.exp(-9*max(0,im))*(im>0);cam((.05,4.20,.44+.006*s*sn(t*90)),(.005,4.60,.03),50,.55,4.)
elif shot=='T4':   # permen biru menggelinding; satu-satunya warna
    G=lapangan(0);B=barisan(y0=3.4,ny=3,nx=3);P=emp();kristal((0,0,-.010),7,.0165,2,.013,par=P);bsdf(KRM()).inputs['Emission Strength'].default_value=.10
    light('POINT',(.0,4.4,.10),(0,0,0),.12,.02,(.15,.45,1))
    def upd(t):
        u=min(1,t/1.45);e=1-(1-u)**2.2;x=-.42+.44*e;P.location=(x,4.62-.10*e,.020+.006*abs(sn(9*e*pi/2))*(1-e));P.rotation_euler=(.4,(x+.42)/.020*.55,.3+.5*e);cam((.09,4.27,.070),(.0,4.56,.030),58,.27,3.2)
elif shot=='T5':   # borgol nutup, mukanya nggak kelihatan
    G=lapangan(0);K=taruhs(kepsek(),0,5.0,pi);K.o.location.z=getattr(K,'sol',0)+.0;B=barisan(y0=8.2,ny=2,nx=4,lorong=.35);g1,h1=borgol();g2,h2=borgol();rnt_=rantai(5);TK=.66
    def pasang(g,q):
        a=K.o.matrix_world@K.pm['lowerarm01'+q].translation;b=K.o.matrix_world@K.pm['wrist'+q].translation;d=(b-a).normalized();g.location=b+d*.020;g.scale=(1.06,)*3;g.rotation_euler=d.to_track_quat('Z','Y').to_euler();return g
    def upd(t):
        im=t-TK;s=math.exp(-10*max(0,im))*(im>0);y=.012*s*sn(t*70)
        diri(K,spine=(.05,0,0),neck=(.05,0,0),head=(.2,0,0),**{'hand.L':((.075+.012*sn(t*2)*(im<0),.205+y,.985),(1,.7,-.1),(-.35,.05,-1),(0,1,0)),'hand.R':((-.075,.205-y,.965),(-1,.7,-.1),(.35,.05,-1),(0,1,0)),'curl.L':.55,'curl.R':.5});up();pasang(g1,'.L');pasang(g2,'.R');h1.rotation_euler=(0,0,0);o=1-ez((t-TK+.10)/.10);h2.rotation_euler=(0,0,-1.75*o);up();w_=(g2.location-g1.location).normalized();rnt_(g1.location+w_*.040,g2.location-w_*.040)
        cam(V((.16,3.92,1.12)).lerp(V((.13,4.02,1.10)),t/1.4),(0,4.80,.985),56,.80,3.5)
elif shot=='T6':   # penghapus melayang pelan di lorong
    G=lapangan();B=barisan(y0=3.4,ny=9,nx=4);P=penghapus();r=np.random.default_rng(3);kp=mat('kpd',(.93,.93,.90),.9);D=[(sph('db_',(0,0,-5),.0014,kp,noise=.3,seed=i),r.uniform(0,1),V((r.normal()*.03,r.normal()*.03,r.normal()*.03)),r.uniform(.5,1.6)) for i in range(190)]
    pos=lambda u:V((.10-.16*u,-3.9+2.3*u,1.42+.22*u-.10*u*u))
    def upd(t):
        u=t/1.4;P.location=pos(u);P.rotation_euler=(.5+1.9*u,.3+.8*u,1.1+.9*u)
        for o,a,v,s in D:
            b=u-a*.55
            if b<-.3:o.location=(0,0,-5);continue
            q=pos(b);w=(u-b);o.location=q+v*(.4+3*w)+V((0,0,-.10*w*w));o.scale=(s,s,s)
        cam(pos(u)+V((.44,-.52,.10-.05*u)),pos(u)+V((-.04,.10,.0)),44,.66,3.2)
elif shot=='T7':   # satu tangan ngambil topi
    lab(.05);T=topimeja((0,.32,.886),.25);H=taruhs(herlambang(1,0),.03,.64,0);light('AREA',(-.9,-.5,1.9),(0,.32,.95),44,.5,(1,.95,.88));light('AREA',(.8,.9,1.5),(0,0,.95),20,.4,(.7,.8,1))
    def upd(t):
        a=ez((t-.35)/.55);c=ez((t-.85)/.18);n=ez((t-1.05)/.85);n=n*n;L=V((-.02,-.02,.42))*n;T.location=V((0,.32,.886))+L;T.rotation_euler=(-.35*n,.10*n,.25);up()
        w=T.location+V((-.172,-.045,.088));m=H.o.matrix_world.inverted();p=V((-.44,.34,1.16)).lerp(w,a);diri(H,spine=(.34,0,-.04),**{'hand.R':(tuple(m@p),(-1,.5,-.2),(1,.12,-.42),(-.35,-.30,-1)),'curl.R':(.20+.25*c,.12+.28*c,.14+.30*c,.16+.32*c,.2+.34*c),'hand.L':((.30,.10,1.0),(1,.4,-.2),(0,-.1,-1),(-1,0,0))});cam((.06,-.70,1.04),(-.085,.32,.93+.09*n),56,1.0,3.)
elif shot[0] in 'MSV' and shot[1].isdigit():
    exec(compile(open(RD+'bantu2.py').read(),'bantu2','exec'));_tr=teras;teras=lambda *q:(_tr(*q),teras_hidup())[0];exec(compile(open(RD+{'M':'adegan2.py','S':'adegan3.py','V':'adegan4.py'}[shot[0]]).read(),shot,'exec'))
if HIDUP:
    _kt=upd;_t0=sum(map(ord,shot))*1.37%23
    def upd(t):
        _kt(t);[f(t+_t0) for f in HIDUP]
