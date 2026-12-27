"""python3 adegan.py SHOT frame_awal frame_akhir folder  (SHOT: A kamar, B ruang tamu, C close-up, D sendok, E lubang)"""
import sys,os,math,time,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from manusia import *
S=bpy.context.scene;FPS=24
def box(n,loc,size,m,bev=.008,rot=(0,0,0),sub=0,par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.name=n;o.scale=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3 if bev>.02 else 2;o.data.shade_smooth();w=o.modifiers.new('w','WEIGHTED_NORMAL')
    if par:o.parent=par
    return o
def cyl(n,loc,r,h,m,r2=None,rot=(0,0,0),bev=.004,N=32,par=None):
    bpy.ops.mesh.primitive_cone_add(vertices=N,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=rot);o=bpy.context.object;o.name=n;o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;o.data.shade_smooth();o.modifiers.new('w','WEIGHTED_NORMAL')
    if par:o.parent=par
    return o
def sph(n,loc,r,m,sc=(1,1,1),par=None,noise=0,seed=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4 if noise else 3,radius=r,location=loc);o=bpy.context.object;o.name=n;o.scale=sc;o.data.materials.append(m);o.data.shade_smooth()
    if noise:
        from mathutils import noise as nz
        for v in o.data.vertices:v.co+=v.co.normalized()*r*noise*nz.fractal(v.co/r*2.2+V((seed,0,0)),.7,2,5)
    if par:o.parent=par
    return o
def bsdf(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def tile(name,c1,c2,grout,size,rough=.18):
    m=mat(name,c1,rough);N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeTexBrick');t.offset=0;t.inputs['Color1'].default_value=(*c1,1);t.inputs['Color2'].default_value=(*c2,1);t.inputs['Mortar'].default_value=(*grout,1)
    t.inputs['Scale'].default_value=1;t.inputs['Brick Width'].default_value=size;t.inputs['Row Height'].default_value=size;t.inputs['Mortar Size'].default_value=.004;g=N.new('ShaderNodeNewGeometry');L.new(g.outputs['Position'],t.inputs['Vector'])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=8;L.new(g.outputs['Position'],n.inputs['Vector']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=.35;L.new(t.outputs[0],x.inputs[6]);L.new(n.outputs[0],x.inputs[7]);L.new(x.outputs[2],bsdf(m).inputs['Base Color'])
    b=N.new('ShaderNodeBump');b.invert=True;b.inputs['Strength'].default_value=.4;b.inputs['Distance'].default_value=.004;L.new(t.outputs[1],b.inputs['Height']);L.new(b.outputs[0],bsdf(m).inputs['Normal']);return m
def wood(name,a,b,rough=.45,sc=(9,9,1.2)):
    m=mat(name,a,rough);N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeTexCoord');p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=sc;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=7;n.inputs['Distortion'].default_value=1.2
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);L.new(t.outputs['Object'],p.inputs[0]);L.new(p.outputs[0],n.inputs['Vector']);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],bsdf(m).inputs['Base Color']);return m
def pattern(m,c1,c2,scale=22,obj='Object'):
    N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=scale;L.new(t.outputs[obj],v.inputs['Vector']);w=N.new('ShaderNodeMath');w.operation='SINE';k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=26;L.new(v.outputs[0],k.inputs[0]);L.new(k.outputs[0],w.inputs[0])
    x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*c1,1);x.inputs[7].default_value=(*c2,1);L.new(w.outputs[0],x.inputs[0]);L.new(x.outputs[2],bsdf(m).inputs['Base Color']);return m
def light(kind,loc,tgt,e,size=1,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('l',kind);d.energy=e;d.color=col;o=bpy.data.objects.new('l',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    if kind=='AREA':d.size=size;d.shape='RECTANGLE';d.size_y=sy or size
    o.visible_glossy=kind=='SUN'
    if kind=='SUN':d.angle=.02
    return o
WOOD=lambda:wood('kayu',(.16,.062,.022),(.34,.15,.06));WHITE=lambda:mat('putih',(.78,.76,.72),.4)
def curtain(x,y,z0,z1,w,m,wave=9):
    vs=[];fs=[];n=60
    for i in range(n+1):
        for j,z in enumerate((z0,z1)): u=i/n;vs.append((x+(u-.5)*w*(1 if j else 1.05),y+.03*math.sin(u*wave*6.28),z))
        if i:a=2*i-2;fs.append((a,a+2,a+3,a+1))
    me=bpy.data.meshes.new('g');me.from_pydata(vs,[],fs);me.materials.append(m);me.shade_smooth();o=bpy.data.objects.new('gorden',me);S.collection.objects.link(o)
def floor(m,hole=None,X=4,Y=6):
    if not hole: box('lantai',(0,0,-.05),(X*2,Y*2,.1),m,0);return
    x0,x1,y0,y1=hole
    for a,b,c,d in((-X,x0,-Y,Y),(x1,X,-Y,Y),(x0,x1,-Y,y0),(x0,x1,y1,Y)):box('lantai',((a+b)/2,(c+d)/2,-.03),(b-a,d-c,.06),m,0)
HX=(-.4,.4,-.95,-.25)
def kamar(hole=False):
    wall=mat('dinding',(.36,.52,.52),.9,noise=.07,scale=2.2,bump=.35,bscale=30);w=WHITE();k=WOOD()
    floor(tile('keramik',(.74,.70,.62),(.68,.64,.56),(.28,.25,.21),.4),HX if hole else None)
    # dinding belakang dengan jendela (x -1.45..-.55, z 1.05..1.95)
    yb=1.55
    for a,b,c,d in((-3,-1.45,0,3),(-.55,3,0,3),(-1.45,-.55,0,1.05),(-1.45,-.55,1.95,3)):box('d',((a+b)/2,yb+.06,(c+d)/2),(b-a,.12,d-c),wall,0)
    box('kiri',(-2.05,-1,1.5),(.1,6,3),wall,0);box('kanan',(2.05,-1,1.5),(.1,6,3),wall,0);box('plafon',(0,-1,2.85),(5,6,.05),w,0)
    box('plint',(0,yb-.008,.05),(4.2,.02,.1),w)
    for a,b,c,d in((-1.0,1.05,.98,.05),(-1.0,1.95,.98,.05)):box('kusen',(a,yb-.0,b),(c,.1,d),k)
    for x in(-1.47,-1.0,-.53):box('kusen',(x,yb,1.5),(.045,.1,.9),k)
    LG=[box('langit',(-1,yb+3,1.8),(9,.02,6),mat('langit',(.36,.64,1),1,emit=2.6),0)]+[sph('daun',(-2+.55*i,yb+1.6,.75+.25*(i%3)),.55,mat('daun',(.05,.19,.03),.8,noise=.5,scale=9),noise=.5,seed=i) for i in range(5)]
    for o in LG:o.visible_shadow=False
    g=mat('gorden',(.72,.30,.06),.9,sheen=.3);curtain(-1.5,yb-.09,.72,2.12,.34,g,4);curtain(-.5,yb-.09,.72,2.12,.34,g,4);cyl('rel',(-1,yb-.09,2.14),.012,1.5,k,rot=(0,math.pi/2,0))
    # pintu
    dx=.82;box('kusenp',(dx-.45,yb-.01,1.03),(.07,.14,2.06),k);box('kusenp',(dx+.45,yb-.01,1.03),(.07,.14,2.06),k);box('kusenp',(dx,yb-.01,2.09),(.97,.14,.07),k)
    pd=wood('pintu',(.25,.10,.035),(.42,.20,.08));box('pintu',(dx,yb-.02,1.02),(.83,.05,2.04),pd)
    for z,h in((.52,.75),(1.5,.85)):box('panel',(dx,yb-.05,z),(.58,.025,h),pd,.012);box('panel2',(dx,yb-.063,z),(.46,.02,h-.12),pd,.012)
    br=mat('kuningan',(.72,.48,.16),.25,metal=1);cyl('gagang',(dx-.33,yb-.075,1.02),.022,.05,br,rot=(math.pi/2,0,0));cyl('gagang',(dx-.28,yb-.1,1.02),.011,.12,br,rot=(0,math.pi/2,0))
    # kasur
    box('dipan',(-1.38,.55,.17),(1.15,1.95,.2),k,.015);box('kepala',(-1.38,1.47,.5),(1.15,.06,.8),k,.02)
    sp=pattern(mat('sprei',(.1,.2,.5),.9,sheen=.2),(.07,.16,.42),(.60,.66,.72),9);box('kasur',(-1.38,.52,.36),(1.12,1.85,.22),sp,.06)
    b=box('bantal',(-1.38,1.18,.53),(.68,.4,.15),mat('bantal',(.8,.76,.68),.9,bump=.3,bscale=12),.07);b.rotation_euler=(.25,0,.08)
    s=sph('selimut',(-1.3,.15,.47),.42,mat('selimut',(.62,.10,.07),.95,bump=.6,bscale=12,sheen=.4),(1.1,1.25,.36),noise=.5,seed=4)
    # dekor
    for i,(x,z,wd,hh,c) in enumerate(((-.12,1.72,.36,.5,(.75,.18,.08)),(1.55,1.75,.3,.42,(.09,.25,.36)))):
        box('bingkai',(x,yb-.012,z),(wd,.02,hh),mat('hitam',(.02,.02,.022),.4));box('poster',(x,yb-.024,z),(wd-.04,.006,hh-.04),mat(f'poster{i}',c,.6));cyl('bulat',(x,yb-.03,z+.03),.09,.004,mat('kuning',(.85,.55,.09),.6),rot=(math.pi/2,0,0),bev=0)
    # kursi tumpukan baju
    cx,cy=1.55,.75;cm=mat('kursi',(.03,.12,.20),.5);box('dudukan',(cx,cy,.45),(.44,.44,.04),cm,.015);box('sandaran',(cx,cy+.21,.75),(.42,.035,.5),cm,.015)
    for a in(-.18,.18):
        for q in(-.18,.18):cyl('kaki',(cx+a,cy+q,.215),.014,.43,mat('besi',(.25,.25,.26),.35,metal=1))
    for i,c in enumerate(((.65,.5,.1),(.12,.35,.18),(.6,.12,.2),(.7,.68,.63),(.08,.12,.3))):sph('baju',(cx+.05*math.sin(i*2.3),cy+.03*math.cos(i*3),.52+.085*i),.22-.018*i,mat(f'tb{i}',c,.95,bump=.7,bscale=14,sheen=.3),(1,.95,.36),noise=.65,seed=i*7)
    light('AREA',(-1,yb+.4,1.6),(-.2,-1.5,.6),130,1.2,(1,.93,.82));light('AREA',(-2.2,-4.2,2.6),(0,.3,.8),330,1.6,(1,.91,.80));light('AREA',(2.4,-3.6,1.8),(0,.3,.8),95,1.8,(.75,.86,1))
    light('SUN',(-2.4,4,3.2),(.1,-.6,0),9,col=(1,.83,.6))
def sofa(x,y,r,w,m):
    e=bpy.data.objects.new('sofa',None);S.collection.objects.link(e)
    box('s',(0,.05,.2),(w,.8,.26),m,.05,par=e);n=max(1,round(w/.62))
    for i in range(n):q=w/n;box('b',(-w/2+q*(i+.5),-.02,.38),(q-.02,.74,.15),m,.05,par=e);box('sd',(-w/2+q*(i+.5),.33,.66),(q-.03,.2,.46),m,.07,rot=(-.14,0,0),par=e)
    for a in(-1,1):box('l',(a*(w/2+.08),.05,.36),(.17,.84,.5),m,.06,par=e)
    e.location=(x,y,0);e.rotation_euler=(0,0,r)
CAMB=V((.05,-3.15,1.62))
def ruangtamu():
    wall=mat('dindingt',(.80,.62,.36),.9,noise=.05,scale=2,bump=.3,bscale=30);w=WHITE();k=WOOD();yb=2.55
    floor(tile('keramik',(.74,.70,.62),(.68,.64,.56),(.28,.25,.21),.4));box('b',(0,yb+.05,1.5),(7,.1,3),wall,0);box('l',(-2.3,0,1.5),(.1,6,3),wall,0);box('r',(2.3,0,1.5),(.1,6,3),wall,0);box('plafon',(0,0,2.95),(6,7,.05),w,0);box('plint',(0,yb-.01,.05),(4.6,.02,.1),w)
    m=mat('sofa',(.36,.05,.045),.75,bump=.25,bscale=30,sheen=.4);sofa(0,1.95,0,2.55,m);sofa(-1.62,.3,math.pi/2,1.95,m);sofa(1.62,.3,-math.pi/2,1.95,m)
    kp=pattern(mat('karpet',(.4,.1,.08),.98,sheen=.5),(.34,.05,.045),(.62,.42,.16),3.2);box('karpet',(0,.1,.008),(2.0,2.6,.016),kp,.006)
    box('meja',(0,.55,.36),(.72,1.0,.045),k,.015);[box('kk',(a,.55+b,.17),(.05,.05,.34),k) for a in(-.3,.3) for b in(-.43,.43)]
    for i,(x,y) in enumerate(((-.2,.85),(.0,.9),(.2,.85),(-.12,.55))):
        cyl('toples',(x,y,.45),.065,.13,mat(f'kue{i%3}',[(.75,.45,.10),(.55,.28,.10),(.80,.66,.38)][i%3],.35,noise=.4,scale=60,coat=1));cyl('tutup',(x,y,.53),.069,.03,mat(f'tutup{i%2}',[(.65,.03,.03),(.75,.5,.05)][i%2],.3))
    sr=mat('sirup',(.55,.012,.02),.06,coat=1);[cyl('gelas',(x,y,.435),.03,.1,sr,.036) for x,y in((-.27,.3),(-.05,.22),(.18,.28),(.28,.55),(-.29,.68),(.1,.42))]
    for i,(x,z,a,b) in enumerate(((-.75,1.85,.5,.62),(0,2.0,.8,.5),(.78,1.85,.5,.62))):box('bk',(x,yb-.015,z),(a,.03,b),mat('emas',(.62,.40,.12),.3,metal=.9),.012);box('ft',(x,yb-.034,z),(a-.09,.008,b-.09),pattern(mat(f'ft{i}',(.3,.3,.3),.4),[(.05,.16,.12),(.02,.02,.02),(.10,.16,.32)][i],[(.5,.45,.3),(.65,.45,.12),(.72,.6,.48)][i],[4,7,4][i]))
    g=mat('gordent',(.10,.28,.20),.9,sheen=.4);curtain(-1.9,yb-.1,.05,2.6,.7,g,7);curtain(1.9,yb-.1,.05,2.6,.7,g,7)
    # daun pintu yang sedikit terbuka (sudut pandang mengintip)
    pd=wood('pintu',(.25,.10,.035),(.42,.20,.08));box('pintu',(-.50,-2.25,1.05),(.5,.045,2.2),pd,.01,rot=(0,0,.5));box('kusen',(.40,-2.3,1.2),(.09,.14,2.6),k)
    light('AREA',(0,.4,2.85),(0,.4,0),62,1.6,(1,.87,.68));light('AREA',(-1.4,-3.6,2.7),(0,1,.7),95,1.6,(1,.92,.82));light('AREA',(1.6,-3.4,1.9),(0,1,.7),35,1.6,(.8,.88,1))
    R=random.Random(4);T=[];cols=[(.50,.06,.12),(.07,.28,.34),(.62,.36,.06),(.30,.12,.38),(.10,.33,.15),(.70,.33,.36),(.08,.13,.36),(.55,.50,.42)]
    seats=[(x,1.8,0,'s') for x in(-.93,-.31,.31,.93)]+[(-1.47,y,math.pi/2,'s') for y in(.92,.3,-.32)]+[(1.47,y,-math.pi/2,'s') for y in(.92,.3,-.32)]+[(-.55,-.45,math.pi*.86,'f'),(.52,-.35,-math.pi*.80,'f')]
    lk=[1,4,8,11]
    for i,(x,y,r,t) in enumerate(seats):
        c=cols[i%8];man=i in lk;sk=(.42+.1*R.random()-.05,)*1;f=R.uniform(.85,1.2);skin=(.42*f,.205*f,.11*f);old='old' if R.random()<.55 else 'young'
        if man:
            h=Human(f't{i}',age=old,weight=R.uniform(-.2,.7),skin=skin,shirt=(.2,.1,.05),pants=(.03,.03,.035),long=True,hairc=(.05,.05,.05),detail=0,tipis=i!=8);b=bpy.data.materials[f't{i}_baju'];a=[((.10,.035,.015),(.62,.36,.12)),((.02,.05,.13),(.55,.42,.2)),((.16,.02,.02),(.62,.42,.16)),((.02,.09,.06),(.6,.48,.2))][lk.index(i)];pattern(b,*a,13)
            if i!=8:h.peci()
        else:h=Human(f't{i}',female=True,age=old,weight=R.uniform(0,.8),skin=skin,shirt=c,pants=tuple(q*.35 for q in c),hair=tuple(min(.8,q*1.25+.05) for q in cols[(i*3+1)%8]) if i%3 and i<10 else c,long=True,detail=0)
        h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);h.ph=R.uniform(0,9);h.r=r;h.kind=t;h.yaw=R.uniform(-.5,.5);T.append(h)
    return T
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def duduk(h,t,turn,tnya):
    ph=h.ph;fz=h.H['foot.L'].z;d=S.camera.location-h.o.location;want=(math.atan2(d.y,d.x)+math.pi/2-h.r+math.pi)%(2*math.pi)-math.pi;want=max(-1.75,min(1.75,want))
    k=ez(turn*1.0);talk=max(0,math.sin(t*(5.5+ph%2)+ph*3))*(.55 if math.sin(t*1.1+ph)>-.2 else .05)*(1-k)+tnya*(.75*abs(math.sin(t*11+ph*.2)))
    y=(h.yaw+.18*math.sin(t*1.3+ph))*(1-k)+want*k;nod=.07*math.sin(t*3+ph)*(1-k);g=math.sin(t*2.2+ph)*(1-k);hz=h.H['upperleg01.L'].z
    p=dict(neck=(nod*.5,0,y*.42),head=(nod+.04*k,.10*math.sin(t*1.7+ph)*(1-k),y*.38),jaw=talk,look=(y*.12,0),naik=.25+.75*k,lid=-.55*k-.05)
    if h.kind=='s':
        p.update(root=((0,.0,.535-hz),(-.06,0,0)),spine=(.10,0,y*.2));fy=-.40
        p.update({'foot.L':((.11,fy,fz),(.05,-1,.4)),'foot.R':((-.11,fy-.03,fz),(-.05,-1,.4))});lap=(.15,-.36,.64)
    else:
        p.update(root=((0,.05,.13-hz),(-.1,0,0)),spine=(.22,0,y*.2));p.update({'foot.L':((-.12,-.30,.07),(1,-.35,.25),(.3,0,-1.2)),'foot.R':((.12,-.24,.07),(-1,-.35,.25),(.3,0,1.2))});lap=(.2,-.27,.27)
    up=.5+.5*g if int(ph)%2 else 0;L=V(lap);Q=V((.2,-.36,lap[2]+.38))
    p['hand.L']=(L.lerp(Q,up*.9),(1,.35,-.3));p['hand.R']=(V((-L.x,L.y,L.z)),(-1,.35,-.3));p['curl.L']=p['curl.R']=.45;h.last=p;h.pose(p)
def sendok():
    e=bpy.data.objects.new('sendok',None);S.collection.objects.link(e);m=mat('stainless',(.78,.78,.80),.14,metal=1)
    b=sph('kepala',(0,0,.115),.026,m,(.85,.28,1.35),par=e);b2=box('gagang',(0,0,.015),(.011,.005,.17),m,.002,par=e);box('ujung',(0,0,-.075),(.017,.005,.04),m,.002,par=e)
    for o in e.children:o.scale=tuple(x*1.45 for x in o.scale);o.location*=1.45
    return e
def pegang(h,e,q='.R',fl=1):
    w=h.o.matrix_world@h.pm['wrist'+q];f=h.o.matrix_world@h.pm['finger2-1'+q];g=h.o.matrix_world@h.pm['finger5-1'+q];mid=(f.translation+g.translation)/2;ax=(f.translation-g.translation).normalized()*fl;fw=((f.translation+g.translation)/2-w.translation).normalized()
    pn=fw.cross(ax);inn=h.palm;p=mid+inn*.028+fw*.022;e.matrix_world=M.Translation(p+ax*.045)@basis(ax,inn).to_4x4()
def cam(loc,tgt,lens,dof=None,f=2.8):
    c=S.camera
    if not c:c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(c);S.camera=c
    c.location=loc;c.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();c.data.lens=lens
    if dof:c.data.dof.use_dof=True;c.data.dof.focus_distance=dof;c.data.dof.aperture_fstop=f
shot=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3]);out=sys.argv[4]
if shot not in'BN':
    kamar(shot=='E');K=Human('kamu',skin=(.52,.285,.165),shirt=(.80,.40,.03),pants=(.05,.075,.13));fz=K.H['foot.L'].z;hz=K.H['upperleg01.L'].z
def setpalm(v):K.palm=v
if shot=='A':
    K.o.location=(.12,.35,0);K.o.rotation_euler=(0,0,.15);cam((.18,-3.55,1.28),(.06,.4,.93),42)
    def upd(t):
        s=math.sin(t*13);q=.5+.5*math.sin(t*6.5);door=ez((t-1.1)/.3)
        K.pose(dict(root=((.02*math.sin(t*6.5),0,-.075-.025*abs(s)),(.16,.05*math.sin(t*6.5),0)),spine=(.30,.06*math.sin(t*6.5),0),neck=(-.22,0,.5*door),head=(-.2,.10*math.sin(t*6.5),.55*door),look=(.25*door,0),cemas=1,jaw=.22+.12*s,lid=-.28 if int(t*24)%40>2 else .9,bahu=.18,
          **{'hand.L':((.045,-.165,hz+.05),(1,.5,.1),(-.5,-.15,-.85),(0,1,-.1)),'hand.R':((-.03,-.175,hz+.07),(-1,.5,.1),(.5,-.15,-.85),(0,1,-.1)),'curl.L':.35,'curl.R':.35,'foot.L':((-.015,-.09,fz+.03*max(0,s)),(-.25,-1,0),(.35*max(0,s),0,.1)),'foot.R':((-.045,.09,fz+.03*max(0,-s)),(.35,-1,0),(.35*max(0,-s),0,-.1))}))
elif shot in'BN':
    T=ruangtamu();cam(CAMB,(.03,1.2,.80),29,4.2,2.4) if shot=='B' else cam((0,-2.0,1.45),(0,1.6,.88),29,3.4,4);TT=float(os.environ.get('TURN','3.25'));TQ=float(os.environ.get('TANYA','3.85'))
    def upd(t):
        for i,h in enumerate(T):duduk(h,t,(t-TT-.02*(i%4))/.22,1 if TQ<t<TQ+.75 else 0)
elif shot=='C':
    K.o.location=(.55,.95,0);K.o.rotation_euler=(0,0,0);cam((.50,-.30,1.52),(.548,.95,1.475),50,1.2,4)
    dr=[sph('keringat',(0,0,0),.007,mat('air',(.75,.9,1),.03,coat=1),(1,.8,1.4)) for _ in range(5)]
    def upd(t):
        j=.012*math.sin(t*46);K.pose(dict(root=((0,0,0),(0,0,0)),spine=(.03,0,0),neck=(.02,0,j),head=(-.03,j,j),look=(.09*math.sin(t*5),0),cemas=1,naik=.5,jaw=.24+.08*math.sin(t*30),lid=-.45 if not .55<t<.62 else .9,bahu=.35,**{'hand.L':((.085,-.17,1.30),(1,.3,-.6),(-.35,-.05,1),(-.2,1,0)),'hand.R':((-.085,-.17,1.30),(-1,.3,-.6),(.35,-.05,1),(.2,1,0)),'curl.L':.75,'curl.R':.75}))
        for i,o in enumerate(dr):
            u=(t*.55+i*.23)%1;x=[-.044,.046,-.028,.052,.02][i];z=K.eyeC[0].z+.058-.10*u*u;r=K.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];o.location=K.o.location+(r if r else V((x,-.1,z)))+V((0,-.004,-.0))
elif shot=='D':
    K.o.location=(-.05,-.05,0);K.o.rotation_euler=(0,0,.32);cam((.42,-2.75,1.15),(-.03,-.2,.80),42);e=sendok();gl=light('POINT',(0,0,0),(0,0,1),0,1)
    def upd(t):
        r=ez((t-.1)/.4);w=ez((t-.62)/.2);hp=V((-.20,-.34,.62)).lerp(V((-.25,-.33,1.10)),r)+V((0,0,.012*math.sin(t*5)));dr=V((.25,-.9,.1)).lerp(V((.25,-.75,.45)),r);ph=V((.9,.25,-.1))
        K.pose(dict(root=((0,.12,.50-hz),(.03,0,0)),spine=(.06-.08*r,0,-.08*r),neck=(-.06*r,0,-.28*r),head=(.1-.24*r,.05*r,-.30*r),look=(-.16*r,.10*r),naik=r,jaw=.12+.32*r,lid=-.35*r,
          **{'hand.R':(hp,(-1,.1,-.6),dr,ph),'curl.R':(.55,.95,.95,.95,.95),'hand.L':((.25,-.10,.52),(1,.4,0),(-.1,-1,-.35),(0,-.3,-1)),'curl.L':.3,'foot.L':((.13,.5,.09),(.12,-1,-.6),(1.2,0,0)),'foot.R':((-.13,.5,.09),(-.12,-1,-.6),(1.2,0,0))}))
        K.palm=(K.o.rotation_euler.to_matrix()@ph).normalized();pegang(K,e);tip=e.matrix_world@V((0,0,.2));gl.location=tip+V((.06,-.16,.06));gl.data.energy=2.5*math.exp(-((t-.62)/.10)**2)
elif shot=='G':
    K.o.location=(-.02,.12,0);K.o.rotation_euler=(0,0,.12);cam((.42,-1.95,.50),(.0,-.30,.36),38,1.75,5);e=sendok();R=random.Random(2);PX,PY=-.02,-.452;HO=[-.03,.012,.25];hits=[.22,.58,.94]
    ch=[(sph('serpih',(0,0,0),R.uniform(.005,.017),mat('serpihan',(.7,.66,.58),.6),(1,.8,.5),noise=.4,seed=i),R.uniform(-1.1,1.1),R.uniform(-1.1,.5),R.uniform(1.0,2.4),i%3) for i in range(48)]
    crack=[];cm=mat('retak',(.05,.04,.03),.9)
    for i in range(9):
        an=i*.698+R.uniform(-.2,.2);x,y=PX,PY
        for j in range(3):
            l=R.uniform(.035,.075);an+=R.uniform(-.5,.5);nx,ny=x+l*math.cos(an),y+l*math.sin(an);crack.append((box('retak',((x+nx)/2,(y+ny)/2,-1),(l,.006-.0015*j,.002),cm,0,rot=(0,0,an)),j));x,y=nx,ny
    dent=cyl('lubangkecil',(PX,PY,-1),.05,.002,cm,bev=0,N=9)
    def upd(t):
        n=sum(t>=h for h in hits);st=max([ez(1-(h-t)/.13) if t<h else 1-ez((t-h-.05)/.17) for h in hits]+[0]);lift=V((-.17,-.42,.68));L3=K.o.matrix_world.inverted()@V((PX,PY,0));hit=V((L3.x+HO[0],L3.y+HO[1],HO[2]-.012*n));hp=lift.lerp(hit,st);dr=V((.25,-1,.05)).lerp(V((.2,-1,-.12)),st);ph=V((1,.2,0))
        K.pose(dict(root=((0,.16,.44-hz-.05*st),(.42+.10*st,0,0)),spine=(.42+.30*st,0,.16*st-.05),neck=(-.38-.1*st,0,.05),head=(-.26-.08*st,.05,.03),look=(-.03,-.16),naik=.0,cemas=0,jaw=.18+.35*st,lid=.15-.2*st,bahu=.1,
          **{'hand.R':(hp,(-1,.3,-.1),dr,ph),'curl.R':(.55,.95,.95,.95,.95),'hand.L':((.23,-.46,.055),(1,.35,.1),(.1,-1,-.12),(0,-.1,-1)),'curl.L':.12,'foot.L':((.14,.5,.09),(.12,-1,-.6),(1.2,0,0)),'foot.R':((-.14,.5,.09),(-.12,-1,-.6),(1.2,0,0))}))
        K.palm=(K.o.rotation_euler.to_matrix()@ph).normalized();pegang(K,e,fl=-1);K.tip=e.matrix_world@V((0,0,.215))
        for i,(o,vx,vy,vz,g) in enumerate(ch):
            w=t-hits[g];T1=vz/4.9;w2=min(w,T1);o.location=(PX+vx*w2*.55,PY+vy*w2*.55,.008+max(0,vz*w2-4.9*w2*w2)) if w>0 else (0,0,-1);o.rotation_euler=(w2*9*vx,w2*7,i)
        for o,j in crack:o.location.z=.0012 if n>j else -1
        dent.location.z=.0014 if n>1 else -1
elif shot=='E':
    tn=mat('tanah',(.17,.075,.032),.95,noise=.5,scale=14,bump=1,bscale=22);x0,x1,y0,y1=HX;cam((.55,-3.35,1.75),(.0,-.38,.36),43);e=sendok();K.o.location=(.0,-.55,-.78);K.o.rotation_euler=(0,0,.2)
    for x,y,sx,sy in((x0-.02,-.6,.04,.8),(x1+.02,-.6,.04,.8),(0,y0-.02,.9,.04),(0,y1+.02,.9,.04)):box('galian',(x,y,-.56),(sx,sy,1.0),tn,0)
    box('dasar',(0,-.6,-.85),(1,1,.1),tn,0);R=random.Random(5)
    for i,(x,y,r) in enumerate(((-.86,-.45,.36),(-.62,-.02,.28),(-1.12,-.78,.24),(.78,-.1,.26))):sph('gundukan',(x,y,.0),r,tn,(1.15,1,.80),noise=.30,seed=i*3)
    for i in range(130):a_=R.uniform(0,6.28);r=R.uniform(.5,1.0);sph('k',(r*math.cos(a_),-.6+r*.75*math.sin(a_),.01),R.uniform(.006,.026),tn,noise=.6,seed=i)
    tb=tile('keramik',(.74,.70,.62),(.68,.64,.56),(.28,.25,.21),.4)
    for i in range(16):
        s=i%4;u=R.uniform(-.38,.38);x,y=((x0-.01,-.6+u*.85),(x1+.01,-.6+u*.85),(u,y0-.01),(u,y1+.01))[s];box('pecah',(x,y,.012+.01*R.random()),(R.uniform(.08,.17),R.uniform(.06,.14),.012),tb,.002,rot=(R.uniform(-.22,.22),R.uniform(-.22,.22),R.uniform(0,3)))
    lp=mat('helm',(.85,.55,.02),.3,coat=1);cl=[(sph('lempar',(0,0,-3),R.uniform(.012,.034),tn,noise=.6,seed=i),R.uniform(-.25,.25),R.uniform(-.3,.3),R.uniform(-.3,.3),i%2,R.uniform(0,.08)) for i in range(26)]
    PR=.8
    def upd(t):
        S.world.node_tree.nodes['Background'].inputs[1].default_value=.35;c=(t/PR)%1;u=ez(c/.32) if c<.32 else 1-ez((c-.5)/.4);s=math.sin(c*6.28)
        lo=V((.12,-.33,hz+.05));hi=V((-.42,-.12,1.32));hp=lo.lerp(hi,u);dr=V((.2,-.75,-.5)).lerp(V((-.55,.1,.8)),u);ph=V((.2,.3,-.9)).lerp(V((-.75,.1,-.5)),u);wd=ez((t-1.75)/.25)
        K.pose(dict(root=((0,0,-.02*(1-u)),(.05,0,-.1*u)),spine=(.38*(1-u)-.05,0,-.35*u+.1),neck=(-.05,0,.25*u),head=(-.12+.15*(1-u),0,.2*u),look=(.1,-.1*(1-u)),naik=.7,cemas=.2,jaw=.25+.2*u,lid=-.2,
          **{'hand.R':(hp,(-1,.3,-.5),dr,ph),'curl.R':(.55,.95,.95,.95,.95),'hand.L':((.36,-.12,.86),(1,.3,.3),(.2,-1,-.1),(0,0,-1)),'curl.L':.25,'foot.L':((.13,-.05,fz),(.1,-1,0)),'foot.R':((-.13,.05,fz),(-.1,-1,0))}))
        K.palm=(K.o.rotation_euler.to_matrix()@ph).normalized();pegang(K,e)
        for o,a1,a2,a3,g,dl in cl:
            w=(t-.24-dl*.5-PR*g)%(2*PR);w=w if t-.24-dl*.5-PR*g>0 else -1;o.location=(-.42+(-.75+a1)*w,-.62+(.35+a2)*w,.62+(1.9+a3)*w-4.9*w*w) if 0<w<.8 else (0,0,-3)
if 'UJI' in os.environ:
    for f in(0,3,5,6,14,23):upd(f/FPS);print('ujung',f,[round(x,3) for x in K.tip],'tangan',[round(x,3) for x in (K.o.matrix_world@K.pm['wrist.R']).translation],flush=True)
    sys.exit()
if not S.world:w=bpy.data.worlds.new('w');S.world=w
w=S.world;w.use_nodes=True
if 'Background' in w.node_tree.nodes:bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.75,.85,1,1);bg.inputs[1].default_value=.35
r=S.render;r.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=int(os.environ.get('SPP','20'));C.use_adaptive_sampling=True;C.adaptive_threshold=.03;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False
C.max_bounces=5;C.diffuse_bounces=2;C.glossy_bounces=2;C.transmission_bounces=2;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=4
r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','4'));pc=int(os.environ.get('PC','50'));r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=pc;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EV','0'));r.image_settings.file_format='PNG'
BD=dict(A=(.22,.27,.86,.88),B=(0,.37,1,.82),C=(0,.24,1,1),N=(0,.36,1,1),D=(.18,.13,.88,.96),G=(.08,.03,1,.96),E=(0,.27,.95,.87))[shot]
if 'BD' in os.environ:BD=tuple(float(x) for x in os.environ['BD'].split(','))
BG='BG' in os.environ
if not BG and 'FULL' not in os.environ:r.use_border=r.use_crop_to_border=True;r.border_min_x,r.border_max_x=BD[0],BD[2];r.border_min_y,r.border_max_y=1-BD[3],1-BD[1]
fr=[int(x) for x in os.environ['FR'].split(',')] if 'FR' in os.environ else range(a,b)
for f in fr:
    p=f'{out}/{shot}'+('_bg' if BG else f'{f:04d}')+'.png'
    if os.path.exists(p) and 'FR' not in os.environ:continue
    t0=time.time();upd(f/FPS);r.filepath=p;bpy.ops.render.render(write_still=True);print(shot,f,round(time.time()-t0,1),'dtk',flush=True)
