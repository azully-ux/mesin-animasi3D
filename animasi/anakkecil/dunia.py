"""Rumah kamu (dinding putih), rumah Bu Rini, dan benda-benda"""
_dt=open('/home/user/animasi/tetangga/dunia.py').read();exec(compile(_dt,'duniaT','exec'))
GB=lambda n:RD+n
PUTIHD=(.80,.77,.70)
def rumahku(jam=(15,0),pintu=0.,krg=1):   # ruang tamu kamu: tembok putih bersih
    N1['full']=1;G=rumah('sore',isi=0,jam=jam,pintu=pintu);pagi();redup(.25);recolor('dtg',PUTIHD);recolor('dtg2',(.74,.71,.64));recolor('gdr',(.10,.36,.33))
    light('AREA',(.6,-1.9,2.4),(0,1.0,1.2),30,1.3,(1,.94,.86))
    if krg:kp=pattern(mat('krp',(.4,.1,.08),.98,sheen=.5),(.10,.30,.28),(.78,.66,.42),3.2);box('krp',(0,.9,.008),(2.2,1.7,.016),kp,.006)
    return G
def sofaku(x,y,r=0,w=1.5):sofa(x,y,r,w,mat('sfm',(.50,.17,.08),.8,bump=.25,bscale=30,sheen=.4))
def mejakecil(x,y,z=.72,w=1.0,d=.55):
    k=WOOD();box('mjk',(x,y,z-.02),(w,d,.04),k,.012);[box('mjx',(x+a*(w/2-.05),y+b*(d/2-.05),(z-.04)/2),(.05,.05,z-.04),k,.006) for a in(-1,1) for b in(-1,1)]
def robot(s=1.):   # tinggi ~.30; titik asal di telapak; hadap -Y; G['kepala'] bisa copot
    e=emp();a=mat('rb1',(.80,.82,.84),.25,metal=.5,coat=.6);b=mat('rb2',(.78,.05,.04),.25,coat=.8);g=mat('rb3',(.05,.055,.065),.4,metal=.6);k=mat('rb4',(.90,.60,.08),.3,coat=.5);n=NS('rbm',(.15,.95,1),5)
    for q in(-1,1):
        box('kk',(q*.038,-.010,.014),(.048,.075,.028),b,.007,par=e);cyl('kk',(q*.038,0,.052),.013,.06,g,par=e);box('kk',(q*.038,0,.085),(.040,.044,.045),a,.007,par=e)
        sph('bh',(q*.082,0,.190),.027,b,par=e);cyl('ln',(q*.092,0,.150),.011,.07,g,par=e,rot=(0,-q*.12,0));box('tg',(q*.098,-.004,.110),(.034,.040,.048),a,.008,par=e)
        for z in(-1,1):box('jp',(q*.098,-.014+z*.012,.078),(.012,.009,.026),g,.002,par=e)
    box('pg',(0,0,.115),(.090,.052,.024),g,.005,par=e);box('dd',(0,0,.168),(.128,.076,.086),a,.016,par=e);box('dd2',(0,-.038,.170),(.082,.010,.052),b,.008,par=e);cyl('it',(0,-.045,.172),.017,.008,n,rot=(pi/2,0,0),par=e);cyl('lh',(0,0,.218),.014,.020,g,par=e);[box('rs',(q*.035,.050,.178),(.034,.030,.070),k,.008,par=e) for q in(-1,1)]
    h=emp((0,0,.222));h.parent=e;box('kp',(0,0,.040),(.096,.078,.070),a,.016,par=h);box('ms',(0,-.037,.044),(.074,.010,.030),g,.006,par=h);[sph('mt',(q*.019,-.042,.045),.0095,n,(1,.5,1),par=h) for q in(-1,1)];[cyl('tl',(q*.052,0,.040),.017,.012,b,rot=(0,pi/2,0),par=h) for q in(-1,1)];cyl('an',(0,0,.092),.003,.036,g,par=h,bev=0);sph('an',(0,0,.113),.009,b,par=h);box('jw',(0,-.038,.018),(.044,.008,.007),b,.002,par=h)
    e.scale=(s,)*3;MV.append(e);return dict(e=e,kepala=h)
def hp_(par=None):
    e=emp();e.parent=par;box('hp',(0,0,0),(.074,.009,.155),mat('hpb',(.02,.02,.025),.25,coat=.8),.004,par=e);box('hl',(0,-.0050,0),(.066,.001,.142),NS('hpl',(.10,.42,.95),.9),0,par=e);MV.append(e);return e
def akuarium(x,y,z=.72):   # kaca .80 x .36 x .46
    W_,D_,H_=.80,.36,.46;e=emp((x,y,z));g=mat('kacaa',(.45,.75,.85),.10);bsdf(g).inputs['Alpha'].default_value=.035;ai=mat('airq',(.04,.42,.70),.4);bsdf(ai).inputs['Alpha'].default_value=.16;k=mat('aqh',(.02,.022,.026),.35,coat=.4)
    for q in(-1,1):box('ak',(0,q*D_/2,H_/2),(W_,.006,H_),g,0,par=e);box('ak',(q*W_/2,0,H_/2),(.006,D_,H_),g,0,par=e)
    box('ar',(0,D_/2-.02,.40/2+.02),(W_-.02,.004,.40),mat('aqb',(.015,.17,.30),.8,emit=.12),0,par=e);box('ai',(0,-D_/2+.012,.21),(W_-.02,.002,.38),ai,0,par=e);box('ai2',(0,0,.402),(W_-.02,D_-.02,.003),ai,0,par=e)
    for zz in(.0,H_):[box('fr',(0,q*D_/2,zz),(W_+.02,.022,.022),k,.004,par=e) for q in(-1,1)];[box('fr',(q*W_/2,0,zz),(.022,D_,.022),k,.004,par=e) for q in(-1,1)]
    box('ps',(0,0,.025),(W_-.02,D_-.02,.04),mat('psr',(.72,.55,.32),.95,noise=.5,scale=60,bump=1,bscale=90),0,par=e);r=np.random.default_rng(2)
    for i in range(16):sph('bt',(r.uniform(-.36,.36),r.uniform(-.1,.14),.05),r.uniform(.012,.03),mat(f'bk{i%3}',[(.30,.32,.34),(.55,.50,.44),(.18,.22,.26)][i%3],.6),(1.2,1,.7),par=e)
    hj=mat('gng',(.04,.38,.08),.5,emit=.05)
    for i in range(9):
        X=(-.33,-.29,-.25,.30,.34,.26,-.31,.32,.22)[i];Y=.05+.09*r.random();L=r.uniform(.14,.28);vs=[];fs=[]
        for j in range(9):u=j/8;w=.010*(1-u*.8);cx=X+.016*sn(u*6+i);vs+=[V((cx-w,Y,.04+L*u)),V((cx+w,Y,.04+L*u))];j and fs.append((2*j-2,2*j-1,2*j+1,2*j))
        ob('gg',vs,fs,hj,e)
    IK=[]
    for i,c in enumerate(((1,.32,.03),(1,.75,.10),(.95,.12,.10))):
        f=emp((0,0,.2));f.parent=e;m=mat(f'ik{i}',c,.35,coat=.5,emit=.08);sph('ib',(0,0,0),.030,m,(1.35,.5,.85),par=f);q=ob('ie',[V((-.034,0,0)),V((-.072,0,.030)),V((-.062,0,0)),V((-.072,0,-.030))],[(0,1,2),(0,2,3)],m,f);[sph('im',(.026,s*.011,.007),.0055,mat('hitam',(.02,.02,.022),.45),par=f) for s in(-1,1)];MV.append(f);IK.append(f)
    GL=[sph('gb',(0,0,-9),.006+.003*(i%3),mat('glb',(.85,.97,1),.05,coat=1,emit=.4),par=e) for i in range(12)];MV.extend(GL);light('AREA',(x,y-.05,z+.62),(x,y,z),5,.5,(.8,.95,1))
    def f(t,px=0,g=0.):   # g: waktu sejak HP jatuh
        for i,o in enumerate(IK):a=t*(.9+.25*i)+i*2.1;o.location=(.26*sn(a),-.06+.05*i,.17+.07*i+.015*sn(a*2.3));o.rotation_euler=(0,0,0 if cs(a)>0 else pi)
        for i,o in enumerate(GL):u=(t*.75+i*.137)%1;o.location=(px+.03*sn(i*5+t*4),-.10+.01*i,.10+.29*u)
    light('AREA',(x,y-.6,z+.3),(x,y,z+.2),3,.5,(.9,.97,1));return e,f
def tv(x,y,z,r=0):   # layar .98 x .56, hadap -Y sebelum diputar
    e=emp((x,y,z),r);b=mat('tvb',(.015,.016,.018),.3,coat=.4);box('tb',(0,.02,0),(1.04,.045,.62),b,.010,par=e);box('tk',(0,.02,-.34),(.30,.18,.02),b,.006,par=e);box('tk',(0,.03,-.32),(.06,.03,.06),b,0,par=e)
    m=mat('tvl',(0,0,0),.2,emit=1);N=m.node_tree.nodes;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(GB('layar.png'));B=bsdf(m);m.node_tree.links.new(t.outputs[0],B.inputs['Emission Color']);o=ob('ly',[V((sx*.49,-.004,sz*.28)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],m,e);u=o.data.uv_layers.new().data
    for j,q in enumerate(((0,0),(1,0),(1,1),(0,1))):u[j].uv=q
    MV.append(o);k=B.inputs['Emission Strength'];return e,k,o
def stopkontak(x,z,y=2.487):   # di tembok; kembalikan steker yang bisa dicabut
    w=mat('stk',(.92,.91,.88),.3,coat=.4);h=mat('hitam',(.02,.02,.022),.45);box('sk',(x,y,z),(.105,.018,.105),w,.008);cyl('sk',(x,y-.010,z),.034,.006,mat('stk2',(.70,.69,.66),.4),rot=(pi/2,0,0));[cyl('sl',(x+a,y-.014,z),.0045,.004,h,rot=(pi/2,0,0),bev=0) for a in(-.010,.010)]
    e=emp((x,y-.014,z));cyl('st',(0,-.020,0),.020,.036,h,rot=(pi/2,0,0),par=e);[cyl('sp',(a,.006,0),.0035,.020,mat('krom',(.80,.81,.83),.12,metal=1),rot=(pi/2,0,0),par=e,bev=0) for a in(-.010,.010)];MV.append(e);return e
def kabel(P,r=.006):   # kabel melewati titik-titik P, diperbarui tiap gambar
    cu=bpy.data.curves.new('kb','CURVE');cu.dimensions='3D';cu.bevel_depth=r;s=cu.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;o=bpy.data.objects.new('kb',cu);S.collection.objects.link(o);cu.materials.append(mat('hitam',(.02,.02,.022),.45));MV.append(o)
    def f(P):
        for q,p in zip(s.points,P):q.co=(*p,1)
    f(P);return f
def stik():   # pengendali game
    e=emp();m=mat('stm',(.88,.88,.90),.35,coat=.4);h=mat('hitam',(.02,.02,.022),.45);box('s',(0,0,0),(.125,.062,.028),m,.012,par=e)
    for q in(-1,1):o=sph('g',(q*.058,-.022,-.006),.026,m,(1,1.6,.8),par=e);cyl('an',(q*.026,-.012,.018),.010,.012,h,par=e)
    [cyl('tb',(.045+a,.010+b,.015),.0055,.006,mat(f'tb{i}',c,.3,coat=.6),par=e) for i,(a,b,c) in enumerate(((.011,0,(.8,.05,.05)),(-.011,0,(.05,.3,.8)),(0,.011,(.1,.6,.15)),(0,-.011,(.85,.6,.05))))];MV.append(e);return e
def spidol(par=None,buka=0,s=1.35):   # sepanjang Z, ujung di atas
    e=emp();e.parent=par;h=mat('spb',(.93,.93,.92),.35,coat=.4);t=mat('sph',(.015,.015,.02),.3,coat=.6);cyl('b',(0,0,0),.0095,.105,h,par=e);cyl('b2',(0,0,-.056),.0096,.012,t,par=e);cyl('g',(0,0,.004),.0099,.030,mat('spm',(.75,.03,.03),.4),par=e,bev=0)
    if buka:cyl('l',(0,0,.060),.0068,.016,t,.0045,par=e);cyl('u',(0,0,.073),.0032,.012,mat('spu',(.01,.01,.012),.9),.0016,par=e)
    else:cyl('t',(0,0,.072),.0102,.044,t,par=e)
    e.scale=(s,)*3;MV.append(e);return e
def spidolbesar():   # dari dekat, tulisan terbaca; sepanjang X, hadap -Y
    e=emp();h=mat('spb',(.93,.93,.92),.35,coat=.4);t=mat('sph',(.015,.015,.02),.3,coat=.6);R=(0,pi/2,0);cyl('b',(0,0,0),.030,.33,h,rot=R,par=e,N=64);cyl('t',(.222,0,0),.0325,.13,t,rot=R,par=e,N=64);cyl('b2',(-.176,0,0),.0303,.03,t,rot=R,par=e,N=64);box('kl',(.222,-.034,.0),(.09,.006,.012),t,.002,par=e)
    m=mat('spt',(.80,.02,.02),.5);k=teks('PERMANEN',(-.012,-.0315,-.001),.046,m,par=e);k.data.extrude=.0004;q=teks('SPIDOL',(-.012,-.0285,.0215),.013,t,par=e);q.data.extrude=.0003;MV.append(e);return e
def cangkir(par=None):
    e=emp();e.parent=par;m=mat('ckr',(.90,.90,.86),.15,coat=.8);bub('ck',[(0,0),(.022,0),(.024,.004),(.038,.052),(.041,.066),(.038,.066),(.030,.030),(0,.012)],m,e,40);cyl('th',(0,0,.055),.036,.002,mat('teh',(.36,.10,.012),.06,coat=1),par=e,bev=0);o=cyl('gg',(0,0,0),.1,.1,m,par=e);bpy.data.objects.remove(o)
    bpy.ops.mesh.primitive_torus_add(major_radius=.017,minor_radius=.0038,location=(.046,0,.036),rotation=(pi/2,0,0));o=bpy.context.object;o.data.materials.append(m);o.data.shade_smooth();o.parent=e;MV.append(e);return e
def tempelgambar(m,f,obj,x0,x1,z0,z1,kuat=1.):   # gambar transparan diproyeksikan dari samping
    N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);i=B.inputs['Base Color'];c=N.new('ShaderNodeTexCoord');c.object=obj;s=N.new('ShaderNodeSeparateXYZ');L.new(c.outputs['Object'],s.inputs[0]);k=N.new('ShaderNodeCombineXYZ')
    for j,(n,a,b) in enumerate((('X',x0,x1),('Z',z0,z1))):r=N.new('ShaderNodeMapRange');r.clamp=False;L.new(s.outputs[n],r.inputs[0]);r.inputs[1].default_value=a;r.inputs[2].default_value=b;L.new(r.outputs[0],k.inputs[j])
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(GB(f),check_existing=True);t.extension='CLIP';L.new(k.outputs[0],t.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA'
    if i.links:L.new(i.links[0].from_socket,x.inputs[6])
    else:x.inputs[6].default_value=i.default_value
    L.new(t.outputs[0],x.inputs[7]);L.new(t.outputs[1],x.inputs[0]);L.new(x.outputs[2],i)
def tasmahal(coret=1):   # titik asal = gagang
    e=emp();m=mat('tsm',(.62,.10,.16),.35,coat=.5,bump=.15,bscale=160);g=mat('emas',(.80,.55,.14),.22,metal=1);box('ts',(0,0,-.265),(.30,.115,.21),m,.028,par=e);box('tt',(0,-.052,-.215),(.28,.020,.11),m,.012,par=e);box('kc',(0,-.066,-.262),(.045,.010,.028),g,.004,par=e)
    for y in(-.03,.03):bpy.ops.mesh.primitive_torus_add(major_radius=.088,minor_radius=.0075,location=(0,y,-.095),rotation=(pi/2,0,0));o=bpy.context.object;o.scale=(1,1.10,1);o.data.materials.append(m);o.data.shade_smooth();o.parent=e
    coret and tempelgambar(m,'corettas.png',e,-.16,.16,-.38,-.14);MV.append(e);return e
def mobil(x,y,r,coret=1):   # mobil kecil putih, panjang 3.5 m sepanjang X (depan +X)
    e=emp((x,y,0),r);ct=mat('cat',(.86,.87,.88),.16,coat=1);kc=mat('kcm2',(.018,.028,.036),.05,coat=1);h=mat('bn',(.02,.02,.022),.75);kr=mat('krom',(.80,.81,.83),.12,metal=1)
    def gembung(n,S_,m,W0):   # S_: potongan (x, z bawah, z atas, setengah lebar bawah, setengah lebar atas)
        vs=[];fs=[];M_=28
        for i,(X,a,b,wa,wb) in enumerate(S_):
            for j in range(M_):
                f=2*pi*j/M_;cx,cz=cs(f),sn(f);p=.36;u=math.copysign(abs(cx)**p,cx);v=math.copysign(abs(cz)**p,cz);z=(a+b)/2+(b-a)/2*v;w=wa+(wb-wa)*((v+1)/2);vs.append(V((X,u*w,z)))
            if i:
                for j in range(M_):q=(j+1)%M_;fs.append(((i-1)*M_+j,(i-1)*M_+q,i*M_+q,i*M_+j))
        fs+=[tuple(range(M_))[::-1],tuple(range(len(vs)-M_,len(vs)))];o=ob(n,vs,fs,m,e);d=o.modifiers.new('S','SUBSURF');d.levels=d.render_levels=2;o.data.shade_smooth();return o
    gembung('bd',[(-1.74,.42,.80,.66,.62),(-1.70,.30,.92,.76,.72),(-1.45,.24,.99,.82,.78),(-.9,.22,1.01,.83,.79),(.0,.22,1.00,.83,.79),(.70,.22,.98,.83,.78),(1.25,.24,.90,.81,.74),(1.62,.28,.80,.76,.68),(1.74,.36,.68,.66,.60)],ct,0)
    gembung('kb',[(-1.60,.86,1.02,.70,.66),(-1.50,.86,1.36,.74,.62),(-1.30,.86,1.51,.76,.60),(-.70,.86,1.57,.77,.60),(.0,.86,1.54,.77,.60),(.38,.86,1.40,.76,.62),(.80,.86,1.10,.74,.68),(1.02,.86,.95,.70,.68)],ct,0)
    for s in(-1,1):   # kaca samping & pintu
        def panel(P,m,d=.006):
            Q=[V((X,s*(.772-.17*max(0,(z-.95)/.60)+d),z)) for X,z in P];o=ob('kc',Q,[tuple(range(len(Q)))[::s]],m,e);q=o.modifiers.new('T','SOLIDIFY');q.thickness=.012;return o
        panel([(-.30,1.03),(.62,1.03),(.24,1.36),(.10,1.42),(-.30,1.45)],kc,.004);panel([(-1.32,1.03),(-.38,1.03),(-.38,1.45),(-1.08,1.43),(-1.22,1.36)],kc,.004)
        for X in(-.34,.66,-1.18):box('gp',(X,s*.832,.68),(.008,.004,.56),h,0,par=e)
        for X in(-.16,-1.02):box('hd',(X,s*.845,.86),(.15,.022,.026),kr,.008,par=e)
        box('sp',(.60,s*.90,1.06),(.10,.17,.11),ct,.03,par=e)
        for X in(-1.10,1.12):
            cyl('rl',(X,s*.70,.31),.36,.27,h,rot=(pi/2,0,0),par=e,N=48);cyl('bn',(X,s*.745,.30),.30,.20,h,rot=(pi/2,0,0),par=e,N=48,bev=.03);cyl('vl',(X,s*.845,.30),.19,.02,kr,rot=(pi/2,0,0),par=e,N=40)
            for i in range(5):box('jr',(X+.10*cs(i*1.257),s*.858,.30+.10*sn(i*1.257)),(.17,.012,.035),mat('vl2',(.35,.36,.38),.3,metal=1),.004,rot=(0,-i*1.257,0),par=e)
        sph('lp',(1.60,s*.52,.68),.12,mat('lpd',(.95,.97,1),.05,coat=1,emit=.5),(.6,1.2,.65),par=e);box('lb',(-1.70,s*.60,.78),(.06,.16,.14),mat('lpb',(.75,.02,.02),.2,coat=1),.02,par=e)
    kd=ob('kd',[V((.44,-.47,1.365)),V((.44,.47,1.365)),V((.88,.54,1.045)),V((.88,-.54,1.045))],[(0,1,2,3)],kc,e);kd.location=(.012,0,.012);box('gr',(1.735,0,.50),(.03,.70,.12),h,.02,par=e);box('pl',(1.765,0,.40),(.02,.40,.10),mat('plt2',(.04,.04,.05),.4),.004,par=e)
    coret and tempelgambar(ct,'coretan.png',e,-1.72,1.60,.26,1.02);return e
def temboksebelah(jam=(6,30),pintu=0.):   # rumah Bu Rini
    G=rumah('sore',isi=0,jam=jam,pintu=pintu);redup(.10);pagi()
    for n,c in(('dtg',(.80,.42,.46)),('dtg2',(.42,.10,.16)),('gdr',(.85,.80,.70))):recolor(n,c)
    return G
def buangdepan():   # tembok & pohon di seberang jalan disingkirkan supaya kamera muat
    for o in list(S.objects):
        if o.location.y>11.5 and o.type=='MESH':bpy.data.objects.remove(o)
    b=box('lgt',(0,-16,8),(70,.02,40),NS('langit3',(.22,.52,.98),1.25),0);b.visible_shadow=False
    for i in range(11):pohon(-6+1.2*i,-.5-.5*(i%2),1.25,3.7+.35*sn(i*5),60+i)
_ry=open('/home/user/animasi/kebelet/ruang.py').read();exec(compile('def ayam_(c'+_ry.split('def ayam(c',1)[1].split('def halaman',1)[0],'ayam','exec'))
