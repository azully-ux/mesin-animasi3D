"""Jalan semi kota siang hari: aspal, trotoar, ruko, gedung, minimarket, mobil, motor boncengan, galon"""
# box & cyl versi cepat: tanpa bpy.ops (bpy.ops melambat kalau benda di adegan sudah ribuan)
def box(n,loc,size,m,bev=.008,rot=(0,0,0),sub=0,par=None):
    a,b,c=[q/2 for q in size];o=ob(n,[(-a,-b,-c),(-a,-b,c),(-a,b,-c),(-a,b,c),(a,-b,-c),(a,-b,c),(a,b,-c),(a,b,c)],[(0,1,3,2),(2,3,7,6),(6,7,5,4),(4,5,1,0),(2,6,4,0),(7,3,1,5)],m,par,bool(bev));o.location=loc;o.rotation_euler=rot
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3 if bev>.02 else 2;o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def cyl(n,loc,r,h,m,r2=None,rot=(0,0,0),bev=.004,N=32,par=None):
    r2=r if r2 is None else r2;o=ob(n,[(q*sn(2*pi*i/N),q*cs(2*pi*i/N),z) for q,z in((r,-h/2),(r2,h/2)) for i in range(N)],[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)]+[tuple(range(N)),tuple(reversed(range(N,2*N)))],m,par,bool(bev));o.location=loc;o.rotation_euler=rot
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2;o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
_d=open('/home/user/animasi/remote2/dunia.py').read();exec(compile('def kresek'+_d.split('def kresek',1)[1].split('def pasangsandal',1)[0],'kresek','exec'))
exec(compile('def jinjing'+_d.split('def jinjing',1)[1].split('def kabutgas',1)[0],'jinjing','exec'))
def langit():   # biru di atas, putih di kaki langit; hanya untuk kamera
    dunia((.66,.80,1),.80);t=S.world.node_tree;N=t.nodes;L=t.links;bg=N['Background'];b2=N.new('ShaderNodeBackground');tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');L.new(tc.outputs['Generated'],sp.inputs[0]);L.new(sp.outputs[2],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.72,.88,1,1);e[1].position=.55;e[1].color=(.10,.36,.90,1);L.new(r.outputs[0],b2.inputs[0]);b2.inputs[1].default_value=1.15
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=6;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.2);L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector']);r2=N.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.54;r2.color_ramp.elements[1].position=.70;L.new(n.outputs[0],r2.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(r2.outputs[0],x.inputs[0]);L.new(r.outputs[0],x.inputs[6]);x.inputs[7].default_value=(1,1,1,1);L.new(x.outputs[2],b2.inputs[0])
    lp=N.new('ShaderNodeLightPath');m=N.new('ShaderNodeMixShader');L.new(lp.outputs[0],m.inputs[0]);L.new(bg.outputs[0],m.inputs[1]);L.new(b2.outputs[0],m.inputs[2]);L.new(m.outputs[0],N['World Output'].inputs[0])
WR=[(.86,.62,.30),(.42,.66,.62),(.88,.50,.38),(.62,.72,.44),(.82,.80,.70),(.50,.62,.80)]
def salin(o,loc,rz=0,s=1.):q=o.copy();S.collection.objects.link(q);q.location=loc;q.rotation_euler=(0,0,rz);q.scale=[s*k for k in o.scale];return q
_ph={}
def pohons(x,y,s=1.,k=0):   # batang + tajuk, disalin supaya ringan
    if not _ph:
        for i in range(3):_ph[i]=sph('tjk',(0,0,-50),1.,mat('dn%d'%i,[(.10,.34,.05),(.16,.42,.06),(.07,.28,.07)][i],.85,noise=.4,scale=5,bump=.8,bscale=9),noise=.30,seed=i*7+1)
        _ph['b']=cyl('btg',(0,0,-50),.09,2.4,mat('btgm',(.24,.13,.07),.95,bump=.8,bscale=20),r2=.06,bev=0,N=12)
    salin(_ph['b'],(x,y,1.1*s),0,s);salin(_ph[k%3],(x,y,2.75*s),k*1.3,1.05*s);salin(_ph[(k+1)%3],(x+.45*s,y+.4*s,2.35*s),k*2.1,.7*s)
def rumahs(e,c,sd=0,W=7.,pagar=1,teras=1):   # menghadap -Y lokal; muka tembok y=2.4
    R=random.Random(sd);w=mat('rm%s'%(c,),c,.9,noise=.05,scale=2,bump=.2,bscale=25);pt=mat('rph',(.90,.88,.82),.6);k=wood('pintu',(.25,.10,.035),(.42,.20,.08));gt=mat('gtgs',(.62,.17,.07),.8,noise=.15,scale=6,bump=.6,bscale=8);kc=mat('kcs',(.10,.22,.30),.12,coat=1);D=5.;H=3.0
    box('rb',(0,2.4+D/2,H/2),(W,D,H),w,0,par=e);box('rb2',(0,2.4+D/2,.25),(W+.06,D+.06,.5),mat('rdb',(.40,.30,.24),.9),0,par=e);box('pt',(-.2,2.37,1.05),(.95,.08,2.1),k,.01,par=e);box('ks',(-.2,2.385,1.08),(1.12,.06,2.2),pt,.01,par=e)
    for x in(-2.2,1.9):box('jk',(x,2.385,1.55),(1.5,.06,1.25),pt,.01,par=e);box('jc',(x,2.36,1.55),(1.32,.05,1.08),kc,0,par=e);box('jp',(x,2.34,1.55),(.05,.05,1.1),pt,0,par=e);box('jp',(x,2.34,1.62),(1.35,.05,.05),pt,0,par=e)
    a=1.75;l=(D/2+1.55);vs=[V((sx*(W/2+.45),2.4+D/2+sy*l,H-.12)) for sy in(-1,1) for sx in(-1,1)]+[V((sx*(W/2+.45),2.4+D/2,H+a)) for sx in(-1,1)];o=ob('at',vs,[(0,1,5,4),(3,2,4,5)],gt,e,False);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.09
    ob('gb',[V((s*(W/2),2.4+q*D,H-.05)) for s in(-1,1) for q in(0,1)]+[V((s*W/2,2.4+D/2,H+a-.30)) for s in(-1,1)],[(0,1,4),(2,5,3)],w,e,False)
    if teras:box('tr',(0,1.6,.06),(W,1.7,.12),mat('trs',(.62,.30,.20),.5,coat=.2),.01,par=e);[box('tg',(x,.95,1.5),(.16,.16,2.9),pt,.01,par=e) for x in(-W/2+.2,W/2-.2)]
    # hiasan depan rumah
    nt=mat('nom',(.06,.22,.50),.4,coat=.4);box('nm',(.62,2.35,1.95),(.30,.03,.20),nt,.01,par=e);teks('%d'%(3+abs(sd)%40),(.62,2.33,1.95),.14,mat('nmt',(.95,.95,.92),.5),par=e);box('mtr',(-1.05,2.30,1.75),(.24,.14,.32),mat('mtrm',(.72,.73,.72),.5),.02,par=e);box('acr',(3.05,2.20,2.25),(.78,.34,.52),mat('acm',(.86,.86,.84),.5),.02,par=e);cyl('acp',(2.92,2.02,2.25),.19,.02,mat('rkg',(.045,.04,.04),.8),rot=(pi/2,0,0),par=e)
    cw=mat('trnr',(.90,.42,.05),.45);cyl('trr',(-2.6,7.0,5.0),.60,1.2,cw,par=e)
    if pagar:
        pg=mat('pgs',(.10,.24,.20),.5);[box('pb',(x,-.05,.35),(l_,.14,.7),w,.01,par=e) for x,l_ in((-2.35,W-2.3 if 0 else 2.3+.0),(2.35,2.3))]
        for x in(-3.45,-1.2,1.2,3.45):box('tb',(x,-.05,.62),(.22,.22,1.24),pt,.015,par=e)
        for x0 in(-3.3,1.35):[box('pj',(x0+.18*i,-.05,.92),(.03,.03,.45),pg,0,par=e) for i in range(11)];box('ph',(x0+.95,-.05,1.12),(2.0,.035,.035),pg,0,par=e)
def minimarket(e):   # menghadap -Y lokal; kaca y=2.0
    pt=mat('mmp',(.92,.92,.90),.5);mr=mat('mmm',(.80,.05,.04),.4,coat=.4);kn=mat('mmk',(1,.68,.03),.4,coat=.3);bi=mat('mmb',(.04,.18,.60),.4,coat=.3);W=8.;box('mb',(0,4.6,1.9),(W,4.8,3.8),pt,0,par=e);box('ml',(0,1.2,.05),(W,2.0,.1),tile('mml',(.70,.70,.68),(.64,.64,.62),(.45,.45,.45),.5,.4),.01,par=e)
    box('pp',(0,1.85,3.25),(W+.1,.5,.95),kn,.03,par=e);box('pp2',(0,1.84,2.84),(W+.14,.52,.14),mr,.01,par=e);box('pp3',(0,1.84,3.68),(W+.14,.52,.10),bi,.01,par=e);teks('WARUNGMART',(0,1.585,3.27),.62,mr,par=e)
    for x in(-2.6,2.6):
        box('dl',(x,2.16,1.35),(2.6,.02,2.3),mat('mmd',(.85,.80,.66),.6,emit=.55),0,par=e);R=random.Random(int(x*9))
        for z in(.55,1.05,1.55,2.05):
            box('rk',(x,2.12,z-.14),(2.5,.06,.03),pt,0,par=e);[box('br',(x-1.15+.21*i,2.10,z),(.16,.05,R.uniform(.18,.28)),mat('mb%d'%(q:=R.randrange(6)),[(.80,.06,.04),(.95,.65,.05),(.05,.35,.70),(.10,.50,.16),(.85,.85,.85),(.65,.15,.50)][q],.5),0,par=e) for i in range(12)]
        box('kc',(x,2.02,1.35),(2.6,.015,2.4),kaca('mmkc',(.8,.95,1),.10),0,par=e);[box('fr',(x+q,2.02,1.35),(.06,.07,2.4),bi,0,par=e) for q in(-1.3,0,1.3)];box('fr',(x,2.02,2.55),(2.7,.07,.08),bi,0,par=e)
    for x in(-.6,.6):box('pk',(x,2.0,1.25),(1.1,.03,2.4),kaca('mmkp',(.55,.80,.90),.42),0,par=e);box('pg',(x*.25,1.96,1.2),(.03,.04,.5),mat('krom',(.80,.81,.83),.14,metal=1),.005,par=e);[box('fr',(x+q,2.0,1.25),(.05,.06,2.4),bi,0,par=e) for q in(-.55,.55)]
    for x in(-3.6,3.6):cyl('ts',(x,1.0,.45),.22,.7,mr,.25,par=e)
# ---------- semi kota ----------
def satukan(objs,nm):   # banyak benda jadi satu mesh ringan yang bisa disalin
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();bm=bmesh.new();ms=[]
    for o in objs:
        if o.type not in('MESH','FONT','CURVE') or o.hide_render:continue
        q=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(q,preserve_all_data_layers=True,depsgraph=dg);me.transform(o.matrix_world);mp=[]
        for m in (me.materials if len(me.materials) else [None]):
            if m not in ms:ms.append(m)
            mp.append(ms.index(m))
        for p in me.polygons:p.material_index=mp[min(p.material_index,len(mp)-1)]
        bm.from_mesh(me);bpy.data.meshes.remove(me)
    me=bpy.data.meshes.new(nm);bm.to_mesh(me);bm.free();[me.materials.append(m) for m in ms];o=bpy.data.objects.new(nm,me);S.collection.objects.link(o);o.location=(0,0,-80);return o
def buangpohon(e):
    bpy.data.batch_remove(list(e.children_recursive)+[e])
def profil(n,P_,w,m,e,bev=.05,ta=1.):   # potongan samping (y,z) ditebalkan ke kiri-kanan; ta: atas lebih sempit
    z0=min(p[1] for p in P_);z1=max(p[1] for p in P_);N=len(P_);vs=[V((s*w/2*(1-(1-ta)*(z-z0)/(z1-z0)),y,z)) for s in(-1,1) for y,z in P_];o=ob(n,vs,[tuple(range(N)),tuple(reversed(range(N,2*N)))]+[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)],m,e,False)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free()
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def mobil(c,jenis='mobil'):   # moncong ke -Y, alas z=0
    e=emp();m=mat('mbl%s'%(c,),c,.22,coat=1);k=mat('mblk',(.02,.03,.04),.08,coat=1);bn=mat('mblb',(.02,.02,.022),.8);vl=mat('mblv',(.55,.56,.58),.3,metal=.8)
    if jenis=='angkot':
        profil('b',[(-1.95,.32),(-2.0,.95),(-1.62,1.80),(1.88,1.84),(1.95,.32)],1.62,m,e,.07,.90);profil('kd',[(-1.80,1.10),(-1.52,1.66),(-.92,1.66),(-.92,1.10)],1.625,k,e,0,.955)
        for y0,y1 in((-.80,.35),(.45,1.70)):profil('k2',[(y0,1.10),(y0,1.66),(y1,1.66),(y1,1.10)],1.625,k,e,0,.955)
        ob('kc',[V((s*x,y,z)) for (x,y,z) in((.70,-1.975,1.06),(.66,-1.70,1.70)) for s in(-1,1)],[(0,1,3,2)],k,e,False);box('stp',(0,0,.62),(1.60,3.6,.10),mat('mbs',(.95,.80,.10),.4),.01,par=e);box('tr',(0,-1.45,1.92),(.72,.18,.17),mat('mbt',(.93,.93,.90),.4),.02,par=e);teks('07',(0,-1.545,1.92),.14,mat('mbtx',(.05,.05,.06),.5),par=e);L_=(-1.25,1.25)
    else:
        profil('b',[(-1.95,.30),(-1.97,.62),(-1.80,.82),(-.95,.96),(1.72,1.00),(1.93,.86),(1.95,.30)],1.64,m,e,.07);profil('kb',[(-.98,.93),(-.30,1.44),(1.10,1.48),(1.72,.98)],1.52,k,e,.05,.80);profil('at',[(-.34,1.42),(-.24,1.47),(1.06,1.51),(1.18,1.44)],1.26,m,e,.02);[box('pl',(s*.70,.42,1.20),(.05,.07,.46),m,.01,rot=(0,-s*.26,0),par=e) for s in(-1,1)];L_=(-1.22,1.20)
    for y in L_:
        for s in(-1,1):cyl('bn',(s*.72,y,.31),.31,.20,bn,rot=(0,pi/2,0),bev=.03,par=e);cyl('vl',(s*.735,y,.31),.19,.19,vl,rot=(0,pi/2,0),par=e)
    zl=.70 if jenis=='mobil' else .72
    for s in(-1,1):box('lp',(s*.60,-1.93,zl),(.32,.09,.14),mat('mbl1',(.95,.95,.90),.1,emit=.35),.03,par=e);box('lb',(s*.64,1.91,zl+.05),(.22,.07,.16),mat('mbl2',(.75,.02,.02),.2,emit=.2),.02,par=e)
    box('pt',(0,-1.975,.48),(.44,.02,.12),bn,.005,par=e);o=satukan(e.children_recursive,'mbl');buangpohon(e);return o
NMT=[('TOKO BERKAH',(.05,.30,.62),(1,.95,.3)),('LAUNDRY KILAT',(.10,.55,.75),(1,1,1)),('APOTEK SEHAT',(.05,.45,.16),(1,1,1)),('PULSA & KUOTA',(.72,.06,.08),(1,.9,.2)),('WARTEG MAMAH',(.90,.62,.06),(.55,.04,.03)),('FOTOKOPI',(.85,.85,.82),(.05,.15,.55)),('BENGKEL JAYA',(.10,.10,.12),(1,.55,.05)),('SALON AYU',(.80,.22,.45),(1,1,1)),('MIE AYAM',(.75,.10,.05),(1,.95,.6)),('PANGKAS RAMBUT',(.06,.12,.40),(1,1,1)),('TOKO BANGUNAN',(.95,.75,.08),(.08,.08,.10)),('SERVIS HP',(.20,.08,.45),(1,.85,.2))]
WRK=[(.80,.78,.70),(.55,.72,.74),(.88,.72,.52),(.74,.60,.56),(.70,.76,.60),(.84,.83,.80),(.60,.64,.74)]
def ruko(e,k,sd=0,W=4.4,lt=2):   # menghadap -Y lokal, muka di y=1.7
    R=random.Random(sd*13+k);c=WRK[(k*3+sd)%7];w=mat('rk%s'%(c,),c,.85,noise=.07,scale=1.6,bump=.2,bscale=25);pt=mat('rph',(.90,.88,.82),.6);kc=mat('kcs',(.10,.22,.30),.12,coat=1);nm,cb,ct=NMT[k%12];Y=1.7;H=3.5+3.0*(lt-1);D=8.;gl=mat('rkg',(.045,.04,.04),.8);ab=mat('rkab',(.55,.56,.58),.4,metal=.6)
    box('rb',(0,Y+D/2,H/2),(W-.004,D,H),w,0,par=e);box('rl',(0,Y-.65,.05),(W-.004,1.4,.1),tile('rkl',(.62,.60,.56),(.56,.54,.50),(.36,.35,.33),.6,.4),.01,par=e)
    box('kl',(-W/2,Y-.05,H/2),(.24,.22,H),pt,.01,par=e)
    if R.random()<.70:   # toko buka: isi rak
        box('in',(0,Y-.004,1.42),(W-.4,.02,2.7),mat('rki%d'%(k%3),[(.75,.66,.48),(.70,.74,.76),(.78,.70,.60)][k%3],.8,emit=.28),0,par=e)
        for z in(.55,1.10,1.65,2.2):box('rk',(0,Y-.05,z-.15),(W-.5,.10,.03),ab,0,par=e);[box('br',(-W/2+.42+.27*i,Y-.07,z),(R.uniform(.14,.23),.08,R.uniform(.18,.30)),mat('mb%d'%(q:=R.randrange(6)),[(.80,.06,.04),(.95,.65,.05),(.05,.35,.70),(.10,.50,.16),(.85,.85,.85),(.65,.15,.50)][q],.5),0,par=e) for i in range(int((W-.7)/.27)) if R.random()<.88]
        box('mj',(R.choice((-.8,.8)),Y-.55,.52),(1.4,.45,.84),mat('rkm%d'%(k%4),[(.45,.24,.10),(.10,.35,.55),(.75,.72,.68),(.55,.10,.08)][k%4],.5),.02,par=e)
    else:   # rolling door
        for i in range(18):box('rd',(0,Y-.02,.18+.15*i),(W-.4,.05,.135),mat('rkd%d'%(k%2),[(.42,.50,.55),(.30,.42,.36)][k%2],.45,metal=.3),.02,par=e)
    tm=mat('rkt%d'%(k%4),[(.10,.42,.22),(.78,.12,.08),(.08,.28,.58),(.92,.55,.08)][k%4],.8);tm2=mat('rktp',(.90,.88,.84),.8);n=11
    for i in range(n):x0=-W/2+.05+(W-.1)*i/n;x1=x0+(W-.1)/n;ob('tn',[V((x0,Y,2.92)),V((x1,Y,2.92)),V((x1,Y-1.15,2.52)),V((x0,Y-1.15,2.52)),V((x0,Y-1.15,2.34)),V((x1,Y-1.15,2.34))],[(0,3,2,1),(3,4,5,2)],tm if i%2 else tm2,e,False)
    box('pp',(0,Y-.16,3.42),(W-.15,.20,.80),mat('pp%d'%(k%12),cb,.4,coat=.3),.02,par=e);t=teks(nm,(0,Y-.275,3.40),min(.44,(W-.6)/(.68*len(nm))),mat('ppt%d'%(k%12),ct,.5,emit=.15),par=e)
    for l in range(1,lt):
        z=3.5+3.0*l-1.45
        for x in(-W/4,W/4):box('jk',(x,Y-.02,z),(1.42,.08,1.45),pt,.01,par=e);box('jc',(x,Y-.05,z),(1.26,.06,1.29),kc,0,par=e);box('jp',(x,Y-.08,z),(.05,.04,1.29),pt,0,par=e);box('jt',(x,Y-.22,z+.84),(1.6,.46,.07),pt,.01,par=e)
        if R.random()<.8:x=R.choice((-1,1))*W*.02;box('ac',(x,Y-.22,z-.95),(.80,.32,.52),mat('acm',(.86,.86,.84),.5),.02,par=e);cyl('kp',(x-.14,Y-.385,z-.95),.19,.02,mat('rkg',(.045,.04,.04),.8),rot=(pi/2,0,0),par=e)
        if R.random()<.6:   # jemuran / balkon
            box('bl',(0,Y-.45,z-1.42),(W-.3,.9,.10),pt,.01,par=e) if l==1 and 0 else None
    box('pr',(0,Y+.02,H+.22),(W-.01,.16,.5),pt,.01,par=e)
    if R.random()<.75:cw=[(.90,.42,.05),(.06,.28,.62)][R.randrange(2)];x=R.uniform(-1.2,1.2);bub('tr',[(0,0),(.52,0),(.55,.08),(.55,.95),(.46,1.12),(.14,1.22),(0,1.22)],mat('trn%d'%int(cw[0]*9),cw,.45),(lambda q:(setattr(q,'parent',e),q)[1])(emp((x,Y+1.4,H+.55))),32);[box('trk',(x+a,Y+1.4+b,H+.27),(.07,.07,.56),ab,0,par=e) for a in(-.35,.35) for b in(-.35,.35)]
    if R.random()<.5:box('ng',(-W/2+.1,Y-.55,4.3),(.07,.85,1.25),mat('pp%d'%((k+5)%12),NMT[(k+5)%12][1],.4,coat=.3),.02,par=e)
def gedung(x,y,w,d,h,k):   # gedung jauh: kotak + kisi jendela dalam satu mesh
    c=[(.62,.68,.74),(.74,.70,.64),(.56,.62,.70),(.78,.77,.74)][k%4];box('gd',(x,y,h/2),(w,d,h),mat('gd%d'%(k%4),c,.8),0);vs=[];fs=[];R=random.Random(k);kc=mat('gdk%d'%(k%2),[(.16,.32,.46),(.22,.30,.36)][k%2],.15,coat=.6);nz=int(h/3.1)
    for ax,L_,q in((0,w,-1),(1,d,-1),(1,d,1)):
        n=max(2,int(L_/2.1));u=L_/n
        for i in range(n):
            for z in range(nz):
                a=-L_/2+u*(i+.5);zz=1.7+3.1*z;P=[(a-u*.34,zz-.85),(a+u*.34,zz-.85),(a+u*.34,zz+.95),(a-u*.34,zz+.95)];b=len(vs);vs+=[V((x+s_,y-d/2-.05,z_)) if ax==0 else V((x+q*(w/2+.05),y+s_,z_)) for s_,z_ in P];fs.append((b,b+1,b+2,b+3))
    ob('gdj',vs,fs,kc,None,False);box('gda',(x+w*.15,y,h+.9),(w*.35,d*.4,1.8),mat('gd%d'%((k+1)%4),c,.8),0)
def orangjauh():   # tiga orang figuran, dibekukan jadi mesh ringan; tiap orang: berdiri & melangkah
    L=[]
    for nm,sk,rb,bj,at,cl,w in(('f1',(.56,.40,.30),'short01','male_casualsuit01',(.70,.10,.10),(.06,.08,.16),0.),('f2',(.66,.49,.38),'short04','male_casualsuit04',(.86,.86,.88),(.20,.17,.13),.3)):
        h=pria(nm,[('head/head-round',.4)],w,.2,sk,rb,bj,at,cl);HM.remove(h)
        for ps in(dasarp(h),jalankaki(h,.9,.26)):h.pose(ps);L.append(satukan([o for o in h.o.children_recursive],nm+'_b'))
        buangpohon(h.o)
    return L
def spanduk(y,s,c=(.80,.06,.05),z=5.0,x0=-5.7,x1=4.2):
    box('spd',((x0+x1)/2,y,z),(x1-x0-1.0,.03,.95),mat('spd',c,.7),0);teks(s,((x0+x1)/2,y-.03,z-.02),.52,mat('spt',(1,.95,.55),.6,emit=.1))
    for a,b in((x0-.6,x0+.5),(x1+.1,x1-.5)):
        for dz in(-.45,.45):p=V((a,y,z+dz*1.3));q=V((b,y,z+dz));d=q-p;c_=cyl('tl',(p+q)/2,.012,d.length,mat('kbl',(.02,.02,.022),.6),bev=0,N=6);c_.rotation_euler=d.to_track_quat('Z','Y').to_euler()
def kabelan(P0,P1,sag=.5,r=.019):
    kw=mat('kbl',(.02,.02,.022),.6);Q=[V(P0).lerp(V(P1),j/8)-V((0,0,sag*sn(pi*j/8))) for j in range(9)]
    for p,q in zip(Q,Q[1:]):d=q-p;c=cyl('kw',(p+q)/2,r,d.length,kw,bev=0,N=6);c.rotation_euler=d.to_track_quat('Z','Y').to_euler()
def isi_():q=light('SUN',(-1.5,-8,2.5),(0,0,0),1.0,col=(1,.96,.92));q.data.use_shadow=False   # cahaya pengisi supaya muka di bawah helm tidak gelap
LLN=[]   # kendaraan yang ikut jalan: (benda, x, y awal, laju)
XK=-5.25   # kerb seberang
def jalans(isi=(),y0=-60,y1=60,sd=5,matahari=(-5,-4,7),rapat=1,lalu=(),orang=1,parkir=1,kosong=(0,0)):
    """isi: [(jenis,y,sisi)] jenis: 'mart' / (r,g,b) rumah. Lalu lintas kiri; motor melaju ke -Y di x=+1.7. lalu: (jenis,warna,x,y,laju)"""
    PC_=[mobil((.75,.76,.78)),mobil((.62,.05,.05)),mobil((.05,.10,.28)),mobil((.05,.32,.62),'angkot')] if parkir else [];PM_=[]
    for c in((.55,.05,.05),(.10,.20,.50),(.80,.80,.78)) if parkir else ():e=motors(c);MV.remove(e);PM_.append(satukan(e.children_recursive,'mtp'));buangpohon(e)
    F=orangjauh() if orang else [];LLN.clear();[LLN.append((mobil(c,jn),x,y,v)) for jn,c,x,y,v in lalu]
    N1['full']=1;R=random.Random(sd);langit();isi_();light('SUN',matahari,(0,0,0),4.2,col=(1,.93,.80)).data.angle=.03
    L=y1-y0;yc=(y0+y1)/2;box('rpt',(0,yc,-.12),(120,L+80,.1),mat('rpt',(.40,.39,.36),.95,noise=.15,scale=1.5,bump=.4,bscale=30),0);xt=(3.1+XK+.05)/2;box('jln',(xt,yc,-.05),(3.1-XK-.05,L,.1),mat('aspl',(.105,.108,.115),.85,noise=.18,scale=3,bump=.6,bscale=70),0);tr=tile('trtk',(.62,.50,.44),(.56,.54,.50),(.40,.38,.35),.8,.22)
    kb=mat('kb1',(.88,.87,.82),.7);kb2=mat('kb2',(.05,.05,.055),.7);n=int(L/1.2)
    for s in(-1,1):
        xk=3.15 if s>0 else XK;box('trt',(xk+s*.60,yc,.03),(1.1,L,.14),tr,.01);A=box('kbn',(xk,yc,.045),(.14,1.17,.17),kb,.01);B=box('kbn',(xk,yc,.045),(.14,1.17,.17),kb2,.01)
        for i in range(n):salin(B if i%2 else A,(xk,y0+.6+i*1.2,.045))
    mk=mat('mrks',(.86,.85,.80),.8,noise=.12,scale=20);a=box('mrk',(0,yc,.002),(.14,1.7,.004),mk,0);[salin(a,(0,y0+1.5+i*3.4,.002)) for i in range(int(L/3.4))];box('mr2',(-3.25,yc,.002),(.10,L,.004),mk,0)
    pk={-1:[],1:[]};G=[];XB={1:4.35,-1:XK-1.2}
    for q in isi:
        jn,y,s=q[:3];e=emp((XB[s],y,0),-s*pi/2);G.append(e);pk[s].append((y-4.2,y+4.2));minimarket(e) if jn=='mart' else rumahs(e,jn,int(y))
    k=sd;RK=[]
    for s in(-1,1):
        y=y0+2.4
        while y<y1-2:
            if all(y+2.25<=p or y-2.25>=q for p,q in pk[s]):k+=1;e=emp((XB[s],y,0),-s*pi/2);RK.append(e);ruko(e,k,sd,4.5,(2,3,2,2,3)[k%5] if s>0 else 2);y+=4.5
            else:y+=.3
    gb_=satukan([o for e in RK for o in e.children_recursive],'rukos');gb_.location=(0,0,0);bpy.data.batch_remove([o for e in RK for o in [e,*e.children_recursive]])
    for i in range(int(L/13)):   # pohon trotoar & pot
        for s in(-1,1):
            y=y0+7+13*i+(4 if s>0 else 0)
            if all(not(p-.5<y<q+.5) for p,q in pk[s]):pohons(XB[s]-s*.15,y,.92,i)
    k=0
    for i in range(9):   # gedung di belakang
        for s in(-1,1):k+=1;gedung(s*R.uniform(21,30),y0+L*i/8.5+R.uniform(-3,3),R.uniform(8,13),R.uniform(8,12),R.uniform(9,18),k)
    for i,(x,h) in enumerate(((-26,14),(-12,21),(3,12),(17,24),(31,16))):gedung(x,y1+38+9*(i%2),11,9,h,i+3);gedung(x,y0-38-9*(i%2),11,9,h,i+4)
    tl=mat('tls',(.45,.44,.42),.8);X=XK-1.05
    for i in range(int(L/16)):
        y=y0+6+16*i;cyl('tl',(X,y,3.6),.09,7.2,tl,r2=.07,bev=0,N=14);box('tlx',(X,y,6.8),(1.1,.08,.08),tl,0);box('tlx',(X,y,6.3),(.9,.08,.08),tl,0);cyl('trf',(X+.25,y,5.6),.20,.7,mat('trfm',(.50,.52,.52),.5),par=None) if i%2 else None
        if i<int(L/16)-1:[kabelan((X+dx,y,z),(X+dx,y+16,z),.45+.1*abs(dx)) for dx,z in((-.5,6.85),(-.15,6.85),(.5,6.85),(-.4,6.35),(.4,6.35))]
        if i%2==0:kabelan((X,y,6.3),(4.6,y+3,5.6),.7)
    if parkir:
        pc=PC_;y=y0+4;i=0
        while y<y1-3:
            if R.random()<.62:salin(pc[i%4],(-4.25,y,0),pi+R.uniform(-.03,.03));i+=1
            y+=R.uniform(4.9,6.)
        pm_=PM_
        for i in range(int(L/5)):
            y=y0+3+5*i+R.uniform(-1,1);s=R.choice((-1,1,1))
            if all(not(p-.8<y<q+.8) for p,q in pk[s]):[salin(pm_[(i+j)%3],(XB[s]+s*.55,y+.75*j,.10),s*(pi/2)+R.uniform(-.12,.12)-.25) for j in range(R.randrange(1,4))]
    if orang:
        for i in range(int(L/5.5)):
            y=y0+2+5.5*i+R.uniform(-1.5,1.5);s=R.choice((-1,1))
            if kosong[0]<y<kosong[1] and s>0:continue
            if all(not(p-1.<y<q+1.) for p,q in pk[s]) or s<0:j=R.randrange(2);w=R.random()<.55 and orang>1;salin(F[2*j+(1 if w else 0)],((3.75 if s>0 else XK-.6)+R.uniform(-.2,.25),y,.10),(R.choice((0,pi)) if w else R.uniform(0,6.28)))
    for o,x,y,v in LLN:o.rotation_euler=(0,0,0 if x>0 else pi)
    return G
def lalin(t):
    for o,x,y,v in LLN:o.location=(x,y+v*t,.004*sn(t*17+x))
def motors(c,loc=(0,0,0),rz=0,plat='B 1234 NGK'):
    a=set(bpy.data.objects);e=motor(loc,rz,False);m=mat('mtr%s'%(c,),c,.22,coat=1)
    for o in list(e.children_recursive):
        if o.name.startswith('std'):bpy.data.objects.remove(o);continue
        if o.type in('MESH','FONT'):
            for s in o.material_slots:
                if s.material and s.material.name=='motorc':s.material=m
            if o.type=='FONT':o.data.body=plat
    hk=mat('hitam',(.02,.02,.022),.45);[cyl('pjk',(s*.17,.24,.32),.014,.12,hk,rot=(0,pi/2,0),par=e) for s in(-1,1)];MV.append(e);return e
def galon(par=None):   # galon air 19 liter; alas di z=0
    e=emp();e.parent=par;m=mat('gln',(.10,.42,.85),.08,coat=1);bsdf(m).inputs['Alpha'].default_value=.62;bub('gb',[(0,0),(.12,0),(.135,.02),(.135,.09),(.128,.10),(.135,.11),(.135,.19),(.128,.20),(.135,.21),(.135,.30),(.11,.365),(.04,.40),(.034,.44),(0,.44)],m,e,48);cyl('ga',(0,0,.17),.124,.32,mat('gla',(.35,.65,.92),.1,coat=.5),par=e);cyl('gt',(0,0,.455),.040,.05,mat('glt',(.90,.10,.08),.4),par=e);box('gl',(0,-.133,.20),(.15,.012,.12),mat('gll',(.95,.95,.95),.5),.004,par=e);teks('AIR',(0,-.141,.20),.075,mat('glx',(.05,.2,.6),.5),par=e);return e
# ---------- gerak ----------
def lp(p,q,u):   # campur dua pose
    if isinstance(p,(tuple,list)) or hasattr(p,'x'):
        if not isinstance(q,(tuple,list)) and not hasattr(q,'x'):q=(q,)*len(p)
        n=max(len(p),len(q));return tuple(lp(p[i],q[i],u) for i in range(min(len(p),len(q)))) if n==min(len(p),len(q)) else (q if u>.5 else p)
    if isinstance(q,(tuple,list)):return lp((p,)*len(q),q,u)
    return p+(q-p)*u
def campur(p,q,u):o=dict(p);[o.__setitem__(k,lp(p[k],v,u) if k in p else v) for k,v in q.items()];return o
def dasarp(h):fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;return {'root':((0,0,0),(0,0,0)),'spine':(.02,0,0),'neck':(0,0,0),'head':(0,0,0),'foot.L':((.10,-.01,fz),(.12,-1,0),(0,0,0)),'foot.R':((-.10,.01,fz),(-.12,-1,0),(0,0,0)),'hand.L':((.27,-.06,hz-.04),(.5,1,0),(.05,-.15,-1),(-1,0,0)),'hand.R':((-.27,-.06,hz-.04),(-.5,1,0),(-.05,-.15,-1),(1,0,0)),'curl.L':.4,'curl.R':.4}
def supir(h,y=.10,**k):   # pose pengendara
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;p=dasarp(h);p.update({'root':((0,y,.905-hz),(.04,0,0)),'spine':(.06,0,0),'foot.L':((.11,-.22,.32+fz),(.5,-1,.2),(0,0,0)),'foot.R':((-.11,-.22,.32+fz),(-.5,-1,.2),(0,0,0)),'hand.L':((.29,-.345,1.10),(1,.5,-.5),(0,-1,-.1),(0,0,-1)),'hand.R':((-.29,-.345,1.10),(-1,.5,-.5),(0,-1,-.1),(0,0,-1)),'curl.L':.75,'curl.R':.75});p.update(k);return p
def boncengan(h,y=.55,**k):   # pose penumpang: tangan di paha sendiri
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;p=dasarp(h);p.update({'root':((0,y,.93-hz),(0,0,0)),'spine':(.03,0,0),'foot.L':((.19,.20,.345+fz),(.75,-1,.35),(0,0,.15)),'foot.R':((-.19,.20,.345+fz),(-.75,-1,.35),(0,0,-.15)),'hand.L':((.20,y-.29,1.045),(1,.5,-.3),(-.05,-1,-.12),(0,0,-1)),'hand.R':((-.20,y-.29,1.045),(-1,.5,-.3),(.05,-1,-.12),(0,0,-1)),'curl.L':.25,'curl.R':.25});p.update(k);return p
def jalankaki(h,w,am=.24,**k):
    fz=h.H['foot.L'].z;p=dasarp(h);s=sn(w)
    for q,sg,f in(('.L',1,w),('.R',-1,w+pi)):
        u=(f/(2*pi))%1;y,z=(-am+2*am*u/.55,0) if u<.55 else (am-2*am*(u-.55)/.45,.10*sn((u-.55)/.45*pi));p['foot'+q]=((sg*.08,y,fz+z),(sg*.1,-1,0),(z*3,0,0));b=p['hand'+q];p['hand'+q]=((b[0][0],b[0][1]+sg*.20*sn(w)*-1,b[0][2]+.03),*b[1:])
    p['root']=((0,0,-.02+.015*abs(s)),(.04,0,.05*s));p.update(k);return p
def getar(t,v=1.):return V((0,0,.006*v*sn(t*23)+.004*v*sn(t*37+1)))   # getaran jalan
def rombongan(mt,D_,P_,y,t,x=1.7,v=1.):   # motor + dua orang di posisi y
    g=getar(t,v);mt.location=(x+.03*sn(t*1.7),y,g.z);mt.rotation_euler=(0,.012*sn(t*2.1),0)
    for h in(D_,P_):
        if h:h.o.location=mt.location;h.o.rotation_euler=mt.rotation_euler
def airmt():m=mat('airmt',(.75,.88,1.),.03,coat=1,emit=.12);bsdf(m).inputs['Alpha'].default_value=.72;return m
def muka_r(h,x,z):   # titik permukaan muka (ruang istirahat)
    from mathutils.bvhtree import BVHTree
    if not hasattr(h,'bvm'):me=h.body.data;h.bvm=BVHTree.FromPolygons([v.co.copy() for v in me.vertices],[tuple(p.vertices) for p in me.polygons])
    r=h.bvm.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];return (r if r else V((x,-.1,z)))+V((0,-.002,0))
def kakigalon(h):p=supir(h);fz=h.H['foot.L'].z;p['foot.L']=((.185,-.16,.32+fz),(.8,-1,.2),(0,0,.12));p['foot.R']=((-.185,-.16,.32+fz),(-.8,-1,.2),(0,0,-.12));return p
