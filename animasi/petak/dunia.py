"""Tempat Petak Umpet: banjir malam, rumah kebanjiran, genteng, halaman + jemuran, pengungsian, ban & perahu"""
WK_['badai']=dict(L=[(0,(.10,.135,.21)),(.08,(.085,.115,.19)),(.2,(.055,.08,.15)),(.45,(.030,.047,.10)),(1,(.015,.025,.06))],k=1.0,isi=1.9,sun=(0,(1,1,1)),el=30,aw=.55,halo=.0)
WK_['pagi']=dict(L=[(0,(1.,.74,.52)),(.08,(.92,.70,.60)),(.22,(.62,.64,.74)),(.5,(.36,.48,.68)),(1,(.18,.30,.55))],k=1.,isi=1.5,sun=(5.0,(1,.74,.48)),el=14,aw=.7,halo=.7)
WK_['emas']=dict(L=[(0,(1.,.62,.22)),(.10,(1.,.55,.20)),(.25,(.96,.50,.26)),(.5,(.62,.40,.40)),(1,(.28,.28,.46))],k=1.1,isi=1.7,sun=(11.,(1,.62,.28)),el=14,aw=.7,halo=1.2)
WK_['cerah']=dict(L=[(0,(1.,.78,.50)),(.08,(.90,.74,.60)),(.24,(.48,.64,.82)),(.55,(.20,.42,.74)),(1,(.10,.26,.58))],k=1.0,isi=1.35,sun=(8.5,(1,.76,.46)),el=30,aw=.9,halo=.6)
AIR=[]
def air(z=0,X=40,Y=60,c=(.060,.050,.040),om=1.,y0=-8,par=None):   # muka air keruh; ombak dari derau yang bergerak
    m=mat('air',c,.10);q=Simpul(m);B=bsdf(m);B.inputs['Specular IOR Level'].default_value=.7;g=q('ShaderNodeNewGeometry',out=0);w=q('ShaderNodeValue');AIR.append(w)
    a=q('ShaderNodeTexNoise',{'Vector':g,'W':w,'Scale':1.6,'Detail':3.},noise_dimensions='4D');b=q('ShaderNodeTexNoise',{'Vector':g,'W':w,'Scale':7.,'Detail':2.},noise_dimensions='4D');bp=m.node_tree.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55*om;bp.inputs['Distance'].default_value=.10;q.L.new(q.mt('ADD',a,q.mt('MULTIPLY',b,.22)),bp.inputs['Height']);q.L.new(bp.outputs[0],B.inputs['Normal'])
    o=ob('air',[(-X,y0,z),(X,y0,z),(X,Y,z),(-X,Y,z)],[(0,1,2,3)],m);return o
def ombak(t,v=.45):
    for w in AIR:w.default_value=t*v if not hasattr(w,'node') else 0
def beriak(h,z,r=.5,c=(.42,.45,.48)):   # buih tipis di sekeliling badan yang terendam
    pass
def bannya(R=.36,r=.135,par=None,c=(.020,.020,.022)):   # ban dalam truk
    e=emp();m=mat('ban',c,.38,coat=.25,noise=.15,scale=9);bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=72,minor_segments=26);o=bpy.context.object;o.data.materials.append(m);o.data.shade_smooth();o.parent=e
    for k in(.80,-.80):
        bpy.ops.mesh.primitive_torus_add(major_radius=R+r*cs(k)*1.0,minor_radius=.0055,major_segments=72,minor_segments=8);p=bpy.context.object;p.location=(0,0,r*sn(k));p.data.materials.append(m);p.data.shade_smooth();p.parent=e
    cyl('pentil',(0,-R+r*.55,r*.86),.007,.06,mat('pntl',(.6,.52,.3),.3,metal=1),par=e,N=12)
    for a in(.6,2.5,3.9,5.6):   # tambalan & tali
        t=mat('tbl',(.32,.05,.04),.7);p=sph('tb',((R+r*.55)*cs(a),(R+r*.55)*sn(a),r*.80),.045,t,(1,1,.25),e);p.rotation_euler=(0,.7,a)
    MV.append(e);return e
def pohonbj(z=-1.9,sd=2):   # pucuk pohon & atap tetangga muncul dari banjir
    for i,(x,y,h,c) in enumerate(((-4.6,11,5.6,.8),(4.4,13,6.4,-.7),(8.5,18,7,.6),(-9,17,6.6,-.6),(1.2,22,7.2,.5))):kelapa(x,y,h+z,1.15,c,i)
    dm=daunm('dmbj',(.030,.075,.022),(.10,.20,.05));daunan([(-3.0,6.4,z+2.3,.9),(-3.7,6.9,z+2.6,.8),(5.6,8.2,z+2.6,1.1),(4.9,8.7,z+2.2,.8)],1.2,2600,dm,3)
def tetangga(z=-1.9,ny=.9):
    for x,y,rz,c in((-6.4,10.5,.20,0),(-.6,14.5,.05,1),(5.4,12.5,-.18,5),(11,9.5,-.4,3)):rumahkp(x,y,rz,4.6,3.4,2.5,c,ny if c in(1,) else 0,teras=0).location.z=z
    A=[(-7.5,8.6,z+5.6-.32),(.8,10.2,z+5.6-.32),(8.6,8.8,z+5.6-.32)];[setattr(o,'location',o.location) for o in ()]
    b=mat('tlk',(.18,.16,.15),.8)
    for x,y,zz in A:cyl('tl',(x,y,z+2.8),.075,5.6,b,r2=.055,bev=0,N=12);box('pl',(x,y,zz-.03),(1.1,.08,.08),b,0)
    [kabel(a,b_,.6) for a,b_ in zip(A,A[1:])]
def malambanjir(z=0,ny=.9,dal=-1.9):   # kampung terendam, malam hujan
    langit('badai',0.);air(z);tetangga(z+dal,ny);pohonbj(z+dal);hj=mat('jauhb',(.012,.020,.034),1);[sph('jh',(x,40+3*sn(x),z),6.0+1.5*sn(x*1.7),hj,(1.6,.4,.6),noise=.25,seed=int(x)) for x in range(-36,37,9)]
    rg=random.Random(4)   # benda hanyut
    for i,(x,y) in enumerate(((-1.9,4.6),(2.3,6.0),(1.5,3.3))):o=[lambda:sandalj((.70,.10,.08),1.1),lambda:cyl('em',(0,0,0),.15,.24,mat('embr',(.70,.12,.10),.4),r2=.19,N=28),lambda:box('ky',(0,0,0),(.9,.12,.05),mat('kyh',(.16,.09,.05),.8),.01)][i]();o.location=(x,y,z+.02);o.rotation_euler=(.2*(i==1)*4,.1,rg.uniform(0,3))
def cahayabulan(k=1.):light('AREA',(-5,3.5,7),(0,.6,.6),620*k,3.5,(.42,.60,1.));light('AREA',(3.5,4.5,3.),(0,.5,.8),130*k,1.6,(.50,.68,1.))
def lentera(p,e=26,par=None,on=1):   # lampu badai kecil
    q=emp(p);b=mat('ltr',(.45,.05,.03),.35,metal=.3,coat=.4);cyl('l1',(0,0,-.09),.05,.045,b,par=q,N=24);cyl('l2',(0,0,.075),.038,.03,b,r2=.02,par=q,N=24);sph('l3',(0,0,-.005),.045,kaca('ltk',(1,.85,.6),.16),(1,1,1.35),q);sph('l4',(0,0,-.015),.016,NS('lta',(1,.55,.16),60),(1,1,1.9),q);batang([V((.045*cs(a),0,.07+.085*sn(a))) for a in np.linspace(0,pi,9)],.003,.003,b,6,q)
    [cyl('l5',(s*.050,0,-.005),.003,.16,b,bev=0,par=q,N=8) for s in(-1,1)];l=light('POINT',(0,-.02,.02),(0,0,0),e,.09,(1,.62,.28));l.parent=q;MV.append(q);return q
def atapbesar(z0=0,sd=0,rusak=0):   # genteng satu-satu: bubungan di y=0,z=z0; miring ke depan & belakang
    m=mat('gtb',(.30,.085,.045),.42,noise=.30,scale=3.,coat=.35);q=Simpul(m);a=q('ShaderNodeAttribute',attribute_name='wrn',out=2);q.warna(q.campur(a,(.20,.055,.032),(.40,.125,.062)));rg=np.random.default_rng(3);sw,sh,al=.24,.30,.50;vs=[];fs=[];co=[];nu=9
    for s,ny in((-1,9),(1,5)):
        for j in range(ny):
            for i in range(-19,20):
                x0=i*sw+(.5*sw if j%2 else 0);b=len(vs);dz=rg.uniform(-.008,.008);tl=rg.uniform(-.012,.012);w=rg.random()
                for k,(v,hh) in enumerate(((0.,.0),(1.12,.045))):
                    for u in range(nu):
                        f=u/(nu-1);x=x0+f*sw*1.04;h=.042*sn(f*2*pi+.6)+.016;d=(j+v)*sh;vs.append((x,s*d*cs(al)+s*(h+hh)*sn(al),z0-d*sn(al)+(h+hh+dz+tl*f)*cs(al)));co.append(w)
                for u in range(nu):x,y,z=vs[b+nu+u];vs.append((x,y-s*.018*sn(al),z-.030));co.append(w*.4)
                fs+=[(b+u,b+u+1,b+nu+u+1,b+nu+u) for u in range(nu-1)]+[(b+nu+u,b+nu+u+1,b+2*nu+u+1,b+2*nu+u) for u in range(nu-1)]
    jala('gtbs',vs,fs,m,smooth=True,col=co)
    for i in range(-14,15):o=cyl('nk',(i*.33,0,z0+.045),.115,.36,m,r2=.10,rot=(0,pi/2,0),bev=.01,N=18);o.scale=(1,1,1);o.location.z+=.006*(i%2)
class Sprei:   # kain jemuran besar yang bergerak; buka(u) menyingkap ke kiri
    def __init__(s,x,w,h,z,tex,y=0,par=None,sd=0,nx=44,nz=22,rgh=.9):
        s.a=(x,w,h,z,y,sd,nx,nz);m=bpy.data.materials.get('spr'+tex)
        if not m:
            m=mat('spr'+tex,(.9,.9,.9),rgh);q=Simpul(m);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(PT+'gbr/'+tex+'.png',check_existing=True);uv=q('ShaderNodeTexCoord',out=2);q.L.new(uv,t.inputs[0]);q.warna(t.outputs[0]);B=bsdf(m);tr=q('ShaderNodeBsdfTranslucent',{0:t.outputs[0]});x_=m.node_tree.nodes.new('ShaderNodeMixShader');x_.inputs[0].default_value=.38;out=next(n_ for n_ in m.node_tree.nodes if n_.type=='OUTPUT_MATERIAL');q.L.new(B.outputs[0],x_.inputs[1]);q.L.new(tr,x_.inputs[2])
            if tex=='kemeja':z_=m.node_tree.nodes.new('ShaderNodeMixShader');bg=q('ShaderNodeBsdfTransparent');q.L.new(t.outputs[1],z_.inputs[0]);q.L.new(bg,z_.inputs[1]);q.L.new(x_.outputs[0],z_.inputs[2]);x_=z_
            q.L.new(x_.outputs[0],out.inputs[0])
        P=[(0,0,0)]*(nx*nz);F=[(nx*j+i,nx*j+i+1,nx*(j+1)+i+1,nx*(j+1)+i) for j in range(nz-1) for i in range(nx-1)];s.o=ob('spr',P,F,m,par);uv=s.o.data.uv_layers.new(name='UVMap');[setattr(uv.data[l],'uv',((s.o.data.loops[l].vertex_index%nx)/(nx-1),1-(s.o.data.loops[l].vertex_index//nx)/(nz-1))) for l in range(len(s.o.data.loops))];s(0);BEKU or MV.append(s.o)
        for i in(.12,.5,.88):
            j=box('jpt',(x+w*i,y-.012,z+.005),(.014,.03,.075),mat('jpt%d'%int(i*10),(.75,.30,.10) if i<.5 else (.85,.80,.70),.6),.002);j.parent=par
    def __call__(s,t,angin=.5,buka=0.,lip=0.):
        x,w,h,z,y,sd,nx,nz=s.a;t=2. if BEKU else t;U=np.linspace(0,1,nx)[None,:];K=np.linspace(0,1,nz)[:,None];sg=.035*angin;g=.5+.5*math.sin(t*.9+sd);ww=w*(1-.74*buka);X=x+ww*U+.02*K*np.sin(U*7+t*1.4+sd);Y=y+K**1.3*(.10*angin*g+.30*angin*(.5+.5*math.sin(t*1.25+sd*2))*.8)+sg*(.3+K)*np.sin(U*11+t*2.6+sd)+.022*(.25+K)*np.sin(U*23+sd*3)+(.05*buka)*np.sin(U*44)-.25*lip*K;Z=z-h*K*(1-.05*angin*g)-.018*np.sin(U*pi)*1.;c=np.stack(np.broadcast_arrays(X,Y,Z),-1).reshape(-1,3);s.o.data.vertices.foreach_set('co',c.astype(np.float32).ravel());s.o.data.update()
def jemuranbesar(y=3.2,isi=(('sprei1',-1.9,1.55,1.40),('sprei2',-.25,1.65,1.42)),kem=1,x0=-2.1,x1=2.5,z=1.86):
    k=mat('kykp',(.22,.10,.045),.6);[(cyl('tj',(x,y,.95),.035,1.95,k,N=12),cyl('tj2',(x,y,z+.02),.022,.42,k,rot=(pi/2,0,0),N=10)) for x in(x0,x1)];batang(lengkung((x0,y,z+.01),(x1,y,z+.01),-.03,12),.006,.006,mat('tlj',(.7,.7,.7),.6),6);L=[Sprei(x,w,h,z,t,y,sd=i*1.7) for i,(t,x,w,h) in enumerate(isi)]
    if kem:L.append(Sprei(x1-.86,.74,.74,z,'kemeja',y,sd=5))
    return L
def halaman(w='cerah',liar=0,tua=0,az=-2.45):   # halaman rumah Arka
    langit(w,az);tanahlap('sore',liar,22000);ny={'cerah':0,'emas':0,'sore':1.2}.get(w,0);rumahkp(-2.6,6.6,.10,4.8,3.6,2.5,2,ny);rumahkp(4.6,10.2,-.18,4.6,3.4,2.5,3,ny);rumahkp(-9.5,9.0,.35,4.6,3.4,2.5,0,ny)
    for i,(x,y,h,c) in enumerate(((.9,13,7.4,.7),(7.6,15,7.8,.8),(-7.,14,7.6,-.6),(3.2,18,8.6,-.5))):kelapa(x,y,h,1.15,c,i)
    for i,(x,y,s) in enumerate(((1.3,8.8,1.05),(1.9,9.4,1.2),(7.4,9.4,.9))):pisang(x,y,s,i)
    pg=mat('pgbb',(.42,.27,.13),.85,noise=.25,scale=8);[cyl('pb',(x,8.2+.02*sn(x*9),.36+.03*sn(x*31)),.022,.74,pg,bev=0,N=6) for x in np.arange(.4,7,.17)];smk=[(x,8.6+.3*sn(x*5),.25,.42+.12*sn(x*3)) for x in np.arange(.4,8,1.1)]+[(x,8.8,.3,.5) for x in(-6.4,-5.6)];daunan(smk,.8,3600,daunm('dsmk',(.035,.11,.02),(.18,.30,.05)),9);hj=mat('jauhh',(.12,.20,.13),1);[sph('jh',(x,42+3*sn(x),0),6.0+1.5*sn(x*1.7),hj,(1.6,.4,.7),noise=.25,seed=int(x)) for x in range(-36,37,9)]
