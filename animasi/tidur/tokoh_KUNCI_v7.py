"""Tokoh 'Pura-pura Tidur': gaya Terowongan, versi ditingkatkan. Dijalankan setelah ayah/tokoh.py."""
AY='/home/user/animasi/tidur/'
def bakul(m,src): # sambungkan warna
    m.node_tree.links.new(src,bsdf(m).inputs['Base Color'])
def ubin(m,f,skala):   # motif kain dari koordinat objek
    N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(AY+f,check_existing=True);t.projection='BOX';t.projection_blend=.25;c=N.new('ShaderNodeAttribute');c.attribute_name='rest';p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(skala,)*3;L.new(c.outputs['Vector'],p.inputs[0]);L.new(p.outputs[0],t.inputs[0]);return t.outputs[0]
def istirahat(o,batas=None):   # simpan posisi asal supaya motif ikut kain; tandai bagian atasan
    me=o.data;a=me.attributes.new('rest','FLOAT_VECTOR','POINT');n=len(me.vertices);z=np.zeros(n*3,dtype=np.float32);me.vertices.foreach_get('co',z);a.data.foreach_set('vector',z)
    if batas is None:return
    z=z.reshape(-1,3)[:,2];pr=list(range(n))
    def cari(i):
        while pr[i]!=i:pr[i]=pr[pr[i]];i=pr[i]
        return i
    for e in me.edges:
        i,j=cari(e.vertices[0]),cari(e.vertices[1])
        if i!=j:pr[i]=j
    ak=np.array([cari(i) for i in range(n)]);b=me.attributes.new('atas','FLOAT','POINT');w=np.ones(n,dtype=np.float32)
    for r in set(ak):
        q=ak==r
        if z[q].min()<batas:w[q]=0
    b.data.foreach_set('value',w)
def garisrambut(h,x,y,z,g):
    e,R,y0,y1=g;yy=(y-y0)/(y1-y0);X_=(0,.17,.23,.285,.31,.40,.46,.60,.70,.84,1.2);Z_=(.58,.56,.36,.25,.08,-.20,-.20,-.24,-.46,-.60,-.64);return e.z+R*float(np.interp(yy,X_,Z_))+.02*R*sn(x*110)
def kulitkepala(h,g):
    e,R,y0,y1=g;me=h.body.data;a=me.attributes.new('rbt','FLOAT','POINT');w=np.zeros(len(me.vertices),dtype=np.float32)
    for i,v in enumerate(me.vertices):
        x,y,z=v.co
        if z<e.z-1.2*R:continue
        yy=(y-y0)/(y1-y0)
        if h.kup(x,y,z):continue
        w[i]=min(1,max(0,(z-garisrambut(h,x,y,z,g))/(.16*R)+.15))
    a.data.foreach_set('value',w);m=me.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);src=B.inputs['Base Color'].links[0].from_socket;A=N.new('ShaderNodeAttribute');A.attribute_name='rbt';q=N.new('ShaderNodeMath');q.operation='MULTIPLY';L.new(A.outputs['Fac'],q.inputs[0]);q.inputs[1].default_value=.93;x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(q.outputs[0],x.inputs[0]);L.new(src,x.inputs[6]);x.inputs[7].default_value=(.018,.014,.012,1);L.new(x.outputs[2],B.inputs['Base Color'])
def rambutberdiri(h,col=(.013,.010,.009)):   # potongan spiky: rambut mengalir dari pusaran di belakang kepala ke depan, duri di puncak & belakang
    e=(h.eyeC[0]+h.eyeC[1])*.5;hp=h.headP;y0,y1=float(hp[:,1].min()),float(hp[:,1].max());R=h.top-e.z;C=V((0,(y0+y1)/2+.05*(y1-y0),e.z+.15*R));rg=np.random.default_rng(int(os.environ.get('RSD','4')));vs=[];fs=[];n_=0;gr=(e,R,y0,y1)
    xk=max(abs(q[0]) for q in hp if abs(q[2]-e.z-.42*R)<.012);kup=lambda x,y,z:abs(x)>xk+.0015 and z<e.z+.24*R and .43<(y-y0)/(y1-y0)<.80;h.kup=kup;kulitkepala(h,gr);YY=lambda p:(p.y-y0)/(y1-y0);U=rg.uniform
    def muka(d):
        d=d.normalized();r=h.bv.ray_cast(C+d*.5,-d);return (r[0],r[1] if r[1].dot(d)>0 else -r[1]) if r[0] else (None,None)
    W_=muka(V((.012,.62,.80)))[0]
    def alir(p,n):   # arah sisir: menjauhi pusaran + sedikit turun
        a=p-W_;a=a.normalized() if a.length>1e-5 else V((0,-1,0));bl=min(1,max(0,(YY(p)-.55)/.3));a=a*(1-.35*bl)+V((0,-.35*(1-bl),-.30-.75*bl));cb=min(1,max(0,(.62-YY(p))/.08))*min(1,max(0,(.42-(p.z-e.z)/R)/.25));a=a*(1-.8*cb)+V((0,-.10,-1))*cb;a-=n*a.dot(n);return a.normalized() if a.length>1e-5 else V((0,-1,0))
    F=[]
    while len(F)<900:   # gumpalan halus yang mengikuti sisiran
        d=V((rg.normal(),rg.normal(),rg.normal()+.35)).normalized();p,n=muka(d)
        if p and p.z>e.z-1.1*R:f=alir(p,n);f=(f+f.cross(n)*rg.normal()*.24).normalized();F.append((d,p,n,f,U(.8,1.2),U(.003,.0085)))
    FD=np.array([tuple(q[0]) for q in F]);G=[]
    while len(G)<330:   # duri lancip
        d=V((rg.normal(),rg.normal()+.35,abs(rg.normal())*1.1-.25)).normalized();p,n=muka(d)
        if not p:continue
        yy=YY(p);z_=(p.z-e.z)/R
        if not(z_>.60 or yy>.70 and z_>.10) or yy<.13 or any(d.dot(q[0])>.9968 for q in G):continue
        pk=max(0,1-(p-W_).length/.065);D=n*(.50+.10*pk)+alir(p,n)*.62+V((0,0,.06))+V(rg.normal(size=3))*.30;G.append((d,p,D.normalized(),U(.018,.031)*(1.10 if yy>.45 else .92)*(1 if z_>.60 else .8)))
    GD=np.array([tuple(q[0]) for q in G]);PN=[]
    for ly,(a,b,li,st) in enumerate(((.23,.34,.001,.0066),(.32,.45,.0045,.0075),(.44,.60,.009,.009))):   # lapisan poni
        xs=-.080+ly*.003
        while xs<.080:PN.append((xs,U(a,b),rg.normal()*.005,li+U(0,.004),ly));xs+=st*U(.7,1.3)
    N=int(os.environ.get('NH','30000'));ts=(0,.22,.48,.76,1)
    while n_<N:
        d=V(rg.normal(size=3)).normalized();p,n=muka(d)
        if not p:continue
        yy=YY(p);ln=garisrambut(h,p.x,p.y,p.z,gr)
        if p.z<ln or kup(*p) or (.425<yy<.62 and p.z<e.z+.10*R):continue
        u=min(1,(p.z-ln)/(.07*R))
        if rg.random()>.45+.55*u:continue
        z_=(p.z-e.z)/R;w=U(.00035,.0006);i=int((GD@np.array(d)).argmax());q=G[i];dk=q[0].dot(d)
        if yy<.30 and z_>.50 and rg.random()<(.72 if yy<.20 else .38):   # poni
            ly=0 if rg.random()<.45 else 1 if rg.random()<.55 else 2;g=min((q for q in PN if q[4]==ly),key=lambda q:abs(q[0]-p.x*1.03));tz=e.z+g[1]*R+U(-.002,.004);r=h.bv.ray_cast(V((g[0]+g[2],-.6,tz)),V((0,1,0)))
            if not r[0]:continue
            uj=r[0]+V((p.x-g[0],0,0))*.15+V((0,-.0045-U(0,.0015)-g[3],g[3]*.2));m1=muka(((p-C).normalized()*.55+(uj-C).normalized()*.45))[0]
            if not m1:continue
            tb=U(.005,.011)+g[3]*.75;md=m1+(m1-C).normalized()*tb+V((0,-.004,.003));w*=1.1
        elif dk>.9976 and rg.random()<.8:   # duri
            L=q[3]*U(.7,1.08);uj=(p+q[2]*L).lerp(q[1]+q[2]*q[3]*U(.85,1.05),.86);w*=.8;md=p+n*L*.36+alir(p,n)*L*.22
        else:   # mengikuti sisiran
            c=F[int((FD@np.array(d)).argmax())];tk=min(1,max(0,(yy-.62)/.2))*min(1,max(0,(.35-z_)/.5));L=(.016+.020*min(1,max(0,(z_+.15)/.6)))*(1-.35*tk*min(1,max(0,(.05-z_)/.3)))*c[4]*U(.8,1.1)*(.40+.60*min(1,(p.z-ln)/(.45*R)) if yy<.60 else 1)
            if kup(*(p+c[3]*L)):L*=.45
            sb=yy<.5 and z_<.25;w*=.75 if sb else 1;L*=.8 if sb else 1;t1=(p+c[3]*L).lerp(c[1]+c[3]*L,.12 if sb else .50);a=h.bv.find_nearest(t1)[0];b_=h.bv.find_nearest(p+c[3]*L*.5)[0]
            if not a or not b_:continue
            lf=c[5]*(.25 if z_<.15 and yy<.6 else .7 if yy<.55 and z_<.45 else 1)+U(0,.002)+.002*tk;uj=a+n*lf;md=b_+n*(lf*1.25+.002)
        sd=(uj-p).cross(n);sd=sd.normalized() if sd.length>1e-7 else V((1,0,0));b=len(vs)
        for t,k in zip(ts,(1,1,.95,.7,.1)):c=(p-n*.0008)*(1-t)**2+md*2*t*(1-t)+uj*t*t;vs+=[c-sd*w*k,c+n*w*k,c+sd*w*k]
        for j in range(4):f=b+3*j;fs+=[(f,f+1,f+4,f+3),(f+1,f+2,f+5,f+4)]
        n_+=1
    return h.headobj('rambut2',vs,fs,mat(h.name+'_rbt',col,.42),0)
def alishelai(h,col=(.014,.010,.009),tb=.80,n=430):   # alis tebal dari helai, ikut ekspresi
    [bpy.data.objects.remove(o) for o in h.br];c=h.eyeC[0];rg=np.random.default_rng(8);vs=[];fs=[]
    for sg in(-1,1):
        for _ in range(n):
            u=rg.uniform(0,1)**.9;v=rg.uniform(-1,1);tz=lambda u:.0142+.0050*u/.62 if u<.62 else .0192-.0062*((u-.62)/.38)**1.4
            hf=tb*(.0036*min(1,.70+u*2)*(1-.72*max(0,(u-.45)/.55)**1.2));x=abs(c.x)-.0195+.0435*u;z=c.z+tz(u)+v*hf
            if u<.16 and rg.random()>.30+u*4.4:continue
            r=h.bv.ray_cast(V((sg*x,-.6,z)),V((0,1,0)))
            if not r[0]:continue
            p=r[0];m=r[1] if r[1].y<0 else -r[1];a=(1.15*(1-min(1,u/.22)) if u<.22 else 0)+.38*(1-u)*(1 if v<.3 else .3)-.45*max(0,u-.6)-.25*max(0,v)+rg.normal()*.10
            d=V((sg*cs(a),0,sn(a)));d-=m*d.dot(m);d.normalize();sd=d.cross(m);L=rg.uniform(.0050,.0078)*(1-.25*u);w=rg.uniform(.00020,.00032);b=len(vs)
            for k,q in((0,1),(.4,1),(.75,.7),(1,.1)):o_=p+m*(-.0002+.0014*sn(min(1,k*1.1)*2.6)+.0003)+d*L*k;vs+=[o_-sd*w*q,o_+m*w*q,o_+sd*w*q]
            for k in range(3):e=b+3*k;fs+=[(e,e+1,e+4,e+3),(e+1,e+2,e+5,e+4)]
    o=h.headobj('alis',vs,fs,mat(h.name+'_alish',col,.5),0);o.shape_key_add(name='B');a=o.shape_key_add(name='cemas');b=o.shape_key_add(name='naik')
    for k,v in enumerate(o.data.vertices):u=(abs(v.co.x)-abs(c.x)+.021)/.047;a.data[k].co=v.co+V((0,-.0006,.0042*(1-u)-.002*u));b.data[k].co=v.co+V((0,-.0004,.0040))
    h.br=[o]
def dasar(h,kulit,tint,alis='eyebrow008',ca=(.5,.42,.36),bm='eyelashes01',tebal=1.5):
    kulit_(h,kulit,tint);alisnya(h,alis,helai_(h.name+'_alis',f'eyebrows/{alis}/{alis}.png',ca,.8,alfa=tebal));pakai(h,'bulum',f'eyelashes/{bm}/{bm}',helai_(h.name+'_bulu',f'eyelashes/{bm}/{bm}.png'),sub=0);bsdf(bpy.data.materials['mata']).inputs['Coat Weight'].default_value=.25
def bajuuv(nm,jalur,atas,bawah,batas):   # warnai atasan & celana terpisah pada satu tekstur
    m=kain_(nm,jalur);N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);t=next(n for n in N if n.type=='TEX_IMAGE' and 'diffuse' in n.image.name);s=N.new('ShaderNodeAttribute');s.attribute_name='atas';g=N.new('ShaderNodeMath');g.operation='GREATER_THAN';L.new(s.outputs['Fac'],g.inputs[0]);g.inputs[1].default_value=.5
    bw=N.new('ShaderNodeRGBToBW');L.new(t.outputs[0],bw.inputs[0])
    def ton(c,lo,hi):
        r=N.new('ShaderNodeMapRange');L.new(bw.outputs[0],r.inputs[0]);r.inputs[1].default_value=lo;r.inputs[2].default_value=hi;r.inputs[3].default_value=.72;r.inputs[4].default_value=1.12;x=N.new('ShaderNodeVectorMath');x.operation='SCALE'
        if isinstance(c,tuple):x.inputs[0].default_value=c
        else:L.new(c(m),x.inputs[0])
        L.new(r.outputs[0],x.inputs['Scale']);return x.outputs[0]
    x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(g.outputs[0],x.inputs[0]);L.new(ton(*bawah),x.inputs[6]);L.new(ton(*atas),x.inputs[7]);L.new(x.outputs[2],B.inputs['Base Color']);return m
def potong(o,z):   # potong ujung celana lurus
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1),clear_inner=True)
    # hanya kaki yang terpotong; lengan selalu lebih tinggi
    bm.to_mesh(o.data);bm.free()
def kamulama():h=Human('kamu',skin=(.52,.285,.165),shirt=(.80,.40,.03),pants=(.05,.075,.13));HM.append(h);return h
BIRU_LANGIT=(.045,.34,.86)   # baju ciri khas tokoh utama Tesseracta Lab; warna lama: BAJU_MC=kuning
WARNA_MC=lambda:(.80,.345,.012) if os.environ.get('BAJU_MC')=='kuning' else BIRU_LANGIT
def kamu():
    mk=int(os.environ.get('MK','2'));X=[('head/head-oval',[.25,.35,.25][mk]),('head/head-fat-decr',[.35,.5,.45][mk]),('head/head-scale-horiz-decr',[0,.10,.05][mk]),('head/head-scale-vert-decr',[.10,.10,.25][mk]),('chin/chin-height-decr',[.10,.10,.15][mk]),('chin/chin-triangle',[0,0,.25][mk]),('chin/chin-prominent-incr',.25),('nose/nose-scale-depth-incr',.55),('nose/nose-volume-decr',.45),('nose/nose-scale-horiz-decr',.30),('nose/nose-point-up',.10),('nose/nose-hump-incr',.12),('mouth/mouth-scale-horiz-decr',.15),('mouth/mouth-upperlip-volume-decr',.6),('mouth/mouth-lowerlip-volume-decr',.5),('mouth/mouth-scale-vert-decr',.55),('neck/neck-double-decr',1.),('chin/chin-jaw-drop-decr',.5),('torso/torso-scale-horiz-decr',1.0),('macrodetails/universal-male-young-averagemuscle-averageweight',-.3),('macrodetails/universal-male-young-maxmuscle-averageweight',.3)]+D2('eyes/eye-scale-incr',.9)+D2('eyes/eye-height2-incr',.25)+D2('eyes/eye-bag-decr',.6)
    Tokoh.cv=.90;h=Tokoh('kamu',skin=(.52,.285,.165),shirt=WARNA_MC(),pants=(.05,.075,.13),hair=None,sleeve=.4,extra=X,weight=-.35);buang(h,'baju','celana','bulu');h.cm0,h.nk0=.38,.15;h.u=0
    dasar(h,'young_lightskinned_male_diffuse3',(.70,.515,.39),os.environ.get('AL','eyebrow001'),(.42,.34,.29),tebal=3.);alishelai(h);rambutberdiri(h)
    lt=h.H['lowerleg01.L'].z+.055;b='clothes/male_casualsuit06/male_casualsuit06';m=bajuuv('km_baju',b,(WARNA_MC(),.5,.70),((.030,.050,.115),.03,.35),.585)
    o,dl=pakai(h,'baju',b,m,sub=1);potong(o,lt);h.shirt=o;istirahat(o,h.H['upperleg01.L'].z-.12);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:(p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y) or p.z<lt+.05);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.004;d.offset=1
    HM.append(h);return h
def emak(nm,X,warnahj,bunga,rokc,berat,tint,kunci,tua=.4,panjang=.33):
    Tokoh.lgn=1.05;Tokoh.cv=.72;X=X+[('macrodetails/asian-female-young',-tua),('macrodetails/asian-female-old',tua)];h=Tokoh(nm,female=True,age='young',skin=KL_,shirt=(.4,.2,.5),pants=rokc,hair=None,long=True,extra=X,weight=berat);buang(h,'bulu')
    dasar(h,'middleage_lightskinned_female_diffuse',tint,'eyebrow011',(.42,.33,.28),'eyelashes02');h.cm0,h.nk0=.12,.2;h.lid0=.07;h.ank=False
    if os.environ.get('HJ')!='0':hijab_(h,nm+'_hj',warnahj,panjang=panjang,kunci=kunci,ciput=tuple(c*.45 for c in warnahj))
    bm=h.shirt.data.materials[0];istirahat(h.shirt);bakul(bm,ubin(bm,bunga,4.2));rok3(h,rokc,h.H['foot.L'].z+.03)
    HM.append(h);return h
def ibu():
    X=[('head/head-round',.45),('nose/nose-scale-horiz-incr',.1),('nose/nose-point-up',.2),('mouth/mouth-angles-up',.35),('mouth/mouth-lowerlip-volume-incr',.2)]+D2('eyes/eye-scale-incr',1.2)+D2('eyes/eye-height2-incr',.25)+D2('cheek/cheek-volume-incr',.45)
    return emak('ibu',X,(.50,.33,.58),'bunga_ungu.png',(.14,.04,.16),.35,(.66,.485,.375),'ibu',tua=.75)
def tante():
    X=[('head/head-square',.25),('head/head-oval',.3),('nose/nose-scale-horiz-decr',.1),('chin/chin-prominent-incr',.2),('mouth/mouth-scale-horiz-incr',.25),('mouth/mouth-upperlip-volume-incr',.4),('mouth/mouth-lowerlip-volume-incr',.4)]+D2('eyes/eye-scale-incr',1.1)+D2('cheek/cheek-bones-incr',.4)
    h=emak('tante',X,(.72,.10,.24),'bunga_pink.png',(.02,.12,.12),.7,(.72,.53,.41),'tante',tua=.65);h.cm0,h.nk0=-.05,.45;em=mat('emast',(.90,.58,.14),.22,metal=1.)
    kc=mat('kcmt',(.05,.012,.02),.25,coat=.5)
    for c in h.eyeC:   # kacamata cat-eye
        sg=1 if c.x>0 else -1;vs=[];fs=[];n=40
        for i in range(n):
            t=2*pi*i/n;u=(sn(t)>0)*max(0,sg*cs(t))*.0065
            rk_=abs(c.x)*.90-.0035
            for q,rr in((-.0022,rk_),(.0022,rk_),(.0022,rk_+.0032),(-.0022,rk_+.0032)):vs.append(V((c.x*1.05+rr*cs(t)*1.04,c.y-.026+q+.10*abs(rr*cs(t))*(sg*cs(t)>0)*.6,c.z-.003+rr*.84*sn(t)+u)))
            for k in range(4):fs.append((4*i+k,4*i+(k+1)%4,4*((i+1)%n)+(k+1)%4,4*((i+1)%n)+k))
        h.headobj('km',vs,fs,kc,1)
    c=h.eyeC[0];h.headobj('kb',*ell((0,c.y-.027,c.z+.004),(.0075,.0018,.0018),12,8),kc,0)
    from mathutils.bvhtree import BVHTree
    hv=h.hj.data;bv=BVHTree.FromPolygons([v.co.copy() for v in hv.vertices],[tuple(p.vertices) for p in hv.polygons]);nk=h.H['neck01'].z;vs=[];fs=[]
    for i in range(37):   # kalung emas di atas hijab
        u=i/36*2-1;x=.118*sn(u*1.35);z=nk-.045-.105*cs(u*1.45);r=bv.ray_cast(V((x,-.8,z)),V((0,1,0)))
        if not r[0]:continue
        R_=.0062+(.014 if i==18 else 0);a,f=ell(tuple(r[0]+V((0,-.005,-.012*(i==18)))),(R_,R_*(.4 if i==18 else 1),R_),12,8);b=len(vs);vs+=a;fs+=[tuple(b+k for k in q) for q in f]
    o=h.mesh('kalung',np.array([tuple(v) for v in vs]),[[(i,-1) for i in f] for f in fs],em,W={'spine01':np.ones(len(vs))*.5,'spine02':np.ones(len(vs))*.5},sub=0)
    for q in('.L','.R'):   # gelang emas bertumpuk
        a=h.H['lowerarm01'+q];b=h.H['wrist'+q];d=(b-a).normalized();sx=d.cross(V((0,1,0))).normalized();sy=d.cross(sx);vs=[];fs=[]
        for g in range(4):
            c=b-d*(.004+.010*g);n=28;B=len(vs)
            for i in range(n):
                t=2*pi*i/n;e_=sx*cs(t)*.036+sy*sn(t)*.031
                for k in range(6):f=2*pi*k/6;vs.append(c+e_*(1+.085*cs(f))+d*.0034*sn(f))
                for k in range(6):fs.append((B+i*6+k,B+i*6+(k+1)%6,B+((i+1)%n)*6+(k+1)%6,B+((i+1)%n)*6+k))
        h.mesh('gelang'+q,np.array([tuple(v) for v in vs]),[[(i,-1) for i in f] for f in fs],em,W={'wrist'+q:np.ones(len(vs))},sub=0)
    return h
def pakrt():
    tua=.8;X=[('head/head-round',.35),('head/head-fat-incr',.25),('nose/nose-scale-horiz-incr',.35),('nose/nose-volume-incr',.2),('macrodetails/asian-male-young',-tua),('macrodetails/asian-male-old',tua)]+D2('eyes/eye-scale-incr',.9)+[('stomach/stomach-pregnant-incr',.85),('stomach/stomach-tone-decr',.8)]+D2('cheek/cheek-volume-incr',.3)
    Tokoh.cv=.90;Tokoh.lgn=1.05;h=Tokoh('pakrt',skin=KL_,shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=True,extra=X,weight=.75);buang(h,'baju','celana','bulu');h.cm0,h.nk0=-.1,.15;h.u=0
    dasar(h,'middleage_lightskinned_male_diffuse',(.72,.55,.44));kumis2(h,(.05,.045,.042))
    pakai(h,'ramb','hair/short02/short02',helai_('rt_ramb','hair/short02/short02_diffuse.png',(.34,.31,.29),.5,abu=.35),sub=1);peci_(h)
    b='clothes/male_casualsuit03/male_casualsuit03';m=bajuuv('rt_baju',b,(lambda m:ubin(m,'batik.png',4.6),-2,.0),((.022,.022,.026),.03,.35),float(os.environ.get('UB','.5')));o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o;istirahat(o,h.H['lowerleg01.L'].z);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y);HM.append(h);return h
def peci_(h):
    z0=h.eyeC[0].z+.050;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();c=(y0+y1)/2;ry=(y1-y0)/2+.012;rx=np.abs(q[:,0]).max()+.012;top=h.top+.012-z0;vs=[];fs=[];N=64
    for r,(k,zz,t) in enumerate(((.985,.004,0),(1.,0,0),(1.,.004,0),(.99,top*.5,.5),(.975,top-.005,1),(.955,top,1),(.90,top-.003,1),(.5,top-.007,1),(.01,top-.007,1))):
        for n in range(N):a=2*pi*n/N;x=rx*k*cs(a);y=ry*k*sn(a);vs.append(V((x,c+y,z0+zz-.018*(y/ry)*(1-t)-.004*(y/ry)*t)))
        if r:
            for n in range(N):a0=(r-1)*N+n;a1=(r-1)*N+(n+1)%N;fs.append((a0,a1,a1+N,a0+N))
    fs.append(tuple(range(len(vs)-N,len(vs))))
    for o in h.o.children:   # rambut di dalam peci diratakan
        if o.type=='MESH' and 'ramb' in o.name:
            for v in o.data.vertices:v.co.z=min(v.co.z,z0+top*.55)
    h.headobj('peci2',vs,fs,mat('peci2',(.010,.010,.012),.92,sheen=.15,bump=.2,bscale=300),1)
