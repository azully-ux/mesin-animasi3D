"""Jalan malam, truk, supir, belanjaan, sandal di kaki, remote bertepi cahaya biru"""
import random
BIRU=(.04,.34,1.0)
def nyala_biru(r,k=1.):   # garis tepi bercahaya
    m=mat('biru%d'%id(r),BIRU,1,emit=7.*k);bmesh_rr('cahaya',r.W+.0034,r.L+.0034,.0030,.0115,m,r.e,-.0005,8,.0008);l=light('POINT',(0,0,.045),(0,0,0),.22*k,.03,(.10,.42,1));l.parent=r.e;l.location=(0,0,.045);r.biru=(m,l,7.*k,.22*k);return r
def biru(r,k):m,l,a,b=r.biru;bsdf(m).inputs['Emission Strength'].default_value=a*k;l.data.energy=b*k
def lampujalan(x,y,on=1,e=420):
    s=1 if x<0 else -1;b=mat('tlm',(.15,.16,.17),.5,metal=.6);cyl('tl',(x,y,2.4),.06,4.8,b,bev=0,N=20);cyl('tl2',(x+s*.55,y,4.85),.035,1.2,b,rot=(0,pi/2,0),bev=0,N=16);box('tlk',(x+s*1.1,y,4.82),(.5,.2,.09),b,.02);sph('tlp',(x+s*1.1,y,4.76),.12,NS('tlpm',(1,.72,.36),22 if on else .2),(1.5,.7,.35))
    if on:l=light('SPOT',(x+s*1.1,y,4.70),(x+s*1.25,y+.05,0),e,.16,(1,.70,.36));l.data.spot_size=1.9;l.data.spot_blend=.75
def jalanraya(warung=1,lampu=((-3.0,1.3,800),(3.0,13,800),(-3.0,-9,800)),bl=1.,mundur=0):   # jalan memanjang +Y, kamu di sekitar (0,0)
    N1['full']=1;R=random.Random(5);asp=mat('asp2',(.050,.052,.060),.62,noise=.3,scale=3,bump=.8,bscale=70);box('jln',(0,18,-.05),(5.6,100,.1),asp,0);tr=mat('trt2',(.34,.33,.31),.9,noise=.12,scale=5,bump=.4,bscale=40);kb=mat('kbn',(.62,.60,.54),.8);kb2=mat('kbn2',(.04,.04,.045),.8)
    for s in(-1,1):
        box('trt',(s*3.35,18,.0),(1.1,100,.14),tr,.01)
        for i in range(60):box('kbn',(s*2.85,-24+i*1.2,.035),(.12,1.17,.15),kb if i%2 else kb2,.01)
    ma=mat('mrkm',(.78,.77,.72),.8,noise=.2,scale=20)
    for i in range(28):box('mrk',(0,-24+i*3.2,.0015),(.12,1.6,.004),ma,0)
    wr=[(.50,.42,.30),(.24,.36,.36),(.52,.30,.22),(.40,.42,.34),(.34,.30,.40)];gt=mat('gtg',(.30,.09,.045),.85,noise=.2,scale=6,bump=.6,bscale=8);pg=mat('pgr2',(.05,.13,.11),.45,metal=.4);jn=[NS('jd0',(1,.70,.32),2.4),NS('jd1',(.55,.72,1),.9),mat('jd2',(.03,.04,.06),.2,coat=.5)]
    for s in(-1,1):
        y=-26
        for i in range(15):
            L=4.2+R.random()*1.6;yc=y+L/2;w=mat('tb%d'%((i*2+(s>0))%5),wr[(i*2+(s>0))%5],.95,noise=.12,scale=2,bump=.4,bscale=25);X=s*4.0
            if not(warung and s>0 and 5.<yc<9.6):
                box('tb',(X,yc-.7,.72),(.14,L-1.5,1.45),w,0);box('tbt',(X,yc-.7,1.48),(.24,L-1.5,.08),mat('gt2',(.36,.11,.05),.8),.01);box('tp',(X,y+L-1.35,.85),(.26,.26,1.75),w,.01);box('tp',(X,y+L-.05,.85),(.26,.26,1.75),w,.01)
                for k in range(9):cyl('pj',(X,y+L-1.22+k*.13,.75),.012,1.3,pg,bev=0,N=8)
                for z in(.25,1.3):box('ph',(X,y+L-.7,z),(.03,1.15,.04),pg,0)
            H=2.9+R.random()*.5;hx=s*(6.4+R.random()*.4);box('rm',(hx,yc,H/2),(2.6,L-.6,H),w,0);o=box('at',(hx-s*.6,yc,H+.42),(2.6,L-.1,.10),gt,0,rot=(0,s*.55,0))
            for q in(-.9,.7):box('jd',(hx-s*1.32,yc+q,1.75),(.05,.75,.85),jn[R.randrange(3)],0)
            y+=L
    for i in range(14):x=(5.2 if i%2 else -5.3)+R.uniform(-.2,.2);pohon(x,-24+i*5.6+R.uniform(-1,1),R.uniform(.8,1.25),R.uniform(2.5,3.1),i+3,(.035,.12,.03))
    k_=mat('kbl',(.012,.012,.014),.6)
    for x,z in((-3.55,5.6),(-3.35,5.45),(3.55,5.7)):
        for j in range(7):
            P_=[V((x,-32+j*12+12*q/8,z-.45*sn(pi*q/8))) for q in range(9)]
            for a,b in zip(P_,P_[1:]):d=b-a;c=cyl('kb',(a+b)/2,.012,d.length,k_,bev=0,N=6);c.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    lg=box('langit',(0,62,60),(500,.02,170),mat('langit',(1,1,1),1,emit=1),0);lg.visible_shadow=False;l2=box('langit2',(0,-45,60),(500,.02,170),lg.data.materials[0],0);l2.visible_shadow=False;m=lg.data.materials[0];t=m.node_tree;g=t.nodes.new('ShaderNodeNewGeometry');sp=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');q=t.nodes.new('ShaderNodeMapRange');q.inputs[2].default_value=26;t.links.new(g.outputs['Position'],sp.inputs[0]);t.links.new(sp.outputs[2],q.inputs[0]);t.links.new(q.outputs[0],r.inputs[0]);r.color_ramp.elements[0].color=(.10,.12,.26,1);r.color_ramp.elements[1].color=(.008,.014,.060,1);t.links.new(r.outputs[0],bsdf(m).inputs['Emission Color']);bsdf(m).inputs['Emission Strength'].default_value=1.
    bt=NS('btg',(.85,.9,1),2.5);[sph('bt',(R.uniform(-28,28),61,R.uniform(9,34)),R.uniform(.03,.085),bt) for _ in range(120)];sph('bln',(6.5,60,19),1.3,NS('blnm',(1,.95,.80),2.6))
    dunia((.10,.14,.34),.34*bl);light('AREA',(0,-5,8),(0,4,0),150*bl,7,(.36,.48,1))
    for x,y,e in lampu:lampujalan(x,y,1,e)
    if warung:warungkecil(3.7,7.2)
def warungkecil(x,y):   # warung terang di pinggir jalan, menghadap -X
    e=emp((x,y,0));k=WOOD();d=mat('wrd',(.10,.36,.40),.8,noise=.05,scale=3);box('w1',(1.0,0,1.25),(.1,3.0,2.5),d,0,par=e);[box('w2',(.45,s*1.5,1.25),(1.1,.1,2.5),d,0,par=e) for s in(-1,1)];box('w3',(-.05,0,.5),(.35,2.9,1.0),k,.01,par=e);box('w4',(.35,0,2.55),(1.9,3.3,.08),mat('sng',(.35,.38,.40),.5,metal=.5),.01,rot=(0,.10,0),par=e);R=random.Random(3);cl=[(.75,.10,.06),(.90,.60,.08),(.10,.38,.16),(.10,.25,.60),(.85,.80,.70),(.70,.25,.50)]
    for z in(1.25,1.65,2.05):
        box('rk',(.85,0,z-.09),(.28,2.8,.03),k,0,par=e)
        for i in range(15):c=cl[R.randrange(6)];box('br',(.82,-1.3+i*.185,z+.04),(.12,.12,.15+.10*R.random()),mat('br%s'%(c,),c,.45),.01,par=e)
    for i in range(9):c=cl[(i*5)%6];[box('ct',(-.32,-1.2+i*.3,2.15-.13*j),(.015,.12,.11),mat('br%s'%(c,),c,.35,coat=.4),.004,par=e) for j in range(4)]
    for i in range(5):cyl('tpl',(-.06,-1.1+i*.28,1.12),.075,.22,mat('br%s'%(cl[i%6],),cl[i%6],.3,coat=.6),par=e)
    b=box('pp',(-.62,0,2.72),(.05,2.2,.42),mat('wpp',(.75,.08,.05),.5,emit=.25),.01,par=e);t=teks('WARUNG',(-.66,0,2.72),.32,NS('wpt',(1,.92,.6),1.8),(pi/2,0,-pi/2),e);cyl('ln',(.2,0,2.35),.025,1.1,NS('lnw',(1,.93,.78),10),rot=(pi/2,0,0),par=e);light('AREA',(x-.2,y,2.3),(x-1.6,y-.6,0),95,1.4,(1,.86,.62))
def supir():
    h=orang('spr',[('head/head-round',.5),('head/head-fat-incr',.45),('nose/nose-volume-incr',.35)],.55,.45,(.60,.43,.33),None,(.10,.30,.52),(.05,.05,.06),1);h.nk0=.2
    z0=h.eyeC[0].z+.030;q=h.headP[(h.headP[:,2]>z0-.01)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();ry=(y1-y0)/2+.014;rx=np.abs(q[:,0]).max()+.012;cy=(y0+y1)/2;top=h.headP[:,2].max()+.012;m=mat('tps',(.70,.06,.04),.8,sheen=.3);vs=[];fs=[];N=48;J=7
    for j in range(J+1):
        u=j/J*pi/2
        for n in range(N):a=2*pi*n/N;vs.append(V((rx*cs(u)**.6*cs(a),cy+ry*cs(u)**.6*sn(a),z0+(top-z0)*sn(u))))
        if j:fs+=[((j-1)*N+n,(j-1)*N+(n+1)%N,j*N+(n+1)%N,j*N+n) for n in range(N)]
    h.headobj('topis',vs,fs,m,1);vs=[];fs=[]
    for j in range(5):
        for n in range(17):a=pi+pi*(n/16*.72+.14);k=1+.62*j/4;vs.append(V((rx*(1+.12*j/4)*cs(a),cy+ry*k*sn(a),z0+.006-.016*j/4)))
        if j:fs+=[((j-1)*17+n,(j-1)*17+n+1,j*17+n+1,j*17+n) for n in range(16)]
    o=h.headobj('lidah',vs,fs,mat('tps2',(.93,.90,.84),.8),1);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.004;return h
class Bnd:   # empty + atribut
    def __init__(s,o):s.__dict__['o']=o
    def __getattr__(s,k):return getattr(s.__dict__['o'],k)
    def __setattr__(s,k,v):setattr(s.o,k,v) if k in('location','rotation_euler','scale','parent') else s.__dict__.__setitem__(k,v)
def truk(par=None,orangnya=1):   # moncong di y=0, menghadap -Y
    e=emp();E_=Bnd(e);e.parent=par;kn=mat('trk',(.93,.52,.02),.22,coat=1);hk=mat('trh',(.018,.018,.02),.5);kr=mat('krom',(.80,.81,.83),.14,metal=1);pt=mat('trp',(.88,.87,.83),.35,coat=.6);W_=1.96;dl=mat('trd',(.10,.09,.085),.7)
    box('c1',(0,.80,1.02),(W_,1.55,.86),kn,.09,par=e);box('atap',(0,.86,2.33),(W_-.10,1.42,.20),kn,.09,par=e);box('blkg',(0,1.54,1.8),(W_-.06,.08,1.1),kn,.02,par=e);[box('pl',(s*(W_/2-.07),.22,1.86),(.09,.10,1.0),kn,.03,rot=(-.20,0,0),par=e) for s in(-1,1)];[box('pl2',(s*(W_/2-.06),1.42,1.86),(.09,.18,1.0),kn,.03,par=e) for s in(-1,1)];[box('pl3',(s*(W_/2-.05),.80,1.40),(.08,1.3,.12),kn,.02,par=e) for s in(-1,1)]
    k=kaca('kct',(.70,.85,1),.07);box('kc',(0,.175,1.87),(W_-.20,.012,.92),k,0,rot=(-.20,0,0),par=e);box('dsb',(0,.42,1.42),(W_-.16,.42,.10),dl,.03,par=e);box('jk',(-.45,1.36,1.62),(.62,.12,.86),mat('jkt',(.16,.08,.05),.8),.05,par=e);box('jk',(.45,1.36,1.62),(.62,.12,.86),mat('jkt',(.16,.08,.05),.8),.05,par=e)
    vs=box('vs',(0,.045,2.20),(W_-.10,.10,.20),mat('trv',(.05,.10,.34),.4,coat=.5),.02,rot=(-.2,0,0),par=e);teks('DOA IBU',(0,-.012,2.19),.165,NS('trt_',(1,.93,.72),1.5),(pi/2-.2,0,0),e)
    box('gr',(0,.012,1.02),(1.05,.05,.34),hk,.03,par=e);[box('grs',(0,-.018,.90+.08*i),(.98,.02,.022),kr,.006,par=e) for i in range(4)];box('bmp',(0,-.05,.50),(W_+.04,.22,.26),pt,.04,par=e);teks('SANTUY',(0,-.168,.50),.15,mat('btx',(.75,.05,.03),.5),(pi/2,0,0),e);box('plt',(0,-.03,.72),(.42,.015,.12),hk,.006,par=e);teks('B 1905 MAH',(0,-.04,.72),.075,mat('platt',(.9,.9,.9),.5),(pi/2,0,0),e)
    lp_=NS('lptr',(1,.93,.76),26)
    for s in(-1,1):
        cyl('lr',(s*.73,.01,1.00),.165,.08,kr,rot=(pi/2,0,0),par=e,N=48);cyl('ll',(s*.73,-.035,1.00),.135,.03,lp_,rot=(pi/2,0,0),par=e,N=48);box('sn',(s*.73,-.0,.76),(.24,.05,.08),mat('snt',(1,.35,.02),.2,coat=1,emit=.6),.02,par=e)
        l=light('SPOT',(s*.73,-.10,1.0),(s*.55,-6,.55),520,.13,(1,.90,.70));l.parent=e;l.location=(s*.73,-.10,1.0);l.data.spot_size=1.15;l.data.spot_blend=.8
        box('spi',(s*(W_/2+.17),.10,1.78),(.17,.05,.38),hk,.03,par=e);cyl('spt',(s*(W_/2+.08),.14,1.95),.012,.2,hk,rot=(0,pi/2,0),par=e)
        for y in(.95,4.1,5.1):cyl('bn',(s*(W_/2-.16),y,.42),.42,.28,hk,rot=(0,pi/2,0),par=e,N=40,bev=.04);cyl('vl',(s*(W_/2-.02),y,.42),.22,.03,pt,rot=(0,pi/2,0),par=e,N=32)
        box('spk',(s*(W_/2-.08),.95,.90),(.30,1.05,.12),hk,.05,par=e)
    by=mat('bak',(.10,.30,.52),.6,noise=.1,scale=4);by2=mat('bak2',(.80,.16,.08),.55);box('sas',(0,3.5,.72),(1.0,4.6,.16),hk,0,par=e);box('lt',(0,3.75,1.0),(2.1,4.2,.10),by,0,par=e)
    for i in range(4):
        z=1.18+.30*i;c=by if i%2 else by2;[box('bk',(s*1.05,3.75,z),(.05,4.2,.24),c,.006,par=e) for s in(-1,1)];box('bk',(0,1.68,z),(2.1,.05,.24),c,.006,par=e);box('bk',(0,5.83,z),(2.1,.05,.24),c,.006,par=e)
    for y in(1.75,2.8,3.85,4.9,5.8):[box('tg',(s*1.09,y,1.62),(.05,.08,1.25),hk,0,par=e) for s in(-1,1)]
    R=random.Random(1);kr2=mat('krg',(.62,.52,.34),.95,noise=.2,scale=10,bump=.4,bscale=80)
    for i in range(14):sph('krg',(R.uniform(-.75,.75),1.98+i*.27,1.95+R.uniform(-.1,.45)),.40,kr2,(1.1,.8,.62),par=e,noise=.15,seed=i)
    sb=emp((.45,.66,1.55));sb.parent=e;sb.rotation_euler=(-1.0,0,0);bpy.ops.mesh.primitive_torus_add(major_radius=.20,minor_radius=.016,major_segments=40,minor_segments=10);o=bpy.context.object;o.data.materials.append(hk);o.parent=sb;box('st',(0,0,0),(.38,.03,.02),hk,.005,par=sb);cyl('sp',(0,0,-.18),.02,.36,hk,par=sb)
    li=light('AREA',(.35,.36,1.55),(.45,1.2,1.95),7,.3,(1,.82,.60));li.parent=e;li.location=(.35,.36,1.55);E_.dalam=li
    if orangnya:
        h=E_.h=supir();h.o.parent=e;hz=h.H['upperleg01.L'].z;h.o.location=(.45,1.10,1.20-hz+.02)
        def f(t,kg=1.,rem=1.):   # kg: kaget
            fz=h.H['foot.L'].z;b=dict(root=((0,0,0),(-.05,0,0)),spine=(.10-.05*kg,0,0),neck=(.02,0,0),head=(.03-.05*kg,.05*kg,.03*sn(t*1.3)),jaw=.05+.85*kg,naik=.2+1.3*kg,cemas=.8*kg,lid=-.55*kg,look=(-.05,-.10*kg),senyum=-.3*kg)
            for q,s in(('.L',1),('.R',-1)):b['foot'+q]=((s*.12,-.42,hz-.42),(s*.2,-1,.4));b['hand'+q]=((s*.165,-.40,hz+.44),(s*1,.4,-.6),(-s*.25,-.55,.75),(-s*.6,-.75,0));b['curl'+q]=.72
            h.pose(b)
        E_.f=f;f(0)
    MV.append(e);return E_
def kresek(par=None,s=1.):   # kantong belanja merah: kangkung, telur, kecap
    e=emp();e.parent=par;m=mat('krs2',(.78,.03,.035),.32,coat=.5,bump=.6,bscale=22);t=m.node_tree;vs=[];fs=[];N=64;J=16
    for j in range(J+1):
        u=j/J;r=.135*s*(sn(pi*min(1,.16+.62*u))**.8)*(1-.42*max(0,u-.6)/.4)
        for i in range(N):a=2*pi*i/N;w=1+.10*sn(a*5+u*3)*u+.05*sn(a*11+u*7);vs.append(V((r*w*cs(a),.72*r*w*sn(a),-.34*s+.30*s*u+.012*sn(a*3)*u)))
        if j:fs+=[((j-1)*N+i,(j-1)*N+(i+1)%N,j*N+(i+1)%N,j*N+i) for i in range(N)]
    fs.append(tuple(reversed(range(N))));o=ob('krs',vs,fs,m,e);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.002
    g=mat('kkg',(.06,.30,.05),.6,noise=.3,scale=20);g2=mat('kkb',(.22,.45,.12),.5);R=random.Random(2)
    for i in range(16):
        a=R.uniform(0,6.28);b=R.uniform(.1,.55);L=R.uniform(.06,.105)*s;d=V((sn(b)*cs(a),sn(b)*sn(a)*.6,cs(b)));p0=V((-.04*s,0,-.08*s));o=cyl('bt',p0+d*L/2,.0035*s,L,g2,par=e,bev=0,N=8);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();q=sph('dn',p0+d*(L+.015),.028*s,g,(.45,.10,1.2),par=e);q.rotation_euler=d.to_track_quat('Z','Y').to_euler()+0*0 if 0 else d.to_track_quat('Z','Y').to_euler()
    cyl('kcp',(.055*s,.0,-.03*s),.026*s,.15*s,mat('kcpm',(.03,.012,.008),.12,coat=1),par=e);cyl('kcp2',(.055*s,.0,.055*s),.013*s,.03*s,mat('kct2',(.75,.05,.03),.4),par=e)
    for o in e.children:o.location.z-=.13
    for q in(-1,1):   # tali: dari bibir plastik, naik, masuk ke dalam kepalan, turun lagi
        Q=[(-.082*s,q*.040*s,-.185),(-.074,q*.026,-.12),(-.056,q*.009,-.035),(-.042,q*.005,.0),(0,q*.004,.004),(.042,q*.005,.0),(.056,q*.009,-.035),(.074,q*.026,-.12),(.082*s,q*.040*s,-.185)];c=bpy.data.curves.new('tl','CURVE');c.dimensions='3D';c.bevel_depth=.0062;s_=c.splines.new('NURBS');s_.points.add(len(Q)-1);s_.use_endpoint_u=True;s_.order_u=3;[setattr(s_.points[i],'co',(*p,1)) for i,p in enumerate(Q)];c.materials.append(m);o=bpy.data.objects.new('tl',c);S.collection.objects.link(o);o.parent=e
    MV.append(e);return e
def pasangsandal(h,q,s,sx=0,dz=0):   # sandal menempel di telapak
    X=h.o.matrix_basis@h.pm['foot'+q]@h.rest['foot'+q].inverted();P=h.P[:13380];sg=1 if q=='.L' else -1;F=P[(P[:,2]<.06)&(P[:,0]*sg>0)];c=V((F[:,0].mean(),(F[:,1].min()+F[:,1].max())/2,F[:,2].min()-.017));s.matrix_world=X@M.Translation(c)@M.Rotation(pi,4,'Z')
from mathutils import Quaternion as QT_
def _simpan(fn,ke,dari):   # hasil hitung genggaman disimpan supaya tidak dihitung ulang
    def g(s,*a):
        p=RD+'genggam/'+'_'.join([s.h.name,s.q[1:],fn.__name__]+[str(x) if not hasattr(x,'x') else '%.4f,%.4f,%.4f'%tuple(x) for x in a]).replace('/','-')+'.json';s.C=getattr(s,'C',0)
        if os.path.exists(p):return [dari(x) for x in json.load(open(p))]
        r=fn(s,*a);os.makedirs(RD+'genggam',exist_ok=True);q=p+str(os.getpid());json.dump([ke(x) for x in r],open(q,'w'));os.replace(q,p);return r
    return g
Genggaman.jari=_simpan(Genggaman.jari,lambda m:[list(v) for v in m],lambda x:M(x));Genggaman.jempol=_simpan(Genggaman.jempol,list,lambda x:QT_(x))
class Tangan:   # remote di tangan kanan orang lain
    def __init__(s,h,r):s.h=h;s.r=r;s.G=Genggaman(h,r)
    def __call__(s,b,w,fd,pd,jp=(('play^',1),),siku=(-1,.25,-1.1),g_=(.023,.012,0)):
        G=s.G;w,fd,pd=V(w),V(fd),V(pd);fd.normalize();inn=(pd-fd*pd.dot(fd)).normalized();ax=inn.cross(fd)*(1 if G.inn.cross(G.fw).dot(G.ax)>0 else -1);X=ax.cross(inn);T=M.Translation(w+fd*(G.r0.length+g_[0]-.012)+ax*(.012+g_[1])+inn*(.0135+s.r.H/2))@M((X,ax,inn)).transposed().to_4x4();w,fd,pd=G.tangan(T);b=dict(b);b['hand.R']=(w,siku,tuple(fd),tuple(pd));diri(s.h,**b);up();G.pasang(jp)
def ibuku():   # Mamah + remote + belanjaan
    I=ibu();r=nyala_biru(Remote('18:57'));T=Tangan(I,r);k=kresek();return I,r,T,k
JJG=lambda:((.265,-.03,.835),(.35,1,-.3),(0,-.06,-1),(-1,0,0));JJC=(1.0,.92,.96,1.,1.)
def jinjing(I,k,q='.L'):   # titik tengah kepalan + arah buku jari
    up();g=lambda n:(I.o.matrix_world@I.pm[n+q]).translation;a,b=g('finger2-1'),g('finger5-1');t=(g('finger3-1')+g('finger4-1')+g('finger3-3')+g('finger4-3'))/4;ax=a-b;k.location=t;k.rotation_euler=(0,0,math.atan2(ax.y,ax.x))
def kabutgas(n=10):pass
def asap(n,p0,sd,c=(.55,.62,.72),al=.16,s0=.16):
    r=np.random.default_rng(sd);m=mat('asp_',c,1);N_=m.node_tree.nodes;w=N_.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N_.new('ShaderNodeMapRange');q.inputs[1].default_value=.0;q.inputs[2].default_value=.62;q.inputs[3].default_value=al*.55;q.inputs[4].default_value=0;m.node_tree.links.new(w.outputs['Facing'],q.inputs[0]);m.node_tree.links.new(q.outputs[0],bsdf(m).inputs['Alpha']);L=[(sph('as',(0,0,-5),s0,m,noise=.08,seed=i),V((r.normal()*.8,-r.random()*.8,r.random()*.5)),r.uniform(.6,1.5)) for i in range(n)]
    def f(t):
        for o,v,s in L:
            if t<=0 or t>2.2:o.location=(0,0,-5);continue
            g=s*(.6+1.9*(1-math.exp(-2*t)))*(1-t/2.2)**.7;o.location=V(p0)+v*(1-math.exp(-2.2*t))*.9;o.scale=(g,g,g*.7)
    return f
def asap(n,p0,sd,c=(.55,.8,.45),al=.13,s0=.10):   # gas bocor: gumpalan tipis yang terus keluar
    r=np.random.default_rng(sd);m=mat('gas_',c,1,emit=.10);N_=m.node_tree.nodes;w=N_.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N_.new('ShaderNodeMapRange');q.inputs[1].default_value=0;q.inputs[2].default_value=.62;q.inputs[3].default_value=al;q.inputs[4].default_value=0;m.node_tree.links.new(w.outputs['Facing'],q.inputs[0]);m.node_tree.links.new(q.outputs[0],bsdf(m).inputs['Alpha']);L=[(sph('gs',(0,0,-5),s0,m,noise=.10,seed=i),V((r.normal()*.45,-abs(r.normal())*.30,r.uniform(.15,.75))),r.random(),r.uniform(.7,1.4)) for i in range(n)]
    def f(t):
        for o,v,ph,s in L:u=(t/2.6+ph)%1;o.location=V(p0)+v*u**.8;g=s*(.25+1.6*u)*min(1,(1-u)*4)**.5;o.scale=(g,g,g*.8)
    return f
