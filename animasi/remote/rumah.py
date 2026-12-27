"""Rumah: ruang tamu + teras + jalan dalam satu set; dapur terpisah. mode: sore / besok / malam"""
def jamdinding(loc,j,mn,rot=0,par=None,r=.15):   # menghadap -Y
    e=emp(loc,rot);e.parent=par;hk=mat('jhk',(.03,.03,.035),.35,coat=.4);cyl('jb',(0,0,0),r,.035,mat('jkn',(.62,.05,.035),.3,coat=.6),rot=(pi/2,0,0),par=e,N=64,bev=.006);cyl('jm',(0,-.012,0),r*.90,.018,mat('jpt',(.90,.88,.82),.5),rot=(pi/2,0,0),par=e,N=64,bev=.002)
    for i in range(12):
        a=pi/6*i;teks(str(i or 12),(r*.72*sn(a),-.0225,r*.72*cs(a)),r*.21,hk,par=e).data.extrude=.0005
    for i in range(60):
        a=pi/30*i;o=box('jt',(r*.86*sn(a),-.0222,r*.86*cs(a)),(r*.012,.001,r*(.05 if i%5==0 else .025)),hk,0,par=e);o.rotation_euler=(0,a,0)
    H_=[]
    for l,w,y in((.48,.055,-.025),(.70,.035,-.028),(.76,.012,-.031)):q=emp((0,y,0));q.parent=e;box('jr',(0,0,r*l*.42),(r*w,.002,r*l*1.16),hk if w>.02 else mat('jmr',(.8,.03,.02),.4),.0005,par=q);H_.append(q)
    cyl('jp',(0,-.033,0),r*.05,.006,hk,rot=(pi/2,0,0),par=e)
    def f(j,mn,s=0):H_[0].rotation_euler=(0,2*pi*(j%12+mn/60)/12,0);H_[1].rotation_euler=(0,2*pi*mn/60,0);H_[2].rotation_euler=(0,2*pi*s/60,0)
    f(j,mn);return f
def pohon(x,y,r,z,sd,c=(.05,.19,.03)):sph('daun',(x,y,z),r,mat('daun',c,.85,noise=.5,scale=9,bump=.8,bscale=14),noise=.5,seed=sd)
def pot(x,y,sd=0,s=1.):
    e=emp((x,y,0));bub('pt',[(.09*s,0),(.125*s,.20*s),(.135*s,.20*s),(.135*s,.235*s),(.115*s,.235*s),(.10*s,.21*s),(0,.21*s)],mat('ptm',(.42,.14,.06),.8,bump=.3,bscale=60),e);rg=np.random.default_rng(sd);dn=mat('dnp',(.05,.20,.04),.55,noise=.3,scale=12)
    for i in range(26):
        a=rg.uniform(0,2*pi);l=rg.uniform(.22,.42)*s;b=rg.uniform(.25,1.05);vs=[];fs=[]
        for k in range(7):
            u=k/6;p=V((l*sn(b)*u*cs(a),l*sn(b)*u*sn(a),.21*s+l*(cs(b)*u-.55*u*u*sn(b))+.10*s*u));w=.026*s*sn(pi*min(1,u*.92+.08))**.8;sd_=V((-sn(a),cs(a),0));vs+=[p-sd_*w,p+V((0,0,-.006*s)),p+sd_*w]
            if k:q=3*k;fs+=[(q-3,q-2,q+1,q),(q-2,q-1,q+2,q+1)]
        ob('dl',vs,fs,dn,e)
    return e
def kursiplastik(x,y,r,c=(.03,.25,.12)):
    e=emp((x,y,0),r);m=mat('kp'+str(c),c,.4,coat=.3);box('dd',(0,0,.43),(.42,.42,.03),m,.012,par=e);box('sd',(0,.20,.68),(.40,.025,.42),m,.012,rot=(-.12,0,0),par=e);[box('kk',(a,b,.21),(.035,.035,.43),m,.008,rot=(b*.25,-a*.25,0),par=e) for a in(-.18,.18) for b in(-.18,.18)];[box('ln',(a*.215,.0,.62),(.035,.40,.03),m,.01,par=e) for a in(-1,1)];return e
def rumah(mode='sore',isi=1,pintu=1.75,jam=(17,10),luar=1):
    G={};k=WOOD();w=WHITE();dg=mat('dtg',(.42,.56,.47),.9,noise=.06,scale=2,bump=.3,bscale=30);dg2=mat('dtg2',(.16,.30,.25),.7,noise=.05,scale=2,bump=.2,bscale=30);lt=tile('kr1',(.72,.66,.56),(.66,.60,.50),(.30,.27,.22),.4,.14);yb=2.5;xk=2.3
    box('lt',(0,0,-.03),(2*xk,2*yb+.1,.06),lt,0)
    for s in(-1,1):box('sm',(s*(xk+.05),0,1.95),(.1,5.2,2.1),dg,0);box('sm2',(s*(xk+.05),0,.45),(.11,5.2,.9),dg2,0);box('ls',(s*(xk-.006),0,.905),(.02,5.2,.045),w,.004)
    box('blk',(0,-yb-.05,1.95),(4.8,.1,2.1),dg,0);box('blk2',(0,-yb-.05,.45),(4.8,.11,.9),dg2,0);box('ls',(0,-yb+.006,.905),(4.6,.02,.045),w,.004);box('pf',(0,0,2.95),(4.8,5.3,.06),w,0)
    # dinding depan: pintu x -.95...-.05, jendela x .62..1.72
    for a,b,c,d in((-xk,-.95,0,3),(-.05,.62,0,3),(1.72,xk,0,3),(-.95,-.05,2.12,3),(.62,1.72,0,.95),(.62,1.72,2.05,3)):
        for z0,z1,m in((c,min(d,.9),dg2),(max(c,.9),d,dg)):
            if z1>z0:box('dp',((a+b)/2,yb+.06,(z0+z1)/2),(b-a,.12,z1-z0),m,0)
    for x in(-.975,-.025):box('ks',(x,yb+.05,1.06),(.07,.17,2.12),k)
    box('ks',(-.5,yb+.05,2.14),(1.02,.17,.07),k)
    for z in(.95,2.05):box('ks',(1.17,yb+.05,z),(1.2,.17,.06),k)
    for x in(.62,1.17,1.72):box('ks',(x,yb+.05,1.5),(.055,.16,1.1),k)
    for x in(.80,.98,1.36,1.54):cyl('tr',(x,yb+.06,1.5),.008,1.08,mat('besi3',(.08,.08,.09),.4),bev=0)
    e=emp((-.94,yb-.01,0));pd=wood('pintu',(.25,.10,.035),(.42,.20,.08));box('pintu',(.44,0,1.05),(.86,.045,2.08),pd,par=e)
    for z,h in((.50,.72),(1.48,.90)):
        for s in(-1,1):box('pn',(.44,s*.028,z),(.60,.02,h),pd,.010,par=e);box('pn',(.44,s*.040,z),(.46,.016,h-.14),pd,.010,par=e)
    kn=mat('kuningan',(.72,.48,.16),.25,metal=1);[cyl('gg',(.78,s*.05,1.02),.012,.10,kn,rot=(pi/2,0,0),par=e) for s in(-1,1)];e.rotation_euler=(0,0,-pintu);G['pintu']=e
    gm=mat('gdr',(.70,.42,.10),.9,sheen=.4);curtain(.62,yb-.09,.70,2.22,.36,gm,4);curtain(1.72,yb-.09,.70,2.22,.36,gm,4);cyl('rl',(1.17,yb-.09,2.24),.012,1.5,k,rot=(0,pi/2,0))
    G['jam']=jamdinding((.28,yb-.03,2.28),*jam,r=.17)
    if luar:   # teras, pagar, jalan
        ub=tile('tr1',(.40,.16,.10),(.34,.13,.08),(.22,.18,.15),.3,.35);box('trs',(0,yb+.95,-.05),(5.6,1.9,.06),ub,0);box('atp',(0,yb+1.0,2.86),(6.2,2.5,.07),w,.01);gt=mat('gtg',(.42,.12,.05),.8,noise=.2,scale=6,bump=.6,bscale=8)
        vs=[];fs=[];NX,NY=200,16
        for j in range(NY+1):
            for i in range(NX+1):x=-3.6+7.2*i/NX;v=j/NY;vs.append(V((x,yb-.05+2.55*v,3.62-.72*v+.030*abs(sn(x*pi/.22))-.022*((v*8)%1))))
            if j:
                for i in range(NX):q=(j-1)*(NX+1)+i;fs.append((q,q+1,q+NX+2,q+NX+1))
        ob('gt',vs,fs,gt);box('lsp',(0,yb+2.46,2.90),(7.2,.04,.20),WOOD(),.005)
        for x in(-2.55,2.55):box('tg',(x,yb+1.75,1.4),(.22,.22,2.85),w,.01);box('tg2',(x,yb+1.75,.30),(.28,.28,.62),dg2,.01)
        for x in(-3.3,3.3):box('sp',(x,yb+.06,1.5),(2.0,.12,3),dg,0)
        box('hlm',(0,6.0,-.08),(14,3.4,.06),mat('smn',(.34,.33,.31),.95,noise=.15,scale=3,bump=.5,bscale=40),0)
        pg=mat('pgr',(.07,.20,.16),.4,metal=.4)
        for a,b in((-4.6,-1.25),(.55,4.6)):
            box('pgb',((a+b)/2,6.1,.22),(b-a,.12,.50),dg2,.01);n=int((b-a)/.13)
            for i in range(n+1):cyl('pj',(a+(b-a)*i/n,6.1,.80),.009,.72,pg,bev=0,N=8)
            for z in(.62,1.12):box('ph',((a+b)/2,6.1,z),(b-a,.025,.03),pg,.004)
        for x in(-1.25,.55):box('tp',(x,6.1,.65),(.18,.18,1.36),w,.01);box('tp2',(x,6.1,1.36),(.24,.24,.07),dg2,.01)
        box('jln',(0,9.6,-.10),(26,4.0,.06),mat('asp',(.055,.055,.060),.92,noise=.25,scale=4,bump=.9,bscale=90),0);box('trt',(0,7.62,-.06),(26,.28,.10),mat('trt',(.45,.44,.41),.9,noise=.1,scale=6,bump=.4,bscale=40),.01)
        [box('mrk',(-9+2.4*i,9.6,-.069),(1.2,.10,.004),mat('mrkm',(.75,.74,.70),.8,noise=.15,scale=20),0) for i in range(9)]
        tb=mat('tbk',(.62,.52,.40),.95,noise=.1,scale=2,bump=.4,bscale=25);box('tb',(0,12.1,1.0),(26,.2,2.2),tb,0);box('tb2',(0,12.05,2.13),(26,.34,.08),mat('gt2',(.42,.12,.05),.8),.01)
        for i,(x,r_,z) in enumerate(((-6,1.5,3.2),(-3.3,1.1,2.9),(-.6,1.4,3.5),(2.2,1.0,2.8),(4.6,1.6,3.4),(7.4,1.3,3.0))):pohon(x,13.6,r_,z,i+3)
        for i in range(15):pohon(-7+i*1.05,14.9,1.15,2.55+.25*sn(i*5),40+i)
        pot(-2.1,yb+1.35,1);pot(1.9,yb+1.4,2,1.15);pot(2.25,yb+.55,3,.9);pot(-1.5,5.6,4,1.2);pot(1.15,5.55,5,1.1)
        lk=[box('langit',(0,24,7),(60,.02,30),mat('langit',(1,1,1),1,emit=1),0)];lk[0].visible_shadow=False
        if mode=='malam':cyl('ln',(-.5,yb+1.0,2.80),.09,.03,NS('lnt',(1,.80,.48),9));cyl('tl',(3.4,8.0,2.2),.045,4.6,mat('tlm',(.15,.16,.17),.5,metal=.6));sph('tlp',(3.2,7.8,4.4),.14,NS('tlpm',(1,.72,.35),14))
    if isi:perabot(mode)
    B_=bsdf(bpy.data.materials['langit']) if luar else None
    if mode=='sore':
        if B_:B_.inputs['Emission Color'].default_value=(1,.62,.32,1);B_.inputs['Emission Strength'].default_value=1.9
        dunia((.80,.72,.68),.34);light('SUN',(5,14,6.0),(0,1,0),5.0,col=(1,.72,.42));light('AREA',(1.17,yb+.3,1.5),(0,0,.6),70,1.1,(1,.80,.55));light('AREA',(-.5,yb+.3,1.4),(-.4,0,.5),55,1.0,(1,.82,.60));light('AREA',(0,.2,2.86),(0,.2,0),46,1.8,(1,.93,.82));light('AREA',(.6,-2.2,2.4),(0,1.2,1.0),40,1.6,(1,.94,.86))
    elif mode=='besok':
        if B_:B_.inputs['Emission Color'].default_value=(.78,.84,.90,1);B_.inputs['Emission Strength'].default_value=1.35
        dunia((.74,.80,.86),.60);light('AREA',(0,9,9),(0,4,0),900,9,(.90,.95,1));light('AREA',(1.17,yb+.3,1.5),(0,0,.6),60,1.1,(.85,.93,1));light('AREA',(-.5,yb+.3,1.4),(-.4,0,.5),60,1.0,(.86,.93,1));light('AREA',(0,-.3,2.86),(0,-.3,0),34,1.8,(.92,.96,1))
    else:
        if B_:B_.inputs['Emission Color'].default_value=(.060,.095,.26,1);B_.inputs['Emission Strength'].default_value=1.
        dunia((.10,.14,.34),.30);light('AREA',(0,.2,2.86),(0,.2,0),40,1.5,(1,.76,.48));light('AREA',(-.5,yb+1.0,2.7),(-.5,yb+1.4,0),36,.6,(1,.74,.42));light('AREA',(3.2,7.6,4.2),(1,8.2,0),260,.5,(1,.66,.30));light('AREA',(0,12,8),(0,7,0),160,7,(.35,.48,1));light('AREA',(.6,-2.2,2.2),(0,1.4,1.0),16,1.6,(1,.82,.60))
    return G
def perabot(mode):
    k=WOOD();w=WHITE()
    if mode!='besok':
        m=mat('sfm',(.10,.24,.33),.8,bump=.25,bscale=30,sheen=.4);sofa(-1.78,.55,pi/2,1.75,m);bt=[mat('bt1',(.85,.45,.06),.9,sheen=.4,bump=.3,bscale=40),mat('bt2',(.72,.12,.08),.9,sheen=.4,bump=.3,bscale=40)]
        for i,(y,r) in enumerate(((1.05,.25),(.12,-.2))):b=box('bt',(-1.80,y,.62),(.15,.40,.38),bt[i],.07);b.rotation_euler=(0,-.30,r)
        kp=pattern(mat('krp',(.4,.1,.08),.98,sheen=.5),(.45,.10,.05),(.80,.56,.22),3.2);box('krp',(-.55,.35,.008),(1.35,1.9,.016),kp,.006)
        e=emp((-.72,.45,0));box('mj',(0,0,.38),(.56,.95,.04),k,.012,par=e);box('mj2',(0,0,.17),(.48,.85,.02),k,.006,par=e);[box('kk',(a,b,.19),(.045,.045,.38),k,par=e) for a in(-.24,.24) for b in(-.42,.42)]
        for i,(x,y) in enumerate(((-.10,.28),(.08,.22),(-.06,.10))):cyl('tp',(x,y,.465),.055,.12,mat(f'ku{i}',[(.75,.45,.10),(.55,.28,.10),(.80,.66,.38)][i],.35,noise=.4,scale=60,coat=1),par=e);cyl('tt',(x,y,.538),.059,.028,mat(f'tu{i%2}',[(.65,.03,.03),(.06,.28,.40)][i%2],.3),par=e)
        cyl('gl',(.10,-.12,.455),.032,.11,mat('teh',(.36,.10,.012),.06,coat=1),.037,par=e);box('mjl',(-.06,-.26,.408),(.19,.26,.012),mat('mj1',(.80,.20,.10),.4),.002,rot=(0,0,.3),par=e);box('mjl',(-.05,-.27,.420),(.19,.26,.010),mat('mj2m',(.12,.36,.55),.4),.002,rot=(0,0,-.15),par=e)
    # lemari tv di kanan
    e=emp((2.02,.40,0),-pi/2);box('ltv',(0,0,.27),(1.45,.42,.50),k,.012,par=e)
    for x in(-.36,.36):box('pl',(x,-.212,.27),(.66,.015,.42),wood('pintu',(.25,.10,.035),(.42,.20,.08)),.006,par=e);cyl('kb',(x*.25,-.228,.30),.012,.02,mat('kuningan',(.72,.48,.16),.25,metal=1),rot=(pi/2,0,0),par=e)
    box('tv',(0,.05,.92),(1.05,.05,.62),mat('hitam',(.02,.02,.022),.45),.012,par=e);box('tvl',(0,.022,.92),(1.00,.004,.57),mat('tvm',(.010,.012,.016),.08,coat=1),0,par=e);box('tvk',(0,.05,.56),(.34,.18,.09),mat('hitam',(.02,.02,.022),.45),.01,par=e)
    x0=emp((1.95,1.55,0));cyl('ka',(0,0,.03),.17,.05,w,par=x0);cyl('kt',(0,0,.55),.018,1.05,w,par=x0);cyl('kp',(-.02,0,1.15),.20,.10,mat('kpb',(.10,.34,.50),.4),rot=(0,pi/2-.1,.35),par=x0)
    # pigura dinding depan
    P_=[(-1.50,1.78,.34,.44,(.70,.20,.10)),(-1.95,1.60,.26,.34,(.10,.28,.40)),(-1.62,2.28,.40,.26,(.80,.55,.12))]
    for i,(x,z,a,b,c) in enumerate(P_):box('bk',(x,2.488,z),(a,.03,b),mat('emas',(.62,.40,.12),.3,metal=.9),.008);box('ft',(x,2.470,z),(a-.06,.006,b-.06),pattern(mat(f'ftp{i}',c,.5),c,(.86,.80,.66),[3,5,4][i]),0)
def dapur(gosong=0,jam=(18,55)):   # menghadap +Y; kompor di tengah
    w=WHITE();k=WOOD();yb=1.4;dd=mat('ddp',(.80,.70,.50),.9,noise=.06,scale=2,bump=.3,bscale=30);kt=tile('ktp',(.78,.80,.78),(.70,.74,.73),(.40,.42,.42),.15,.12)
    for n in list(kt.node_tree.nodes):
        if n.type=='TEX_BRICK':
            L=kt.node_tree.links;g=[q for q in kt.node_tree.nodes if q.type=='NEW_GEOMETRY'][0];mp=kt.node_tree.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(pi/2,0,0);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector'])
    box('lt',(0,0,-.03),(4,4,.06),tile('kr1',(.72,.66,.56),(.66,.60,.50),(.30,.27,.22),.4,.14),0);box('dn',(0,yb+.05,1.5),(4,.1,3),dd,0);box('dk',(0,yb-.004,1.24),(2.9,.012,.66),kt,0);box('kr',(-1.45,0,1.5),(.1,4,3),dd,0);box('kn',(1.45,0,1.5),(.1,4,3),dd,0);box('pf',(0,0,2.85),(4,4,.05),w,0)
    lb=mat('lbm',(.10,.30,.34),.45,coat=.4);gn=mat('grn',(.16,.15,.15),.2,noise=.6,scale=120,coat=.5);box('mj',(0,yb-.31,.88),(2.9,.62,.05),gn,.006)
    for a,b in((-1.45,.02),(.66,1.45)):box('mb',((a+b)/2,yb-.28,.43),(b-a,.50,.84),lb,.004)
    for x in(-1.08,-.38,1.06):box('pt',(x,yb-.54,.44),(.64,.02,.74),lb,.006);cyl('gg',(x+.22,yb-.565,.66),.008,.12,mat('kuningan',(.72,.48,.16),.25,metal=1))
    box('rg',(.34,yb-.10,.44),(.64,.03,.84),mat('hitam',(.02,.02,.022),.45),0);tg=mat('tbg',(.10,.42,.14) if not gosong else (.02,.022,.02),.5,coat=.3);e=emp((.34,yb-.42,0));cyl('tb',(0,0,.23),.150,.34,tg,par=e,bev=.06,N=48);cyl('tb0',(0,0,.03),.11,.05,tg,par=e);cyl('tb2',(0,0,.44),.085,.07,tg,par=e);cyl('tb3',(0,0,.46),.022,.09,mat('kuningan',(.72,.48,.16),.25,metal=1),par=e)
    P_=[(.34,yb-.42,.50),(.30,yb-.70,.60),(.16,yb-.72,.90),(.08,yb-.52,.95)];d=bpy.data.curves.new('sl','CURVE');d.dimensions='3D';d.bevel_depth=.011;s_=d.splines.new('NURBS');s_.points.add(3);s_.use_endpoint_u=True;[setattr(s_.points[i],'co',(*q,1)) for i,q in enumerate(P_)];d.materials.append(mat('slg',(.75,.20,.03) if not gosong else (.015,.013,.012),.5));S.collection.objects.link(bpy.data.objects.new('sl',d))
    st=mat('stl',(.72,.73,.75),.22,metal=1) if not gosong else mat('stlg',(.03,.028,.026),.75,metal=.4,bump=.6,bscale=60);hk=mat('hitam',(.02,.02,.022),.45);e=emp((0,yb-.33,.905));box('kp',(0,0,.045),(.66,.36,.085),st,.012,par=e)
    for x in(-.17,.17):
        cyl('bn',(x,.01,.092),.055,.016,hk,par=e);cyl('kb',(x,-.19,.045),.024,.03,hk,rot=(pi/2,0,0),par=e);box('kb2',(x,-.21,.045),(.008,.012,.04),st,.002,par=e)
        for q in range(4):a=pi/4+pi/2*q;box('gr',(x+.07*cs(a),.01+.07*sn(a),.108),(.075,.009,.012),hk,.002,rot=(0,0,a),par=e)
    pc=mat('pcm',(.75,.10,.05),.25,coat=.7) if not gosong else st;bub('pc',[(0,.115),(.10,.115),(.115,.13),(.118,.235),(.122,.238),(.112,.238),(.11,.14),(0,.125)],pc,e,48).location=(-.17,.01,0);bub('ptt',[(.122,.240),(.10,.262),(.03,.278),(0,.280)],pc,e,48).location=(-.17,.01,0);sph('pk',(-.17,.01,.292),.014,hk,par=e);[box('ph',(-.17+x*.135,.01,.205),(.04,.05,.014),hk,.004,par=e) for x in(-1,1)]
    bub('wj',[(0,.112),(.05,.114),(.11,.137),(.145,.18),(.149,.18),(.112,.132),(.05,.110)],hk,e,48).location=(.17,.01,0);cyl('wh',(.17,-.21,.20),.012,.16,k,rot=(pi/2-.25,0,0),par=e)
    # rak, bumbu, peralatan
    box('rk',(-.05,yb-.10,1.78),(1.9,.20,.03),k,.004)
    if gosong:box('rk2',(.75,yb-.15,1.55),(.9,.18,.03),k,.004,rot=(0,.55,.1))
    for i in range(7):
        x=-.82+.24*i;c=[(.65,.08,.04),(.80,.55,.08),(.12,.36,.14),(.75,.72,.66),(.45,.18,.05),(.08,.25,.42),(.70,.35,.05)][i];h=.13+.05*(i%3)
        if gosong and i in(2,3,5):continue
        cyl('bt',(x,yb-.10,1.795+h/2),.038,h,mat(f'bb{i}{gosong}',c if not gosong else (.025,.022,.02),.35,coat=.5));cyl('bt2',(x,yb-.10,1.80+h+.012),.034,.026,hk)
    for i in range(4):
        x=.62+.16*i;o=emp((x,yb-.03,1.42));o.rotation_euler=(0,0,0) if not gosong else (0,.3*(i%2)-.2,0);cyl('gt',(0,0,.08),.006,.16,st,par=o,bev=0)
        if i%2:sph('sd',(0,-.012,-.02),.038,st,(1,.35,1.2),par=o)
        else:box('st',(0,0,-.03),(.07,.006,.09),st,.004,par=o)
    G={'jam':jamdinding((-.98,yb-.03,2.05),*jam,r=.19)};box('tls',(-.95,yb-.35,.92),(.42,.30,.03),wood('tlk',(.55,.34,.15),(.68,.46,.22)),.006)
    if not gosong:
        for i,(x,y,r) in enumerate(((-1.02,yb-.38,.034),(-.93,yb-.32,.032),(-.88,yb-.42,.030))):sph('tm',(x,y,.935+r),r,mat('tmm',(.75,.04,.02),.15,coat=.7),(1,1,.85))
        [sph('cb',(-1.08+.02*i,yb-.27,.950),.018,mat('cbm',(.62,.10,.18),.4),(.8,.8,1)) for i in range(4)];light('AREA',(.2,-.4,2.75),(0,.8,.9),50,1.1,(1,.78,.50));light('AREA',(-.8,-1.4,2.0),(0,1.2,1.1),18,1.2,(1,.84,.64));dunia((.10,.13,.28),.35)
    else:
        for m_,k_ in((dd,1.),(kt,.85),(lb,.95),(w,.8),(k,.95),(gn,.6)):arang(m_,k_)
        rg=np.random.default_rng(6);ab=mat('abm',(.030,.027,.025),.95,bump=1.,bscale=50)
        for i in range(70):
            x=rg.normal()*.55;y=yb-.55-abs(rg.normal())*.5;sph('pg',(x,y,.012),rg.uniform(.012,.045),ab,(1,1.2,.5),noise=.6,seed=i)
        for i in range(14):box('kyb',(rg.normal()*.5,yb-.7-abs(rg.normal())*.4,.03+.012*(i%4)),(rg.uniform(.15,.42),.03,.022),ab,.004,rot=(rg.uniform(-.2,.2),rg.uniform(-.15,.15),rg.uniform(0,3)))
        light('AREA',(-.3,-1.0,2.7),(0,1,.9),44,1.5,(.82,.90,1));light('AREA',(1.0,-1.5,1.7),(0,1.2,1.1),20,1.0,(.90,.94,1));dunia((.5,.56,.62),.32)
    return G
def arang(m,k=1.):   # jelaga: makin dekat kompor makin hitam
    N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeVectorMath');s.operation='SUBTRACT';L.new(g.outputs['Position'],s.inputs[0]);s.inputs[1].default_value=(.12,1.2,1.35);c=N.new('ShaderNodeVectorMath');c.operation='MULTIPLY';L.new(s.outputs[0],c.inputs[0]);c.inputs[1].default_value=(1,.7,.62);l=N.new('ShaderNodeVectorMath');l.operation='LENGTH';L.new(c.outputs[0],l.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=.8;L.new(g.outputs['Position'],n.inputs['Vector']);a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';L.new(n.outputs[0],a.inputs[0]);a.inputs[1].default_value=-1.5;L.new(l.outputs['Value'],a.inputs[2]);r=N.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs[1].default_value=-.15;r.inputs[2].default_value=.62;r.inputs[3].default_value=.985*min(1,k+.05);r.inputs[4].default_value=0;L.new(a.outputs[0],r.inputs[0])
    x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(r.outputs[0],x.inputs[0]);i=B.inputs['Base Color']
    if i.links:L.new(i.links[0].from_socket,x.inputs[6])
    else:x.inputs[6].default_value=i.default_value
    x.inputs[7].default_value=(.010,.009,.008,1);L.new(x.outputs[2],i);ro=N.new('ShaderNodeMix');L.new(r.outputs[0],ro.inputs[0]);ro.inputs[2].default_value=B.inputs['Roughness'].default_value;ro.inputs[3].default_value=.95;L.new(ro.outputs[0],B.inputs['Roughness'])
