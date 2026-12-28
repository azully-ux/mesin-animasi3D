"""Tempat: sel, kantor, gerbang penjara, jalan malam, ruang sidang; benda: kardus roti, kertas, buku"""
def polos(n,c,r=.85,**k):return bpy.data.materials.get(n) or mat(n,c,r,**k)
def gambarm(n,tex,r=.8):
    m=bpy.data.materials.get(n)
    if m:return m
    m=mat(n,(.8,.8,.8),r);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(KD+'gbr/'+tex+'.png',check_existing=True);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color']);return m
def lembar(tex,w,h,lg=.06,par=None,nx=9,ny=9,tebal=.0):   # kertas melengkung, tegak di bidang xz, muka ke -y
    P=[];F=[]
    for j in range(ny):
        for i in range(nx):u=i/(nx-1);v=j/(ny-1);P.append(((u-.5)*w,lg*w*4*(u-.5)**2,(.5-v)*h))
    F=[(nx*j+i,nx*(j+1)+i,nx*(j+1)+i+1,nx*j+i+1) for j in range(ny-1) for i in range(nx-1)];o=ob('lbr',P,F,gambarm('g_'+tex,tex),par);uv=o.data.uv_layers.new(name='UVMap')
    for l in range(len(o.data.loops)):k=o.data.loops[l].vertex_index;uv.data[l].uv=((k%nx)/(nx-1),1-(k//nx)/(ny-1))
    MV.append(o);return o
def bukunya(w=.42,h=.29):   # buku terbuka, muka ke +z, bawah buku ke -y
    e=emp();a=lembar('buku',w,h,0,e,17,3)
    for v in a.data.vertices:x,_,z=v.co;v.co=(x,z,.004+.030*abs(sn(min(1,abs(x)/(w/2))*pi*.8))*1.)
    box('smp',(0,0,-.004),(w+.02,h+.015,.008),polos('smpl',(.45,.05,.06),.6),.003,par=e);box('hlm',(0,0,.004),(w-.004,h-.004,.010),polos('hlmn',(.80,.76,.66),.8),.002,par=e);MV.append(e);return e
KK=dict(w=.64,d=.50,h=.50)
def kotakroti(tutup=0.,kaki_=0):   # kardus roti; .buka(u) 0 tertutup 1 terbuka
    e=emp();m=polos('krd',(.42,.225,.095),.88,noise=.10,scale=7,bump=.15,bscale=40);w,d,h=KK['w'],KK['d'],KK['h'];b=.012
    box('kd1',(0,d/2,h/2),(w,b,h),m,0,par=e);box('kd2',(-w/2,0,h/2),(b,d,h),m,0,par=e);box('kd3',(w/2,0,h/2),(b,d,h),m,0,par=e);box('kd4',(0,-d/2+.002,h/2),(w,b,h),m,0,par=e);f=lembar('roti',w,h,0,e,2,2);f.location=(0,-d/2-.0062,h/2);L=[]
    for (x,y),s,ax in(((0,-d/2),(w-.01,d/2,.008),0),((0,d/2),(w-.01,d/2,.008),0),((-w/2,0),(w/2*.72,d-.02,.008),1),((w/2,0),(w/2*.72,d-.02,.008),1)):
        g=emp((x,y,h));g.parent=e;box('tt',(0,-math.copysign(s[1]/2,y),0) if ax==0 else (-math.copysign(s[0]/2,x),0,-.006),s,m,0,par=g);L.append((g,ax,1 if (y if ax==0 else x)<0 else -1))
    def buka(u,go=0.):
        for i,(g,ax,s) in enumerate(L):
            a=(pi*1.18-.12*i)*u+go*(1-u)
            if ax==0:g.rotation_euler=(s*a,0,0)
            else:g.rotation_euler=(0,-s*a,0)
    buka(tutup);MV.append(e);return e,buka
def kakikecil(par):   # kaki mungil di bawah kardus
    k=polos('kkl',(.62,.345,.21),.5);L=[]
    for s in(1,-1):q=emp((s*.10,0,0));q.parent=par;cyl('bt',(0,0,.13),.034,.26,k,r2=.040,bev=0,par=q,N=18);sph('tp',(0,-.030,.022),.045,k,(.85,1.6,.62),q);L.append(q)
    return L
def dinding(p,s,z0=0,z1=2.75):   # tembok dua warna
    a=polos('dsa',(.150,.205,.150),.8,noise=.22,scale=2.4,bump=.14,bscale=14);b=polos('dsb',(.50,.455,.355),.9,noise=.20,scale=2.,bump=.12,bscale=14);zt=1.12
    box('dd',(p[0],p[1],(z0+zt)/2),(s[0],s[1],zt-z0),a,0);box('dd',(p[0],p[1],(zt+z1)/2),(s[0],s[1],z1-zt),b,0);box('dg',(p[0],p[1],zt),(s[0]+.012,s[1]+.012,.028),polos('dgs',(.07,.10,.07),.7),0)
def jeruji(y=2.9,x0=-2.,x1=2.,z1=2.55,pintu=(.35,1.35)):
    m=polos('jrj',(.075,.085,.082),.42,metal=.55,noise=.15,scale=12);P=[]
    for x in np.arange(x0+.07,x1,.142):P.append(x)
    for x in P:cyl('jr',(x,y,z1/2),.0145,z1,m,bev=0,N=10)
    for z in(.06,1.18,z1-.02):box('jh',((x0+x1)/2,y,z),(x1-x0,.035,.050),m,.004)
    for x in pintu:box('jp',(x,y-.01,z1/2),(.055,.055,z1),m,.006)
    box('knc',(pintu[0]+.10,y-.03,1.18),(.15,.07,.20),m,.01);cyl('lbk',(pintu[0]+.10,y-.07,1.16),.012,.012,polos('htm',(.01,.01,.01),.8),rot=(pi/2,0,0),bev=0,N=12);box('ats',((x0+x1)/2,y,(z1+2.75)/2),(x1-x0,.12,2.75-z1),polos('dsb',(.5,.45,.35)),0)
def sel(mlm=0,turus=30,ranjang=1):   # sel: jeruji & lorong di belakang, jendela kecil kiri
    os.environ.setdefault('EV','.85' if mlm else '.60');dunia((.10,.12,.16) if mlm else (.42,.40,.36),.30 if mlm else .75);X=2.0
    box('lt',(0,1.6,-.04),(4.2,7.4,.08),polos('lts',(.215,.205,.190),.62,noise=.28,scale=2.2,bump=.10,bscale=9),0);box('pl',(0,1.6,2.79),(4.2,7.4,.08),polos('pls',(.36,.34,.29),.9,noise=.15,scale=2),0)
    dinding((-X-.05,.4),(.1,5.1));dinding((X+.05,.4),(.1,5.1));jeruji();dinding((0,4.75),(9,.1));[dinding((s*4.3,3.8),(.1,2)) for s in(-1,1)]
    k=polos('kcj',(.02,.03,.05),.2);nl=NS('jdl%d'%mlm,(.25,.38,.75) if mlm else (1.,.86,.60),1.6 if mlm else 7.);box('jd',(-X+.002,1.55,2.05),(.02,.62,.46),nl,0);m=polos('jrj',(.075,.085,.082));[cyl('jj',(-X+.03,1.55+dy,2.05),.012,.48,m,bev=0,N=8) for dy in(-.2,-.07,.07,.2)];[box('bj',(-X+.01,1.55+a,2.05+b),s,polos('bjd',(.30,.28,.24),.8),.004) for a,b,s in((0,.25,(.06,.72,.05)),(0,-.25,(.06,.72,.05)),(.33,0,(.06,.05,.5)),(-.33,0,(.06,.05,.5)))]
    if turus:   # coretan hari di tembok
        g=polos('trs',(.86,.84,.76),.8)
        for i in range(turus):q,r_=divmod(i,5);b,c=divmod(q,6);y0=.35+c*.24;z0=1.62-b*.17;o=box('tr',(-X+.004,y0+r_*.030 if r_<4 else y0+.045,z0),(.006,.007 if r_<4 else .007,.10 if r_<4 else .16),g,0,rot=(0 if r_<4 else 1.05,0,0))
    if ranjang:
        b=polos('rjb',(.085,.10,.095),.5,metal=.3);ks=polos('ksr',(.36,.33,.27),.95,noise=.15,scale=9);sl=polos('slm',(.21,.10,.085),.95,sheen=.3)
        for z in(.42,1.42):box('rj',(1.55,1.75,z-.05),(.84,1.95,.05),b,.006);box('ks',(1.55,1.75,z+.03),(.80,1.88,.11),ks,.03);box('sl',(1.56,1.30,z+.095),(.83,.80,.045),sl,.02);box('bt',(1.55,2.50,z+.13),(.50,.28,.10),polos('btl',(.62,.60,.54),.95),.04)
        [cyl('rt',(x,y,.95),.022,1.9,b,bev=0,N=10) for x in(1.14,1.95) for y in(.80,2.70)]
    cyl('em',(-1.72,2.45,.14),.13,.28,polos('ebr',(.16,.30,.20),.5),r2=.165,N=28);box('hdk',(-1.93,2.35,1.45),(.03,.34,.62),polos('hdkk',(.55,.20,.16),.95,sheen=.3),.01)
    if mlm:
        batang([(0,1.35,2.75),(0,1.35,2.38)],.006,.006,polos('kbl',(.02,.02,.02),.6),6);sph('bl',(0,1.35,2.30),.045,NS('blp',(1,.68,.32),34));light('POINT',(0,1.32,2.20),(0,0,0),58,.10,(1,.68,.36));light('AREA',(-1.9,1.5,2.0),(.4,1.3,.4),26,.6,(.36,.52,1.));light('POINT',(-1.1,4.0,2.4),(0,0,0),16,.15,(1,.75,.45))
    else:light('AREA',(-1.86,1.5,2.05),(.5,1.2,.45),95,.65,(1,.80,.54));light('POINT',(.9,3.9,2.45),(0,0,0),46,.2,(1,.88,.70));light('AREA',(0,.6,2.65),(0,1.2,0),26,1.6,(1,.90,.76))
def cahaya(p,k=1.,c=(1,.82,.62),dx=-1.1,dy=-2.2,dz=.9):return muka((p[0]+dx,p[1]+dy,p[2]+dz),p,30*k,1.4,c)
def kantor():
    dunia((.62,.60,.55),.9);box('lt',(0,1.6,-.04),(6,8,.08),tile('ltk',(.60,.58,.53),(.56,.54,.49),(.36,.34,.31),.5,.22),0);w=polos('dkt',(.66,.61,.50),.9);box('dd',(0,3.3,1.4),(6,.1,2.8),w,0);[box('dd',(s*2.3,1.,1.4),(.1,6,2.8),w,0) for s in(-1,1)];box('ls',(0,3.24,.08),(6,.03,.16),polos('lsk',(.22,.12,.07),.6),0);box('pl',(0,1.6,2.82),(6,8,.05),polos('plk',(.74,.72,.66),.9),0)
    b=polos('brk',(.075,.085,.095),.35,metal=.5,coat=.3);box('br',(1.25,2.95,.55),(.72,.56,1.06),b,.02);box('br2',(1.25,2.672,.55),(.58,.02,.90),polos('htm',(.01,.01,.01),.8),0);e=emp((.94,2.66,.55),-1.9);box('br3',(.30,0,0),(.62,.05,.94),b,.015,par=e);cyl('br4',(.40,-.04,0),.075,.03,polos('krm',(.7,.7,.7),.2,metal=1),rot=(pi/2,0,0),par=e);box('br5',(1.25,2.80,.55),(.56,.3,.02),b,0)
    k=wood('mjk',(.24,.11,.045),(.36,.18,.08));box('mj',(-1.35,2.75,.72),(1.2,.6,.05),k,.01);[box('mk',(-1.35+a*.52,2.75,.35),(.05,.52,.70),k,.004) for a in(-1,1)];box('kom',(-1.45,2.80,1.02),(.50,.05,.34),polos('kmp',(.03,.03,.035),.3),.015);[box('mp',(-.98,2.72,.76+.035*i),(.24,.32,.03),polos('mp%d'%i,c,.8),.003) for i,c in enumerate(((.55,.10,.08),(.12,.32,.18),(.62,.50,.30)))]
    box('jd',(-.05,3.24,1.75),(1.15,.03,.95),NS('jdk',(1.,.90,.72),2.6),0);[box('jk',(-.05+x,3.21,1.75),(.05,.05,1.0),polos('jkk',(.74,.72,.68),.5),0) for x in(-.58,0,.58)];[box('jk',(-.05,3.21,1.75+z),(1.2,.05,.05),polos('jkk',(.74,.72,.68),.5),0) for z in(-.49,.49)]
    light('AREA',(0,1.2,2.7),(0,1.4,0),95,2.,(1,.93,.82));light('AREA',(-.3,3.1,1.9),(0,1,.6),40,1.,(1,.88,.66))
def sapu():   # sapu ijuk; asal di tengah gagang
    e=emp();k=polos('ggs',(.50,.24,.09),.5);cyl('gg',(0,0,.0),.013,1.05,k,bev=0,par=e,N=12);cyl('gg2',(0,0,-.55),.035,.09,polos('gg2',(.60,.07,.06),.5),r2=.02,par=e,N=18);bub('ij',[(.034,-.58),(.085,-.70),(.125,-.85),(.05,-.855)],polos('ijk',(.045,.028,.018),.95,bump=.8,bscale=90),e,28).scale=(1.5,.55,1);MV.append(e);return e
def gerbang(w='kelabu',buka=0.):   # tembok penjara + pintu besi dua daun
    langit(w,-2.6 if w=='siang' else None);box('jl',(0,-1,-.05),(40,14,.1),polos('jln',(.235,.225,.215),.85,noise=.25,scale=1.3,bump=.2,bscale=22),0);box('trt',(0,3.35,.03),(40,1.6,.12),polos('trt',(.36,.34,.31),.8,noise=.2,scale=2.),.01)
    m=polos('tbk',(.44,.42,.37),.9,noise=.26,scale=.8,bump=.2,bscale=8);Y=4.4
    for a,b in((-14,-1.35),(1.35,14)):box('tb',((a+b)/2,Y,2.),(b-a,.4,4.),m,0);box('tba',((a+b)/2,Y,4.05),(b-a,.5,.12),polos('tbt',(.30,.29,.27),.9),0)
    box('tbb',(0,Y,3.62),(2.75,.4,.86),m,0);[box('pil',(s*1.5,Y-.12,2.),(.34,.62,4.),polos('pil',(.36,.35,.32),.9,noise=.2,scale=1.5),.02) for s in(-1,1)]
    p=box('ppn',(0,Y-.26,3.62),(2.3,.06,.46),polos('ppn',(.035,.12,.07),.5),.01);teks('LEMBAGA PEMASYARAKATAN',(0,Y-.295,3.62),.130,polos('hrf',(.92,.90,.82),.6))
    P=[V((x,Y+.16*cs(x*16),4.32+.16*sn(x*16))) for x in np.arange(-6,6,.035)];batang(P,.008,.008,polos('kwt',(.35,.35,.35),.4,metal=.7),5)
    g=polos('gbs',(.040,.105,.075),.42,metal=.35,noise=.12,scale=5);L=[]
    for s in(-1,1):
        e=emp((s*1.33,Y-.05,0));box('gb',(-s*.66,0,1.6),(1.30,.06,3.14),g,.01,par=e);[box('gr',(-s*.66,-.045,z),(1.26,.04,.08),g,.006,par=e) for z in(.25,1.15,2.05,2.95)];[sph('pk',(-s*(.10+.225*i),-.07,z),.017,g,par=e) for i in range(6) for z in(.25,1.15,2.05,2.95)];L.append((e,s));MV.append(e) if buka or w=='siang' else None
    cyl('gg',(1.21,-.09,1.25),.05,.03,polos('krm',(.7,.7,.7),.2,metal=1),rot=(pi/2,0,0),par=L[0][0])   # gagang ikut daun pintu kiri
    def bk(u):
        for e,s in L:e.rotation_euler=(0,0,-s*1.45*u)
    bk(buka);return bk
def jalanmalam():
    langit('malam',.3);box('jl',(0,2,-.05),(40,20,.1),polos('jlm',(.10,.095,.095),.75,noise=.3,scale=1.4,bump=.2,bscale=20),0);box('trt',(0,3.2,.04),(40,1.5,.14),polos('trm',(.24,.225,.21),.8,noise=.2,scale=2),.01);t=polos('tmk',(.34,.27,.20),.9,noise=.3,scale=1.2,bump=.15,bscale=9);box('tm',(0,4.2,.95),(40,.16,1.9),t,0);box('tma',(0,4.2,1.93),(40,.24,.08),polos('tma',(.22,.18,.15),.9),0)
    rumahkp(-3.4,7.4,.06,4.6,3.4,2.5,2,1.8);rumahkp(3.6,7.8,-.08,4.6,3.4,2.5,0,1.8);kelapa(.4,9.5,6.8,1.15,.7,1);lampujl(-.95,2.75,1,330)
def sidang(balik=0):   # ruang sidang; balik=1 melihat ke bangku penonton
    dunia((.36,.31,.25),.8);k=wood('kys',(.115,.046,.018),(.215,.095,.040),.42,(5,5,.8));k2=wood('kys2',(.19,.085,.034),(.30,.145,.065),.40,(5,5,.8));kr=polos('dks',(.60,.53,.42),.9);box('lt',(0,2,-.04),(9,12,.08),tile('lsd',(.42,.36,.29),(.38,.32,.26),(.22,.18,.15),.6,.16),0)
    Y=5.2;box('dd',(0,Y,1.9),(9,.1,3.8),kr,0);[box('dd',(s*3.1,1.5,1.9),(.1,8,3.8),kr,0) for s in(-1,1)];[box('pn',(x,Y-.08,.75),(.80,.05,1.40),k2,.012) for x in np.arange(-3.6,3.7,.90)];box('ls',(0,Y-.09,1.50),(9,.08,.08),k,.006);box('pl',(0,2,3.8),(9,12,.05),polos('pls2',(.70,.65,.56),.9),0)
    if not balik:
        box('mh',(0,3.9,.72),(3.3,.62,1.44),k,.015);[box('mhp',(x,3.575,.74),(.92,.03,1.05),k2,.01) for x in(-1.04,0,1.04)];box('mha',(0,3.84,1.47),(3.5,.82,.07),k2,.012);[(box('krs',(x,4.55,1.75),(.62,.12,1.25),polos('krsm',(.30,.035,.035),.6,sheen=.3),.05)) for x in(-1.04,0,1.04)]
        g=polos('ems',(.72,.50,.17),.28,metal=1);cyl('tb1',(0,Y-.14,2.72),.022,.72,g);sph('tb2',(0,Y-.14,3.12),.05,g);box('tb3',(0,Y-.14,3.00),(.92,.035,.035),g,.008);box('tb4',(0,Y-.14,2.35),(.34,.06,.05),g,.01);[(batang([V((s*.42,Y-.14,3.0)),V((s*.42-.14,Y-.14,2.68))],.005,.005,g,6),batang([V((s*.42,Y-.14,3.0)),V((s*.42+.14,Y-.14,2.68))],.005,.005,g,6),bub('tb5',[(.0,-.06),(.10,-.045),(.16,0),(.0,.0)],g,None,24).__setattr__('location',(s*.42,Y-.14,2.68))) for s in(-1,1)]
        cyl('pl1',(.62,3.80,1.53),.05,.05,k,rot=(0,pi/2,0));[cyl('tb',(s*2.2,4.6,1.35),.02,2.7,g,bev=0) for s in(-1,1)];[box('bd',(-2.2+.26,4.6,z),(.50,.02,.24),polos('bd%d'%i,c,.8),0) for i,(z,c) in enumerate(((2.45,(.70,.02,.02)),(2.21,(.88,.87,.84))))];box('bd3',(2.2-.26,4.6,2.33),(.50,.02,.48),polos('bdh',(.05,.24,.12),.8),0)
    else:
        for j in range(3):[box('bk',(x,2.35+j*.95,.42),(2.1,.38,.06),k2,.012) or box('bk2',(x,2.56+j*.95,.72),(2.1,.05,.52),k,.012) for x in(-1.2,1.2)]
        box('pt',(0,Y-.07,1.15),(1.5,.06,2.3),k2,.01)
    light('AREA',(0,1.4,3.6),(0,1.8,0),150,2.6,(1,.88,.70));light('AREA',(-2.8,1.0,2.6),(.2,1.8,.9),80,1.3,(1,.82,.56));light('AREA',(1.2,4.2,3.5),(0,4.6,2.2),45,1.2,(1,.86,.66))
def kursi(x,y,rz=0):
    e=emp((x,y,0),rz);k=polos('krk',(.13,.052,.022),.45,coat=.2);box('kr',(0,0,.43),(.46,.44,.05),k,.012,par=e);[box('kk',(a*.20,b*.19,.21),(.045,.045,.42),k,.004,par=e) for a in(-1,1) for b in(-1,1)];box('ks',(0,.215,.76),(.46,.04,.58),k,.015,par=e);return e
