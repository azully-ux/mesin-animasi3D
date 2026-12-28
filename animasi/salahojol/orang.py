"""Pemain: kepala asli diratakan, lalu gambar muka ditempel melengkung mengikuti kepala"""
import bmesh
MK=RD+'muka/'
#        berkas   tinggi gambar (m), titik tengah (dx,dz) dari antara mata
MUKA={1:('m1.png',.160,(0,-.024)),2:('m2.png',.150,(0,-.026)),3:('m3.png',.150,(.0,-.024)),4:('m4.png',.150,(-.002,-.022)),5:('m5.png',.124,(0,-.026))}
def polos(h):   # tekstur kulit diganti satu warna, supaya sambungan ke muka datar tidak kelihatan
    m=h.body.data.materials[0];N=m.node_tree.nodes;L=m.node_tree.links
    for n in list(N):
        if n.type=='TEX_IMAGE' and 'skin' in n.image.filepath:
            r=N.new('ShaderNodeRGB');r.outputs[0].default_value=(.66,.47,.36,1)
            for l in list(n.outputs[0].links):L.new(r.outputs[0],l.to_socket)
    return m
def tempel(h,k,k2=None,sk=1.):
    """k: nomor muka; k2: muka kedua (h.ganti(0/1)); mengembalikan benda muka"""
    from mathutils.bvhtree import BVHTree
    m0=polos(h);hp=h.headP;e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;C=V((0,float(hp[:,1].mean())+.012,e.z-.012));B=base()['F']['body'];T=BVHTree.FromPolygons([tuple(p) for p in h.P],[[i for i,_ in f] for f in B])
    dr=lambda a,b:V((sn(a)*cs(b),-cs(a)*cs(b),sn(b)))
    def kena(a,b):
        q=T.ray_cast(C+dr(a,b)*.4,-dr(a,b));return (q[0]-C).length if q[0] else None
    A=[];R_=[];W_=[]
    for a in np.linspace(-1.30,1.30,41):
        for b in np.linspace(-.98,.80,37):
            r=kena(a,b)
            if r is None:continue
            x=r*sn(a);z=r*sn(b)+C.z-e.z   # mata, hidung, mulut tidak dipakai mengukur
            hd=abs(x)<.034+.012*(z<-.02) and -.092<z<.022;mt=.012<abs(x)<.056 and -.026<z<.024
            A.append((a,b));R_.append(r);W_.append(.02 if hd or mt else 1.)
    A=np.array(A);R_=np.array(R_);W_=np.array(W_);F_=lambda a,b:np.stack([a**(2*i)*b**j for i in range(3) for j in range(5-i)],-1)
    co=np.linalg.lstsq(F_(A[:,0],A[:,1])*W_[:,None],(R_)*W_,rcond=None)[0];rh=lambda a,b:float(F_(np.array(a),np.array(b))@co)
    AX,BA,BB=1.04,.74,-1.02   # batas oval muka
    ov=lambda a,b:(a/AX)**2+(b/(BA if b>0 else -BB))**2;sud=lambda p:(math.atan2((p-C).x,-(p-C).y),math.asin(max(-1,min(1,(p-C).z/(p-C).length))))
    for o in list(h.o.children):
        if any(q in o.name for q in('mata','gigi','lidah','bulum','alis','bulu')) and o.name.startswith(h.name):bpy.data.objects.remove(o)
    h.br=[];h.sm=None;me=h.body.data
    if me.shape_keys:h.body.shape_key_clear()
    # mata, hidung, mulut 3D dibuang semua; lubangnya diisi cincin-cincin halus yang menyatu dengan kepala
    bm=bmesh.new();bm.from_mesh(me);hd=lambda v:(v.co-C).length<.21 and (v.co-C).y<.045 and abs(v.co.x)<.075+.03*((v.co-C).y<-.02)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if hd(v) and ov(*sud(v.co))<1],context='VERTS')
    lih=set();K=[]   # sisa rongga mulut/mata yang lepas ikut dibuang
    for v in bm.verts:
        if v in lih:continue
        st=[v];lih.add(v);g=[]
        while st:
            q=st.pop();g.append(q)
            for ed in q.link_edges:
                w=ed.other_vert(q)
                if w not in lih:lih.add(w);st.append(w)
        K.append(g)
    for g in K:
        if len(g)<900 and all((v.co-C).length<.16 for v in g):bmesh.ops.delete(bm,geom=g,context='VERTS')
    te=[ed for ed in bm.edges if ed.is_boundary and all((v.co-C).length<.17 and (v.co-C).y<.05 for v in ed.verts)];nb={}
    for ed in te:
        for v in ed.verts:nb.setdefault(v,[]).append(ed.other_vert(v))
    LP=[];sd=set()
    for v0 in nb:
        if v0 in sd:continue
        L_=[v0];sd.add(v0);v=v0
        while True:
            n=[w for w in nb[v] if w not in sd]
            if not n:break
            v=n[0];sd.add(v);L_.append(v)
        LP.append(L_)
    LP=max(LP,key=len);A0=[sud(v.co) for v in LP];n=len(LP)
    if sum(x0*y1-x1*y0 for (x0,y0),(x1,y1) in zip(A0,A0[1:]+A0[:1]))<0:LP=LP[::-1];A0=A0[::-1]
    dv=np.array([(v.co-C).length-rh(*q) for v,q in zip(LP,A0)]);print('LOG muka',h.name,'tepi',n,'beda mm',round(1000*abs(dv).max(),1));dl_=bm.verts.layers.deform.active;gi=h.body.vertex_groups['head'].index
    for _ in range(3):   # tepi dihaluskan dikit
        dv=.5*dv+.25*(np.roll(dv,1)+np.roll(dv,-1))
    for v,q,d in zip(LP,A0,dv):v.co=C+dr(*q)*(rh(*q)+float(d))
    NR=16;pv=LP;co_=np.mean(A0,0);baru=[]
    for i in range(1,NR+1):
        u_=1-i/NR
        if i<NR:
            rg=[]
            for q,d in zip(A0,dv):
                f=math.atan2(q[1]-co_[1],q[0]-co_[0]);x_=co_[0]+(q[0]-co_[0])*u_;y_=co_[1]+(q[1]-co_[1])*u_;v=bm.verts.new(C+dr(x_,y_)*(rh(x_,y_)+float(d)*ez((u_-.45)/.55)));v[dl_][gi]=1.;rg.append(v)
            for j in range(n):baru.append(bm.faces.new((pv[j],pv[(j+1)%n],rg[(j+1)%n],rg[j])))
            pv=rg
        else:
            v=bm.verts.new(C+dr(*co_)*rh(*co_));v[dl_][gi]=1.;[baru.append(bm.faces.new((pv[j],pv[(j+1)%n],v))) for j in range(n)]
    for f in baru:f.smooth=True
    # kulit di sekitar tepi ikut dirapikan supaya tidak ada lekuk
    dk=[v for v in bm.verts if (v.co-C).length<.2 and (v.co-C).y<.0 and .92<ov(*sud(v.co))<1.45 and (v.co-C).z>-.13]
    for _ in range(10):bmesh.ops.smooth_vert(bm,verts=dk,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(me);bm.free();o=h.body
    m=m0;N=m.node_tree.nodes;L=m.node_tree.links;P=bsdf(m);asal=P.inputs['Base Color'].links[0].from_socket;h.campur=None;rr=.098
    def lapis(k,nm,asal):
        f,t,(dx,dz)=MUKA[k];im=bpy.data.images.load(MK+f,check_existing=True);t*=sk;l=t*im.size[0]/im.size[1];uv=me.uv_layers.new(name=nm,do_init=False).data;vc=me.vertices
        for p in me.polygons:
            dp=all((vc[i].co-C).length<.2 and vc[i].co.y<C.y-.012 for i in p.vertices)
            for li,vi in zip(p.loop_indices,p.vertices):
                if dp:a,b=sud(vc[vi].co);uv[li].uv=((a*rr-dx)/l+.5,(b*rr+C.z-e.z-dz)/t+.5)
                else:uv[li].uv=(-9,-9)
        x=N.new('ShaderNodeTexImage');x.image=im;x.extension='CLIP';u=N.new('ShaderNodeUVMap');u.uv_map=nm;L.new(u.outputs[0],x.inputs[0]);w=N.new('ShaderNodeMix');w.data_type='RGBA';L.new(x.outputs[1],w.inputs[0]);L.new(asal,w.inputs[6]);L.new(x.outputs[0],w.inputs[7]);return w.outputs[2]
    a1=lapis(k,'m1',asal)
    if k2:x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(a1,x.inputs[6]);L.new(lapis(k2,'m2',asal),x.inputs[7]);x.inputs[0].default_value=0;h.campur=x;a1=x.outputs[2]
    L.new(a1,P.inputs['Base Color']);h.ganti=lambda v:setattr(h.campur.inputs[0],'default_value',float(v));return o
RBT=('ramb','rmb','duri','helai')
def cangkang(cy,z0,rx,ry,h_,buka=.92):   # helm separuh muka: verts, faces ; (0,cy,z0)=tengah kepala setinggi dahi
    vs=[];fs=[];N=64;J=18
    for j in range(J+1):
        for i in range(N):
            a=2*pi*i/N;d=min(1,max(0,(abs(((a+pi/2+pi)%(2*pi))-pi)-buka)/.42));d=d*d*(3-2*d);bw=.012-(.125*d);  # depan berhenti di dahi, samping & belakang turun
            v=j/J;zt=bw+(h_-bw)*sn(v*pi/2);k=cs(v*pi/2)**.72 if j<J else .0;q=max(0,-zt)/.125;k*=1-.07*q
            vs.append(V((rx*k*cs(a),cy+ry*k*sn(a),z0+zt)))
        if j:
            for i in range(N):p=(j-1)*N+i;w=(j-1)*N+(i+1)%N;fs.append((p,w,w+N,p+N))
    return vs,fs
def helm_(h,col,pita=(.93,.93,.90),sembunyi=1):
    z0=h.eyeC[0].z+.040;q=h.headP[(np.abs(h.headP[:,2]-z0)<.02)];y0,y1=q[:,1].min(),q[:,1].max();rx=np.abs(q[:,0]).max()+.030;ry=(y1-y0)/2+.028;cy=(y0+y1)/2;hh=h.top-z0+.036
    if sembunyi:[setattr(o,'hide_render',True) for o in h.o.children if any(q in o.name for q in RBT)]
    L=bikinhelm(col,pita,cy,z0,rx,ry,hh,lambda n,v,f,m:h.headobj(n,v,f,m,1));h.helm=L;return L
def bikinhelm(col,pita,cy,z0,rx,ry,hh,buat):
    nm='hlm%02d%02d%02d'%tuple(int(c*99) for c in col);m=mat(nm,col,.22,coat=1);hk=mat('hlmk',(.02,.02,.022),.5);A=[];v,f=cangkang(cy,z0,rx,ry,hh);o=buat('helm',v,f,m);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.014;d.offset=-1;A.append(o)
    N=64;vs=[];fs=[]
    for i in range(N):   # karet tepi
        p=v[i];n=(p-V((0,cy,p.z))).normalized()
        for k in range(6):a=2*pi*k/6;vs.append(p+n*(.0065*cs(a)-.006)+V((0,0,.0065*sn(a))))
        for k in range(6):fs.append((6*i+k,6*i+(k+1)%6,6*((i+1)%N)+(k+1)%6,6*((i+1)%N)+k))
    A.append(buat('karet',vs,fs,hk));vs=[];fs=[];J=20
    for j in range(2*J+1):   # pita putih dari dahi ke belakang, menempel di cangkang
        v=j/J if j<=J else 2-j/J;s1=-1 if j<=J else 1;v=.10+.9*v if s1<0 else .25+.75*v;v=min(v,.9999);zt=.012+(hh-.012)*sn(v*pi/2) if s1<0 else -.113+(hh+.113)*sn(v*pi/2);k=cs(v*pi/2)**.72*(1-.07*max(0,-zt)/.125);n=V((0,s1*cs(v*pi/2),sn(v*pi/2)))*.0012
        for s in(-1,1):vs.append(V((s*.020,cy+s1*ry*math.sqrt(max(0,k*k-(.020/rx)**2)),z0+zt))+n)
        if j:fs.append((2*j-2,2*j-1,2*j+1,2*j))
    A.append(buat('pita',vs,fs,mat('pth%d'%int(1000*sum(pita)),pita,.3,coat=.6)));vs=[];fs=[]
    for i in range(21):   # pet kecil
        a=-pi/2+(i/20-.5)*1.9;k=cs((i/20-.5)*pi)
        for r_,dz in((1.0,.022),(1.0,.016),(1+.26*k,.012),(1+.26*k,.018)):vs.append(V((rx*r_*cs(a),cy+ry*r_*sn(a),z0+dz)))
        if i:p=4*i-4;w=4*i;fs+=[(p,w,w+3,p+3),(p+1,p+2,w+2,w+1),(p+3,w+3,w+2,p+2)]
    A.append(buat('pet',vs,fs,hk));return A
def helmlepas(col,pita=(.93,.93,.90)):   # helm dibawa di tangan; asal = tengah bukaan bawah
    e=emp();bikinhelm(col,pita,0,.0,.108,.128,.112,lambda n,v,f,m:(lambda o:(o.modifiers.new('D','SUBSURF'),o)[1])(ob(n,v,f,m,e)));box('busa',(0,.01,-.02),(.15,.17,.05),mat('hlmb',(.05,.05,.055),.95),.02,par=e);MV.append(e);return e
def pria(nm,X,w,tua,kulit,ramb,baju,atas,cel,wr=(.2,.17,.15),pj=1,abu=0,spt=(.5,.5,.5)):
    X=X+[('macrodetails/asian-male-young',-tua),('macrodetails/asian-male-old',tua),('neck/neck-double-decr',.6)];Tokoh.cv=.90;Tokoh.lgn=1.05
    h=Tokoh(nm,skin=KL_,shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=True,extra=X,weight=w);buang(h,'baju','celana','bulu');h.cm0=h.nk0=0;h.u=0;dasar(h,'young_lightskinned_male_diffuse3',kulit)
    ramb and pakai(h,'ramb',f'hair/{ramb}/{ramb}',helai_(nm+'_ramb',f'hair/{ramb}/{ramb}_diffuse.png',wr,.5,abu=abu),sub=1)
    b=f'clothes/{baju}/{baju}';o,dl=pakai(h,'baju',b,bajuuv(nm+'_baju',b,(atas,*((-9.,9.) if baju=='male_casualsuit02' else (.10,.75))),(cel,.03,.45),.5),sub=1);h.shirt=o;istirahat(o,h.H['upperleg01.L'].z-.12);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y)
    o,dl=pakai(h,'sepatu','clothes/shoes01/shoes01',kain_(nm+'_spt','clothes/shoes01/shoes01',spt,rough=.5,sheen=0),sub=1);buangtubuh(h,dl);HM.append(h);return h
def tulisbaju(h,s,z,y0,sz,m,blk=0,dx=0):   # tulisan di dada / punggung, menempel ke tulang dada
    from mathutils.bvhtree import BVHTree
    v=h.shirt.data;T=BVHTree.FromPolygons([q.co.copy() for q in v.vertices],[tuple(p.vertices) for p in v.polygons]);t=teks(s,(0,0,0),sz,m,(pi/2,0,pi if blk else 0));t.data.extrude=.0;t.data.resolution_u=3;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(t.evaluated_get(dg));bm=bmesh.new();bm.from_mesh(me);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=2);bm.to_mesh(me);bm.free();s_=1 if blk else -1;P=[]
    for q in me.vertices:
        x=q.co.x*(-1 if blk else 1)+dx;zz=z+q.co.y;r=T.ray_cast(V((x,s_*.6,zz)),V((0,-s_,0)))[0];P.append((r.x,r.y+s_*.0025,r.z) if r else (x,y0,zz))
    o=h.mesh('tls'+str(blk),np.array(P),[[(i,-1) for i in p.vertices] for p in me.polygons],m,W={'spine02':np.ones(len(P))*.6,'spine01':np.ones(len(P))*.4},sub=0);bpy.data.objects.remove(t);return o
HJ1=(.035,.30,.085);HJ2=(.02,.52,.12)   # hijau jaket lama, hijau ojol
def mc(helm=0):
    h=kamu();tempel(h,4);o,dl=pakai(h,'sepatu','clothes/shoes04/shoes04',kain_('mc_spt','clothes/shoes04/shoes04',(.95,.95,.95),rough=.5,sheen=0),sub=1);buangtubuh(h,dl,lambda p:p.z>.14);h.sol=max(0,-min(v.co.z for v in o.data.vertices))
    if helm:helm_(h,HMC)
    return h
HMC=(.80,.05,.035)
def bapak(helm=1,baru=0,kaget=0):
    h=pria('bpk',[('head/head-rectangular',.3)],.45,.5,(.62,.45,.345),'short04','male_casualsuit02',HJ2 if baru else HJ1,(.045,.045,.055),abu=.35);tempel(h,1,2 if kaget else None);jaket(h,baru)
    if helm:helm_(h,HJ2 if baru else (.05,.05,.06),(.93,.93,.90) if baru else (.10,.30,.12))
    return h
def jaket(h,baru):
    from mathutils.bvhtree import BVHTree
    v_=h.shirt.data;T=BVHTree.FromPolygons([q.co.copy() for q in v_.vertices],[tuple(p.vertices) for p in v_.polygons]);nk=h.H['neck01'].z;hp=h.H['upperleg01.L'].z;P=[];fs=[];M_=24   # ritsleting
    for j in range(M_+1):
        z=nk-.035-(nk-.035-hp-.02)*j/M_
        for x in(-.007,0,.007):r=T.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];P.append((x,(r.y if r else P[-3][1] if len(P)>2 else -.12)-(.0045 if x==0 else .0015),z))
        if j:fs+=[(3*j-3,3*j-2,3*j+1,3*j),(3*j-2,3*j-1,3*j+2,3*j+1)]
    P=np.array(P);W={b:np.zeros(len(P)) for b in('spine01','spine02','spine03','spine04','spine05')};zb={b:(h.H[b].z+h.TL[b].z)/2 for b in W}
    for i,p in enumerate(P):
        q=sorted(W,key=lambda b:abs(zb[b]-p[2]))[:2];d=[abs(zb[b]-p[2])+1e-4 for b in q];W[q[0]][i]=d[1]/sum(d);W[q[1]][i]=d[0]/sum(d)
    h.mesh('slt',P,[[(i,-1) for i in f] for f in fs],mat('sltm',(.03,.035,.03),.35,metal=.5),W=W,sub=0)
    if baru:p=mat('tlp',(.95,.95,.92),.5,emit=.15);nk=h.H['neck01'].z;tulisbaju(h,'OJOL',nk-.15,-.15,.052,p,0,.088);tulisbaju(h,'OJOL',nk-.20,.15,.13,p,1)
def ojolasli():
    h=pria('ojl',[('head/head-oval',.5)],-.3,.0,(.66,.49,.38),'short02','male_casualsuit02',HJ2,(.03,.03,.04));jaket(h,1);helm_(h,HJ2);return h
def bapakgalon(helm=1):
    h=pria('bpg',[('head/head-round',.4)],.15,.25,(.56,.40,.30),'short01','male_casualsuit03',(.70,.42,.10),(.16,.13,.10));tempel(h,3)
    if helm:helm_(h,(.10,.20,.55))
    return h
def poni(h,wr=(.045,.022,.014)):   # rambut bob pendek, poni rata di atas alis
    from mathutils.bvhtree import BVHTree
    me=h.body.data;T=BVHTree.FromPolygons([v.co.copy() for v in me.vertices],[tuple(p.vertices) for p in me.polygons]);e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;Q=h.headP;Q=Q[np.abs(Q[:,2]-e.z-.03)<.02];y0,y1=Q[:,1].min(),Q[:,1].max();cy=(y0+y1)/2+.004;z0=e.z+.030;rx=np.abs(Q[:,0]).max()+.017;ry=(y1-y0)/2+.017;hh=h.top-z0+.022;R=np.random.default_rng(4);N=360;J=30
    g=sum(np.interp(np.arange(N),np.linspace(0,N,k+1),np.r_[(q:=R.normal(size=k)),q[0]])*w for k,w in((26,.0016),(60,.0013),(130,.0008)));uj=np.interp(np.arange(N),np.linspace(0,N,91),np.r_[(q:=R.uniform(-1,1,90)),q[0]])
    vs=[];fs=[]
    for j in range(J+1):
        v=j/J
        for i in range(N):
            a=2*pi*i/N;d=abs(((a+pi/2+pi)%(2*pi))-pi);k=ez((d-.80)/.16);bw=(e.z+.031-z0+.003*uj[i])*(1-k)+(e.z-.088-z0-.012*ez((d-1.2)/1.5)+.004*uj[i])*k
            if v<.55:z=bw*(1-v/.55);r=1.+(.045*k*(-z/.12))-.05*k*max(0,1-v/.14)
            else:u=(v-.55)/.45;z=hh*sn(u*pi/2);r=cs(u*pi/2)**.80 if j<J else 0
            o=g[i]*(1.6 if v<.55 else 1.6*(1-(v-.55)/.45));vs.append(V(((rx*r+o)*cs(a),cy+(ry*r+o)*sn(a),z0+z)))
        if j:
            for i in range(N):p=(j-1)*N+i;w=(j-1)*N+(i+1)%N;fs.append((p,w,w+N,p+N))
    m=mat('rpon',wr,.38,coat=.25);NN=m.node_tree.nodes;L=m.node_tree.links;at=NN.new('ShaderNodeAttribute');at.attribute_name='ht';n=NN.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;n.inputs['Detail'].default_value=3;n.noise_dimensions='1D';L.new(at.outputs['Fac'],n.inputs['W']);r=NN.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.75;r.color_ramp.elements[0].color=(*[c*.45 for c in wr],1);r.color_ramp.elements[1].color=(*[c*2.1 for c in wr],1);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],bsdf(m).inputs['Base Color'])
    o=h.headobj('ramb',vs,fs,m,0);q=o.data.attributes.new('ht','FLOAT','POINT')
    if len(o.data.vertices)==len(vs):
        for i in range(len(vs)):a=(i%N)/N;q.data[i].value=abs(2*a-1)*6
    d=o.modifiers.new('T','SOLIDIFY');d.thickness=.010;d.offset=-1;return o
def istri():
    _h=os.environ.get('HJ');os.environ['HJ']='0';h=emak('ist',[('head/head-square',.6)],(.5,.3,.5),'bunga_pink.png',(.30,.05,.12),.55,(.72,.52,.38),'ibu',tua=.4);os.environ.pop('HJ') if _h is None else os.environ.__setitem__('HJ',_h);tempel(h,5,sk=1.05);poni(h);em=mat('emast',(.90,.58,.14),.22,metal=1.);e=h.eyeC[0];Q=h.headP
    for s in(-1,1):   # anting bulat besar
        q=Q[(Q[:,0]*s>0)&(np.abs(Q[:,2]-(e.z-.030))<.012)];i=int(np.argmax(q[:,0]*s));p=V(q[i])+V((s*.004,0,-.034));vs=[];fs=[];N=36
        for a in range(N):
            f=2*pi*a/N;d=V((0,cs(f),sn(f)))
            for k in range(8):g=2*pi*k/8;vs.append(p+d*(.026+.0032*cs(g))+V((.0032*sn(g),0,0)))
            for k in range(8):fs.append((8*a+k,8*a+(k+1)%8,8*((a+1)%N)+(k+1)%8,8*((a+1)%N)+k))
        h.headobj('anting',vs,fs,em,0)
    return h
