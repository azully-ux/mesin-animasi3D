"""Lokasi HERLAMBANG"""
KY_=WOOD
_t=open('/home/user/animasi/tidur/tamu.py').read();exec(compile(_t,'tamu','exec'))
def hdp(s,t,**k):   # hidup: napas, kedip, kepala tidak pernah mati
    b=dict(spine=(.03+.008*hal(s,t),0,.02*hal(s+1,t)),neck=(.03,0,0),head=(.02*hal(s+2,t),.02*hal(s+3,t),.04*hal(s+4,t)),look=(.03*hal(s+5,t),0));kd=kedip(s,t)
    for a in('spine','neck','head','look'):
        if a in k:k[a]=tuple(x+(y*.5 if a!='neck' else 0) for x,y in zip(k[a],b[a]))
    b.update(k);b['lid']=max(k.get('lid',0),kd);return b
def taruhs(h,x,y,r=0):h.o.location=(x,y,getattr(h,'sol',0));h.o.rotation_euler=(0,0,r);return h
def murid(i,**k):   # teman sekelas, muka beda-beda
    D=[([('head/head-round',.6),('nose/nose-scale-horiz-incr',.4)],.5,(.60,.43,.33),'short01'),([('head/head-oval',.6),('nose/nose-scale-vert-incr',.2)],-.4,(.68,.52,.41),'short02'),([('head/head-triangular',.5),('mouth/mouth-scale-horiz-incr',.3)],-.1,(.56,.40,.30),'short02'),([('head/head-square',.5),('cheek/cheek-volume-incr',.0) if 0 else ('nose/nose-volume-incr',.4)],.7,(.64,.47,.36),'short04')]
    X,w,kl,rb=D[i%4];h=orang(f'mr{i}',X,w,0,kl,rb,(.80,.80,.80),(.20,.21,.24),wr=[(.20,.17,.15),(.26,.20,.16),(.17,.15,.14),(.22,.18,.15)][i%4]);seragam(h);return h
def mejas(x,y,r=0,buku=1,sd=0):   # meja & kursi murid; murid duduk di sisi -y
    e=emp((x,y,0),r);k=KY_();box('ms',(0,0,.72),(.62,.44,.03),k,.006,par=e);bs=mat('besi',(.10,.11,.12),.4,metal=.6);[box('mk',(a,b,.355),(.03,.03,.71),bs,.004,par=e) for a in(-.28,.28) for b in(-.19,.19)]
    if buku:box('bu',(-.05,.02,.745),(.19,.25,.018),mat(f'bk{sd%4}',[(.55,.08,.06),(.06,.20,.45),(.10,.35,.14),(.65,.42,.06)][sd%4],.6),.003,rot=(0,0,.2-.13*(sd%4)),par=e)
    return e
def kelas(depan=1):   # papan tulis di +y; murid menghadap papan
    dg=mat('dk1',(.74,.70,.56),.9,noise=.06,scale=2,bump=.3,bscale=30);dg2=mat('dk2',(.10,.28,.24),.7,noise=.06,scale=2,bump=.2,bscale=30);w=WHITE();k=KY_();N1['full']=1
    box('lt',(0,-.8,-.03),(7,7,.06),tile('krk',(.66,.62,.54),(.60,.56,.48),(.32,.30,.26),.4,.18),0);Y=2.3
    box('db',(0,Y+.05,2.0),(7,.1,2.0),dg,0);box('db2',(0,Y+.05,.5),(7,.11,1.0),dg2,0);box('ls',(0,Y-.006,1.005),(7,.02,.04),k,.004);box('pf',(0,-.6,3.0),(7,6.6,.06),w,0)
    for x in(-2.6,2.6):box('ds',(x+(.05 if x>0 else -.05),-.6,2.0),(.1,6.6,2.0),dg,0);box('ds2',(x+(.05 if x>0 else -.05),-.6,.5),(.11,6.6,1.0),dg2,0)
    for y in(-1.6,.4):   # jendela kiri, cahaya pagi
        box('jl',(-2.56,y,1.85),(.02,1.3,1.1),NS('lgp',(1,.93,.78),2.2),0);[box('kj',(-2.54,y+a,1.85+b),s,k,.004) for a,b,s in((-.65,0,(.05,.05,1.15)),(.65,0,(.05,.05,1.15)),(0,.56,(.05,1.35,.05)),(0,-.56,(.05,1.35,.05)),(0,0,(.04,.03,1.1)))]
    if depan:
        pt=mat('ppn',(.018,.075,.045),.75,noise=.35,scale=2.2);box('pp',(0,Y-.02,1.72),(2.9,.03,1.15),pt,0);[box('pk',(a,Y-.03,1.72+b),s,k,.005) for a,b,s in((0,.60,(3.02,.05,.06)),(0,-.60,(3.02,.07,.06)),(-1.48,0,(.06,.05,1.25)),(1.48,0,(.06,.05,1.25)))]
        kp=mat('kpr',(.82,.84,.80),.9);teks('KIMIA',(-.86,Y-.040,2.10),.20,kp);teks('gula + panas = ???',(-.62,Y-.040,1.82),.115,kp);teks('PR hal. 45',(.95,Y-.040,2.12),.10,kp)
        cs6=[(.95+.17*cs(i*pi/3+pi/6),1.70+.17*sn(i*pi/3+pi/6)) for i in range(6)]
        for i in range(6):
            p,q=cs6[i],cs6[(i+1)%6];o=box('hx',((p[0]+q[0])/2,Y-.040,(p[1]+q[1])/2),(math.hypot(p[0]-q[0],p[1]-q[1]),.004,.012),kp,0);o.rotation_euler=(0,-math.atan2(q[1]-p[1],q[0]-p[0]),0)
        jamdinding((2.05,Y-.03,2.35),9,50,r=.17);box('mg',(1.35,1.25,.76),(1.1,.55,.04),k,.008);box('mgb',(1.35,1.45,.38),(1.05,.03,.74),k,0);box('bkt',(1.55,1.2,.83),(.22,.28,.10),mat('bkh',(.45,.07,.05),.6),.006)
        bb=box('phc',(0,Y-.05,1.10),(.6,.08,.02),k,.003)
    else:
        for i,(x,c) in enumerate(((-1.5,(.62,.16,.08)),(-.2,(.08,.25,.42)),(1.2,(.66,.45,.08)))):box('ps',(x,Y-.012,1.95),(.70,.012,.50),pattern(mat(f'ps{i}',c,.6),c,(.85,.80,.68),5),0);
        teks('KELAS XI IPA 2',(0,Y-.02,2.55),.18,mat('kls',(.55,.08,.05),.6))
    light('AREA',(-2.3,-.6,2.0),(0,.4,1.1),70,1.6,(1,.92,.76));light('AREA',(0,-1.2,2.9),(0,.4,.5),55,2.4,(1,.97,.92));dunia((.80,.80,.78),.38)
def debu(n,p0,sd,k=1.):   # semburan bedak kapur
    r=np.random.default_rng(sd);m=mat('kpd',(.93,.93,.90),.9);bsdf(m).inputs['Alpha'].default_value=.22;D=[(sph('db_',(0,0,-5),.0065,m,(1,1,1),noise=.3,seed=i),V((r.normal()*.9,r.normal()*.7-.3,r.normal()*.8+.35)).normalized()*r.uniform(.3,1.5)*k,r.uniform(.6,1.8)) for i in range(n)]
    def f(t,p=None):
        q=V(p or p0)
        for o,v,s in D:
            if t<=0 or t>1.4:o.location=(0,0,-5);continue
            d=(1-math.exp(-4.5*t))/4.5;o.location=q+v*d+V((0,0,-.10*t*t));g=s*(.5+3.2*t)*(1-min(1,t/1.4))**.8+.001;o.scale=(g,g,g)
    return f
def kantor():
    dg=mat('dn1',(.60,.64,.60),.9,noise=.06,scale=2,bump=.3,bscale=30);k=KY_();N1['full']=1;box('lt',(0,0,-.03),(6,6,.06),tile('krk',(.66,.62,.54),(.60,.56,.48),(.32,.30,.26),.4,.18),0);box('db',(0,2.05,1.5),(6,.1,3.2),dg,0);box('dk',(-2.0,0,1.5),(.1,6,3.2),dg,0);box('pf',(0,0,3.0),(6,6,.06),WHITE(),0)
    box('mj',(.15,.55,.75),(1.55,.75,.05),k,.01);box('mjd',(.15,.25,.37),(1.45,.04,.72),k,.006);box('ks',(.30,1.42,.95),(.62,.12,.95),mat('klt',(.09,.035,.02),.35,coat=.4),.05)
    box('lm',(-1.25,1.80,1.05),(1.0,.40,2.1),k,.01);em=mat('emas',(.80,.55,.14),.2,metal=1)
    for i in range(3):
        for z in(1.02,1.52):box('lk',(-1.25,1.58,z),(.90,.02,.42),mat('lkg',(.10,.05,.025),.6),0)
        x=-1.52+.27*i;bub('pl',[(0,0),(.05,0),(.05,.025),(.012,.04),(.012,.09),(.055,.14),(.062,.20),(.055,.20),(0,.10)],em,emp((x,1.52,1.33 if i%2 else .84)),32)
    teks('KEPALA SEKOLAH',(.45,1.99,2.42),.135,mat('kpt',(.50,.33,.05),.4,metal=.5));box('pg',(.45,1.98,1.98),(.52,.03,.38),em,.008);box('pg2',(.45,1.963,1.98),(.44,.01,.30),pattern(mat('pg2',(.1,.3,.5),.5),(.10,.25,.45),(.86,.80,.66),4),0)
    box('np',(.52,.20,.825),(.42,.05,.09),mat('hitam',(.02,.02,.022),.45),.006);teks('KEPSEK',(.52,.172,.825),.058,em);[box('krt',(-.40,.62,.785+.012*i),(.21,.29,.011),mat('krts',(.86,.85,.80),.8),.001,rot=(0,0,.06*sn(i*2))) for i in range(9)]
    light('AREA',(-.4,-1.6,2.5),(.1,.8,1.1),60,1.6,(1,.95,.88));light('AREA',(1.8,.6,2.6),(0,.8,.9),36,1.,(1,.90,.74));dunia((.75,.78,.82),.36)
def cucian():   # tempat cuci mobil
    N1['full']=1;box('as',(0,0,-.05),(16,16,.1),mat('asp',(.12,.12,.125),.30,noise=.4,scale=3,bump=.4,bscale=120,coat=.35),0);dunia((.55,.70,.92),.75);light('SUN',(-3,-4,6),(0,0,0),2.2,1,(1,.92,.80)).data.angle=.12;box('lgt2',(0,-40,8),(120,.02,500),NS('langit2',(.22,.48,.96),1.1),0);box('lgt',(0,40,8),(120,.02,110),NS('langit2',(.22,.48,.96),1.1),0)
    for o in bpy.data.objects:
        if o.name.startswith('lgt'):o.visible_diffuse=o.visible_shadow=o.visible_glossy=False
    c=mat('mbl',(.45,.012,.016),.12,coat=1,metal=.3);kc_=mat('kcg',(.02,.03,.04),.04,coat=1);bn=mat('bn',(.02,.02,.022),.7);kr_=mat('krom',(.80,.81,.83),.12,metal=1);Y=1.75
    box('b1',(0,Y,.62),(4.2,1.7,.62),c,.16);box('b2',(.1,Y,1.12),(2.2,1.5,.62),c,.22);box('kcs',(.1,Y-.752,1.14),(1.9,.03,.40),kc_,.06);box('tg',(.12,Y-.77,1.14),(.07,.03,.44),c,.01);box('hd',(.42,Y-.86,.80),(.17,.03,.03),kr_,.01)
    for x in(-1.25,1.25):cyl('rd',(x,Y-.80,.34),.34,.20,bn,rot=(pi/2,0,0),bev=.03,N=48);cyl('vl',(x,Y-.90,.34),.21,.03,kr_,rot=(pi/2,0,0),N=48);[box('jr',(x+.10*cs(i*1.2566),Y-.915,.34+.10*sn(i*1.2566)),(.19,.02,.045),bn,.006,rot=(0,-i*1.2566,0)) for i in range(5)]
    r=random.Random(2);bs=mat('busa',(.93,.95,.97),.35,bump=.5,bscale=200);[sph('bs',(-1.0+.55*sn(i*2.4)+.3,Y-.852,.78+.10*sn(i*1.7)),.02+.03*((i*37)%10)/10,bs,(1.3,.35,.9)) for i in range(34)];[sph('bs',(r.gauss(-.95,.16),.62+r.uniform(-.12,.12),.01),r.uniform(.012,.04),bs,(1,1,.6)) for _ in range(40)]
    bub('em',[(0,0),(.12,0),(.15,.26),(.156,.26),(.125,-.003)],mat('embr',(.05,.20,.55),.4),emp((-.98,.62,0)),40);sph('bse',(-.98,.62,.25),.135,bs,(1,1,.4),noise=.25)
    box('tb',(0,4.6,1.6),(14,.1,3.4),mat('tb',(.70,.64,.50),.9,noise=.1,scale=2,bump=.3,bscale=30),0);box('tb2',(0,4.53,.45),(14,.06,.9),mat('tb2',(.06,.26,.40),.8,noise=.1,scale=3),0);box('pp',(-.2,4.5,2.35),(3.6,.04,.80),mat('ppb',(.04,.16,.50),.5),.01);teks('CUCI MOBIL',(-.2,4.47,2.50),.40,mat('ppt',(.95,.80,.12),.5));teks('Rp10.000',(-.2,4.47,2.14),.20,mat('ppw',(.95,.95,.92),.5))
    ai=mat('gn',(.16,.19,.22),.02,coat=1);[sph('gn',(a,b,.0),s,ai,(1.5,1,.012),noise=.2,seed=i) for i,(a,b,s) in enumerate(((.10,-.25,.42),(-.5,.1,.3),(.7,.3,.3)))]
def uang(L_=.15,H_=.066,s=1.):   # selembar uang; bisa diremas/jatuh
    um=bpy.data.materials.get('um')
    if not um:um=mat('um',(1,1,1),.6);t=um.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/home/user/animasi/herlambang/uang.png');um.node_tree.links.new(t.outputs[0],bsdf(um).inputs['Base Color'])
    N=12;vs=[];fs=[]
    for j in range(N+1):
        for q in(0,1):x=(j/N-.5)*L_;y=(q-.5)*H_;vs.append(V((x,y,.004*sn(j*1.1)+.0015*q)))
        if j:q=j*2;fs.append((q-2,q,q+1,q-1))
    o=ob('ug',vs,fs,um);uv=o.data.uv_layers.new(name='u')
    for l in o.data.loops:p=vs[l.vertex_index];uv.data[l.index].uv=(p.x/L_+.5,p.y/H_+.5)
    return o
def sekolah():   # halaman sekolah, pagi
    N1['full']=1;dunia((.60,.74,.95),.8);light('SUN',(-4,-5,6),(0,0,0),2.6,1,(1,.90,.74)).data.angle=.10;box('lgt',(0,60,10),(200,.02,160),NS('langit2',(.24,.50,.97),1.1),0);box('tn',(0,10,-.05),(60,60,.1),mat('hlm',(.34,.31,.27),.95,noise=.25,scale=1.2,bump=.4,bscale=20),0)
    w=mat('dsk',(.86,.80,.62),.9,noise=.05,scale=2);w2=mat('dsk2',(.08,.30,.26),.8);k=KY_();g=mat('gtg',(.50,.13,.06),.7,noise=.25,scale=8);kc=mat('kcg2',(.10,.17,.22),.08,coat=1)
    box('gd',(0,12,1.9),(16,3,3.8),w,0);box('gd2',(0,10.46,.5),(16,.1,1.0),w2,0)
    box('gts',(0,10.3,4.35),(17.4,3.4,.10),g,0,rot=(.42,0,0));[cyl('gt',(-8.6+.215*i,10.3,4.40),.085,3.4,g,rot=(pi/2+.42,0,0),bev=0,N=12) for i in range(81)]
    for i in range(6):
        x=-6.6+2.64*i
        if abs(x)>1:box('jn',(x,10.44,2.1),(1.5,.1,1.3),kc,0);[box('jk',(x+a,10.40,2.1),(.07,.08,1.4),k,0) for a in(-.77,0,.77)];box('jk',(x,10.40,2.1),(1.6,.08,.07),k,0)
        cyl('tg',(-6.75+2.7*i,9.0,1.9),.11,3.8,mat('tgg',(.90,.88,.80),.7),bev=0)
    box('pt',(0,10.42,1.15),(1.5,.1,2.3),k,.01);box('pn',(0,9.3,3.35),(5.2,.12,.80),mat('pnn',(.05,.15,.40),.5),.02);teks('SMA HARAPAN',(0,9.22,3.36),.52,mat('pnt',(.95,.92,.82),.5))
    cyl('tb',(2.4,5,2.4),.035,4.8,mat('krom',(.80,.81,.83),.12,metal=1),bev=0);F=[]
    for i,c in enumerate(((.70,.02,.03),(.92,.92,.90))):
        vs=[];fs=[]
        for j in range(17):
            for q in(0,1):vs.append(V((j*.075,0,-q*.4-i*.4)))
            if j:b=j*2;fs.append((b-2,b,b+1,b-1))
        F.append(ob('bd',vs,fs,mat(f'bd{i}',c,.8,sheen=.3),emp((2.44,5,4.7))))
    for x,y,r in((-5,7.6,1.),(5.6,7.8,1.1)):cyl('btg',(x,y,1.0),.11,2.,mat('kyb',(.16,.09,.045),.9),bev=0);[pohon(x+r*a,y+b*r,.75*r,2.4+c,i+int(x)) for i,(a,b,c) in enumerate(((0,0,.6),(.55,0,.2),(-.55,.1,.25),(.1,-.4,.1)))]
    return F
def berkibar(F,t):
    for o in F:
        for i,v in enumerate(o.data.vertices):x=v.co.x;v.co.y=.16*x*sn(x*5-t*7)
        o.data.update()

MLT=lambda h:kpl(h,V((-.006,h.P[:13380][h.L[:13380]>.6][:,1].min()-.012,h.P[:13380][h.L[:13380]>.6].mean(0)[2])))
def tutupmulut(h,q='.R'):   # telapak menutup mulut
    s=-1 if q=='.R' else 1;z=h.P[:13380][h.L[:13380]>.6].mean(0)[2];y=h.P[:13380][h.L[:13380]>.6][:,1].min();return ((s*.075,y-.055,z-.055),(s,.2,-.7),(-s*.75,-.05,.62),(0,1,.05))
def kemulut(h,b,q='.R'):   # hitung posisi tangan menjepit permen di mulut
    b=dict(b);z=h.eyeC[0].z;b['hand'+q]=((-.10,-.26,z-.2),(-1,.25,-.7),(.45,.1,.9),(.2,.9,.1));b['curl'+q]=(.35,.45,.6,.75,.85);diri(h,**b);up();pencet(h,MLT(h),b,q);return b['hand'+q]
def lh(a,b,k):return (tuple(V(a[0]).lerp(V(b[0]),k)),tuple(V(a[1]).lerp(V(b[1]),k)),tuple(V(a[2]).lerp(V(b[2]),k)),tuple(V(a[3]).lerp(V(b[3]),k)))
SMP=lambda q:((.17,-.10,.86),(1,.35,-.2),(0,-.15,-1),(-1,0,0)) if q=='.L' else ((-.17,-.10,.86),(-1,.35,-.2),(0,-.15,-1),(1,0,0))
def permen(s=.013,sd=2,em=1):e=emp((0,0,-5));kristal((0,0,0),4,s,sd,.008,par=e);return e
def jepit(h,o,q='.R'):   # benda di ujung telunjuk
    up();p=h.o.matrix_world@(h.pm['finger2-3'+q]@h.rest['finger2-3'+q].inverted()@V(h.TL['finger2-3'+q]));o.location=p+V((.004,-.006,-.004))
def labpintu():   # dinding lab dengan pintu yang ditendang
    D=mat('dl',(.055,.075,.085),.85,noise=.25,scale=3,bump=.15,bscale=30);k=mat('rk',(.09,.055,.03),.55,noise=.4,scale=12);[box('dp',(x,2.0,2.1),(2.3,.1,4.6),D,0) for x in(-1.75,1.75)];box('dp',(0,2.0,3.3),(1.2,.1,2.2),D,0);box('lt',(0,0,-.05),(7,8,.1),mat('ltl',(.05,.055,.06),.25,coat=.3),0);box('dk',(-2.4,0,2.1),(.1,6,4.6),D,0);box('dn',(2.4,0,2.1),(.1,6,4.6),D,0)
    [box('ks',(x,1.94,1.1),(.09,.10,2.2),k,.006) for x in(-.58,.58)];box('ks',(0,1.94,2.22),(1.25,.10,.09),k,.006);box('luar',(0,3.4,1.3),(5,.02,3.4),NS('lgm',(.10,.20,.46),.55),0)
    pv=emp((0,1.93,0));box('pt',(0,0,1.08),(1.06,.05,2.14),k,.008,par=pv);[box('pt2',(0,-.03,z),(.80,.02,.75),mat('rk2',(.12,.075,.04),.55,noise=.4,scale=12),.012,par=pv) for z in(.60,1.55)]
    mj=mat('mjl',(.045,.05,.055),.18,coat=.6);box('ml',(0,-.42,.86),(2.8,.70,.05),mj,.008);kristal((.10,-.30,.885),26,.017,3,.085);labu((-.62,-.35,.885),.085,(.02,.20,.9),.6,.5);[tabungr((.62+.05*i,-.36,.885),(.02,.25,.9),.5) for i in range(4)];dunia((.10,.17,.30),.30);light('AREA',(0,3.0,2.3),(0,.4,1.1),120,1.2,(.50,.68,1));light('AREA',(-1.1,-1.5,2.3),(0,.7,1.3),82,.8,(1,.88,.74));light('AREA',(.4,-.9,1.2),(.1,.7,1.5),13,.5,(.40,.62,1));light('AREA',(-1.7,1.2,2.4),(0,.7,1.5),34,.5,(.45,.65,1));pv.rotation_euler.x=pi/2-.03;return pv
def asap(n,p0,sd,c=(.55,.62,.72),al=.16,s0=.16):
    r=np.random.default_rng(sd);m=mat('asp_',c,1);N_=m.node_tree.nodes;w=N_.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N_.new('ShaderNodeMapRange');q.inputs[1].default_value=.0;q.inputs[2].default_value=.62;q.inputs[3].default_value=al*.55;q.inputs[4].default_value=0;m.node_tree.links.new(w.outputs['Facing'],q.inputs[0]);m.node_tree.links.new(q.outputs[0],bsdf(m).inputs['Alpha']);L=[(sph('as',(0,0,-5),s0,m,noise=.08,seed=i),V((r.normal()*.8,-r.random()*.8,r.random()*.5)),r.uniform(.6,1.5)) for i in range(n)]
    def f(t):
        for o,v,s in L:
            if t<=0 or t>2.2:o.location=(0,0,-5);continue
            g=s*(.6+1.9*(1-math.exp(-2*t)))*(1-t/2.2)**.7;o.location=V(p0)+v*(1-math.exp(-2.2*t))*.9;o.scale=(g,g,g*.7)
    return f
def gang():   # gang malam, satu lampu jalan
    N1['full']=1;w=mat('gg',(.20,.17,.15),.95,noise=.3,scale=4,bump=.5,bscale=25);box('as',(0,2,-.05),(6,14,.1),mat('asp',(.05,.05,.055),.22,noise=.4,scale=3,bump=.4,bscale=90,coat=.5),0);[box('dg',(x,2,2),(.2,14,5),w,0) for x in(-1.35,1.35)];box('ug',(0,8,2.2),(4,.1,5),NS('lgm',(.05,.09,.20),1.),0)
    for i in range(7):box('jd',(-1.24 if i%2 else 1.24,1+i*.95,2.3+.4*(i%3)),(.02,.42,.5),NS('jdm'+str(i%2),[(1,.62,.22),(.25,.35,.6)][i%2],[2.2,.5][i%2]),0)
    cyl('tl',(1.05,2.3,1.6),.035,3.2,mat('besi',(.10,.11,.12),.4,metal=.6),bev=0);sph('lp',(.85,2.25,3.15),.10,NS('lpj',(1,.75,.40),14));light('SPOT',(.65,2.2,3.15),(0,1.5,0),260,.1,(1,.72,.38)).data.spot_size=1.5;light('AREA',(-.6,-1.2,2.4),(0,1,1.3),9,.9,(.35,.5,1));dunia((.07,.11,.22),.35)
def warung():   # gerobak bakso, malam
    N1['full']=1;box('as',(0,2,-.05),(14,14,.1),mat('asp',(.10,.10,.11),.3,noise=.4,scale=3,bump=.4,bscale=90,coat=.3),0);box('tb',(0,3.4,1.6),(14,.1,3.4),mat('tb',(.42,.36,.26),.9,noise=.15,scale=2,bump=.3,bscale=30),0);k=WOOD();b=mat('grb',(.05,.24,.55),.35,coat=.5)
    box('gb',(0,.32,.55),(1.5,.55,.72),b,.02);box('gm',(0,.32,.93),(1.62,.66,.04),k,.008);[box('gt',(a,c,1.5),(.035,.035,1.15),k,.004) for a in(-.76,.76) for c in(.04,.60)];box('ga',(0,.32,2.12),(1.9,.95,.05),b,.01);box('gn',(0,-.13,2.0),(1.75,.03,.28),mat('gnn',(.80,.06,.04),.5),.01);teks('BAKSO PAK MIN',(.03,-.155,2.0),.13,mat('gnt',(.98,.86,.25),.5));teks('BAKSO',(0,.035,.58),.26,mat('gnw',(.95,.95,.92),.5))
    pc=mat('pnc',(.75,.77,.80),.16,metal=1);cyl('pn',(-.42,.36,1.08),.19,.27,pc,N=48);sph('kh',(-.42,.36,1.215),.175,mat('kuahb',(.55,.38,.18),.08,coat=1),(1,1,.04));bs=mat('bks',(.42,.32,.24),.6,noise=.2,scale=30,bump=.5,bscale=60);[sph('bk',(-.42+.10*cs(i*1.3)*(.4+.12*i%1),.36+.10*sn(i*1.3),1.222),.034,bs) for i in range(7)]
    G=mat('gls',(.80,.90,.92),.04,coat=1);bsdf(G).inputs['Alpha'].default_value=.13;box('kc',(.42,.32,1.20),(.60,.40,.48),G,.004);[sph('mi',(.22+.13*i,.34,1.02),.06,mat('mie',(.85,.62,.18),.6,bump=1,bscale=60),(1,1,.7),noise=.35,seed=i) for i in range(4)];sph('lp',(0,.0,1.90),.045,NS('blm',(1,.86,.62),9));light('POINT',(0,-.10,1.84),(0,0,0),34,.06,(1,.80,.54)).data.shadow_soft_size=.10;light('AREA',(-1.2,-2.0,2.3),(0,.6,1.2),34,1.2,(1,.92,.82));light('AREA',(1.8,2.2,2.6),(0,.8,1.3),30,1.,(.45,.62,1));dunia((.12,.17,.30),.5)
def mangkokb():e=emp();bub('mb',[(0,0),(.04,.0),(.045,.01),(.085,.06),(.088,.06),(.05,.004),(0,0)],mat('ayam_',(.92,.92,.88),.15,coat=.8),e,48);cyl('kb',(0,0,.045),.072,.006,mat('kuahb',(.55,.38,.18),.08,coat=1),bev=0,par=e);[sph('bk',(.03*cs(i*2.1),.03*sn(i*2.1),.052),.022,mat('bks',(.42,.32,.24),.6,noise=.2,scale=30,bump=.5,bscale=60),par=e) for i in range(4)];return e
