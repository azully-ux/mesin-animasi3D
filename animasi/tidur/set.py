"""Pura-pura Tidur. python3 set.py SHOT awal akhir folder (env sama dengan ayah/set.py)"""
import os,sys;os.chdir('/home/user/animasi/ayah')
_s=open('set.py').read();_A=_s.split("exec(compile(open(AY+'tokoh.py')")[0];_B=_s.split("shot2=shot;",1)[1]
exec(compile(_A,'set','exec'));exec(compile(open('tokoh.py').read(),'tokoh','exec'));TD='/home/user/animasi/tidur/'
exec(compile(open(TD+'tokoh_KUNCI_v7.py').read(),'tidur','exec'));exec(compile(open(TD+'tamu.py').read(),'tamu','exec'))
_v=open('/home/user/animasi/viral/set.py').read();exec(compile('def hape'+_v.split('def hape',1)[1].split('def cincinl',1)[0],'hape','exec'));tng=lambda h,q='.R':tng_(h,q)
BX=-.35;KY=-.42;KZ=.575;shot=nama
tng_=lambda h,q='.R':((h.o.matrix_world@h.pm['finger2-1'+q]).translation+(h.o.matrix_world@h.pm['finger5-1'+q]).translation)*.5
kpl=lambda h,p:h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@V(p)
def tidurkan(h):h.o.rotation_euler=(-pi/2,0,0);h.o.location=(BX,KY,KZ)
def up():bpy.context.view_layer.update()
def kam(malam=0,kursi=0,buka=0.,tembus=()):
    """kamar Terowongan: kasur digeser ke tengah, pintu berengsel"""
    n0=set(bpy.data.objects);kamar();G={}
    for o in set(bpy.data.objects)-n0:G.setdefault(o.name.split('.')[0],[]).append(o)
    for n in('dipan','kepala','kasur','bantal'):
        for o in G[n]:o.location.x+=1.38+BX
    G['bantal'][0].location.z=.50;G['bantal'][0].rotation_euler=(.10,0,.03);rm=G['selimut']+G['baju']+([] if kursi else G['dudukan']+G['sandaran']+G['kaki'])
    rm+=[o for o in G['d'] if abs(o.location.x-1.225)<.01];[bpy.data.objects.remove(o) for o in rm];w=bpy.data.materials['dinding'];yb=1.55
    for a,b,c,d in((-.55,.40,0,3),(1.24,3,0,3),(.40,1.24,2.06,3)):box('d',((a+b)/2,yb+.06,(c+d)/2),(b-a,.12,d-c),w,0)
    e=emp((1.235,yb-.02,0));up()
    for k in('pintu','panel','panel2','gagang'):
        for o in G[k]:m=o.matrix_world.copy();o.parent=e;o.matrix_world=m
    e.rotation_euler=(0,0,buka)
    for k in [q for q in tembus if q in G]:
        for o in G[k]:o.visible_camera=False
    if buka or 'lorong' in tembus:box('lr',(.9,3.4,1.5),(3,.1,3),mat('drl',(.78,.60,.36),.9),0);[bpy.data.objects.remove(o) for o in G['daun'] if o.location.x>-.6];box('lrk',(.05,2.62,1.5),(.1,1.8,3),bpy.data.materials['drl'],0);box('lrk',(1.9,2.45,1.5),(.1,1.9,3),bpy.data.materials['drl'],0);light('AREA',(.9,2.4,2.7),(.9,2.2,1),40,.9,(1,.85,.62))
    if not malam:light('AREA',(.5,-2.2,2.5),(-.2,.8,.6),75,2.2,(1,.95,.88));light('AREA',(.2,.3,2.7),(-.2,.9,.5),26,1.6,(1,.95,.88))
    if malam:
        for o in list(bpy.data.objects):
            if o.type=='LIGHT':bpy.data.objects.remove(o)
        bsdf(bpy.data.materials['langit']).inputs['Emission Color'].default_value=(.02,.045,.14,1);bsdf(bpy.data.materials['langit']).inputs['Emission Strength'].default_value=1.
        bsdf(bpy.data.materials['daun']).inputs['Base Color'].default_value=(.01,.03,.02,1);light('AREA',(-1,yb+.35,1.6),(-.4,0,.6),26,.9,(.45,.62,1));light('AREA',(-1.4,-2.6,2.4),(-.3,.6,.7),14,1.8,(.40,.52,1));dunia((.12,.18,.42),.10)
    return e
def selimut(h,yatas=.42):   # kain menutupi badan yang sedang berbaring
    from mathutils.bvhtree import BVHTree;up();dg=bpy.context.evaluated_depsgraph_get();T=[]
    for o in h.o.children_recursive:
        if o.type=='MESH':
            q=o.evaluated_get(dg);me=q.to_mesh();T.append(BVHTree.FromPolygons([q.matrix_world@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]))
    NX,NY=74,64;xs=np.linspace(-.66,.66,NX);ys=np.linspace(-.52,yatas,NY);H=np.zeros((NY,NX))
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):
            z=.485 if abs(x)<.565 else .485-(abs(x)-.565)*4.2
            for t in T:
                r=t.ray_cast(V((BX+x,y,1.6)),V((0,0,-1)))
                if r[0]:z=max(z,r[0].z)
            if y<-.42:z=min(z,.485-(-.42-y)*3.2) if z<.49 else z
            H[j,i]=z
    K=H.copy()
    for _ in range(34):
        P_=np.pad(K,1,'edge');A_=(P_[2:,1:-1]+P_[:-2,1:-1]+P_[1:-1,2:]+P_[1:-1,:-2])/4;K=np.maximum(H,A_-.0006)
    vs=[];fs=[]
    for j in range(NY):
        for i in range(NX):
            x,y=xs[i],ys[j];w=.006*nz.fractal(V((x*6,y*5,2)),.6,2,4)+.004*sn(x*30+5*nz.noise(V((x*3,y*3,1))));ex=max(0,abs(x)-.565);vs.append(V((BX+(x if ex==0 else math.copysign(.565+ex*.22,x)),y,max(.20,K[j,i]+.016+w))))
            if i and j:a=j*NX+i;fs.append((a-NX-1,a-NX,a,a-1))
    m=pattern(mat('slm',(.5,.1,.07),.95,bump=.4,bscale=60,sheen=.5),(.52,.075,.05),(.70,.30,.12),5.5);o=ob('selimut2',vs,fs,m);d=o.modifiers.new('S','SOLIDIFY');d.thickness=.014;d.offset=1;s=o.modifiers.new('U','SUBSURF');s.levels=s.render_levels=1
    # lipatan di tepi atas
    y=ys[-1];vs=[];fs=[]
    for i in range(NX):
        x=xs[i];z=max(.24,K[-1,i]+.030);ex=max(0,abs(x)-.565);xx=BX+(x if ex==0 else math.copysign(.565+ex*.22,x))
        for k,(dy,dz) in enumerate(((-.10,-.004),(-.05,.010),(0,.012),(.018,-.004),(.004,-.018))):vs.append(V((xx,y+dy,z+dz)))
        if i:
            for k in range(4):a=5*i+k;fs.append((a-5,a,a+1,a-4))
    o=ob('lipat',vs,fs,mat('lpt',(.80,.74,.62),.95,sheen=.4));o.modifiers.new('U','SUBSURF').levels=1;return o
def tidur(h,t,**k):   # pose berbaring; napas pelan
    b=sn(2*pi*t/2.);p={'root':((0,0,0),(0,0,0)),'spine':(.05,0,0),'neck':(.16,0,0),'head':(.10,0,0),'foot.L':((.09,.0,h.H['foot.L'].z),(.2,-1,0)),'foot.R':((-.09,.0,h.H['foot.R'].z),(-.2,-1,0)),'hand.L':((.07,-.195-.006*b,1.07),(1,.35,-.2),(-1,-.05,-.12),(0,1,0)),'hand.R':((-.07,-.215-.006*b,1.10),(-1,.35,-.2),(1,-.05,-.12),(0,1,0)),'curl.L':.25,'curl.R':.25,'lid':1.};p.update(k);h.pose(p)
def KM(sl=1,**k):h=kamu();tidurkan(h);tidur(h,0,**k);sl and selimut(h);return h
def uangm(n='uang',wrn=(1,1,1)):
    m=mat(n,(1,1,1),.7);tx=m.node_tree.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load('/home/user/animasi/parkir/uang.png',check_existing=True);m.node_tree.links.new(tx.outputs[0],bsdf(m).inputs['Base Color']);return m
def lembaran(m,par=None,lk=.012):
    vs=[];fs=[];n=8
    for i in range(n+1):
        for q in(0,1):u=i/n;vs.append(V(((u-.5)*.15,lk*sn(u*pi*1.4),(q-.5)*.065)))
        if i:a=2*i-2;fs.append((a,a+2,a+3,a+1))
    o=ob('duit',vs,fs,m,par);uv=o.data.uv_layers.new().data
    for p in o.data.polygons:
        for li_,vi in zip(p.loop_indices,p.vertices):uv[li_].uv=((vi//2)/n,vi%2)
    return o
KUE=lambda:mat('kuem',(.62,.36,.12),.8,noise=.3,scale=40,bump=.4,bscale=60);KRP=lambda:mat('krpm',(.80,.62,.36),.85,noise=.25,scale=30,bump=.9,bscale=50)
def cemilan(i):   # kerupuk / kue kering
    if i%3==0:
        e=emp()
        for r in range(3):bub('kr',[(.014+.016*r+.007*cs(q*pi/4),.007*sn(q*pi/4)) for q in range(9)],KRP(),e,20)
        return e
    return cyl('kue',(0,0,0),.026,.012,KUE(),bev=.004,N=20)
def ngemil(h,o,t,ph,lean=.0,T=1.,k0=None,**kw):   # tangan kanan menyuap, periode T
    u=(t/T+ph)%1;m=ez(min(1,u/.22)) if u<.45 else 1-ez((u-.45)/.25);b=h.o.scale[0]
    base=dict(spine=(lean,0,.04*sn(2*pi*(t/T+ph))),neck=(.10+.02*sn(4*pi*(t/T+ph)),0,0),head=(.12+.02*sn(4*pi*(t/T+ph)),.05*sn(2*pi*(t/T+ph)),0),look=(0,-.05),naik=.3,jaw=.05+.16*(abs(sn(2*pi*(t/T+ph)*2)) if u>.42 or u<.05 else m*1.1),lid=.02);base.update(kw)
    diri(h,**base);hd=h.o.matrix_basis.inverted()@h.o.matrix_basis@h.pm['head']@h.rest['head'].inverted()@V((0,h.headP[:,1].min()-.012,h.eyeC[0].z-.078*h.top/1.6));dn=h.pm['spine02']@h.rest['spine02'].inverted()@V((-.13,-.24,h.H['spine02'].z-.02))
    f=(h.pm['head'].to_3x3()@h.rest['head'].to_3x3().inverted()@V((0,-1,0)));tg=dn.lerp(hd+f*.085+V((-.05,0,-.055)),m);base['hand.R']=(tuple(tg),(-1,.35,-.6),(.45,.15,.9),(.3,1,.1));base['curl.R']=(.5,.55,.7,.8,.85);base.setdefault('hand.L',(tuple(h.pm['spine02']@h.rest['spine02'].inverted()@V((.10,-.23,h.H['spine02'].z-.05))),(1,.35,-.6),(-1,-.2,.1),(0,.3,1)));base['curl.L']=.4
    diri(h,**base)
    if o:up();g=(h.o.matrix_world@h.pm['finger2-3.R']).translation;q=(h.o.matrix_world@h.pm['finger1-3.R']).translation;o.location=(g+q)*.5+V((0,0,.018));ff=(h.o.rotation_euler.to_matrix()@f);o.rotation_euler=ff.to_track_quat('X','Z').to_euler()
WN=['tante','tm0','tw1','tw0','bocah','tm1','tw2','tm3','tw3','tm2','tw4','pakrt']
def buat(n):return globals()[n]()
def cd(h,mr=0.):   # posisi kepala tepat di atas bantal
    up();return kpl(h,(0,h.headP[:,1].min(),h.eyeC[0].z-.02))
def atasan(h,dz=.92,lens=62,dx=.0,dy=-.20,t=0):p=cd(h);cam(p+V((dx,dy,dz)),p+V((0,-.012,0)),lens,None)
exec(compile(open(TD+'bantu.py').read(),'bantu','exec'))
_T=[0]
exec(compile(open(TD+'adegan.py').read(),'adegan','exec'))
_upd=upd
def upd(t):_T[0]=t;_upd(t)
_tail=open('/home/user/animasi/parkir/set.py').read().split("if not S.camera",1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=20")
if not S.camera:upd(0)
os.environ.setdefault('EV','0.18')
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_tail,'akhir','exec'))
