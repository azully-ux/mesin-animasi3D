"""Salah Mah: minimarket (kaca depan menghadap jalan kota), ruang kelas, kasir, muka berganti ekspresi.
Koordinat lokal: u kanan layar, v menjauh dari kamera, z dari lantai. rz=0 menghadap kamera, +pi/2 menghadap kanan layar."""
MK=RD+'muka/'
MUKA.update({1:('asing_kaget.png',.2207,(0,-.024)),3:('temen_datar.png',.2127,(0,-.024)),4:('kamu_datar.png',.2092,(-.002,-.022)),6:('ibu_lirik.png',.1825,(0,-.018)),5:('tutup_senyum.png',.2209,(0,-.0385)),7:('kasir_datar.png',.312,(0,-.012))})
_tempel=tempel
def tempel(h,k,k2=None,sk=1.):
    o=_tempel(h,k,k2,sk);dp=MUKA[k][0].split('_')[0];nd=[n for m in h.body.data.materials if m and m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and os.path.basename(n.image.filepath).startswith(dp+'_')]
    def eks(e):
        im=bpy.data.images.load(MK+f'{dp}_{e}.png',check_existing=True)
        for n in nd:
            if n.image!=im:n.image=im
    h.eks=eks;return o
TP=dict(o=V((0,0,0)),r=0.)
def Wd(u,v,z=0):c,s=cs(TP['r']),sn(TP['r']);return V((u*c-v*s,u*s+v*c,z))
def W(u,v,z=0):return TP['o']+Wd(u,v,z)
def Wi(p):d=V(p)-TP['o'];c,s=cs(TP['r']),sn(TP['r']);return V((d.x*c+d.y*s,-d.x*s+d.y*c,d.z))
def kam(a,b,l):cam(tuple(W(*a)),tuple(W(*b)),l)
def taruh(h,u,v,rz,z=0):h.o.location=W(u,v,z);h.o.rotation_euler=(0,0,rz+TP['r']);h.uv=(u,v,rz)
def _kl(h,d):r=h.uv[2]+TP['r'];c,s=cs(-r),sn(-r);return V((c*d.x-s*d.y,s*d.x+c*d.y,d.z))
def kelokal(h,G):return _kl(h,W(*G)-W(h.uv[0],h.uv[1]))
def arahlokal(h,G):return _kl(h,Wd(*G))
def lk(u,v,z=0,rz=0):return emp(W(u,v,z),rz+TP['r'])
def titik(h,b,d=(0,0,0)):up();return Wi((h.o.matrix_world@h.pm[b]).translation)+V(d)
def raih(h,p,q,G,f,n,k=1.,cr=.25,pj=.09,siku=None):   # telapak ke titik G; f arah jari, n arah telapak
    s=1 if q=='.L' else -1;f_=arahlokal(h,f).normalized();n_=arahlokal(h,n).normalized();v=kelokal(h,G)-f_*pj-n_*.02
    p['hand'+q]=lp(p['hand'+q],(v,siku or (s*.8,.5,-.8),f_,n_),k);p['curl'+q]=(cr if k>.5 else p['curl'+q]) if isinstance(cr,tuple) else lp(p['curl'+q],cr,k);return p
def kepal(h,q):up();g=lambda n:(h.o.matrix_world@h.pm[n+q]).translation;return (g('finger2-1')+g('finger5-1')+g('finger3-3')+g('finger4-3'))/4
def eksp(h,t,L_):
    e=L_[0][1]
    for a_,b_ in L_:
        if t>=a_-1e-6:e=b_
    h.eks(e)
def ringkas(e,nm):   # semua anak e jadi satu mesh ringan
    o=satukan(e.children_recursive,nm);buangpohon(e);o.location=(0,0,0);return o
# ---------- tokoh ----------
def kasir(tas=0):
    X=[('head/head-oval',.5),('head/head-scale-horiz-decr',.15),('chin/chin-triangle',.25),('neck/neck-double-decr',1.),('head/head-age-decr',.15)];Tokoh.cv=.90;Tokoh.lgn=1.05
    h=Tokoh('ksr',female=True,age='young',skin=KL_,shirt=(.03,.2,.6),pants=(.05,.05,.06),hair=None,sleeve=.4,extra=X,weight=-.30);buang(h,'baju','celana','bulu');h.cm0=h.nk0=0;h.u=0
    dasar(h,'young_lightskinned_female_diffuse3',(1.08,.93,.80),'eyebrow011',(.42,.33,.28),'eyelashes02')
    b='clothes/female_casualsuit01/female_casualsuit01';m=kain_('ksr_baju',b,rough=.75,sheen=.15)
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE' and 'diffuse' in n.image.filepath:n.image=bpy.data.images.load(RD+'seragam.png',check_existing=True)
    o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o;nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.14 and abs(p.x)<.075 and p.y<nk.y);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.003;d.offset=1
    o,dl=pakai(h,'sepatu','clothes/shoes04/shoes04',kain_('ksr_spt','clothes/shoes04/shoes04',(.95,.95,.95),rough=.5,sheen=0),sub=1);buangtubuh(h,dl,lambda p:p.z>.14)
    pakai(h,'ramb','hair/long01/long01',helai_('ksr_ramb','hair/long01/long01_diffuse.png',(.42,.34,.32),.36),sub=1);HM.append(h);tempel(h,7);return h
def tamubapak():h=bapak(0);h.o.name='bpk';return h
def bapaksalim():
    h=bapak(0);return h
def mamah():h=ibu();tempel(h,6);return h
def guru():
    h=pria('gru',[('head/head-round',.4)],.15,.25,(.62,.45,.345),'short01','male_casualsuit03',(.98,.42,.05),(.10,.16,.42));tempel(h,3);return h
def pegangsapu(h,sp,d,L_=.80,q='.R'):   # d: arah dari kepalan ke ujung ijuk (u,v,z)
    a=kepal(h,q);d=Wd(*d).normalized();sp.rotation_mode='QUATERNION';sp.rotation_quaternion=(-d).to_track_quat('Z','Y');sp.location=a+d*L_
BW=[(.95,.10,.12),(1,.72,.04),(.06,.66,.36),(.98,.34,.60),(.10,.36,.92),(1,.42,.05),(.52,.18,.80)]
def bendera(e,x0,x1,y,z,n,s=.13,lk_=.12):   # umbul-umbul segitiga
    def z_(q):return z-lk_*4*q*(1-q)
    for i in range(n):
        q=(i+.5)/n;x=x0+(x1-x0)*q;a=math.atan(-lk_*4*(1-2*q)/(x1-x0));w=min(s,.42*(x1-x0)/n);me=bpy.data.meshes.new('bdr');me.from_pydata([(-w,0,0),(w,0,0),(0,0,-w*2.1)],[],[(0,1,2)]);o=bpy.data.objects.new('bdr',me);S.collection.objects.link(o);me.materials.append(mat('bdr%d'%(i%7),BW[i%7],.6,emit=.12));o.location=(x,y,z_(q));o.rotation_euler=(0,a,0);o.parent=e
    for i in range(n):
        a,b=i/n,(i+1)/n;xa,xb=x0+(x1-x0)*a,x0+(x1-x0)*b;box('tl',((xa+xb)/2,y,(z_(a)+z_(b))/2),(math.hypot(xb-xa,z_(b)-z_(a)),.006,.010),mat('tlb',(.95,.95,.92),.7),0,rot=(0,-math.atan2(z_(b)-z_(a),xb-xa),0),par=e)
def warnai(k=1.45):   # benda (bukan orang) lebih jreng
    import colorsys as cs_
    orang=set()
    for h in HM:
        for o in [h.o]+list(h.o.children_recursive):
            if o.type=='MESH':orang|={m.name for m in o.data.materials if m}
    def f(c):
        H_,s_,v=cs_.rgb_to_hsv(*[max(0,min(1,x)) for x in c[:3]]);s_=s_ if s_<.06 else min(1,s_*k);return(*cs_.hsv_to_rgb(H_,s_,min(1,v*1.06)),1)
    for m in bpy.data.materials:
        if m.name in orang or not m.use_nodes or m.name.startswith(('kayu','mu','ksr','kul','kpl')):continue
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED':q=n.inputs['Base Color'];q.default_value=f(q.default_value) if not q.is_linked else q.default_value
            if n.type=='VALTORGB':
                for e in n.color_ramp.elements:e.color=f(e.color)
            if n.type=='MIX' and n.data_type=='RGBA':
                for q in n.inputs:
                    if q.type=='RGBA' and not q.is_linked:q.default_value=f(q.default_value)
# ---------- minimarket ----------
WBR=[(.92,.06,.06),(1,.70,.03),(.04,.36,.90),(.08,.68,.20),(.98,.40,.62),(.55,.14,.80),(1,.38,.03),(.04,.72,.70)]
WR[:]=[(1,.62,.16),(.16,.74,.68),(1,.38,.34),(.52,.80,.22),(1,.84,.30),(.62,.42,.92)]
def isirak(e,w,zs,sd=0,y=-.10,dp=.16):   # barang berjajar di tiap papan
    R=random.Random(sd)
    for z,hm in zs:
        x=-w/2+.03
        while x<w/2-.08:
            q=R.randrange(8);n=R.randrange(2,5);b=R.uniform(.075,.13);t_=hm*R.uniform(.62,.92);bt=R.random()<.35;m=mat('mbr%d'%q,WBR[q],.42,coat=.25);m2=mat('mbl_%d'%((q+3)%8),WBR[(q+3)%8],.5)
            for i in range(n):
                if x+b>w/2-.02:break
                if bt:cyl('bt',(x+b/2,y,z+t_*.42),b*.42,t_*.84,m,bev=0,N=12,par=e);cyl('bt2',(x+b/2,y,z+t_*.92),b*.20,t_*.16,m2,bev=0,N=10,par=e);cyl('bl',(x+b/2,y,z+t_*.42),b*.43,t_*.32,m2,bev=0,N=12,par=e)
                else:box('br',(x+b/2,y,z+t_/2),(b*.92,dp,t_),m,0,par=e);box('bl',(x+b/2,y-dp/2-.001,z+t_*.55),(b*.70,.003,t_*.36),m2,0,par=e)
                x+=b
            x+=.012
def rak(u,v,rz,w,h,n,sd=0,d=.36):
    e=emp();pt=mat('rkp',(.88,.88,.86),.5);bi=mat('mmb',(.04,.18,.60),.4,coat=.3);mr=mat('mmm',(.80,.05,.04),.4,coat=.4);kn=mat('mmk',(1,.68,.03),.4,coat=.3);box('bl',(0,d/2,h/2),(w,.03,h),pt,0,par=e);[box('sm',(s*w/2,0,h/2),(.03,d,h),pt,0,par=e) for s in(-1,1)];hz=(h-.10)/n
    for i in range(n):z=.10+hz*i;box('pp',(0,0,z),(w,d,.025),pt,0,par=e);box('hg',(0,-d/2-.004,z),(w,.012,.045),kn if i%2 else mr,0,par=e);[box('kt',(-w/2+.18+.33*j,-d/2-.012,z),(.10,.004,.036),mat('ktp_',(.95,.95,.93),.6),0,par=e) for j in range(int(w/.33))]
    box('ats',(0,-.02,h+.05),(w+.02,d+.04,.13),bi,0,par=e);isirak(e,w-.06,[(.115+hz*i,hz-.05) for i in range(n)],sd,-d/2+.12);o=ringkas(e,'rak');o.location=W(u,v);o.rotation_euler=(0,0,rz+TP['r']);return o
def toko(lalu=(),jam=(16,40),dekat=1,sore=0):
    """toko di sisi +x jalan salahojol; kaca di v=2.2, kamera di dalam melihat ke jalan"""
    global minimarket
    minimarket=lambda e:None;jalans([('mart',0,1)],-22,22,sd=5,matahari=(6,-4,7),orang=1,lalu=lalu);TP['o']=V((6.9,0,.10));TP['r']=pi/2
    pt=mat('mmp',(.92,.92,.90),.5);mr=mat('mmm',(.80,.05,.04),.4,coat=.4);kn=mat('mmk',(1,.68,.03),.4,coat=.3);bi=mat('mmb',(.04,.18,.60),.4,coat=.3);e=lk(0,0)
    box('lt',(0,-1.2,-.03),(8.2,7.2,.06),tile('mml',(.98,.80,.42),(.97,.90,.72),(.95,.95,.90),.25,.45),0,par=e);box('pf',(0,-1.2,3.03),(8.2,7.2,.06),mat('pfn2',(.45,.86,.84),.9,emit=.38),0,par=e);box('ats',(0,2.6,3.45),(8.4,1.0,.9),kn,0,par=e)
    for s in(-1,1):box('dd',(s*4.12,-1.2,1.5),(.12,7.2,3.1),mat('ddm',(.98,.45,.50),.8),0,par=e)
    box('ls',(0,2.25,2.80),(8.2,.16,.42),kn,0,par=e);box('ls',(0,2.16,2.66),(8.2,.03,.10),mr,0,par=e);box('ls',(0,2.16,2.95),(8.2,.03,.09),bi,0,par=e)
    kc=kaca('mmkc',(.85,.96,1),.07)
    for x in(-4.05,-3.0,-1.85,-.45,1.02,1.62,2.9,4.05):box('fr',(x,2.22,1.3),(.07,.09,2.6),bi,.0,par=e)
    for a,b in((-4.05,-3.0),(-3.0,-1.85),(-1.85,-.45),(-.45,1.02),(1.62,2.9),(2.9,4.05)):box('kc',((a+b)/2,2.22,1.3),(b-a-.07,.012,2.55),kc,0,par=e)
    box('kl',(1.32,2.20,1.5),(.56,.16,3.0),mat('klw',(.98,.36,.42),.6),0,par=e);box('pg',(-1.98,2.13,1.15),(.035,.05,.55),mat('krom',(.80,.81,.83),.14,metal=1),.005,par=e);box('kst',(-2.42,1.55,.006),(1.0,.62,.012),mat('kst',(.70,.05,.10),.95),0,par=e);teks('SELAMAT DATANG',(-2.42,1.55,.016),.09,mat('kstt',(.9,.75,.2),.8),(0,0,0),par=e)
    bendera(e,-4.0,1.0,2.02,2.62,13,.13);bendera(e,1.66,4.0,2.02,2.62,8,.13)
    h_=jamdinding((1.32,2.09,2.12),*jam,par=e,r=.23)
    for x,y,z,s,c in((.30,2.17,2.22,'PROMO',mr),(-1.15,2.17,2.22,'HEMAT',bi)):box('ps',(x,y,z),(.78,.01,.34),c,.004,par=e);teks(s,(x,y-.012,z),.17,mat('pst',(1,.88,.2),.5,emit=.2),par=e)
    # meja kasir: orang di kiri & kanan
    mj=emp((0,.48,0));mj.parent=e;kt=mat('mjp',(.98,.78,.12),.35,coat=.4);box('mb',(0,0,.45),(.42,1.62,.90),kt,.02,par=mj);box('mt',(0,0,.915),(.50,1.70,.035),mat('mjt',(.10,.62,.60),.3,coat=.3),.01,par=mj)
    for z,m,t_ in((.70,mr,.09),(.61,pt,.07),(.53,bi,.07)):box('gr',(0,-.815,z),(.425,.012,t_),m,0,par=mj);box('gr',(-.214,0,z),(.012,1.625,t_),m,0,par=mj)
    teks('KASIR',(0,-.828,.80),.10,bi,par=mj);ht=mat('hitam',(.02,.02,.022),.45);ab=mat('abu3',(.18,.19,.21),.5)
    box('mn',(.08,.42,1.20),(.05,.34,.25),ht,.015,rot=(0,.12,0),par=mj);box('ml',(.112,.42,1.20),(.004,.30,.20),mat('lyr',(.15,.45,.85),.2,emit=.8),0,rot=(0,.12,0),par=mj);box('mk',(.08,.42,1.0),(.05,.05,.16),ab,0,par=mj);box('lc',(.10,.42,.965),(.28,.40,.07),ab,.01,par=mj);box('st',(-.12,.66,1.0),(.16,.16,.14),ab,.02,par=mj);box('kr',(-.12,.62,1.12),(.10,.004,.12),pt,0,rot=(-.2,0,0),par=mj)
    if dekat:   # belanjaan
        for i,(x,y,w,d,h,c,s) in enumerate(((-.13,-.02,.10,.13,.045,(.95,.65,.05),''),(-.13,-.02,.10,.13,.045,(.85,.10,.05),''),(-.02,.07,.09,.09,.19,(.10,.50,.16),''))):box('bj',(x,y,.955+(.047 if i==1 else 0)+(h-.045)/2),(w,d,h),mat('bjj%d'%i,c,.35,coat=.4),.006,rot=(0,0,.2*i),par=mj)
        cyl('bs',(.10,.10,1.03),.032,.19,mat('bjs',(.45,.05,.03),.15,coat=.8),par=mj);cyl('bs2',(.10,.10,1.14),.013,.05,mr,par=mj)
    # rak permen di muka meja sisi pembeli
    o=ringkas(mj,'mejak');rak(1.72,.35,-pi/2,1.9,2.05,6,3);rak(-.62,1.78,0,1.7,1.05,3,8,.30);rak(-3.72,-.2,pi/2,2.6,1.9,5,5)
    for x,y in((-2.2,.6),(0,.6),(2.2,.6),(-1.1,-1.6),(1.1,-1.6)):box('lm',(x,y,2.985),(1.2,.30,.03),NS('lmp',(1,.98,.94),3.2),0,par=e)
    light('AREA',tuple(W(-.4,-1.9,2.85)),tuple(W(0,.4,1.0)),130,2.6,(1,.97,.92));light('AREA',tuple(W(.2,.9,2.9)),tuple(W(.1,.3,.8)),45,1.8,(1,.98,.94));light('AREA',tuple(W(-2.6,-.4,2.8)),tuple(W(-1.6,.6,.9)),45,1.8,(1,.98,.94))
    for i,x in enumerate((3.75,3.0,-3.4)):m_=salin(bpy.data.objects[[o.name for o in bpy.data.objects if o.name.startswith('mtp')][i%3]],(4.35+.0,x,.10),.9) if any(o.name.startswith('mtp') for o in bpy.data.objects) else None
    return h_
def koin(k=1.):   # koin lima ratus
    e=emp((0,0,-5));em=mat('koin',(.74,.76,.80),.35,metal=.6);cyl('kn',(0,0,0),.021*k,.0035*k,em,bev=.0008,par=e);cyl('kn2',(0,0,.0018*k),.0175*k,.0006,mat('koin2',(.56,.59,.64),.45,metal=.5),bev=0,par=e);t=teks('500',(0,0,.0024*k),.0155*k,mat('koin3',(.06,.07,.09),.6),(0,0,0),par=e);t.data.extrude=.0002;return e
# ---------- ruang kelas ----------
def kelas5(pintu=1.):
    """dinding belakang v=2.3: pintu di kiri, jendela di kanan, lorong & lapangan di luar"""
    N1['full']=1;TP['o']=V((0,0,0));TP['r']=0.;k=WOOD();dg=mat('dk1',(1,.80,.30),.9,noise=.05,scale=2,bump=.2,bscale=30);dg2=mat('dk2',(.02,.62,.58),.6,noise=.05,scale=2,bump=.2,bscale=30);pt=mat('rph',(.90,.88,.82),.6);Y=2.3
    langit();light('SUN',(3,-6,6.5),(0,0,0),3.6,col=(1,.94,.82)).data.angle=.04
    box('lt',(0,-.9,-.03),(6.4,6.6,.06),tile('krk',(.98,.62,.42),(.98,.80,.60),(.95,.90,.80),.35,.30),0);box('pf',(0,-.9,3.05),(6.4,6.6,.06),mat('pfn3',(.62,.90,.92),.9,emit=.38),0)
    for x in(-3.1,3.1):box('ds',(x,-.9,2.0),(.1,6.6,2.1),dg,0);box('ds2',(x,-.9,.5),(.11,6.6,1.0),dg2,0)
    def dd(a,b,z0,z1):
        if z0<1.0:box('db2',((a+b)/2,Y+.06,(z0+min(1,z1))/2),(b-a,.12,min(1,z1)-z0),dg2,0)
        if z1>1.0:box('db',((a+b)/2,Y+.06,(max(1,z0)+z1)/2),(b-a,.118,z1-max(1,z0)),dg,0)
    PX=(-1.62,-.66);JD=((-.28,.92),(1.18,2.38))
    dd(-3.1,PX[0],0,3.05);dd(PX[0],PX[1],2.12,3.05);dd(PX[1],JD[0][0],0,3.05);dd(JD[0][0],JD[1][1],0,.98);dd(JD[0][0],JD[1][1],2.15,3.05);dd(JD[0][1],JD[1][0],.98,2.15);dd(JD[1][1],3.1,0,3.05)
    for a,b in JD:
        for x in(a,(a+b)/2,b):box('kj',(x,Y+.04,1.565),(.05,.09,1.19),k,0)
        for z in(.98,2.15):box('kj',((a+b)/2,Y+.03,z),(b-a+.1,.12,.05),k,0)
    for x in PX:box('ks',(x,Y+.05,1.06),(.07,.16,2.14),k,0)
    box('ks',(sum(PX)/2,Y+.05,2.14),(1.05,.16,.07),k,0);d=emp((PX[0]+.03,Y+.04,0));box('dn',(.45,0,1.05),(.90,.045,2.08),mat('pntk',(.92,.22,.24),.5,coat=.2),.01,par=d);box('dn2',(.45,-.026,1.55),(.60,.01,.70),mat('pntk2',(1,.42,.36),.5),.01,par=d);box('dn2',(.45,-.026,.55),(.60,.01,.80),mat('pntk2',(1,.42,.36),.5),.01,par=d);sph('gg',(.82,-.05,1.02),.03,mat('krom',(.80,.81,.83),.14,metal=1),par=d)
    box('pl',(sum(PX)/2,Y-.02,2.40),(.86,.03,.24),mat('plk',(.05,.22,.55),.5),.005);teks('KELAS 5B',(sum(PX)/2,Y-.04,2.40),.135,mat('plt',(1,1,1),.6))
    # luar: lorong, pagar, lapangan, gedung sekolah seberang, tiang bendera
    box('lr',(0,Y+1.0,-.04),(16,1.8,.08),tile('krk2',(.66,.40,.30),(.60,.36,.27),(.35,.25,.2),.5,.3),0);box('lp',(0,20,-.12),(70,36,.1),mat('lpg',(.55,.50,.42),.95,noise=.15,scale=1.5),0);box('rm',(0,14,-.06),(50,9,.05),mat('rmp',(.22,.66,.08),.95,noise=.3,scale=5),0);[box('tg',(x,Y+1.85,1.5),(.14,.14,3.0),pt,0) for x in(-4.2,-1.9,.98,3.6)];box('at',(0,Y+1.0,3.1),(16,2.1,.08),pt,0)
    for x,y,s in((-3.2,8.2,1.05),(1.9,9.4,1.2),(5.0,8.0,1.),(-6.4,11,1.2)):pohons(x,y,s,int(x+9))
    box('gd',(0,25,3.2),(30,4,6.4),mat('gds',(1,.62,.48),.85),0);box('gdt',(0,24.6,6.9),(31,5.6,.8),mat('gtgs',(.62,.17,.07),.8),0)
    for i in range(12):
        for z in(1.6,4.6):box('gj',(-13+2.35*i,22.97,z),(1.5,.06,1.3),mat('kcs',(.10,.22,.30),.12,coat=1),0)
    cyl('tb',(.25,13,3.2),.05,6.4,pt,bev=0);box('bn',(.78,13,5.9),(1.0,.02,.32),mat('bdm',(.80,.03,.03),.7),0);box('bn',(.78,13,5.58),(1.0,.02,.32),pt,0)
    box('dbd',(0,-4.30,2.0),(6.4,.1,2.1),dg,0);box('dbd2',(0,-4.30,.5),(6.4,.11,1.0),dg2,0);box('ppn',(0,-4.23,1.75),(3.0,.03,1.2),mat('ppn',(.018,.10,.06),.75,noise=.25,scale=2.2),0);[box('pk',(0,-4.22,1.75+q),(3.12,.05,.06),k,0) for q in(-.62,.62)];kp=mat('kpr',(.86,.88,.84),.9);teks('PEMBAGIAN RAPOR',(0,-4.205,1.95),.21,kp,(pi/2,0,pi));teks('Senin',(0,-4.205,1.58),.15,kp,(pi/2,0,pi))
    # isi kelas
    bendera(emp(),-3.0,3.0,Y-.10,3.0,19,.115,.05)
    jamdinding((-2.35,Y-.03,2.35),9,10,r=.17)
    for i,(x,z,c) in enumerate(((-2.35,1.62,(.95,.25,.45)),(1.05,2.55,(.45,.20,.80)),(2.75,1.7,(1,.45,.05)))):box('ps',(x,Y-.012,z),(.62 if i!=1 else 1.5,.012,.62 if i!=1 else .34),mat('ps%d'%i,c,.6),0);teks(('RAJIN','AYO MEMBACA','JUJUR')[i],(x,Y-.024,z),(.15,.17,.13)[i],mat('pst2',(1,.95,.75),.6))
    [mejas(x,y,0,1,i) for i,(x,y) in enumerate(((2.35,1.45),(2.35,.35),(-2.45,1.2)))];[kursi(x,y,pi) for x,y in((2.35,.95),(-2.45,.7))]
    m=emp((.19,.10,0));box('mt',(0,0,.745),(.54,1.25,.04),k,.01,par=m);box('ms',(0,-.60,.40),(.48,.03,.66),k,0,par=m);box('ms',(0,.60,.40),(.48,.03,.66),k,0,par=m);box('tp',(0,0,.768),(.49,1.18,.006),pattern(mat('tpl',(.05,.30,.55),.8),(.06,.34,.60),(.80,.85,.88),9),0,par=m);[box('bk',(.13,.38,.785+.026*i),(.20,.27,.024),mat('bk%d'%i,[(.70,.08,.06),(.08,.25,.60),(.10,.45,.18),(.80,.60,.08)][i],.6),.003,rot=(0,0,.12*sn(i*3)),par=m) for i in range(4)];cyl('gl',(-.02,.46,.82),.035,.10,mat('gls2',(.85,.30,.10),.3,coat=.5),par=m);[cyl('pn',(-.02+.012*i-.01,.46,.88),.004,.13,mat('pn%d'%i,[(.9,.7,.1),(.1,.3,.7),(.7,.1,.1)][i],.5),rot=(.12*(i-1),.1,0),par=m) for i in range(3)]
    light('AREA',(-.6,-2.6,2.7),(0,.3,1.0),150,2.4,(1,.97,.92));light('AREA',(-.5,1.0,2.6),(-.6,-1.5,1.2),45,.9,(1,.97,.92));light('AREA',(.8,.9,2.9),(.2,.4,.8),40,1.8,(1,.98,.94));dunia_=S.world;return d
def rapor(par=None):   # buku rapor, terbuka ke atas
    e=emp();e.parent=par;box('rp',(0,0,0),(.17,.235,.012),mat('rpr',(.62,.04,.05),.45,coat=.3),.003,par=e);box('rk',(.004,0,-.001),(.160,.222,.0125),mat('rpk',(.93,.92,.86),.8),0,par=e);box('rb',(0,.02,.0068),(.11,.075,.001),mat('rpl',(.95,.93,.85),.7),0,par=e);t=teks('RAPOR',(0,.02,.0076),.030,mat('rpt',(.1,.08,.08),.6),(0,0,0),par=e);t.data.extrude=.0002;return e
def dudukk(h,b=0,**k):p=dasarp(h);p.update(duduk(h,-.40,.44,.10));p['hand.L']=((.15,-.34,.80),(1,.5,-.3),(-.3,-1,-.05),(0,0,-1));p['hand.R']=((-.15,-.34,.80),(-1,.5,-.3),(.3,-1,-.05),(0,0,-1));p.update(k);return p
