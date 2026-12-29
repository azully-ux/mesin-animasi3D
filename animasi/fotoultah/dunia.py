"""Rumah: ruang tamu, lorong, cermin, album"""
_dt=open('/home/user/animasi/tetangga/dunia.py').read();exec(compile(_dt,'duniaT','exec'))

def kue(x,y,z,n=4,s=1.,api=1):   # kue ulang tahun + lilin
    e=emp((x,y,z));e.scale=(s,)*3;kr=mat('krim',(.80,.72,.64),.45,bump=.25,bscale=30);mr=mat('krm2',(.62,.10,.14),.4,coat=.3);cyl('pr',(0,0,.006),.17,.012,mat('prg',(.75,.73,.70),.2,coat=.6),par=e,N=48);cyl('ke',(0,0,.07),.13,.115,kr,par=e,N=56,bev=.012)
    [sph('ch',(.112*cs(i*pi/7),.112*sn(i*pi/7),.135),.018,mr,par=e) for i in range(14)];[sph('cb',(.133*cs(i*pi/9),.133*sn(i*pi/9),.022),.014,kr,par=e) for i in range(18)]
    for i in range(n):
        a=2*pi*i/max(1,n)+.4;r=.055 if n>1 else 0;p=(r*cs(a),r*sn(a));cyl('ln',(*p,.165),.0055,.075,mat('ll%d'%(i%3),[(.10,.35,.65),(.75,.55,.10),(.70,.12,.20)][i%3],.4),par=e,bev=0,N=12)
        if api:sph('ap',(*p,.217),.0085,NS('apl',(1,.50,.12),22),(1,1,1.9),par=e)
    if api:light('POINT',(x,y-.02,z+.30*s),(0,0,0),1.6,.03,(1,.55,.20))
    return e
def topiultah(h,c=(.62,.10,.14)):
    e=(h.eyeC[0]+h.eyeC[1])*.5;vs=[];fs=[];n=40;R=.062;H_=.15;zt=h.top-.028;y=float(h.headP[:,1].mean())
    for k in range(9):
        for i in range(n):a=2*pi*i/n;r=R*(1-k/8)+.0005;vs.append(V((r*cs(a),y+r*sn(a),zt+H_*k/8)))
        if k:
            for i in range(n):q=(k-1)*n;fs.append((q+i,q+(i+1)%n,q+n+(i+1)%n,q+n+i))
    h.headobj('topiu',vs,fs,pattern(mat('tpu',c,.5),c,(.80,.70,.30),9),0)
def balon(x,y,z,c,r=.13):sph('bl',(x,y,z),r,mat('bl%.2f%.2f'%(c[0],c[1]),c,.18,coat=1),(1,1,1.22));cyl('tl',(x,y,z-.45),.0012,.65,mat('tli',(.7,.7,.7),.6),bev=0,N=6)
def kabut(y,z=1.0,w=7.,h=2.6,k=.30,col=(.42,.52,.62),sd=0.,x=0.,e=.5,sk=.9):   # selapis kabut tipis: bidang tembus dengan derau, tebal di bawah
    m=bpy.data.materials.new('kbt');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.clear();nd=N.new;tc=nd('ShaderNodeTexCoord');mp=nd('ShaderNodeMapping');mp.inputs['Location'].default_value=(sd,sd*.7,0);mp.inputs['Scale'].default_value=(sk,1,sk*1.9);L.new(tc.outputs['Object'],mp.inputs[0]);n=nd('ShaderNodeTexNoise');n.inputs['Detail'].default_value=5;n.inputs['Scale'].default_value=1.3;n.inputs['Distortion'].default_value=.8;L.new(mp.outputs[0],n.inputs['Vector']);s_=nd('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],s_.inputs[0])
    def mr(a,lo,hi,p,q):r=nd('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';L.new(a,r.inputs[0]);[setattr(r.inputs[i],'default_value',v) for i,v in zip((1,2,3,4),(lo,hi,p,q))];return r.outputs[0]
    def mu(a,b):q=nd('ShaderNodeMath');q.operation='MULTIPLY';L.new(a,q.inputs[0]);L.new(b,q.inputs[1]);return q.outputs[0]
    f=mu(mu(mr(n.outputs[0],.30,.72,.15,1),mr(s_.outputs[2],.05,1.,k,0)),mu(mr(s_.outputs[0],0,.12,0,1),mr(s_.outputs[0],.88,1,1,0)));em=nd('ShaderNodeEmission');em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=e;tr=nd('ShaderNodeBsdfTransparent');mx=nd('ShaderNodeMixShader');L.new(f,mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);o=nd('ShaderNodeOutputMaterial');L.new(mx.outputs[0],o.inputs[0])
    p=ob('kabut',[V((-w/2,0,0)),V((w/2,0,0)),V((w/2,0,h)),V((-w/2,0,h))],[(0,1,2,3)],m,None,False);p.location=(x,y,z-1.0);p.visible_shadow=False;p.visible_diffuse=False;p.visible_glossy=False;return p
def pestafoto(n=4):   # ruang tamu tengah malam: lilin + kilat kamera lemah; pintu terbuka ke teras berkabut
    G=rumah('malam',isi=0,jam=(0,0),pintu=1.95);recolor('dtg',(.46,.40,.28));recolor('dtg2',(.20,.14,.085));mejakecil(.14,.36,.62,.95,.5);kue(.16,.30,.62,n)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' and o.data.type=='AREA':o.data.energy*=.30 if o.location.y<2.4 else .75
    for i,(x,y,z) in enumerate(((-1.35,2.1,1.95),(-1.52,2.0,1.70),(-1.22,2.15,1.68),(.42,2.1,1.86),(.30,2.2,1.58))):balon(x,y,z,[(.42,.05,.05),(.50,.32,.05),(.08,.24,.13)][i%3])
    light('AREA',(.16,.05,1.05),(.16,.9,1.25),4.5,.12,(1,.52,.20));light('AREA',(.0,-1.45,1.75),(.1,.9,1.05),7,.10,(1,.93,.84));light('AREA',(-2.4,7.6,3.2),(-.7,4.6,1.0),120,.8,(.45,.62,1));light('AREA',(-.75,4.3,2.7),(-.75,3.6,.6),14,.4,(.70,.82,1))
    kabut(8.4,1.0,18,3.4,.85,sd=3.);kabut(5.2,.98,10,2.4,.55,sd=1.);kabut(3.0,.98,5,1.6,.34,sd=5.);kabut(1.75,1.0,5,1.2,.18,sd=8.,col=(.55,.52,.48),e=.35);return G
def mejakecil(x,y,z=.72,w=1.0,d=.55):
    k=WOOD();box('mjk',(x,y,z-.02),(w,d,.04),k,.012);[box('mjx',(x+a*(w/2-.05),y+b*(d/2-.05),(z-.04)/2),(.05,.05,z-.04),k,.006) for a in(-1,1) for b in(-1,1)]

def tekst(nm,f,rough=.35,coat=.3,em=0):
    m=mat(nm,(1,1,1),rough,coat=coat);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f,check_existing=True);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color']);return m
def lembar(w,h,m,par=None,loc=(0,0,0),rot=(0,0,0),lk=.0,nm='lbr'):   # kertas foto di bidang XY, atas = +Y, sedikit melengkung
    vs=[];fs=[];n=10;uv=[]
    for i in range(n+1):
        for j in(0,1):u=i/n;vs.append(V(((u-.5)*w,(j-.5)*h,lk*(1-(2*u-1)**2))));uv.append((u,j))
        if i:a=2*i-2;fs.append((a,a+2,a+3,a+1))
    o=ob(nm,vs,fs,m,par);o.location=loc;o.rotation_euler=rot;d_=o.data.uv_layers.new().data
    for p in o.data.polygons:
        for l,vi in zip(p.loop_indices,p.vertices):d_[l].uv=uv[vi]
    return o
FTO=lambda k:RD+'foto/%s.png'%k
def album3(x,y,z,kanan,kiri=None,rx=0.,s=1.):   # album tua: halaman hitam, satu foto besar tiap halaman; atas = +Y
    e=emp((x,y,z));e.rotation_euler=(rx,0,0);e.scale=(s,)*3;hl=mat('hlm',(.030,.027,.024),.92,noise=.2,scale=30,bump=.4,bscale=90);kv=mat('kvr',(.16,.022,.026),.45,coat=.35,bump=.5,bscale=70)
    box('kv',(0,0,-.008),(.60,.385,.012),kv,.004,par=e)
    for q in(-1,1):
        for i in range(4):box('hl',(q*(.147-.0015*i),0,.002+.0022*i),(.288,.365,.002),hl,.0006,par=e)
    cyl('sp',(0,0,.002),.008,.38,kv,rot=(pi/2,0,0),par=e)
    P=[]
    for q,k in((1,kanan),(-1,kiri)):
        if k:
            box('fb',(q*.147,0,.0110),(.236,.311,.0010),mat('fbp',(.78,.74,.64),.55),0,par=e);P.append(lembar(.216,.288,tekst('ft'+k,FTO(k)),e,(q*.147,0,.0122),nm='foto_'+k));sd=mat('sdt',(.05,.045,.04),.7)
            for a in(-1,1):
                for b in(-1,1):box('sd',(q*.147+a*.113,b*.150,.0125),(.030,.030,.0008),sd,0,par=e,rot=(0,0,pi/4))
    e['f']=1;return e,P
def ruangmalam(meja=1,terang=1.):   # malam ulang tahun: lampu hangat, sudut ruangan gelap
    G=rumah('malam',isi=0,jam=(20,10),pintu=0.);recolor('dtg',(.40,.36,.27));recolor('dtg2',(.17,.12,.075))
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':o.data.energy*=.34*terang
    if meja:
        kn=pattern(mat('tpl',(.3,.05,.05),.95,sheen=.4),(.26,.045,.045),(.55,.46,.33),9);box('mjt',(0,.05,.36),(1.50,.86,.72),kn,.012)
        light('AREA',(.0,-.1,2.55),(0,.2,.8),30*terang,.35,(1,.70,.40))
    return G
def lorong():   # lorong gelap ke kamar Mamah
    dg=mat('dtg',(.30,.29,.25),.92,noise=.12,scale=3,bump=.4,bscale=30);dg2=mat('dtg2',(.10,.085,.06),.8,bump=.2,bscale=30);k=WOOD();pd=wood('pintu',(.16,.07,.03),(.28,.13,.055));box('lt',(0,1.5,-.03),(1.6,6.4,.06),tile('kr1',(.40,.37,.31),(.36,.33,.28),(.14,.12,.10),.4,.14),0)
    for s in(-1,1):box('d',(s*.80,1.5,1.9),(.1,6.4,2.0),dg,0);box('d2',(s*.80,1.5,.45),(.12,6.4,.9),dg2,0);box('ls',(s*.735,1.5,.91),(.03,6.4,.045),k,.004)
    yb=2.2;box('pf',(0,1.5,2.75),(1.7,6.4,.05),dg,0);[box('db',(q*.63,yb+.05,1.4),(.36,.1,2.8),dg,0) for q in(-1,1)];box('db',(0,yb+.05,2.45),(.95,.1,.72),dg,0)
    for q in(-1,1):box('ks',(q*.475,yb,1.05),(.07,.15,2.10),k)
    box('ks',(0,yb,2.10),(1.02,.15,.07),k);box('pt',(0,yb+.02,1.055),(.88,.045,2.07),pd,.004)
    for z,h in((.52,.72),(1.48,.90)):box('pn',(0,yb-.012,z),(.62,.02,h),pd,.010);box('pn',(0,yb-.024,z),(.48,.016,h-.14),pd,.010)
    kn=mat('kuningan',(.50,.34,.12),.3,metal=1);cyl('gg',(.36,yb-.05,1.02),.012,.10,kn,rot=(pi/2,0,0));cyl('gg2',(.31,yb-.095,1.02),.011,.13,kn,rot=(0,pi/2,0));sl=box('sl',(0,yb+.03,.010),(.87,.02,.016),NS('slt',(1,.62,.25),9),0)
    light('AREA',(0,yb-.10,.05),(0,yb-1.2,0),1.6,.5,(1,.60,.25));dunia((.10,.14,.28),.05);return yb
def kamarcermin():   # yang di dalam bingkai = pantulan; ruang di baliknya dibangun terbalik
    dg=mat('dtg',(.15,.155,.15),.92,noise=.15,scale=3,bump=.5,bscale=25);k=wood('bkg',(.09,.040,.018),(.17,.08,.035));em=mat('emast',(.30,.20,.075),.38,metal=1,bump=.5,bscale=60);a,b0,b1=.44,.62,2.22;yb=1.1
    for x0,x1,z0,z1 in((-3,-a,0,3),(a,3,0,3),(-a,a,0,b0),(-a,a,b1,3)):box('dc',((x0+x1)/2,yb,(z0+z1)/2),(x1-x0,.06,z1-z0),dg,0)
    for q in(-1,1):box('bk',(q*(a+.035),yb-.05,(b0+b1)/2),(.10,.07,b1-b0+.17),k,.014);box('bk2',(q*(a-.012),yb-.075,(b0+b1)/2),(.018,.03,b1-b0),em,.005)
    for z in(b0-.035,b1+.035):box('bk',(0,yb-.05,z),(2*a+.17,.07,.10),k,.014);box('bk2',(0,yb-.075,z+(.047 if z<1 else -.047)),(2*a,.03,.018),em,.005)
    [sph('uk',(q*(a+.035),yb-.075,z),.050,em,(1,.6,1)) for q in(-1,1) for z in(b0-.035,b1+.035)]
    box('lt',(0,2,-.03),(8,8,.06),mat('ltc',(.06,.05,.04),.6),0);box('blk',(0,4.6,1.5),(8,.1,3),dg,0);box('pf',(0,2,2.95),(8,8,.05),dg,0);[box('sm',(q*2.2,3,1.5),(.1,4,3),dg,0) for q in(-1,1)]
    dunia((.10,.14,.26),.05);return yb
