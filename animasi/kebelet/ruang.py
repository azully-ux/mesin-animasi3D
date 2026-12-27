"""Rumah temen: ruang makan + WC (dinding nempel), halaman belakang, properti."""
CEPAT={}
YB=2.0
def ruang(wc=1,makan=1,foto=1):
    G={};k=WOOD();w=WHITE();N1['full']=1
    dg=mat('dtg',(.80,.60,.34),.9,noise=.06,scale=2,bump=.3,bscale=30);dg2=mat('dtg2',(.42,.18,.08),.7,noise=.05,scale=2,bump=.2,bscale=30);lt=tile('kr1',(.70,.64,.54),(.64,.58,.48),(.30,.27,.22),.4,.14)
    box('lt',(1.7,-.3,-.03),(3.4,4.8,.06),lt,0);box('db',(1.7,YB+.05,1.85),(3.4,.1,1.9),dg,0);box('db2',(1.7,YB+.05,.45),(3.4,.11,.9),dg2,0);box('ls',(1.7,YB-.006,.905),(3.4,.02,.045),w,.004)
    box('dk',(3.45,-.2,1.85),(.1,4.5,1.9),dg,0);box('dk2',(3.45,-.2,.45),(.11,4.5,.9),dg2,0);box('pf',(.9,-.2,2.83),(5.2,4.5,.06),w,0)
    # dinding pemisah: sisi makan kuning, sisi WC keramik, penampang bata kelihatan
    tl=tile('kwc',(.46,.70,.70),(.40,.64,.66),(.75,.78,.76),.2,.12);L=tl.node_tree.links
    for n in list(tl.node_tree.nodes):
        if n.type=='TEX_BRICK':g=[q for q in tl.node_tree.nodes if q.type=='NEW_GEOMETRY'][0];mp=tl.node_tree.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(pi/2,0,pi/4);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector'])
    bt=mat('bata',(.52,.17,.08),.95,noise=.3,scale=14,bump=.8,bscale=40);sm=mat('semen',(.52,.50,.46),.95,noise=.1,scale=9,bump=.6,bscale=50)
    box('dp',(.0,.95,1.4),(.07,2.1,2.8),sm,0);box('dpa',(.045,.95,1.85),(.02,2.1,1.9),dg,0);box('dpb',(.045,.95,.45),(.024,2.1,.9),dg2,0);box('dpc',(-.045,.95,.95),(.02,2.1,1.9),tl,0);box('dpd',(-.045,.95,2.35),(.02,2.1,.9),w,0)
    for i in range(28):box('bt',(0,-.105,.05+.1*i),(.066 if i%2 else .058,.03,.082),bt,.006)
    if wc:
        X=-.72;box('lw',(X,-.3,-.03),(1.36,4.8,.06),tile('lwc',(.30,.42,.44),(.26,.38,.41),(.6,.62,.6),.3,.10),0);box('wb',(X,YB+.05,.95),(1.4,.1,1.9),tl,0);box('wb2',(X,YB+.05,2.35),(1.4,.1,.9),w,0);box('wk',(-1.45,.0,.95),(.1,4.2,1.9),tl,0);box('wk2',(-1.45,.0,2.35),(.1,4.2,.9),w,0)
        # jendela kecil, jalan kabur
        box('jd',(-1.0,YB-.004,2.15),(.52,.02,.44),NS('lgw',(.80,.92,1),1.5),0)
        for x,z,a,b in((-1.27,2.15,.04,.52),(-.73,2.15,.04,.52),(-1.0,2.38,.58,.04),(-1.0,1.92,.58,.04),(-1.0,2.15,.025,.44)):box('kj',(x,YB-.02,z),(a,.05,b),k,.004)
        G['kloset']=kloset(X+.02,1.50)
        # bak mandi, gayung, keran
        box('bk',(-1.18,.72,.34),(.42,.70,.68),tl,.01);box('bki',(-1.18,.72,.665),(.34,.62,.04),mat('gelapa',(.05,.10,.11),.5),0);gy=emp((-1.12,.50,.70),.5);gm=mat('gyg',(.85,.10,.22),.35,coat=.4);bub('gy',[(.045,0),(.062,.09),(.066,.09),(.050,-.004),(0,-.004)],gm,gy,40);box('gyt',(0,-.15,.080),(.028,.18,.014),gm,.005,par=gy)
        G['keran']=keran((-1.395,.72,1.02),pi/2)
        cyl('em',(-.20,.62,.15),.13,.30,mat('emb',(.08,.25,.62),.35,coat=.3),.16);sb=box('sb',(-1.05,1.02,.70),(.08,.05,.03),mat('sbn',(.35,.75,.30),.35,coat=.5),.012)
        sk=emp((-.13,1.86,0));cyl('sk',(0,0,.20),.012,.36,mat('skt',(.90,.55,.08),.4),par=sk);sph('skb',(0,0,.07),.055,mat('skb',(.86,.86,.82),.9,bump=1,bscale=200),(1,1,.9),par=sk)
        light('AREA',(X,.9,2.74),(X,.9,0),26,.7,(.93,1,.97));light('AREA',(X+.1,-1.0,1.65),(X,1.2,1.0),44,.9,(1,.97,.92))
    # hiasan ruang makan
    G['foto']=[]
    for i,(x,z,a,b,c) in enumerate(((.62,1.92,.34,.44,(.70,.20,.10)),(1.42,2.02,.62,.46,None),(2.22,1.95,.30,.40,(.10,.28,.40)))):
        e=emp((x,YB-.02,z+b/2));box('bk',(0,0,-b/2),(a,.03,b),mat('emas',(.62,.40,.12),.3,metal=.9),.008,par=e);p=RD+'foto_keluarga.png'
        if c is None and os.path.exists(p):
            o=ob('ft',[V((sx*(a-.07)/2,-.018,-b/2+sz*(b-.07)/2)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],None or gambar2('ftk',p),e);u=o.data.uv_layers.new().data
            for j,q in enumerate(((0,0),(1,0),(1,1),(0,1))):u[j].uv=q
        else:box('ft',(0,-.018,-b/2),(a-.06,.006,b-.06),pattern(mat(f'ftp{i}',c or (.5,.3,.2),.5),c or (.5,.3,.2),(.86,.80,.66),4),0,par=e)
        G['foto'].append(e)
    G['jam']=jamdinding((2.75,YB-.03,2.10),12,20,r=.17)
    kl=emp((3.10,YB-.01,1.75));box('kl',(0,0,-.2),(.30,.008,.42),mat('klp',(.92,.90,.85),.7),0,par=kl);box('kl2',(0,-.005,-.05),(.30,.006,.10),mat('klm',(.70,.05,.04),.6),0,par=kl);teks('26',(0,-.012,-.23),.17,mat('klh',(.05,.05,.06),.6),par=kl)
    lp=emp((1.65,.75,2.80));cyl('kb',(0,0,-.30),.006,.60,mat('hitam',(.02,.02,.022),.45),par=lp,bev=0);bub('kp',[(.03,-.58),(.19,-.74),(.195,-.74),(.035,-.565)],mat('kpl2',(.10,.30,.16),.35,coat=.5),lp,48);sph('bl',(0,0,-.70),.045,NS('blm',(1,.86,.62),7),par=lp);G['lampu']=lp
    light('POINT',(1.65,.75,1.98),(0,0,0),30,.06,(1,.82,.58)).data.shadow_soft_size=.10
    light('AREA',(1.9,-2.0,2.4),(1.6,1.2,.9),74,2.0,(1,.94,.86));light('AREA',(1.6,.2,2.7),(1.6,.8,0),30,1.6,(1,.92,.80));light('AREA',(3.2,-.8,1.6),(1.2,1.2,1.0),20,1.0,(1,.86,.66));dunia((.80,.78,.74),.36)
    if makan:G.update(meja())
    return G
def gambar2(n,f):
    m=mat(n,(1,1,1),.45,coat=.3);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f,check_existing=True);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color']);return m
def kloset(x,y,tutup=1):
    e=emp((x,y,0));pc=mat('porselen',(.90,.90,.87),.12,coat=.9);b=emp((0,-.04,0));b.parent=e;b.scale=(1,1.28,1)
    bub('kl',[(0,.0),(.115,.0),(.110,.10),(.120,.20),(.172,.33),(.188,.385),(.186,.400),(.150,.402),(.135,.36),(.115,.27),(.07,.20),(0,.18)],pc,b,72)
    G={'e':e,'b':b};G['air']=cyl('airk',(0,0,.235),.095,.004,airm(),bev=0,N=48,par=b)
    dk=[];d=emp((0,0,.405));d.parent=b;bub('dk',[(.128,.0),(.128,.018),(.150,.026),(.186,.020),(.192,.004),(.186,0)],mat('dkk',(.86,.86,.84),.3,coat=.4),d,72)
    box('tk',(0,.30,.58),(.40,.17,.36),pc,.03,par=e);box('tkt',(0,.30,.775),(.43,.20,.035),pc,.014,par=e);G['tombol']=cyl('tb',(0,.30,.797),.030,.014,mat('krom',(.80,.81,.83),.12,metal=1),par=e);box('lh',(0,.245,.30),(.20,.13,.30),pc,.04,par=e)
    if tutup:tp=emp((0,.185,.43));tp.parent=e;q=cyl('ttp',(0,0,.20),.185,.018,mat('dkk',(.86,.86,.84),.3,coat=.4),rot=(pi/2-.12,0,0),par=tp,N=64);q.scale=(1,1.12,1)
    return G
def airm():
    m=mat('airkl',(.25,.66,.86),.04,coat=1,emit=.22);B=bsdf(m);B.inputs['Alpha'].default_value=.62;return m
def keran(loc,rot):
    e=emp(loc,rot);kr=mat('krom',(.80,.81,.83),.12,metal=1);cyl('p',(0,-.06,0),.016,.13,kr,rot=(pi/2,0,0),par=e);cyl('p0',(0,-.004,0),.034,.012,kr,rot=(pi/2,0,0),par=e);sph('p1',(0,-.075,0),.024,kr,par=e);cyl('p2',(0,-.13,.0),.014,.09,kr,rot=(pi/2,0,0),par=e);cyl('p3',(0,-.172,-.022),.015,.055,kr,par=e);sph('p4',(0,-.172,.004),.0155,kr,par=e)
    t=emp((0,-.075,.030));t.parent=e;cyl('h',(0,0,.008),.009,.03,kr,par=t);box('hb',(0,0,.028),(.085,.018,.012),mat('hdl',(.75,.06,.04),.3,coat=.5),.006,par=t);return {'e':e,'putar':t,'ujung':(0,-.172,-.052)}
MJ=(1.65,.75);MZ=.755
def kursi(x,y,r):
    e=emp((x,y,0),r);k=WOOD();box('dd',(0,.02,.43),(.42,.42,.04),k,.01,par=e);[box('kk',(a,b,.21),(.04,.04,.42),k,.006,par=e) for a in(-.18,.18) for b in(-.15,.20)];[box('sd',(a,.225,.68),(.035,.03,.52),k,.006,par=e) for a in(-.18,.18)];[box('sr',(0,.225,z),(.36,.022,.07),k,.006,par=e) for z in(.66,.80,.91)];return e
def meja():
    k=WOOD();x,y=MJ;box('mj',(x,y,MZ-.03),(1.72,.86,.035),k,.01);[box('mk',(x+a,y+b,.36),(.06,.06,.72),k,.008) for a in(-.76,.76) for b in(-.34,.34)]
    tp=pattern(mat('tpl',(.7,.1,.08),.95,sheen=.4),(.72,.09,.06),(.88,.82,.72),6.5);vs=[];fs=[];a,b=.875,.445   # taplak
    pr=[(-a,-b),(a,-b),(a,b),(-a,b)];P_=[]
    for i in range(4):
        p,q=V(pr[i]),V(pr[(i+1)%4]);n=int((q-p).length/.02)
        for j in range(n):P_.append((p.lerp(q,j/n),V((q-p)).normalized()))
    n=len(P_)
    for r,(z,o_) in enumerate(((MZ-.008,-.01),(MZ-.012,.004),(MZ-.06,.012),(MZ-.14,.018),(MZ-.21,.022))):
        for i,(p,d) in enumerate(P_):w=o_+.012*sn(i*.42+.5*sn(i*.1))*r/4;vs.append(V((x+p.x+d.y*w,y+p.y-d.x*w,z)))
        if r:
            for i in range(n):s_=(r-1)*n+i;t_=(r-1)*n+(i+1)%n;fs.append((s_,t_,t_+n,s_+n))
    fs.append(tuple(range(n)));ob('tpl',vs,fs,tp);G={'brg':[]};pt=mat('piring',(.90,.89,.85),.15,coat=.7);BR=G['brg']
    def taruh(dx,dy,j=1.):e=emp((x+dx,y+dy,MZ));BR.append((e,j,len(BR)*1.7));return e
    ns=mat('nasi',(.93,.92,.87),.7,noise=.05,scale=90,bump=1.,bscale=130)
    def piring(e,r=.105):bub('pr',[(0,.004),(r*.6,.004),(r,.020),(r+.004,.018),(r*.6,-.001),(0,-.001)],pt,e,56)
    tm=mat('tmp',(.60,.33,.09),.7,noise=.35,scale=45,bump=.9,bscale=70);ky=mat('kang',(.05,.20,.03),.5,noise=.4,scale=30,coat=.4);rg=np.random.default_rng(2)
    for dx,dy in((-.66,.0),(.66,.0),(-.50,.29),(0,.29),(.50,.29)):
        e=taruh(dx,dy);piring(e);sph('ns',(-.02,.01,.022),.052,ns,(1,1,.62),par=e,noise=.12,seed=int(9+dx*9));box('tp',(.052,-.02,.020),(.05,.04,.014),tm,.004,rot=(0,0,.5),par=e);sph('kk',(.03,.05,.018),.024,ky,(1.2,.9,.5),noise=.5,par=e,seed=3)
    for dx,dy in((-.62,-.24),(.60,-.24),(-.30,.22),(.20,.20),(.70,.24)):
        e=taruh(dx,dy,1.5);kc=mat('gls',(.80,.90,.92),.04,coat=1);bsdf(kc).inputs['Alpha'].default_value=.13;cyl('gl',(0,0,.058),.032,.115,kc,.038,par=e);cyl('th',(0,0,.043),.029,.08,mat('teh',(.36,.10,.012),.06,coat=1),.033,par=e)
    # sayur asem
    e=taruh(.02,-.06,.6);bub('mk',[(0,0),(.07,.0),(.075,.012),(.140,.075),(.144,.075),(.080,.004),(0,.0)],mat('mkk',(.10,.22,.50),.15,coat=.8),e,64);sk=mat('kuah',(.62,.30,.06),.08,coat=1);vs=[V((0,0,.062))];fs=[];NR,NA=14,48
    for r in range(1,NR+1):
        for a_ in range(NA):f=2*pi*a_/NA;vs.append(V((.128*r/NR*cs(f),.128*r/NR*sn(f),.062)))
        for a_ in range(NA):
            q=(a_+1)%NA
            if r==1:fs.append((0,1+a_,1+q))
            else:s_=1+(r-2)*NA;fs.append((s_+a_,s_+NA+a_,s_+NA+q,s_+q))
    G['kuah']=ob('kuah',vs,fs,sk,e);G['mangkok']=e;IS=[]
    for i in range(9):f=i*2.4;r=.03+.008*i;c=[(.80,.60,.08),(.10,.30,.05),(.55,.10,.04)][i%3];IS.append(sph('is',(r*cs(f),r*sn(f),.064),.014+.004*(i%3),mat(f'isi{i%3}',c,.4,coat=.3),(1.3,.9,.6),par=e))
    G['isi']=IS;sd=cyl('sd',(.10,-.02,.11),.005,.20,mat('krom',(.80,.81,.83),.12,metal=1),rot=(0,.9,.3),par=e)
    e=taruh(-.32,-.12);piring(e,.115);[box('tp',(.035*cs(i*2.1)*(1+.4*(i%2)),.035*sn(i*2.1),.018+.012*(i//3)),(.055,.045,.014),tm,.004,rot=(.1*sn(i),.1,i*1.3),par=e) for i in range(8)]
    e=taruh(.34,-.14);bub('ck',[(0,0),(.035,0),(.058,.035),(.061,.035),(.04,-.002)],mat('cobek',(.10,.095,.09),.95,bump=1,bscale=80),e,40);sph('sm',(0,0,.024),.045,mat('sambal',(.62,.035,.01),.3,noise=.4,scale=70,bump=.8,bscale=90,coat=.6),(1,1,.35),noise=.2,par=e)
    e=taruh(.56,.10,.5);km=mat('klg',(.70,.06,.04),.3,coat=.6);box('kg',(0,0,.12),(.17,.17,.235),km,.012,par=e);cyl('kc',(0,-.0875,.12),.055,.004,mat('gls2',(.75,.62,.42),.2,coat=1),rot=(pi/2,0,0),par=e);cyl('kt',(0,0,.250),.062,.022,mat('kgt',(.88,.72,.12),.3,coat=.5),par=e);teks('KERUPUK',(0,-.0885,.200),.034,mat('kgx',(.95,.85,.25),.4),par=e);G['kaleng']=e
    return G
def terbang(n,p0,sd,sbr=(.9,.9),v0=(1.6,3.0),bikin=None,lama=.9):   # benda beterbangan: posisi balistik
    rg=np.random.default_rng(sd);L=[]
    for i in range(n):o=bikin(i);a=rg.uniform(0,2*pi);L.append((o,V(p0)+V((rg.normal()*.03,rg.normal()*.03,0)),V((cs(a)*rg.uniform(.1,sbr[0]),sn(a)*rg.uniform(.1,sbr[1]),rg.uniform(*v0))),rg.uniform(0,lama),rg.uniform(-9,9,3)));MV.append(o)
    def f(t,lantai=.77):
        for o,p,v,t0,w in L:
            u=t-t0;o.scale=(1,)*3 if u>0 else (0,)*3
            if u>0:
                q=p+v*u+V((0,0,-4.9*u*u));o.rotation_euler=tuple(w*u)
                if q.z<.02:q.z=.02;o.rotation_euler=(0,0,w[2])
                o.location=q
    return f
def duduk(h,yk=-.42,zk=.455,lb=.11,dz=0):
    hz=h.H['upperleg01.L'].z;fz=h.H['foot.L'].z;return {'root':((0,.02,zk+.10+dz-hz),(0,0,0)),'foot.L':((lb,yk,fz),(.05,-1,.4)),'foot.R':((-lb,yk-.02,fz),(-.05,-1,.4))}
def keringat(h,n=9):
    m=mat('air',(.80,.66,.56),.03,coat=1);bsdf(m).inputs['Alpha'].default_value=.42;bsdf(m).inputs['Specular IOR Level'].default_value=1.;D=[sph('kr',(0,0,0),.0034,m,(1,.75,1.35)) for _ in range(n)]
    def f(t,k):
        up()
        for i,o in enumerate(D):
            x=[-.050,.048,-.030,.034,.058,-.060,.008,.062,-.056][i];z=h.eyeC[0].z+[.040,.044,.046,.044,.010,.006,.042,-.02,-.03][i]-.022*((t*.45+i*.23)%1);r=h.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];o.location=kpl(h,r if r else (x,-.1,z));s=k*(.8+.6*(i%3)/2);o.scale=(s,s*.75,s*1.3)
    return f
def ayam(c=(.45,.16,.04)):
    e=emp();b=mat('ayb'+str(c),c,.85,noise=.35,scale=40,bump=.9,bscale=60,sheen=.4);hk=mat('ayh',(.02,.03,.025),.5,sheen=.5);mr=mat('aym',(.72,.03,.02),.45);kn=mat('ayk',(.80,.50,.08),.5)
    sph('b',(0,0,0),.095,b,(.85,1.35,.95),noise=.12,par=e);S_=[sph('sy',(s*.075,.02,.01),.075,b,(.28,1.25,.75),noise=.15,par=e) for s in(-1,1)]
    for i in range(7):o=sph('ek',(.012*(i-3),.155+.008*(i%2),.075+.012*(i%3)),.055,hk,(.16,.55,1.15),par=e);o.rotation_euler=(-.75-.08*(i%3),.10*(i-3),0)
    k=emp((0,-.09,.05));k.parent=e;sph('l',(0,-.015,.045),.045,mat('ayl',(.62,.30,.06),.8,noise=.3,scale=50,bump=.8,bscale=70),(.85,.85,1.5),par=k);sph('kp',(0,-.030,.115),.032,b,par=k)
    for i in range(4):sph('jg',(0,-.048+.018*i,.150+.006*sn(i*1.2)),.013,mr,(.4,1,1.35),par=k)
    [sph('gm',(s*.008,-.052,.086),.011,mr,(.6,.7,1.5),par=k) for s in(-1,1)];o=cyl('pr',(0,-.070,.113),.011,.032,kn,.001,rot=(pi/2,0,0),par=k,N=16);[ (sph('mt',(s*.027,-.042,.122),.0075,mat('ayw',(.9,.85,.7),.2,coat=1),par=k),sph('mp',(s*.032,-.045,.122),.0042,hk,par=k)) for s in(-1,1)]
    [cyl('kk',(s*.03,.0,-.12),.007,.09,kn,par=e) for s in(-1,1)];return e,k,S_
def halaman(arah='dinding',retak=0):   # arah: dinding (lihat +Y) / warga (lihat -Y)
    N1['full']=1;w=WHITE();k=WOOD();rm=mat('rmp',(.10,.23,.05),.95,noise=.5,scale=7,bump=1.,bscale=120);tn=mat('tnh',(.34,.22,.13),.95,noise=.3,scale=3,bump=.9,bscale=60)
    box('tnh',(0,-2,-.05),(24,16,.1),rm,0);box('jl',(.1,-1.2,.002),(3.4,3.2,.012),tn,0)
    B=[box('langit',(0,s*22,7),(120,.02,110),NS('langit2',(.20,.46,.98),1.15),0) for s in(-1,1)];[setattr(o,'visible_shadow',False) for o in B];G={}
    dg=mat('dlr',(.84,.62,.30),.92,noise=.08,scale=2,bump=.5,bscale=35);dg2=mat('dlr2',(.34,.15,.08),.8,noise=.08,scale=2,bump=.3,bscale=30)
    if arah=='dinding':
        for a,b,c,d in((-5,-1.0,0,3),(-.46,5,0,3),(-1.0,-.46,0,1.72),(-1.0,-.46,2.20,3)):
            for z0,z1,m in((c,min(d,.7),dg2),(max(c,.7),d,dg)):
                if z1>z0:box('dd',((a+b)/2,1.06,(z0+z1)/2),(b-a,.12,z1-z0),m,0)
        for x,z,a,b in((-1.0,1.96,.05,.54),(-.46,1.96,.05,.54),(-.73,2.21,.60,.05),(-.73,1.71,.62,.06)):box('kj',(x,1.0,z),(a,.10,b),w,.006)
        box('dlm',(-.73,1.9,1.9),(1.2,.02,1.4),mat('dlmw',(.30,.42,.42),.8),0);gt=mat('gtg',(.42,.12,.05),.8,noise=.2,scale=6,bump=.6,bscale=8)
        for i in range(34):cyl('gt',(-4.1+.25*i,.62,2.98),.135,1.0,gt,rot=(pi/2-.35,0,0),bev=0,N=20)
        box('lsp',(0,.22,2.80),(10,.04,.18),k,.005);pot(1.9,.72,2,1.2);pot(-1.75,.70,4,1.1);cyl('pp',(1.45,.98,1.4),.035,2.8,w,bev=0);cyl('em',(-1.42,.66,.15),.12,.30,mat('emb',(.08,.25,.62),.35,coat=.3),.15)
        G['jd']=(-.73,1.0,1.96)
        if retak:G['retak']=retakan((.62,.996,1.45))
    else:
        tb=mat('tbk',(.62,.52,.40),.95,noise=.1,scale=2,bump=.4,bscale=25);box('tb',(0,-6.4,.95),(24,.2,1.9),tb,0);box('tb2',(0,-6.4,1.93),(24,.34,.08),mat('gt2',(.42,.12,.05),.8),.01)
        for i,(x,r_,z) in enumerate(((-4.6,1.5,3.2),(-2.6,1.1,2.8),(-.4,1.3,3.3),(1.7,1.0,2.7),(3.7,1.5,3.2))):pohon(x,-8.2,r_,z,i+3)
        for i in range(13):pohon(-6+i*1.05,-9.6,1.1,2.4+.25*sn(i*5),40+i)
        for x in(-2.6,2.7):cyl('tj',(x,-4.4,1.0),.03,2.0,mat('besi3',(.08,.08,.09),.4),bev=0)
        cyl('tl',(.05,-4.4,1.92),.006,5.3,w,rot=(0,pi/2,0),bev=0)
        for i,(x,c,a,b) in enumerate(((-2.1,(.75,.12,.10),.5,.6),(-1.45,(.85,.80,.70),.42,.7),(1.5,(.10,.30,.55),.5,.6),(2.15,(.85,.60,.10),.45,.55))):curtain(x,-4.4,1.92-b,1.92,a,mat(f'jmr{i}',c,.9,sheen=.4),3)
        pot(-2.5,-3.2,3,1.2);pot(2.6,-3.4,5,1.2)
    s=1 if arah=='dinding' else -1
    light('SUN',(3*1,-5 if s>0 else 4,8),(0,0,.5),3.6,col=(1,.90,.74));light('AREA',(-2.5,-3.5*s,3.4),(0,.2,1.2),130,3,(.86,.93,1));dunia((.62,.78,1),.55);return G
def retakan(p):
    rg=np.random.default_rng(12);hk=mat('rtk',(.030,.022,.018),.95);e=emp(p);bt=mat('bata',(.52,.17,.08),.95,noise=.3,scale=14,bump=.8,bscale=40)
    def jalur(a,d,n,l,w):
        L=[V(a)];q=V(d).normalized()
        for i in range(n):q=(q+V((rg.normal()*.55,0,rg.normal()*.30))).normalized();q=(q*.6+V(d).normalized()*.5).normalized();L.append(L[-1]+q*l*rg.uniform(.6,1.3))
        vs=[];fs=[]
        for i,c in enumerate(L):
            t=(L[min(i+1,len(L)-1)]-L[max(i-1,0)]).normalized();s=V((t.z,0,-t.x));h_=w*(1-i/len(L))**.7*rg.uniform(.6,1.3)+.0012;vs+=[c-s*h_,c+s*h_]
            if i:b=2*i;fs.append((b-2,b-1,b+1,b))
        o=ob('rt',vs,fs,hk,e,False);o.location.y=-.004;return L
    A=jalur((-.03,0,-.75),(.10,0,1),38,.055,.034)
    for i,s,z,m in((6,1,-.25,5),(12,-1,.35,4),(17,1,.15,7),(22,-1,-.35,5),(28,1,.5,5),(32,-1,.1,4)):
        B=jalur(A[i],(s,0,z),m,.048,.013)
    for i in(13,24):   # plester lepas, bata kelihatan
        c=A[i];n=11;vs=[V((c.x+.0+.12*(1+.35*rg.normal()*.6)*cs(f),0,c.z+.09*(1+.3*rg.normal()*.6)*sn(f))) for f in np.linspace(0,2*pi,n,endpoint=False)];o=ob('pl',vs,[tuple(range(n))],mat('semen2',(.40,.36,.31),.98,noise=.2,scale=20,bump=1,bscale=50),e,False);o.location.y=-.0015
        for a in range(3):box('btr',(c.x-.03+.05*(a%2),.004,c.z-.045+.045*a),(.10,.016,.036),bt,.004,par=e)
    pl=emp((-.50,-.012,.02));pl.parent=e;pl.scale=(1.18,)*3;em=mat('emas2',(.75,.52,.16),.28,metal=.9);hj=mat('plk',(.015,.045,.03),.35,coat=.5);box('pk',(0,0,0),(.54,.018,.36),em,.008,par=pl);box('pk2',(0,-.010,0),(.50,.006,.32),hj,.004,par=pl);tk=mat('plt',(.92,.72,.28),.3,metal=.6)
    for s,z,u in(('MENGENANG',.110,.048),('TRAGEDI',.045,.082),('2008',-.045,.105),('KORBAN: 3 GENTENG, 1 AYAM',-.122,.032)):teks(s,(0,-.0145,z),u,tk,par=pl)
    [cyl('pu',(a,-.012,b),.010,.008,em,rot=(pi/2,0,0),par=pl) for a in(-.235,.235) for b in(-.145,.145)];return e
