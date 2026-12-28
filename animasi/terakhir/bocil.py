"""Bocil: badan anak MakeHuman yang dilentur jadi gaya kartun 3D + mata, alis, rambut gumpal, baju bergambar, dan mimik."""
def _hal(r,k,r1,r2):   # pembesaran radial: rata di dalam r1, habis di r2
    f=np.clip((r2-r)/(r2-r1),0,1);f=f*f*(3-2*f);return 1+k*f
class Bocil(Human):
    kaki=.84;bahu=.10
    def __init__(s,nm,resep={},**k):
        for a,b in resep.items():setattr(s,a,b)
        k.setdefault('hair',None);s.skl=1.;super().__init__(nm,**k)
    def lentur(s,v,ingat=True):   # badan bocil: bahu sempit, kaki lebih pendek
        B=base();J=B['sk']['joints'];bn=B['sk']['bones'];jt=lambda b,e='head':v[J[bn[b][e]]].mean(0);hy=jt('upperleg01.L')[1];ay=jt('foot.L')[1];sx,sy=jt('upperarm01.L')[:2];ny=jt('head')[1];v=v.copy()
        a=np.clip((np.abs(v[:,0])-.35)/(sx-.35),0,1);b=np.clip((v[:,1]-(sy-2.2))/1.2,0,1);v[:,0]-=np.sign(v[:,0])*s.bahu*a*np.where(np.abs(v[:,0])>sx*.9,1,b)*(v[:,1]<ny+.05)
        v[:,1]=np.where(v[:,1]>hy,v[:,1],np.where(v[:,1]>ay,hy-(hy-v[:,1])*s.kaki,v[:,1]+(hy-ay)*(1-s.kaki)));return v
    def pose(s,p):
        super().pose({**p,'jaw':0,'lid':0,'senyum':0})
        if hasattr(s,'K'):
            s.K.pasang(p);k=p.get('look',(0,0));c=lambda v,a:max(-a,min(a,v))
            if hasattr(s,'vr'):s.vr.inputs['Rotation'].default_value=(-c(k[1],.34),0,c(k[0],.40))
def botak(h):   # buang kepala bawaan, sisakan leher
    import bmesh
    for o in list(h.o.children):
        if any(o.name.startswith(h.name+n) for n in('gigi','lidah','bulu','mata','alis')):bpy.data.objects.remove(o)
    h.br=[];h.sm=None;o=h.body
    if o.data.shape_keys:o.shape_key_clear()
    z=h.H['head'].z-.022;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>z+.35*max(0,v.co.y-h.H['head'].y) and abs(v.co.x)<.15],context='VERTS');bm.to_mesh(o.data);bm.free()
def _attr(o,n,vals):a=o.data.attributes.new(n,'FLOAT','POINT');a.data.foreach_set('value',np.asarray(vals,np.float32))
def _attrv(o,n,vals):a=o.data.attributes.new(n,'FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(vals,np.float32).ravel())
def kulitbadan(h,col):
    m=h.body.data.materials[0];B=bsdf(m);B.inputs['Roughness'].default_value=.50;B.inputs['Subsurface Weight'].default_value=.20;B.inputs['Subsurface Scale'].default_value=.012;B.inputs['Specular IOR Level'].default_value=.32
    for l in list(B.inputs['Base Color'].links):m.node_tree.links.remove(l)
    B.inputs['Base Color'].default_value=(*col,1)
    for n in m.node_tree.nodes:
        if n.type=='BUMP':n.inputs['Strength'].default_value=.03
def matabocil(h,iris=(.042,.015,.007)):   # bola mata sendiri: iris besar, pinggiran gelap, kilau
    for o in list(h.o.children):
        if o.name.startswith(h.name+'mata'):bpy.data.objects.remove(o)
    m=bpy.data.materials.get('mtb_'+h.name) or mat('mtb_'+h.name,(1,1,1),.10,coat=.8);S_=Simpul(m);a=S_('ShaderNodeAttribute',attribute_name='arah',out=1);h.vr=m.node_tree.nodes.new('ShaderNodeVectorRotate');h.vr.rotation_type='EULER_XYZ';h.vr.invert=True;m.node_tree.links.new(a,h.vr.inputs['Vector']);x=S_('ShaderNodeSeparateXYZ',{0:h.vr.outputs[0]});N_=m.node_tree.nodes;   # lirikan diputar di bahan, bolanya diam
    sx=next(n for n in N_ if n.type=='SEPXYZ').outputs
    r=S_.mt('SQRT',S_.mt('ADD',S_.mt('POWER',sx[0],2.),S_.mt('POWER',sx[2],2.)));r=S_.mt('ADD',r,S_.mt('MULTIPLY',S_.mt('GREATER_THAN',sx[1],0.),2.))
    put=(.86,.85,.83);i1=iris;i2=tuple(min(1,c*2.2) for c in iris);c=S_.ramp(r,[(0,(.004,.003,.003)),(.32,(.004,.003,.003)),(.35,tuple(c*.5 for c in i1)),(.48,i1),(.57,i2),(.62,tuple(c*.35 for c in i1)),(.65,(.02,.01,.008)),(.69,put)])
    # iris lebih terang di bawah (gaya film animasi)
    b=S_.mt('MULTIPLY',S_.mt('MULTIPLY',S_.mt('LESS_THAN',r,.62),S_.mt('GREATER_THAN',r,.33)),S_('ShaderNodeMapRange',{0:sx[2],1:.12,2:-.5,3:0.,4:.6}));c=S_.campur(b,c,tuple(min(1,q*2.6) for q in iris),'ADD')
    def titik(px,pz,rr):return S_.mt('LESS_THAN',S_.mt('SQRT',S_.mt('ADD',S_.mt('POWER',S_.mt('SUBTRACT',sx[0],px),2.),S_.mt('POWER',S_.mt('SUBTRACT',sx[2],pz),2.))),rr)
    k=S_.mt('MULTIPLY',S_.mt('MAXIMUM',titik(-.24,.32,.165),titik(.27,-.30,.080)),S_.mt('LESS_THAN',sx[1],0.));S_.warna(S_.campur(k,c,(1,1,1)));B=bsdf(m);S_.hub((1,.98,.94,1),B.inputs['Emission Color']);S_.hub(S_.mt('MULTIPLY',k,.85),B.inputs['Emission Strength'])
    h.mt=[]
    for q,c in(('.L',h.eyeC[0]),('.R',h.eyeC[1])):
        vs,fs=ell((0,0,0),(1,1,1),40,24);A=np.array([tuple(v) for v in vs]);R_=h.eyeR*1.045;P=A*R_+np.array(c);P[:,1]-=0;o=h.mesh('matab'+q[1],P,[[(i,-1) for i in f] for f in fs],m,W={'head':np.ones(len(P))},sub=0);_attrv(o,'arah',A);h.mt.append(o)
def _hit(h,x,z,y0=-1.):r=h.bv.ray_cast(V((x,y0,z)),V((0,1,0)));return r[0],(r[1] if r[1] and r[1].y<0 else (-r[1] if r[1] else None))
def rambutgumpal(h,col,gaya='riki',sd=3):   # rambut gumpal bergaya kartun: topi dasar + ratusan juluran meruncing
    e=(h.eyeC[0]+h.eyeC[1])*.5;hp=h.headP;y0,y1=float(hp[:,1].min()),float(hp[:,1].max());top=h.top;Rz=top-e.z;yl=y1-y0;C=V((0,y0+yl*.55,e.z+Rz*.22));rg=np.random.default_rng(sd);U=rg.uniform;m=mat(h.name+'_rmb',col,.40,noise=.25,scale=26,sheen=.15,coat=.12)
    G=dict(riki=dict(tb=.20,pj=.44,dahi=.70,sis=.12,bl=-.62,w=.135,acak=.40,n=210,naik=.55),tio=dict(tb=.05,pj=.16,dahi=.74,sis=.10,bl=-.45,w=.075,acak=.25,n=420,naik=.25),dika=dict(tb=.13,pj=.42,dahi=.76,sis=.22,bl=-.42,w=.095,acak=.30,n=250,naik=1.15),ucup=dict(tb=.17,pj=.42,dahi=.46,sis=-.22,bl=-.60,w=.115,acak=.10,n=270,naik=.05),gede=dict(tb=.10,pj=.27,dahi=.74,sis=.05,bl=-.58,w=.085,acak=.26,n=330,naik=.50))[gaya]
    yy=lambda y:(y-y0)/yl
    def grs(y,x):   # garis tumbuh rambut
        u=yy(y);return e.z+Rz*float(np.interp(u,(0,.16,.30,.40,.50,.62,.74,1.1),(G['dahi']+.04,G['dahi'],G['dahi']-.10,G['sis'],G['sis']-.18,G['sis']-.02 if gaya!='ucup' else -.20,G['bl']*.7,G['bl'])))
    def muka(d):r=h.bv.ray_cast(C+d*.6,-d);return (r[0],r[1] if r[1].dot(d)>0 else -r[1]) if r[0] else (None,None)
    xk=float(np.abs(hp[(np.abs(hp[:,2]-(e.z+.5*Rz))<Rz*.12)][:,0]).max());tel=lambda p:abs(p.x)>xk*.93 and p.z<e.z+.22*Rz and .36<yy(p.y)<.72
    # topi dasar
    nu,nv=56,26;vs=[];fs=[];ok={}
    for j in range(nv+1):
        t=pi*j/nv*.80
        for i in range(nu):
            f=2*pi*i/nu;d=V((sn(t)*cs(f),sn(t)*sn(f),cs(t)));p,n_=muka(d);p=p or C;g=grs(p.y,p.x);k=min(1,max(0,(p.z-g)/(.20*Rz)));ok[len(vs)]=p.z>g-.03*Rz and not tel(p);vs.append(p+d*(Rz*G['tb']*.62*k**.6-.002*(1-k)))
            if j:a=(j-1)*nu+i;b=(j-1)*nu+(i+1)%nu;fs.append((a,a+nu,b+nu,b))
    fs=[f for f in fs if all(ok[i] for i in f)];us=sorted({i for f in fs for i in f});mp={i:k for k,i in enumerate(us)};h.headobj('rtopi',[vs[i] for i in us],[tuple(mp[i] for i in f) for f in fs],m,1)
    W=muka(V((.10,.42,.95)).normalized())[0];vs=[];fs=[]
    def gumpal(p,n_,d,L,w,lk,puntir=0):   # juluran: penampang lensa, meruncing, melengkung mengikuti kepala
        d=(d-n_*d.dot(n_)*(1-lk)).normalized();sd_=d.cross(n_).normalized();b=len(vs);K=6;M_=6
        for i in range(K+1):
            u=i/K;c=p+d*L*u+n_*(Rz*G['tb']*(.35+.75*sn(min(1,u*1.15)*2.4)*.8))+V((0,0,-L*.22*u*u*(1-lk)))+sd_*puntir*L*u*u;ww=w*(sn(pi*min(1,.30+u*.66))**.8)*(1-.92*u**3.2);cq=(c-C)
            for k in range(M_):a=2*pi*k/M_;vs.append(c+sd_*ww*cs(a)+n_*ww*.52*sn(a))
            if i:fs.extend((b+(i-1)*M_+k,b+(i-1)*M_+(k+1)%M_,b+i*M_+(k+1)%M_,b+i*M_+k) for k in range(M_))
        fs.append(tuple(b+K*M_+k for k in range(M_)));fs.append(tuple(b+k for k in reversed(range(M_))))
    dd=[];tr=0
    while len(dd)<G['n'] and tr<20000:
        tr+=1;d=V(rg.normal(size=3)).normalized();p,n_=muka(d)
        if not p or p.z<grs(p.y,p.x)+.02*Rz or tel(p) or any((p-q).length<Rz*G['w']*.62 for q in dd):continue
        dd.append(p);u=yy(p.y);a=(p-W);a=a.normalized() if a.length>1e-4 else V((0,-1,0));at=min(1,max(0,(p.z-e.z)/Rz-.45)/.5)
        if gaya=='ucup':dr=a+V((0,-.25,-.55))
        elif gaya=='dika':dr=a*.45+V((0,-.30,.25*at))+n_*G['naik']*at+V((0,.3*(1-at),-.5*(1-at)))
        else:dr=a*.9+V((.28,-.38,-.15))*at+n_*G['naik']*at+V((0,.05,-.55))*(1-at)
        dr=dr+V(rg.normal(size=3))*G['acak'];lk=min(1,G['naik'])*at;L=Rz*G['pj']*U(.75,1.2)*(.62+.38*at)*(1 if u>.25 or gaya!='riki' else 1.0);sisi=min(1,max(.42 if u>.33 else .85,(p.z-grs(p.y,p.x))/(.35*Rz)));gumpal(p,n_,dr,L*sisi,Rz*G['w']*U(.75,1.15),lk,U(-.25,.25))
    if gaya in('riki','gede'):   # jambul khas Riki: ada juga waktu dewasa
        k=1 if gaya=='riki' else .62
        for dx,l,pu in((-.16,.44,.7),(-.07,.56,.5),(.02,.60,.35),(.11,.54,-.1),(.20,.42,-.5)):p,n_=muka(V((dx+.05,.30,1)).normalized());gumpal(p,n_,V((dx*2.5+.1,.35,1)),Rz*l*k,Rz*.17*k**.5,1.,pu)
        for i in range(9):x=-.34+.085*i;p,n_=muka(V((x,-.92,.92)).normalized());gumpal(p,n_,V((.55+x*.5,-1,-.10+.15*sn(i*2.1))),Rz*(.42+.08*sn(i*1.7))*k,Rz*.12*k**.5,.45,U(-.2,.3))
    if gaya=='ucup':   # poni mangkok
        for i in range(17):x=-.80+.1*i;p,n_=muka(V((x,-1.05,.98)).normalized());gumpal(p,n_,V((x*.35,-.62,-1)),Rz*.50,Rz*.13,.10,0)
    h.headobj('rgumpal',vs,fs,m,1)
def bajugambar(h,o,png,sc,rough=.85):   # gambar baju dari depan & belakang (png: kiri=depan, kanan=belakang)
    m=o.data.materials[0];S_=Simpul(m);co=np.array([v.co for v in o.data.vertices]);_attrv(o,'rst',co);a=S_('ShaderNodeAttribute',attribute_name='rst',out=1);nx=m.node_tree.nodes.new('ShaderNodeSeparateXYZ');S_.L.new(a,nx.inputs[0]);x,y,z=nx.outputs;z0=co[:,2].min();H_=co[:,2].max()-z0;yc=float((co[:,1].max()+co[:,1].min())/2);W_=float(np.abs(co[:,0]).max());bl=S_.mt('GREATER_THAN',y,yc)
    ux=S_.mt('ADD',S_.mt('MULTIPLY',S_.mt('DIVIDE',x,H_*sc),S_.mt('SUBTRACT',1.,S_.mt('MULTIPLY',bl,2.))),.5,c=True);uv=S_('ShaderNodeCombineXYZ',{0:S_.mt('ADD',S_.mt('MULTIPLY',ux,.5),S_.mt('MULTIPLY',bl,.5)),1:S_.mt('DIVIDE',S_.mt('SUBTRACT',z,z0),H_)})
    t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(RT+'baju/'+png,check_existing=True);t.extension='EXTEND';S_.L.new(uv,t.inputs[0]);la=S_('ShaderNodeAttribute',attribute_name='lengan',out=2);S_.warna(S_.campur(S_.mt('GREATER_THAN',la,.42),t.outputs[0],h.lgn));bsdf(m).inputs['Roughness'].default_value=rough
def kaus(h,col,png=None,lgn=None,lg=.62,lb=.020,bawah=-.03,celana=(.05,.07,.14),lutut=.05,mel=.022):   # kaus longgar + celana pendek
    W=h.W;P=h.P;z=P[:,2];hip=h.H['upperleg01.L'].z;nk=h.H['neck01'].z;k=nk/1.05;armw=sum(W[b+q] for q in('.L','.R') for b in('upperarm01','lowerarm01','wrist'))+sum(W[b] for b in W if b.startswith('finger'))
    ut=lambda a,b:((P-np.array(h.H[a]))@np.array(h.H[b]-h.H[a]))/(h.H[b]-h.H[a]).length_squared
    ua=np.where(P[:,0]>0,ut('upperarm01.L','lowerarm01.L'),ut('upperarm01.R','lowerarm01.R'));TG=base()['F']['helper-tights']
    for n in('baju','celana'):
        for o in list(h.o.children):
            if o.name.startswith(h.name+n):bpy.data.objects.remove(o)
    m1=((armw<.5)|(ua<lg))&(z>hip+bawah*k)&(W['head']<.3)&(z<nk+.018*k)
    m=mat(h.name+'_kaus',col,.85,bump=.12,bscale=22,sheen=.3);b=h.cloth('baju',TG,m1,m,lb*k,lambda p:mel*k*np.clip((nk-.12*k-p[:,2])/(.42*k),0,1)-(lb-.007)*k*np.clip((p[:,2]-nk+.045*k)/(.04*k),0,1)+.012*k*np.clip((ua-.15)/.5,0,1)*(armw>.5));h.shirt=b
    h.lgn=lgn or col;_attr(b,'lengan',armw[h.US['baju']])
    if png:bajugambar(h,b,png,1.0)
    kn=h.H['lowerleg01.L'].z;m2=(z>kn+lutut*k)&(z<hip+.13*k)&(armw<.3);mc=mat(h.name+'_cln',celana,.9,bump=.2,bscale=18,sheen=.25);h.pants=h.cloth('celana',TG,m2,mc,.013*k,lambda p:.030*k*np.clip((hip+.02-p[:,2])/(.22*k),0,1))
def bocil(nm,resep,X,kulit,berat=0,tinggi=1.3,muda=.35,umur='child',muka={},**k):
    if muda:X=X+[(f'macrodetails/asian-male-child',-muda),(f'macrodetails/asian-male-baby',muda),(f'macrodetails/universal-male-child-averagemuscle-averageweight',-muda),(f'macrodetails/universal-male-baby-averagemuscle-averageweight',muda)]
    h=Bocil(nm,resep,age=umur,weight=berat,skin=kulit,extra=X,sleeve=.45,**k);R=muka.get('R',.125);f=(tinggi-1.75*R)/h.H['head'].z;h.o.scale=(f,)*3;h.f=f;botak(h);kulitbadan(h,kulit);h.K=Kepala(h,kulit,rona=muka.pop('pipi_',.55),**muka);HM.append(h);return h
RAMB=(.022,.014,.010);BDN=[('torso/torso-scale-horiz-decr',.7)]
def riki(bw=-.03):
    h=bocil('riki',{},BDN,(.56,.30,.175),0,1.26,muka=dict(R=.152));kaus(h,(.75,.03,.03),'riki.png',(.80,.77,.72),bawah=bw,celana=(.035,.075,.20));h.K.alis(RAMB,1.1);rambutgumpal(h,RAMB,'riki',4);return h
def tio():
    h=bocil('tio',dict(bahu=.04),BDN[:0]+[('stomach/stomach-pregnant-incr',.75)],(.47,.235,.13),1.15,1.24,muka=dict(R=.158,rahang=(1.0,.86,.66),pipi=.47,px=.52,pz=-.40,dagu=.32,dz=-.72,Re=.265,mx=.40,hid=.15,ml=.24,kup=.25));kaus(h,(.05,.42,.16),'tio.png',(.012,.27,.066),celana=(.20,.10,.055),lb=.016,bawah=.02);h.K.alis(RAMB,1.7,.9,.05);rambutgumpal(h,RAMB,'tio',7);return h
def dika():
    h=bocil('dika',dict(kaki=.96,bahu=.08),BDN,(.38,.185,.10),-.65,1.42,.05,muka=dict(R=.140,tinggi=1.05,rahang=(.74,.78,.70),rz=-.40,pipi=.30,px=.42,dagu=.24,dz=-.90,mul=-.56,Re=.275,mx=.37,ml=.28,kup=.30,hid=.125,hz=-.22));kaus(h,(.06,.42,.80),'dika.png',(.022,.30,.75),celana=(.80,.80,.80),lb=.024);h.K.alis(RAMB,1.15,1.05,0,.7,.25);rambutgumpal(h,RAMB,'dika',5);return h
def ucup():
    h=bocil('ucup',{},BDN,(.60,.34,.21),-.1,1.06,.60,muka=dict(R=.150,Re=.31,mx=.42,rahang=(.88,.80,.56),dz=-.68,mul=-.47,ml=.20,hid=.105,kup=.29,pz=-.30));kaus(h,(.42,.12,.62),'ucup.png',(.80,.45,.62),lb=.030,bawah=-.10,mel=.034,celana=(.05,.30,.32));h.K.alis(RAMB,.8,.75,.05,1.2);rambutgumpal(h,RAMB,'ucup',9);kacamatabulat(h);return h
def garis_(h,png,W,H_,bone,z,x=0,maju=.012):   # lembaran kecil di dada
    pass
def rikigede():
    h=bocil('gede',dict(kaki=1.,bahu=.0),[('torso/torso-scale-horiz-decr',.4)],(.52,.275,.16),-.15,1.70,0,'young',muka=dict(R=.138,tinggi=1.03,rahang=(.80,.80,.72),rz=-.40,pipi=.30,px=.43,dagu=.30,dz=-.92,mul=-.56,Re=.262,mx=.37,ml=.27,kup=.27,hid=.130,hz=-.22,pipi_=.3))
    kaus(h,(.62,.70,.78),'gede.png',(.56,.66,.76),lb=.013,mel=.012,bawah=-.02,celana=(.030,.034,.05),lutut=-.36);sepatu(h,mat('sptg',(.02,.018,.018),.35,coat=.4));h.K.alis(RAMB,1.35,1.02,0,.8,.12);rambutgumpal(h,RAMB,'gede',4);return h
def emaktio():
    h=bocil('emak',dict(kaki=.95,bahu=.0),[],(.50,.26,.15),.9,1.52,0,'young',muka=dict(R=.140,rahang=(.95,.84,.66),pipi=.44,px=.50,pz=-.38,dagu=.28,dz=-.74,Re=.255,mx=.39,hid=.13,ml=.25,kup=.01,pipi_=.6));kaus(h,(.70,.16,.34),None,lb=.02,lg=.80,celana=(.70,.16,.34),lutut=-.2);h.K.alis(RAMB,.8,.95,0,1.2)
    K=h.K;P=K.P0;f=((P[:,0]/.80)**2+((P[:,2]+.16)/.86)**2<1)&(P[:,1]<0);ix=np.where(~f)[0];mp={int(i):k for k,i in enumerate(ix)};m=mat('jilbab',(.10,.42,.44),.85,sheen=.3,bump=.1,bscale=12);Q=P[ix]*1.07;o=h.headobj('jbk',K.dunia_(Q),[tuple(mp[i] for i in p.vertices) for p in K.o.data.polygons if all(i in mp for i in p.vertices)],m,0);d=o.modifiers.new('S','SOLIDIFY');d.thickness=.006
    vs=[];fs=[];n=64;R=K.R;c=K.c   # bergo jatuh ke dada + daster melebar sampai betis
    for j in range(10):
        u=j/9;r=R*(.92+1.05*u**.8);z=c[2]-R*(.55+1.75*u);[vs.append(V((r*cs(2*pi*i/n)*(1+.04*sn(i*pi/4)*u),c[1]+R*.15+r*.80*sn(2*pi*i/n)*(1+.04*sn(i*pi/4)*u),z-.10*R*u*(sn(2*pi*i/n)<0)))) for i in range(n)]
        if j:fs+=[((j-1)*n+i,(j-1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i) for i in range(n)]
    o=h.headobj('jbk2',vs,fs,m,1);o.vertex_groups['head'].name='spine01';wz=h.H['spine04'].z;hz=h.H['upperleg01.L'].z;vs=[];fs=[];cy=h.H['spine05'].y
    for j in range(8):
        u=j/7;z=wz+(.22*hz-wz)*u;r=.19+.13*u;[vs.append(V((r*cs(2*pi*i/n)*(1+.05*u*sn(i*pi*9/32)),cy+r*.85*sn(2*pi*i/n)*(1+.05*u*sn(i*pi*9/32)),z))) for i in range(n)]
        if j:fs+=[((j-1)*n+i,(j-1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i) for i in range(n)]
    ds=mat('daster',(.70,.16,.34),.9,sheen=.2);pattern(ds,(.70,.13,.32),(.90,.62,.60),16);o=h.headobj('dst',vs,fs,ds,1);o.vertex_groups['head'].name='spine05';return h
def _tabung(vs,fs,P,r,tutup=False,n=10):
    b=len(vs);N=len(P)
    for i,p in enumerate(P):
        d=((P[(i+1)%N] if tutup else P[min(N-1,i+1)])-(P[i-1] if tutup or i else P[0])).normalized();u=d.cross(V((0,1,.013))).normalized();w=d.cross(u);vs+=[p+u*r*cs(2*pi*k/n)+w*r*sn(2*pi*k/n) for k in range(n)]
        if i or tutup:a=b+((i-1)%N)*n;c=b+i*n;fs+=[(a+k,a+(k+1)%n,c+(k+1)%n,c+k) for k in range(n)]
def kacamatabulat(h):
    KX=max(1.,h.eyeR*1.36/abs(h.eyeC[0].x));m=mat('kcb',(.03,.10,.42),.22,coat=.8);R_=h.eyeR*1.22;vs=[];fs=[];y=min(_hit(h,c.x+dx*R_,c.z+dz*R_)[0].y for c in h.eyeC for dx,dz in((0,1),(0,-1),(.8,0),(-.8,0)) if _hit(h,c.x+dx*R_,c.z+dz*R_)[0])-h.eyeR*.30;tl=float(np.abs(h.headP[:,0]).max())
    for c in h.eyeC:
        s=1 if c.x>0 else -1;cx=c.x*KX;_tabung(vs,fs,[V((cx+R_*cs(a*pi/20),y,c.z-.1*h.eyeR+R_*sn(a*pi/20))) for a in range(40)],h.eyeR*.11,True);_tabung(vs,fs,[V((cx+s*R_,y,c.z+.25*R_)),V((tl*s*.96,y+h.eyeR*2.2,c.z+.2*R_)),V((tl*s*.97,y+h.eyeR*5.2,c.z+.1*R_))],h.eyeR*.09)
        g=h.headobj('lensa',*(lambda e_:e_)(ell((cx,y,c.z-.1*h.eyeR),(R_,h.eyeR*.04,R_),32,16)),kaca('lensab',(.02,.03,.04),.03),0);g.visible_shadow=False
    c=h.eyeC[0];_tabung(vs,fs,[V((-abs(c.x)*KX+R_*.97,y,c.z+.1*R_)),V((0,y-h.eyeR*.1,c.z+.26*R_)),V((abs(c.x)*KX-R_*.97,y,c.z+.1*R_))],h.eyeR*.10);h.headobj('kcb',vs,fs,m,0)
def berdiri(h,**k):   # pose dasar dengan ukuran badan sendiri
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;q=h.H['upperarm01.L'];p={'foot.L':((.085,-.005,fz),(.15,-1,0),(0,0,.18)),'foot.R':((-.085,.005,fz),(-.15,-1,0),(0,0,-.18)),'hand.L':((q.x+.10,q.y-.05,hz+.0),(.6,1,0)),'hand.R':((-q.x-.10,q.y-.05,hz+.0),(-.6,1,0)),'curl.L':.35,'curl.R':.35};p.update(k);h.pose(p)
