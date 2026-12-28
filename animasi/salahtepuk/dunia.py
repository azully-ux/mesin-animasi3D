"""Salah Tepuk: muka berganti ekspresi, tokoh, warung bakso, album, ruang tamu. Koordinat lokal sama dengan Salaman (u kanan layar, v menjauh, z dari lantai)."""
MK=RD+'muka/'
MUKA.update({1:('asing_kaget.png',.2207,(0,-.024)),2:('jual_kaget.png',.2102,(0,-.026)),3:('temen_datar.png',.2127,(0,-.024)),4:('kamu_datar.png',.2092,(-.002,-.022)),5:('tutup_senyum.png',.2209,(0,-.0385)),6:('ibu_lirik.png',.1825,(0,-.018))})
_tempel=tempel
def tempel(h,k,k2=None,sk=1.):
    o=_tempel(h,k,k2,sk);dp=MUKA[k][0].split('_')[0];nd=[n for m in h.body.data.materials if m and m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and os.path.basename(n.image.filepath).startswith(dp+'_')];h.nd=nd
    def eks(e):
        im=bpy.data.images.load(MK+f'{dp}_{e}.png',check_existing=True)
        for n in nd:
            if n.image!=im:n.image=im
    h.eks=eks;return o
# ---------- tempat: jalan (menghadap jalan) atau rumah (menghadap -Y) ----------
TP=dict(o=V((X0,0,ZT)),r=-pi/2)
def Wd(u,v,z=0):c,s=cs(TP['r']),sn(TP['r']);return V((u*c-v*s,u*s+v*c,z))
def W(u,v,z=0):return TP['o']+Wd(u,v,z)
def Wi(p):d=V(p)-TP['o'];c,s=cs(TP['r']),sn(TP['r']);return V((d.x*c+d.y*s,-d.x*s+d.y*c,d.z))
def dirumah(x=0,y=0,z=0):TP['o']=V((x,y,z));TP['r']=0
def kam(a,b,l):cam(tuple(W(*a)),tuple(W(*b)),l)
def taruh(h,u,v,rz):h.o.location=W(u,v);h.o.location.z-=ZT*(TP['r']!=0 and h.o.location.x<3.12);h.o.rotation_euler=(0,0,rz+TP['r']);h.uv=(u,v,rz)
def _kl(h,d):r=h.uv[2]+TP['r'];c,s=cs(-r),sn(-r);return V((c*d.x-s*d.y,s*d.x+c*d.y,d.z))
def kelokal(h,G):return _kl(h,W(*G)-W(h.uv[0],h.uv[1]))
def arahlokal(h,G):return _kl(h,Wd(*G))
def lk(u,v,z=0,rz=0):return emp(W(u,v,z),rz+TP['r'])
def titik(h,b,d=(0,0,0)):up();return Wi((h.o.matrix_world@h.pm[b]).translation)+V(d)   # posisi tulang dalam koordinat lokal
def kepala(h,p):return kpl(h,p)
# ---------- tokoh ----------
def birukan(h):
    for n in bpy.data.materials['km_baju'].node_tree.nodes:
        if n.type=='VECT_MATH' and n.operation=='SCALE' and n.inputs[0].default_value[0]>.7 and n.inputs[0].default_value[2]<.05:n.inputs[0].default_value=(.02,.17,.72)
    return h
_mc=mc
def mc(*a):return birukan(_mc(*a))
KNG=(.88,.50,.03)   # jaket kuning: orang asing & temen asli kembar
def jaketan(nm,k,muka_):
    h=pria(nm,muka_,.0,.05,(.62,.45,.345),'short04','male_casualsuit02',KNG,(.05,.055,.075));tempel(h,k);jaket(h,0);return h
def asing():return jaketan('asg',1,[('head/head-rectangular',.3)])
def temen():return jaketan('tmn',3,[('head/head-oval',.5)])
def ibunya():h=ibu();tempel(h,6);return h
def tantenya():h=emak('tante',[('head/head-round',.4)],(.10,.42,.40),'bunga_pink.png',(.05,.10,.20),.6,(.70,.51,.39),'tante',tua=.4);tempel(h,6);return h
def ayahnya():h=pria('ayh',[('head/head-rectangular',.3)],.5,.8,(.62,.45,.345),'short02','male_casualsuit03',(.90,.90,.86),(.05,.05,.06),wr=(.7,.68,.66),abu=.5);tempel(h,1);peci_(h);return h
def penjual():h=pria('pjl',[('head/head-round',.4)],.3,.3,(.56,.40,.30),'short01','male_casualsuit02',(.75,.10,.06),(.10,.09,.08));tempel(h,2);topi(h,(.80,.78,.72));return h
def cewek():   # anak cewek di foto album
    os.environ['HJ']='0';h=Tokoh('cwk',female=True,age='child',skin=KL_,shirt=(.95,.25,.50),pants=(.95,.30,.55),hair=None,extra=[('head/head-round',.8),('head/head-age-decr',.4)],weight=.5);buang(h,'bulu');kulit_(h,'young_lightskinned_female_diffuse3',(.78,.60,.48));h.cm0=h.nk0=0;HM.append(h);tempel(h,6,sk=1.0);poni(h,(.03,.018,.012));e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;m=bpy.data.materials['rpon'];pk=mat('pitap',(1,.12,.40),.4,coat=.5)
    for s in(-1,1):   # kuncir dua + pita
        for i in range(5):h.headobj('ramb',*ell((s*(.115+.018*i),e.y+.10,e.z+.035-.030*i),(.036-.004*i,.034-.004*i,.040),16,12),m,0)
        for q in(-1,1):h.headobj('pita',*ell((s*.108+q*.024,e.y+.065,e.z+.068),(.026,.012,.020),16,10),pk,0)
        h.headobj('pita',*ell((s*.108,e.y+.058,e.z+.068),(.011,.012,.011),12,8),pk,0)
    rok3(h,(.95,.25,.50),h.H['lowerleg01.L'].z-.02);return h
def burung():   # merpati kecil, alas z=0
    e=emp();a=mat('brg1',(.62,.64,.68),.7);b=mat('brg2',(.22,.25,.32),.7);pr=mat('brg3',(.95,.55,.08),.4);ht=mat('hitam',(.02,.02,.022),.45);pt=mat('brg4',(.95,.95,.95),.3)
    sph('bd',(0,.01,.062),.050,a,(.85,1.30,.88),par=e);k=emp((0,-.050,.115));k.parent=e;sph('kp',(0,0,0),.032,mat('brg5',(.30,.42,.40),.4,coat=.4),par=k);cyl('pr',(0,-.040,-.004),.010,.030,pr,r2=.001,rot=(pi/2,0,0),par=k,bev=0,N=12)
    for s in(-1,1):sph('mt',(s*.022,-.018,.008),.012,pt,par=k);sph('mt2',(s*.029,-.023,.008),.0062,ht,par=k);sph('sy',(s*.036,.02,.066),.034,b,(.35,1.35,.72),par=e);cyl('kk',(s*.015,.0,.012),.004,.026,pr,par=e,bev=0,N=8)
    box('ek',(0,.085,.055),(.045,.075,.010),b,.003,rot=(.25,0,0),par=e);MV.append(e);return e,k
# ---------- benda ----------
def bangku(u,v,c=(.85,.10,.08)):e=lk(u,v);m=mat('bkp%d'%int(c[0]*99),c,.4,coat=.2);cyl('bk',(0,0,.425),.165,.03,m,.155,par=e);[cyl('kk',(.13*cs(f),.13*sn(f),.21),.018,.42,m,r2=.015,par=e,N=10) for f in(.8,2.36,3.93,5.5)];return e
def mangkok(par,loc=(0,0,0),isi=1,s=1.):
    e=emp(loc);e.parent=par;e.scale=(s,)*3;bub('mk',[(0,0),(.042,0),(.046,.012),(.086,.062),(.090,.066),(.084,.064),(.044,.018),(0,.016)],mat('mkb',(.93,.93,.90),.12,coat=.8),e,56);bub('mg',[(.0868,.050),(.0905,.058),(.0885,.0585),(.0850,.051)],mat('mkm',(.80,.06,.05),.2,coat=.6),e,56)
    if isi:
        cyl('kh',(0,0,.052),.076,.004,mat('kuahb',(.62,.40,.16),.08,coat=1),par=e,bev=0,N=48);bm_=mat('bksm',(.50,.38,.30),.55,noise=.12,scale=40,bump=.3,bscale=60)
        for x,y,r_ in((.028,.018,.027),(-.032,.022,.025),(.0,-.034,.029),(.045,-.028,.018),(-.040,-.026,.020)):sph('bs',(x,y,.056),r_,bm_,par=e)
        mi=mat('mie',(.95,.82,.42),.5)
        for i in range(14):q=i*2.4;o=cyl('mi',(.05*cs(q),.05*sn(q),.055),.0028,.055,mi,rot=(pi/2,0,q*1.7),bev=0,N=6,par=e)
    return e
def seledri(par,loc=(0,0,0),n=11,s=1.):   # segelas seledri
    e=emp(loc);e.parent=par;e.scale=(s,)*3;gl=mat('gls',(.80,.90,.92),.04,coat=1);bsdf(gl).inputs['Alpha'].default_value=.22;cyl('gl',(0,0,.055),.034,.11,gl,.040,par=e);hj=mat('sld1',(.22,.55,.08),.5);dn=mat('sld2',(.07,.42,.04),.6,noise=.3,scale=30);R=random.Random(4)
    for i in range(n):
        a=i*2.4;t_=R.uniform(.10,.34);h_=R.uniform(.15,.21);d=V((sn(t_)*cs(a),sn(t_)*sn(a),cs(t_)));o=cyl('bt',d*h_/2+V((0,0,.02)),.0036,h_,hj,par=e,bev=0,N=8);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();p=d*h_+V((0,0,.02))
        for j in range(5):q=j*1.257+a;sph('dn',p+V((.021*cs(q),.021*sn(q),.004*(j%2))),.0165,dn,(1,1,.40),noise=.7,seed=i*5+j,par=e)
    MV.append(e);return e
def gerobak(u,v,rz=0):
    e=lk(u,v,0,rz);bi=mat('grb',(.05,.42,.62),.4,coat=.3);k=wood('mjg',(.30,.14,.05),(.48,.25,.10));pt=mat('rph',(.90,.88,.82),.6);box('bd',(0,0,.62),(1.25,.62,.50),bi,.02,par=e);box('ml',(0,-.02,.89),(1.36,.72,.04),k,.008,par=e);teks('BAKSO',(-.0,-.325,.66),.25,mat('grt',(1,.90,.25),.5),par=e);teks('PAK KUMIS',(0,-.325,.47),.085,mat('grt2',(1,1,1),.5),par=e)
    for x in(-.42,.42):cyl('rd',(x,-.30,.24),.24,.05,mat('hitam',(.02,.02,.022),.45),rot=(pi/2,0,0),par=e);cyl('rv',(x,-.33,.24),.17,.03,mat('krom',(.80,.81,.83),.14,metal=1),rot=(pi/2,0,0),par=e)
    for x in(-.60,.60):
        for y in(-.28,.28):box('tg',(x,y,1.45),(.035,.035,1.12),k,.004,par=e)
    kc=kaca('grk',(.8,.95,1),.12);box('kc',(-.22,-.28,1.20),(.72,.01,.56),kc,0,par=e);box('rk',(-.22,0,1.16),(.72,.5,.02),pt,0,par=e);bm_=mat('bksm',(.50,.38,.30),.55);R=random.Random(2);[sph('bs',(-.52+.10*(i%7),-.18+.10*(i//7),1.20),.042,bm_,par=e) for i in range(21)];[box('mi',(-.50+.14*i,-.08,.96),(.11,.20,.07),mat('mie',(.95,.82,.42),.5),.02,par=e) for i in range(5)]
    cyl('pc',(.38,.02,1.03),.17,.26,mat('krom',(.80,.81,.83),.14,metal=1),par=e);n=14
    for i in range(n):
        x0=-.85+1.7*i/n;x1=x0+1.7/n;m=mat('td1',(.90,.12,.08),.8) if i%2 else mat('td2',(.95,.94,.90),.8);ob('at',[V((x0,-.62,1.98)),V((x1,-.62,1.98)),V((x1,.45,2.16)),V((x0,.45,2.16)),V((x0,-.62,1.84)),V((x1,-.62,1.84))],[(0,1,2,3),(4,5,1,0)],m,e,False)
    return e
def mejabakso(u,v):
    e=lk(u,v);tp=mat('tpb',(.92,.30,.08),.5,coat=.3);box('mj',(0,0,.735),(1.35,.62,.03),tp,.008,par=e);box('mjl',(0,-.305,.68),(1.35,.015,.12),mat('tpb2',(.95,.94,.90),.6),.004,par=e);[box('kk',(x,y,.36),(.04,.04,.72),mat('besi3',(.08,.08,.09),.4),0,par=e) for x in(-.62,.62) for y in(-.26,.26)]
    a=emp((0,0,.75));a.parent=e
    for x,c in((.44,(.75,.05,.03)),(.54,(.10,.04,.02))):cyl('bt',(x,.16,.09),.030,.18,mat('btl%d'%int(c[0]*99),c,.12,coat=.8),r2=.026,par=a);cyl('bt2',(x,.16,.20),.012,.05,mat('btl2',(.95,.85,.15),.4),par=a)
    return a
def album(par=None,foto='foto_cewek.png'):   # album terbuka, halaman menghadap +Z, atas halaman = +Y
    e=emp();e.parent=par;box('kv',(0,0,-.006),(.50,.33,.010),mat('alb',(.45,.06,.05),.5,coat=.3),.004,par=e)
    for s in(-1,1):box('hl',(s*.120,0,.004),(.232,.305,.010),mat('albh',(.93,.89,.78),.8),.003,rot=(0,s*.05,0),par=e)
    def ft(x,y,w,h,f,rz=0):
        box('fb',(x,y,.0155),(w+.022,h+.022,.0014),mat('fbp',(.97,.97,.95),.5),0,rot=(0,0,rz),par=e);o=ob('ft',[V((sx*w/2,sy*h/2,0)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],gambar2('ft_'+f[:-4],RD+f) if os.path.exists(RD+f) else mat('ftk',(.6,.5,.4),.6),e,False);o.location=(x,y,.0175);o.rotation_euler=(0,0,rz);d=o.data.uv_layers.new().data
        for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):d[i].uv=q
    ft(.120,0,.17,.24,foto,.03);W2=[(.42,.60,.42),(.62,.42,.30),(.35,.45,.62)]
    for i,(x,y) in enumerate(((-.165,.075),(-.070,.070),(-.120,-.075))):
        c=W2[i];box('fb',(x,y,.0155),(.098 if i<2 else .16,.118,.0014),mat('fbp',(.97,.97,.95),.5),0,rot=(0,0,.05*(1-i)),par=e);box('fi',(x,y,.0165),(.080 if i<2 else .14,.098,.0012),mat('fi%d'%i,c,.6),0,rot=(0,0,.05*(1-i)),par=e)
        for j in range(1 if i<2 else 3):sph('fo',(x+(j-(0 if i<2 else 1))*.04,y+.008,.0172),.014,mat('fo',(.72,.52,.40),.6),(1,1,.08),par=e);sph('fo',(x+(j-(0 if i<2 else 1))*.04,y-.028,.0172),.022,mat('fo%d%d'%(i,j),((.8,.2,.1),(.1,.3,.6),(.8,.7,.2))[(i+j)%3],.6),(.8,1,.06),par=e)
    MV.append(e);return e
def sofa(u,v,w=1.95):
    e=lk(u,v);m=mat('sfa',(.05,.30,.27),.85,sheen=.4,bump=.3,bscale=60);k=WOOD();box('al',(0,.02,.22),(w,.78,.24),m,.05,par=e);[box('dd',(x*w/3.05,-.03,.385),(w/3.1,.70,.14),m,.05,par=e) for x in(-1,0,1)];box('sd',(0,.36,.66),(w,.20,.72),m,.08,par=e)
    for s in(-1,1):box('ln',(s*(w/2+.06),.02,.36),(.18,.80,.56),m,.07,par=e)
    [box('kk',(x,y,.05),(.06,.06,.10),k,.005,par=e) for x in(-w/2,w/2) for y in(-.28,.30)];return e
def ketupat(par,loc,s=1.):
    e=emp(loc);e.parent=par;e.scale=(s,)*3;m=pattern(mat('ktp',(.45,.62,.10),.6),(.30,.55,.08),(.80,.78,.25),34);q=box('kt',(0,0,-.30),(.14,.06,.14),m,.02,rot=(0,pi/4,0),par=e);cyl('tl',(0,0,-.09),.003,.20,mat('ktt',(.75,.65,.20),.6),par=e,bev=0,N=6)
    for i in(-1,0,1):box('ek',(.025*i,0,-.47),(.012,.004,.16),m,0,rot=(0,-.25*i,0),par=e)
    return e
def jalanan(sd=5,mt=(-3.2,-5.6,6.5),lalu=(),orang=1,sore=0,kosong=(-5,4),r=-.42,x0=3.75):   # r: kamera melihat menyusuri jalan
    TP['o']=V((x0,0,ZT));TP['r']=r;box('isi',(4.5,0,.052),(.6,60,.09),mat('mml2',(.62,.61,.59),.8),0)
    jalans([],-34,26,sd=sd,matahari=mt,orang=orang,kosong=kosong,lalu=lalu)
    for o in list(bpy.data.objects):   # pohon paling dekat dibuang supaya jalan kota kelihatan
        if o.name.split('.')[0] in('tjk','btg') and o.location.x>3 and -7<o.location.y<8.5:bpy.data.objects.remove(o)
    if sore:
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.data.type=='SUN' and o.data.energy>3:o.data.color=(1,.62,.30);o.data.energy=4.6
_ha=open(SO+'adegan.py').read();exec(compile('def halaman'+_ha.split('def halaman',1)[1].split('def gantung',1)[0],'halaman','exec'))
def mejatamu(u,v,w=1.15,z=.60):
    e=lk(u,v);m=pattern(mat('mtt',(.7,.1,.08),.95,sheen=.4),(.72,.09,.06),(.88,.82,.72),6.5);box('mt',(0,0,z/2),(w,.52,z),m,.015,par=e);return e
def ruangtamu(foto=1):
    G=ruang(wc=0,makan=0);dirumah(0,0,0)
    if not foto:
        for e in G['foto']:bpy.data.batch_remove([e,*e.children_recursive])
    return G
