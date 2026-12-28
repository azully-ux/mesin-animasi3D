"""Tanaman pemakan serangga raksasa + kota di dalamnya. Satuan meter; lantai kota z=0, jalan utama sepanjang Y"""
import random
HX_,HY_=34.,98.   # setengah lebar & panjang lantai kota
def node(m):return m.node_tree.nodes,m.node_tree.links
def matt(n,c,r=.55,**k):return mat(n,c,r,**k)
class Rakit:   # kumpulan balok/tabung/prisma jadi satu mesh banyak bahan (ringan, gampang digandakan)
    def __init__(s):s.v=[];s.f=[];s.i=[];s.m=[];s.sm=[]
    def _m(s,m):
        if m not in s.m:s.m.append(m)
        return s.m.index(m)
    def tambah(s,vs,fs,m,smooth=0):
        b=len(s.v);s.v+=[tuple(v) for v in vs];k=s._m(m)
        for f in fs:s.f.append(tuple(b+i for i in f));s.i.append(k);s.sm.append(smooth)
    def kotak(s,c,d,m,rz=0,rx=0,ry=0):
        x,y,z=[q/2 for q in d];R_=Euler((rx,ry,rz)).to_matrix();P=[R_@V((a*x,b*y,e*z))+V(c) for e in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];s.tambah(P,[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],m)
    def putar(s,c,prof,m,N=20,rot=(0,0,0),sm=1,tt=1):   # prof=[(r,z)]
        R_=Euler(rot).to_matrix();vs=[];fs=[]
        for j,(r,z) in enumerate(prof):
            vs+=[R_@V((r*cs(2*pi*i/N),r*sn(2*pi*i/N),z))+V(c) for i in range(N)]
            if j:fs+=[((j-1)*N+i,(j-1)*N+(i+1)%N,j*N+(i+1)%N,j*N+i) for i in range(N)]
        fs+=[tuple(reversed(range(N))),tuple(range(len(vs)-N,len(vs)))] if tt else [];s.tambah(vs,fs,m,sm)
    def tabung(s,c,r,h,m,r2=None,N=16,rot=(0,0,0)):s.putar(c,[(r,-h/2),(r if r2 is None else r2,h/2)],m,N,rot,1)
    def bola(s,c,r,m,nu=16,nv=10):a,f=ell(c,r if isinstance(r,tuple) else (r,)*3,nu,nv);s.tambah(a,f,m,1)
    def atap(s,c,w,d,h,m,g,o=.45,rz=0):   # atap pelana, bubungan arah y
        R_=M.Rotation(rz,3,'Z');W_=w/2+o;D_=d/2+o;t=.22;P=[V(p) for p in((-W_,-D_,0),(0,-D_,h),(W_,-D_,0),(-W_,D_,0),(0,D_,h),(W_,D_,0),(-W_,-D_,t),(0,-D_,h+t*1.2),(W_,-D_,t),(-W_,D_,t),(0,D_,h+t*1.2),(W_,D_,t))];P=[R_@p+V(c) for p in P]
        s.tambah(P,[(0,3,4,1),(1,4,5,2),(6,7,10,9),(7,8,11,10),(0,1,7,6),(1,2,8,7),(3,9,10,4),(4,10,11,5),(0,6,9,3),(2,5,11,8)],m);s.tambah([R_@V(p)+V(c) for p in((-w/2,-d/2,-.02),(w/2,-d/2,-.02),(0,-d/2,h-.15),(-w/2,d/2,-.02),(w/2,d/2,-.02),(0,d/2,h-.15))],[(0,1,2),(4,3,5)],g)
    def jadi(s,n,par=None,loc=(0,0,0),bev=0):
        me=bpy.data.meshes.new(n);me.from_pydata(s.v,[],s.f);[me.materials.append(m) for m in s.m];me.polygons.foreach_set('material_index',s.i);me.polygons.foreach_set('use_smooth',[bool(q) for q in s.sm]);me.update();o=bpy.data.objects.new(n,me);S.collection.objects.link(o);o.parent=par;o.location=loc
        if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
        return o
def ganda(o,loc,rz=0,s=1.,par=None):q=bpy.data.objects.new(o.name,o.data);S.collection.objects.link(q);q.location=loc;q.rotation_euler=(0,0,rz);q.scale=(s,)*3 if not isinstance(s,tuple) else s;q.parent=par;[(lambda m,b:(setattr(b,'width',m.width),setattr(b,'segments',2),setattr(b,'limit_method','ANGLE')))(m,q.modifiers.new('b','BEVEL')) for m in o.modifiers if m.type=='BEVEL'];return q
# ---------- langit, kabut, awan ----------
KB={}
def langit(atas=(.05,.42,.80),teng=(.42,.80,.86),bawah=(.74,.90,.90),k=1.,mat_=(3,-4,6),sun=4.2,scol=(1,.90,.72)):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;t=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');q=N.new('ShaderNodeMapRange');q.inputs[1].default_value=-.25;q.inputs[2].default_value=.75;L.new(t.outputs['Generated'],s.inputs[0]);L.new(s.outputs[2],q.inputs[0]);L.new(q.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.20;e[0].color=(*bawah,1);e[1].position=.85;e[1].color=(*atas,1);m=e.new(.45);m.color=(*teng,1);B=N['Background'];L.new(r.outputs[0],B.inputs[0]);B.inputs[1].default_value=k;KB.update(c=tuple(.5*a+.5*b for a,b in zip(teng,bawah)),w=w,bg=B)
    KB['sun']=light('SUN',mat_,(0,0,0),sun,col=scol) if sun else None;return KB['sun']
def kabut(D_,maks=.75,c=None,z=None):KB.update(D=D_,maks=maks);c and KB.update(c=c)
def kabut_akhir():   # kabut jarak murah: dicampur di bahan, cuma untuk sinar kamera
    if 'D' not in KB:return
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith(('nk_','awan')):continue
        N,L=node(m);o=next((n for n in N if n.type=='OUTPUT_MATERIAL'),None)
        if not o or not o.inputs[0].links:continue
        src=o.inputs[0].links[0].from_socket;cd=N.new('ShaderNodeCameraData');a=N.new('ShaderNodeMath');a.operation='DIVIDE';a.inputs[1].default_value=-KB['D'];L.new(cd.outputs['View Distance'],a.inputs[0]);x=N.new('ShaderNodeMath');x.operation='EXPONENT';L.new(a.outputs[0],x.inputs[0]);y=N.new('ShaderNodeMath');y.operation='SUBTRACT';y.inputs[0].default_value=1;L.new(x.outputs[0],y.inputs[1]);z=N.new('ShaderNodeMath');z.operation='MULTIPLY';z.inputs[1].default_value=KB['maks'];L.new(y.outputs[0],z.inputs[0]);lp=N.new('ShaderNodeLightPath');q=N.new('ShaderNodeMath');q.operation='MULTIPLY';L.new(z.outputs[0],q.inputs[0]);L.new(lp.outputs['Is Camera Ray'],q.inputs[1]);em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*KB['c'],1);em.inputs[1].default_value=KB.get('ke',1.);KB.setdefault('em',[]).append(em);mx=N.new('ShaderNodeMixShader');L.new(q.outputs[0],mx.inputs[0]);L.new(src,mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE'
def awan(n,X,Y,Z,s=(14,30),sd=1,c=(1,.97,.93)):
    r=random.Random(sd);m=mat('awan',c,1,emit=.55);nosamp(m);R_=[]
    for k in range(3):
        a=Rakit();q=random.Random(k+sd)
        for i in range(9):u=(i-4)/4;a.bola((u*1.25+q.uniform(-.1,.1),q.uniform(-.25,.25),q.uniform(-.05,.22)*(1-abs(u))),(.50*(1-.45*abs(u))+q.uniform(0,.12),.42,.36*(1-.4*abs(u))),m,14,9)
        o=a.jadi('awan');o.location=(0,0,-9999);R_.append(o)
    L=[]
    for i in range(n):o=ganda(R_[i%3],(r.uniform(*X),r.uniform(*Y),r.uniform(*Z)),r.uniform(0,6.28),r.uniform(*s));o.visible_shadow=False;L.append(o)
    return L
# ---------- perangkap ----------
wl=lambda y:max(0,1-abs(y/HY_)**3.2)**.55   # lebar lantai menyempit di ujung
def titik(sd,y,u,b,t=0):   # sd=-1/1 sisi; u 0 engsel..1 bibir; b buka 0..1; t tebal ke luar
    h=HX_*wl(y);k=(.16+.84*wl(y*.985)**1.1);a=u*pi/2*.97;x=h*cs(a)**.62+5*k*sn(2*a);z=66*k*sn(a)**.92
    e=.012;a2=a+e;x2=h*max(0,cs(a2))**.62+5*k*sn(2*a2);z2=66*k*sn(a2)**.92;d=V((x2-x,0,z2-z));d=d.normalized() if d.length>1e-6 else V((0,0,1));n=V((d.z,0,-d.x));p=V((x-h,0,z))+n*t   # relatif engsel
    g=-b*1.42;c_,s_=cs(-g),sn(-g);q=V((p.x*c_+p.z*s_,0,-p.x*s_+p.z*c_));dd=V((d.x*c_+d.z*s_,0,-d.x*s_+d.z*c_));return V((sd*(q.x+h),y,q.z)),V((sd*dd.x,0,dd.z))
BK=(0,.2,.4,.6,.8,1.)
def bahan_dalam():
    if 'daunlt' in bpy.data.materials:return bpy.data.materials['daunlt']
    m=mat('daunlt',(.80,.07,.10),.34,coat=.35);N,L=node(m);B=bsdf(m);a=N.new('ShaderNodeAttribute');a.attribute_name='uu';r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.90,.085,.13,1);e[1].position=1;e[1].color=(.55,.78,.10,1)
    for p,c in((.35,(.86,.05,.12,1)),(.72,(.95,.16,.10,1)),(.90,(.98,.55,.10,1))):q=e.new(p);q.color=c
    L.new(a.outputs['Fac'],r.inputs[0]);tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.10;n.inputs['Detail'].default_value=3;L.new(tc.outputs['Object'],n.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.35;mr.inputs[2].default_value=.65;mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.15;L.new(n.outputs[0],mr.inputs[0]);v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=.55;L.new(tc.outputs['Object'],v.inputs['Vector']);mv=N.new('ShaderNodeMapRange');mv.inputs[1].default_value=.12;mv.inputs[2].default_value=.30;mv.inputs[3].default_value=1;mv.inputs[4].default_value=0;L.new(v.outputs['Distance'],mv.inputs[0])
    x=N.new('ShaderNodeVectorMath');x.operation='SCALE';L.new(r.outputs[0],x.inputs[0]);L.new(mr.outputs[0],x.inputs['Scale']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';fm=N.new('ShaderNodeMath');fm.operation='MULTIPLY';fm.inputs[1].default_value=.55;L.new(mv.outputs[0],fm.inputs[0]);L.new(fm.outputs[0],mx.inputs[0]);L.new(x.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1,.36,.40,1)
    pd=N.new('ShaderNodeMix');pd.data_type='RGBA';pd.inputs[0].default_value=0;pd.inputs[7].default_value=(1.,.10,.01,1);L.new(mx.outputs[2],pd.inputs[6]);L.new(pd.outputs[2],B.inputs['Base Color']);KB['pedas']=pd.inputs[0]
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.5;b.inputs['Distance'].default_value=.35;L.new(mv.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B.inputs['Normal']);return m
def perangkap(par=None,NY=64,NU=20,gigi=24,kunci=1,b0=1.):
    e=emp();e.parent=par;md=bahan_dalam();mo=mat('daunluar',(.20,.55,.07),.45,noise=.25,scale=.07,coat=.2);T=3.0;ys=[HY_*.9995*sn(pi/2*(-1+2*j/NY)) for j in range(NY+1)]
    def susun(b):
        V_=[]
        for lp in(0,1):
            for y in ys:
                h=HX_*wl(y);row=[]
                for u in range(NU,0,-1):row.append(titik(-1,y,u/NU,b,T*lp)[0])
                for i in range(9):x=-h+2*h*i/8;row.append(V((x,y,-T*lp*1.6-(4*lp*cs(x/HX_*1.5)))))
                for u in range(1,NU+1):row.append(titik(1,y,u/NU,b,T*lp)[0])
                V_+=row
        return V_
    W_=2*NU+9;n0=W_*(NY+1);fs=[];mi=[]
    for lp in(0,1):
        for j in range(NY):
            for i in range(W_-1):a=lp*n0+j*W_+i;f=(a,a+1,a+W_+1,a+W_);fs.append(f if lp==0 else f[::-1]);mi.append(lp)
    for j in range(NY):
        for i in(0,W_-1):a=j*W_+i;fs.append((a,a+W_,a+W_+n0,a+n0));mi.append(1)
    for j in(0,NY):
        for i in range(W_-1):a=j*W_+i;fs.append((a,a+1,a+1+n0,a+n0));mi.append(1)
    me=bpy.data.meshes.new('trap');me.from_pydata([tuple(v) for v in susun(b0)],[],fs);me.materials.append(md);me.materials.append(mo);me.polygons.foreach_set('material_index',mi);me.shade_smooth();at=me.attributes.new('uu','FLOAT','POINT')
    for k in range(len(me.vertices)):i=k%W_;at.data[k].value=(NU-i)/NU if i<NU else (i-NU-8)/NU if i>NU+8 else 0
    o=bpy.data.objects.new('trap',me);S.collection.objects.link(o);o.parent=e
    # gigi lengkung di bibir
    mg=mat('gigid',(.62,.88,.16),.35,coat=.5);N,L=node(mg);a=N.new('ShaderNodeAttribute');a.attribute_name='uj';r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.40,.75,.08,1);r.color_ramp.elements[1].color=(.95,.12,.16,1);q=r.color_ramp.elements.new(.55);q.color=(.85,.92,.25,1);L.new(a.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],bsdf(mg).inputs['Base Color'])
    NG,NR=9,10;G=[(sd,-.90*HY_+1.80*HY_*(i+(.25 if sd>0 else .75)-.0)/gigi) for sd in(-1,1) for i in range(gigi)]
    def gg(b):
        V_=[]
        for sd,y in G:
            p,d=titik(sd,y,1,b);k=.45+.55*wl(y);q0=titik(sd,y,1,b,T*.5)[0];inw=V((-sd,0,0)) if 0 else V((-sd*d.z,0,sd*d.x))
            Ln=30*k;c=q0-d*2.5
            for j in range(NG):
                w=j/(NG-1);cc=c+d*Ln*w+inw*(Ln*.20*w*w)+V((0,y/HY_*Ln*.12*w,0));rr=2.7*k*(1-w)**.8+.12;tg=(d+inw*.40*w).normalized();n1=V((0,1,0));n2=tg.cross(n1).normalized()
                V_+=[cc+n1*rr*cs(2*pi*i/NR)+n2*rr*sn(2*pi*i/NR) for i in range(NR)]
        return V_
    fs=[]
    for g in range(len(G)):
        for j in range(NG-1):fs+=[(g*NG*NR+j*NR+i,g*NG*NR+j*NR+(i+1)%NR,g*NG*NR+(j+1)*NR+(i+1)%NR,g*NG*NR+(j+1)*NR+i) for i in range(NR)]
        fs.append(tuple(g*NG*NR+(NG-1)*NR+i for i in range(NR)))
    og=ob('gigid',gg(b0),fs,mg,e);at=og.data.attributes.new('uj','FLOAT','POINT');[setattr(at.data[k],'value',(k//NR)%NG/(NG-1)) for k in range(len(at.data))]
    if kunci:
        for ob_,f in((o,susun),(og,gg)):
            ob_.shape_key_add(name='dasar')
            for b in BK:
                s=ob_.shape_key_add(name='b%d'%(b*10));s.data.foreach_set('co',[c for v in f(b) for c in v]);s.value=0
    def buka(b):
        b=max(-.02,min(1.06,b));i=min(len(BK)-2,max(0,int(b*5)));w=(b-BK[i])/(BK[i+1]-BK[i])
        for ob_ in(o,og):
            for j,q in enumerate(BK):K_=ob_.data.shape_keys.key_blocks['b%d'%(q*10)];K_.slider_min=-1;K_.slider_max=2;K_.value=(1-w) if j==i else w if j==i+1 else 0
    e_=dict(e=e,buka=buka,o=o,g=og);kunci and buka(b0);return e_
def bulu(x,y,h=11.,par=None,cond=.0,s=1.):   # bulu pemicu: pangkal gembung, batang lentur; goyang(a,arah)
    m=mat('bulum',(.62,.02,.20),.35,coat=.6);m2=mat('bulum2',(1.,.42,.12),.3,coat=.6,emit=.15);NG,NR=14,12;pr=[(.62,0),(.75,.03),(.66,.07),(.42,.10),(.34,.14),(.36,.18)]+[(.34*(1-u)**.7+.05,.18+.82*u) for u in np.linspace(.08,1,8)];NG=len(pr);o=None;Z=[z*h for _,z in pr]
    def vv(a,ar):
        vs=[]
        for r,z in pr:
            t=max(0,z-.10)/.9;an=a*t;c=V((ar[0]*sn(an*.6)*z*h,ar[1]*sn(an*.6)*z*h,z*h*cs(an*.5)));vs+=[c+V((r*s*cs(2*pi*i/NR),r*s*sn(2*pi*i/NR),0)) for i in range(NR)]
        return vs
    fs=[((j-1)*NR+i,(j-1)*NR+(i+1)%NR,j*NR+(i+1)%NR,j*NR+i) for j in range(1,NG) for i in range(NR)]+[tuple((NG-1)*NR+i for i in range(NR))];o=ob('bulu',vv(0,(1,0)),fs,m,par);o.data.materials.append(m2);o.location=(x,y,0)
    for p in o.data.polygons:
        if p.index//NR>=NG-6:p.material_index=1
    def goyang(a,ar=(1,0)):o.data.vertices.foreach_set('co',[c for v in vv(a,ar) for c in v]);o.data.update()
    o['x']=x;return o,goyang
BLX=[(-7.0,14),(7.2,-22),(7.0,44),(-7.2,-52)]   # letak bulu
def pagar(x,y,r=2.2,par=None,papan=1):
    a=Rakit();k=mat('pgk',(.98,.80,.10),.5);k2=mat('pgk2',(.92,.12,.08),.5);n=10
    for i in range(n):
        t=2*pi*i/n;t2=2*pi*(i+1)/n;p=V((r*cs(t),r*sn(t),0));q=V((r*cs(t2),r*sn(t2),0));a.tabung(p+V((0,0,.55)),.07,1.1,k if i%2 else k2,N=10);a.bola(p+V((0,0,1.14)),.11,k2 if i%2 else k,10,7);c=(p+q)/2
        for z in(.45,.88):a.kotak(c+V((0,0,z)),((q-p).length,.05,.10),k2 if i%2 else k,rz=math.atan2(q.y-p.y,q.x-p.x))
    return a.jadi('pagar',par,(x,y,0))
# ---------- rumah & benda kota ----------
WD=[(.98,.42,.30),(.12,.62,.60),(.99,.76,.16),(.90,.32,.55),(.45,.72,.24),(.98,.90,.78),(.55,.36,.78),(.99,.56,.18)];AT=[(.85,.20,.08),(.10,.38,.55),(.55,.12,.30),(.18,.50,.28),(.95,.50,.08)]
RML=[]
def pustaka():
    if RML:return RML
    kc=mat('kacar',(.25,.62,.72),.12,coat=.6);kn=mat('kusr',(.98,.95,.88),.6);pt=mat('pintr',(.45,.20,.08),.6);tr=mat('terr',(.90,.80,.66),.8);sl=mat('sengr',(.75,.78,.80),.4,metal=.4)
    for i in range(8):
        a=Rakit();w=mat('dnd%d'%i,WD[i],.75);t=mat('atp%d'%(i%5),AT[i%5],.6);W_=[4.6,5.2,4.2,5.0,4.6,5.6,4.4,5.0][i];D_=[5.,4.6,5.2,4.8,4.4,5.,5.4,4.8][i];lt=[1,2,1,1,2,1,2,1][i];H_=2.9*lt+.2;w2=mat('dnd%d'%((i+3)%8),WD[(i+3)%8],.75)
        a.kotak((0,0,.12),(W_+.7,D_+.9,.24),tr);a.kotak((0,0,H_/2+.2),(W_,D_,H_),w)
        if lt==2:a.kotak((0,0,3.1),(W_+.12,D_+.12,.16),kn);a.kotak((0,-D_/2-.55,3.12),(W_*.8,1.1,.14),kn);[a.tabung((x*W_*.38,-D_/2-1.0,3.62),.04,.9,w2,N=8) for x in(-1,-.6,-.2,.2,.6,1)];a.kotak((0,-D_/2-1.0,4.08),(W_*.8,.08,.08),w2)
        a.atap((0,0,H_+.2),W_,D_,1.7+.2*(i%3),t,w)
        a.kotak((-W_*.22,-D_/2-.02,1.25),(1.15,.12,2.2),kn);a.kotak((-W_*.22,-D_/2-.06,1.22),(.95,.12,2.05),pt);a.bola((-W_*.22+.35,-D_/2-.14,1.2),.06,mat('kngr',(.95,.70,.15),.3),8,6)
        for l in range(lt):
            for x in((.24,) if l==0 else(-.24,.24)):
                a.kotak((W_*x,-D_/2-.02,1.65+2.9*l),(1.45,.10,1.25),kn);a.kotak((W_*x,-D_/2-.05,1.65+2.9*l),(1.22,.10,1.02),kc);a.kotak((W_*x,-D_/2-.09,1.65+2.9*l),(.07,.06,1.02),kn);a.kotak((W_*x,-D_/2-.09,1.65+2.9*l),(1.22,.06,.07),kn)
                l==0 and a.kotak((W_*x,-D_/2-.30,.92),(1.4,.35,.22),w2)
            for s in(-1,1):a.kotak((s*(W_/2+.02),.3,1.65+2.9*l),(.10,1.5,1.2),kn);a.kotak((s*(W_/2+.05),.3,1.65+2.9*l),(.10,1.25,.98),kc)
        a.kotak((0,-D_/2-.7,2.62),(W_+.2,1.5,.08),t if i%2 else sl,rx=.28) if lt==1 else None
        if i%3==0:a.tabung((W_*.25,D_*.2,H_+2.3),.55,1.1,mat('torn',(.98,.55,.10),.4),N=18);a.bola((W_*.25,D_*.2,H_+2.85),(.55,.55,.22),mat('torn',(1,1,1)),18,8)
        o=a.jadi('rumah%d'%i,None,(0,0,-9999),.05);up();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me;o.hide_render=True;RML.append(o)
    return RML
def rumah_(i,loc,rz,s=1.,par=None):o=pustaka()[i%8];q=ganda(o,loc,rz,s,par);return q
JAL=3.6   # setengah lebar jalan utama
TT=[]
def kota(par=None,sd=3,y0=-84,y1=84,skip=lambda x,y:False,baris=(8.2,15.5,22.8,29.2),bendera=1):
    r=random.Random(sd);jl=mat('jalan',(.90,.66,.40),.85,noise=.08,scale=.6,bump=.2,bscale=3);a=Rakit();a.kotak((0,0,.03),(JAL*2,2*88,.10),jl);tp=mat('tepij',(.99,.96,.88),.8);[a.kotak((s*(JAL+.18),(-88+i*2.2),.09),(.34,2.0,.20),tp if i%2 else mat('tepij2',(.95,.42,.30),.8)) for s in(-1,1) for i in range(81)];[a.kotak((s*19,y,.035),(31,3.0,.09),jl) for s in(-1,1) for y in(-60,-30,0,30,60)];a.jadi('jalan',par)
    n=0
    for s in(-1,1):
        for k,x in enumerate(baris):
            y=y0+r.uniform(0,2)
            while y<y1:
                X=s*(x+r.uniform(-.4,.4));Y=y+3
                if abs(X)<HX_*wl(Y)-3.4 and not any(abs(Y-q)<4.4 for q in(-60,-30,0,30,60)) and not any((X-bx)**2+(Y-by)**2<95 for bx,by in BLX) and not skip(X,Y):
                    rumah_(r.randrange(8),(X,Y,0),-s*pi/2+(pi if k==1 or k==3 else 0)+r.uniform(-.06,.06),r.uniform(.88,1.08),par);n+=1
                y+=6.3+r.uniform(0,.8)
    if bendera:
        cl=[mat('bdr%d'%i,c,.7) for i,c in enumerate(((.95,.15,.12),(1,.95,.9),(1,.72,.08),(.10,.62,.55),(.90,.30,.60)))];a=Rakit();tl=mat('talib',(.25,.18,.14),.8)
        for j in range(-6,7):
            Y=j*13+3.;h0=5.3
            if any(abs(Y-by)<6 for _,by in BLX):continue
            for q in range(15):
                u0,u1=q/15,(q+1)/15;f=lambda u:V((-JAL-1.4+(2*JAL+2.8)*u,Y,h0-1.0*4*u*(1-u)));p,p2=f(u0),f(u1);a.kotak((p+p2)/2,((p2-p).length,.03,.03),tl,ry=-math.atan2(p2.z-p.z,p2.x-p.x));c=(p+p2)/2;a.tambah([c+V((-.21,0,0)),c+V((.21,0,0)),c+V((0,0,-.55))],[(0,1,2)],cl[(q+j)%5])
            for s in(-1,1):a.tabung((s*(JAL+1.4),Y,2.65),.06,5.3,tl,N=8)
        a.jadi('bendera',par)
    pohonpot(par,r);print('LOG rumah',n);return n
def pohonpot(par,r,n=26,X=None):
    a=[Rakit() for _ in range(3)];p=mat('potp',(.90,.38,.20),.7);bt=mat('btgp',(.50,.28,.12),.8);dn=[mat('dnp%d'%i,c,.7,noise=.15,scale=2) for i,c in enumerate(((.10,.55,.14),(.42,.72,.12),(.06,.45,.30)))]
    for i,q in enumerate(a):
        q.putar((0,0,0),[(.42,0),(.62,.62),(.70,.62),(.70,.78),(.55,.78)],p);q.tabung((0,0,1.4),.10,1.6,bt,.07)
        if i==1:[q.bola((.55*cs(k*1.26),.55*sn(k*1.26),2.2-.1*(k%2)),(.62,.22,.10) if 0 else (.55,.40,.16),dn[i],12,7) for k in range(5)];[q.bola((.16*cs(k*2.1),.16*sn(k*2.1),2.0),.13,mat('buahp',(1,.55,.08),.4),8,6) for k in range(3)]
        else:[q.bola(c,rr,dn[i],14,9) for c,rr in(((0,0,2.5),.72),((.42,.1,2.15),.5),((-.42,-.05,2.2),.52),((0,-.35,2.15),.45))]
    L=[q.jadi('phn%d'%i,None,(0,0,-9999)) for i,q in enumerate(a)]
    for i in range(n):
        s=1 if i%2 else -1;y=-80+i*6.3
        if any(s*bx>0 and abs(y-by)<10 for bx,by in BLX):continue
        ganda(L[i%3],(s*(JAL+1.0+r.uniform(0,.3)),y+r.uniform(-1,1),.02),r.uniform(0,6),r.uniform(.8,1.15),par)
def warung(loc,rz,nama='WARUNG',par=None,c=0):
    a=Rakit();w=mat('wrw%d'%c,[(.10,.60,.55),(.98,.42,.30),(.55,.36,.78)][c],.7);k=mat('wrk',(.62,.32,.12),.7);p=mat('wrp',(1,.96,.86),.7);a.kotak((0,1.2,1.3),(3.6,.12,2.6),w);[a.kotak((s*1.75,.4,1.3),(.12,1.7,2.6),w) for s in(-1,1)];a.kotak((0,-.55,.55),(3.6,.7,1.1),k);a.kotak((0,-.60,1.13),(3.8,.9,.08),p)
    for i in range(9):a.kotak((-1.68+.42*i,-.75,2.72),(.42,1.7,.06),mat('trp1',(.95,.15,.12),.8) if i%2 else mat('trp2',(1,.96,.90),.8),rx=.22)
    a.kotak((0,.4,2.72),(3.8,1.9,.08),k);cl=[(.95,.2,.15),(1,.75,.1),(.15,.65,.35),(.55,.3,.8),(1,.5,.15)]
    for z in(1.35,1.85):
        a.kotak((0,1.05,z),(3.3,.3,.05),k);[a.tabung((-1.5+.25*i,1.02,z+.20),.08,.32,mat('isw%d'%((i+int(z*4))%5),cl[(i+int(z*4))%5],.35,coat=.4),N=10) for i in range(13)]
    [a.tabung((-1.4+.42*i,-.62,1.32),.11,.30,mat('isw%d'%(i%5),cl[i%5],.3,coat=.5),N=14) for i in range(3)]
    a.kotak((0,-1.32,3.10),(2.9,.10,.62),mat('ppnw',(1,.78,.10),.5));o=a.jadi('warung',par,loc,.02);o.rotation_euler=(0,0,rz);t=teks(nama,(0,-1.385,3.10),.42,mat('ppt',(.75,.08,.08),.6),(pi/2,0,0),o);return o
def gerobak(par=None,loc=(0,0,0),rz=0,isi=1,gg=1):   # gerobak bakso; panci di z 1.25
    a=Rakit();b=mat('gbb',(.98,.36,.14),.4,coat=.5);k=mat('gbk',(1,.95,.85),.6);kc=mat('gkc',(.75,.95,1),.05,coat=1);bsdf(kc).inputs['Alpha'].default_value=.16;st=mat('stlg',(.80,.82,.84),.22,metal=.9);h=mat('hitg',(.05,.05,.06),.5);a.kotak((0,0,.80),(1.9,.85,.62),b);a.kotak((0,0,1.13),(2.05,.98,.07),k);a.kotak((-.45,.05,1.55),(.95,.72,.78),kc);[a.kotak((-.45+x*.48,.05+y*.36,1.55),(.05,.05,.80),k) for x in(-1,1) for y in(-1,1)];a.kotak((-.45,.05,1.97),(1.05,.82,.06),k);[a.tabung((x,y,1.85),.035,1.5,k,N=8) for x in(-.98,.98) for y in(-.45,.45)]
    for i in range(8):a.kotak((-1.05+.30*i,0,2.64),(.30,1.35,.05),mat('trp1',(.95,.15,.12),.8) if i%2 else mat('trp2',(1,.96,.90),.8))
    [a.putar((s*.55,y,.42),[(.36,-.05),(.42,-.05),(.42,.05),(.36,.05)],h,24,(pi/2,0,0)) for s in(-1,1) for y in(-.5,.5)];[a.putar((s*.55,y,.42),[(.30,-.03),(.36,-.03),(.36,.03),(.30,.03)],k,20,(pi/2,0,0)) for s in(-1,1) for y in(-.5,.5)];[a.kotak((1.3,y,.98),(.75,.06,.06),k) for y in(-.35,.35) if gg]
    a.putar((.52,.0,1.16),[(.30,0),(.33,.05),(.33,.34),(.36,.36),(.36,.40),(.31,.40),(.30,.30),(.02,.29)],st,28);kb=mat('kuahb',(.90,.62,.28),.12,coat=1);a.tabung((.52,0,1.48),.30,.02,kb,N=28);[a.bola((.52+.17*cs(i*1.05),.17*sn(i*1.05),1.50),.06,mat('bksm',(.62,.44,.32),.6),12,8) for i in range(6)];[a.bola((-.80+.14*(i%6),-.10+.16*(i//6),1.22),.055,mat('bksm',(1,1,1)),10,7) for i in range(12)];[a.tabung((-.15,-.32+.0*i,1.20+.05*i),.12,.045,mat('mkk',(1,.98,.94),.25,coat=.8),r2=.14,N=18) for i in range(4)]
    o=a.jadi('gerobak',par,loc,.012);o.rotation_euler=(0,0,rz);teks('BAKSO',(-.0,-.435,.82),.42,mat('gbt',(1,.93,.35),.5),(pi/2,0,0),o);return o
def jemuran(p,q,n=6,sd=1,par=None):   # tali jemuran penuh baju; kembalikan fungsi kibar(t)
    r=random.Random(sd);p,q=V(p),V(q);cl=[(.95,.2,.2),(1,.8,.15),(.15,.68,.45),(.98,.5,.15),(.7,.35,.8),(1,.97,.92)];d=(q-p);ax=math.atan2(d.y,d.x);tl=mat('talib',(.25,.18,.14),.8);a=Rakit();a.kotak((p+q)/2,(d.length,.025,.025),tl,rz=ax);[a.tabung(V((w.x,w.y,w.z/2)),.05,w.z,tl,N=8) for w in(p,q)];a.jadi('tali',par);L=[]
    for i in range(n):
        u=(i+.5)/n;W_=d.length/n*.78;H_=r.uniform(.7,1.0);k=r.randrange(3);P=[]
        sh=[(-.5,0),(.5,0),(.5,-1),(-.5,-1)] if k==0 else [(-.30,0),(.30,0),(.62,-.16),(.52,-.40),(.32,-.30),(.32,-1),(-.32,-1),(-.32,-.30),(-.52,-.40),(-.62,-.16)] if k==1 else [(-.38,0),(.38,0),(.42,-1),(.08,-1),(0,-.38),(-.08,-1),(-.42,-1)]
        e=emp(p.lerp(q,u),ax);e.parent=par;m=mat('bju%d'%(i%6),cl[(i+sd)%6],.9);import mathutils.geometry as mg
        vs=[V((x*W_,0,z*H_)) for x,z in sh];tri=mg.tessellate_polygon([vs]);o=ob('baju',vs,[tuple(t) for t in tri],m,e,False);L.append((e,r.uniform(0,6)))
    def kibar(t,k=1.):
        for e,f in L:e.rotation_euler.x=k*(.22*sn(t*5+f)+.10*sn(t*8.3+f))
    kibar(0);kibar.L=L;return kibar
def sirine(loc,par=None):   # tiang corong + lampu merah berputar
    a=Rakit();k=mat('srk',(.98,.80,.10),.45);k2=mat('srk2',(.92,.12,.08),.45);[a.tabung((0,0,.35+.7*i),.10,.7,k if i%2 else k2,N=12) for i in range(7)];o=a.jadi('tiangs',par,loc);c=Rakit();ab=mat('crg',(.92,.94,.95),.4)
    for i in range(4):w=i*pi/2+.4;c.putar((.35*cs(w),.35*sn(w),4.6),[(.07,0),(.10,.18),(.20,.42),(.34,.62),(.36,.62)],ab,20,(0,pi/2,w))
    c.jadi('corong',o);l=bub('lmp',[(.16,4.95),(.17,5.10),(.13,5.25),(.01,5.32)],mat('nk_srn',(1,.05,.03),.2,emit=1.),o);L=light('SPOT',(0,0,5.12),(0,0,0),0,.1,(1,.10,.05));L.parent=o;L.location=(0,0,5.12);L.data.spot_size=1.2
    def nyala(t,on=1):bsdf(bpy.data.materials['nk_srn']).inputs['Emission Strength'].default_value=(4+14*max(0,sn(t*14))) if on else .3;L.data.energy=9000*on;L.rotation_euler=(1.35,0,t*9);o.rotation_euler=(.02*sn(t*70)*on,0,0)
    return o,nyala
def warga_mini(n,tempat,sd=5,s=1.,par=None):   # orang kecil sederhana buat gambar jauh; loncat(t)
    r=random.Random(sd);kl=mat('klm',(.88,.60,.42),.6);rb=mat('rbm',(.05,.035,.03),.6);cl=[(.95,.2,.2),(1,.78,.12),(.12,.62,.42),(.98,.5,.15),(.75,.35,.8),(1,.97,.92),(.95,.4,.6)];B=[]
    for i,c in enumerate(cl):
        a=Rakit();m=mat('bjm%d'%i,c,.7);d=mat('clm%d'%(i%3),[(.15,.18,.32),(.40,.24,.14),(.18,.30,.24)][i%3],.8);[a.tabung((x*.12,0,.38),.10,.76,d,N=10) for x in(-1,1)];a.putar((0,0,.72),[(.20,0),(.27,.12),(.24,.45),(.12,.62)],m,14);[a.tabung((x*.30,0,1.30),.07,.55,kl if x>0 else m,rot=(0,x*2.6,0),N=8) for x in(-1,1)];a.bola((0,0,1.60),(.24,.24,.26),kl,14,10);a.bola((0,.04,1.68),(.255,.25,.22),rb if i%3 else m,14,10);[a.bola((x*.085,-.205,1.62),(.055,.04,.07),mat('mtw',(1,1,1),.2),10,7) for x in(-1,1)];[a.bola((x*.080,-.240,1.62),(.028,.02,.038),rb,8,6) for x in(-1,1)];o=a.jadi('mini%d'%i,None,(0,0,-9999));B.append(o)
    L=[]
    for i in range(n):p=V(tempat(i,r));L.append((ganda(B[r.randrange(7)],p,r.uniform(0,6.28),s,par),p,r.uniform(0,6.28),r.uniform(.7,1.3)))
    def loncat(t,k=1.):
        for o,p,f,v in L:o.location=p+V((0,0,.35*s*k*abs(sn(t*8*v+f))));o.rotation_euler.y=.12*k*sn(t*8*v+f)
    loncat.L=L;return loncat
def tangkai(par=None,z1=-240):   # batang & daun dasar, dilihat dari luar
    m=mat('btgt',(.16,.46,.08),.55,noise=.3,scale=.05,bump=.5,bscale=.4);m2=mat('btgt2',(.36,.66,.10),.5);vs=[];fs=[];N=36;J=30
    for j in range(J+1):
        u=j/J;z=-5+(z1+5)*u;c=V((0,-20*sn(u*2.2)+60*u*u,z));r=(9+9*abs(u-.25)**1.1*1.6+20*max(0,u-.75)**1.4*4);r=max(r,26*(1-u*9)) if u<.11 else r
        for i in range(N):a=2*pi*i/N;q=1+.10*sn(a*7)+.9*max(0,abs(cs(a))-.86)*4*(.3+sn(min(1,u*1.3)*pi));vs.append(c+V((r*q*cs(a),r*.8*sn(a)*(1+.08*sn(a*7)),0)))
        if j:fs+=[((j-1)*N+i,j*N+i,j*N+(i+1)%N,(j-1)*N+(i+1)%N) for i in range(N)]
    o=ob('tangkai',vs,fs,m,par);r=random.Random(4);c=lambda u:V((0,-20*sn(u*2.2)+60*u*u,-5+(z1+5)*u))
    a=Rakit()   # sulur melilit
    for s in range(3):
        L=[]
        for i in range(90):u=i/89;w=u*11+s*2.1;rr=13+12*abs(u-.25)+20*max(0,u-.75);L.append(c(u)+V((rr*cs(w),rr*.85*sn(w),0)))
        for p,q in zip(L,L[1:]):d=(q-p);a.tabung((p+q)/2,1.1,d.length*1.15,m2,N=7,rot=tuple(d.to_track_quat('Z','Y').to_euler()))
        for i in range(4,86,6):p=L[i];a.bola(p*1.0+(p-c(i/89)).normalized()*3,(3.2,3.2,1.2),m2,10,6)
    a.jadi('sulur',par);return o
def dataran(z=-240,R_=1500):   # bumi di bawah: sawah, hutan, laut, gunung
    m=mat('bumi',(.28,.60,.16),.9);N,L=node(m);g=N.new('ShaderNodeNewGeometry');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=.016;L.new(g.outputs['Position'],v.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].color=(.22,.58,.12,1);e[1].position=.8;e[1].color=(.12,.42,.16,1)
    for p,c in((.2,(.48,.72,.16,1)),(.4,(.78,.78,.22,1)),(.6,(.16,.50,.22,1))):q=e.new(p);q.color=c
    s=N.new('ShaderNodeSeparateColor');L.new(v.outputs['Color'],s.inputs[0]);L.new(s.outputs[0],r.inputs[0]);L.new(r.outputs[0],bsdf(m).inputs['Base Color']);box('bumi',(0,0,z-1),(2*R_*2,2*R_*2,2),m,0);box('laut',(900,1500,z+.6),(1900,1700,1),mat('laut',(.02,.48,.62),.12,coat=.6),0)
    gn=mat('gunung',(.22,.42,.42),.9);gs=mat('gunung2',(.98,.97,.95),.9)
    for x,y,h,q in((-620,1100,420,420),(-150,1350,560,480),(520,1200,330,330),(-1100,700,380,420),(1000,600,300,320)):bub('gng',[(q,0),(q*.62,h*.28),(q*.30,h*.66),(q*.10,h*.95),(q*.05,h),(.1,h*.96)],gn,None,40).location=(x,y,z)
    r=random.Random(3);a=Rakit();c=[mat('htn%d'%i,c,.9) for i,c in enumerate(((.08,.42,.10),(.20,.56,.12),(.05,.34,.18)))]
    for i in range(420):
        t=r.uniform(0,6.28);d=r.uniform(40,520);q=r.uniform(6,13);a.bola((d*cs(t),d*sn(t)+60,z+q*.5),(q,q,q*.9),c[i%3],9,6)
    a.jadi('hutan')
