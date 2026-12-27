"""Benda-benda: remote waktu, kucing, bakwan, sapu, sandal, bendera, foto"""
def bmesh_rr(n,w,l,h,r,m,par=None,z=0,seg=8,bv=.002):   # lempeng bersudut bulat
    vs=[];pr=[]
    for cx,cy,a0 in((w/2-r,l/2-r,0),(-w/2+r,l/2-r,pi/2),(-w/2+r,-l/2+r,pi),(w/2-r,-l/2+r,1.5*pi)):
        for k in range(seg+1):a=a0+pi/2*k/seg;pr.append((cx+r*cs(a),cy+r*sn(a)))
    N=len(pr);vs=[V((x,y,z-h/2)) for x,y in pr]+[V((x,y,z+h/2)) for x,y in pr];fs=[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]
    o=ob(n,vs,fs,m,par)
    if bv:b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=3;b.limit_method='ANGLE';b.angle_limit=.6;o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def simbol(pts,z,m,par,s=1.,loc=(0,0)):   # poligon datar
    vs=[];fs=[]
    for poly in pts:
        b=len(vs);vs+=[V((loc[0]+x*s,loc[1]+y*s,z)) for x,y in poly];fs.append(tuple(range(b,len(vs))))
    return ob('sim',vs,fs,m,par,False)
TRI=lambda x,d=1:[(x-d*.5,-.6),(x+d*.5,0),(x-d*.5,.6)][::d]
def tulis(s,loc,size,m,par):o=teks(s,loc,size,m,(0,0,0),par);o.data.extrude=.0001;return o
class Remote:
    def __init__(s,layar='18:55'):
        e=s.e=emp();bd=mat('rbd',(.022,.021,.023),.38,coat=.35,bump=.05,bscale=900);ky=wood('rky',(.20,.070,.022),(.40,.17,.055),.32,(30,3,30));bsdf(ky).inputs['Coat Weight'].default_value=.6;kr=mat('rkr',(.62,.60,.56),.24,metal=1);kn=mat('rkn',(.70,.46,.16),.28,metal=1);W_,L_,H_=.056,.182,.021;s.W,s.L,s.H=W_,L_,H_
        N=kr.node_tree.nodes;L=kr.node_tree.links;t=N.new('ShaderNodeTexCoord');p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(1400,14,1);no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1;L.new(t.outputs['Object'],p.inputs[0]);L.new(p.outputs[0],no.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[3].default_value=.16;r.inputs[4].default_value=.42;L.new(no.outputs[0],r.inputs[0]);L.new(r.outputs[0],bsdf(kr).inputs['Roughness'])
        bmesh_rr('badan',W_,L_,H_,.010,bd,e,0,8,.0035);bmesh_rr('kayu',W_+.0022,L_*.93,H_*.42,.010,ky,e,-.0005,8,.0016);bmesh_rr('garis',W_+.0010,L_+.0010,.0010,.0105,kn,e,.0058,8,.0003)
        zt=H_/2;bmesh_rr('muka',W_-.009,L_-.012,.0016,.0065,kr,e,zt+.0002,8,.0005);s.zt=zt=zt+.0010
        # layar
        ly=.058;bmesh_rr('blay',.041,.032,.0030,.004,bd,e,zt+.0010,6,.0010).location.y=ly;bmesh_rr('bkn',.0418,.0328,.0012,.0043,kn,e,zt+.0006,6,.0004).location.y=ly
        s.lm=mat('rlay',(.02,.05,.045),.10,coat=.6);bsdf(s.lm).inputs['Emission Color'].default_value=(.06,.30,.24,1);bsdf(s.lm).inputs['Emission Strength'].default_value=.35;bmesh_rr('lay',.035,.026,.0008,.002,s.lm,e,zt+.0026,6,0).location.y=ly
        s.tm=mat('rtx',(.3,1,.85),1,emit=2.6);s.t=tulis(layar,(0,ly-.0015,zt+.0032),.0125,s.tm,e);s.t2=tulis('HARI INI',(0,ly+.0082,zt+.0032),.0042,s.tm,e);s.bt=[]
        for k in range(4):o=box('bat',(.0085+.0021*k,ly-.0098,zt+.0032),(.0015,.0024,.0002),s.tm,0,par=e);s.bt.append(o)
        # tombol
        kt=mat('rkt',(.045,.045,.05),.62,bump=.05,bscale=700,sheen=.2);wh=mat('rwh',(.85,.83,.76),.6);s.b={}
        def tb(nm,x,y,w,l,m_,sy,r_=.0032,z=.0034):
            q=emp();q.parent=e;q.location=(x,y,zt);bmesh_rr('lub',w+.0022,l+.0022,.0009,r_+.0008,bd,e,zt+.0002,6,0).location=(x,y,0);bmesh_rr('tb',w,l,z,r_,m_,q,z/2,6,.0008);sy and simbol(sy,z+.00012,wh,q,.0044);s.b[nm]=q;return q
        tb('mundur',-.0142,.026,.0125,.0115,kt,[TRI(-.45,-1),TRI(.45,-1)]);tb('pause',0,.026,.0125,.0115,kt,[[(-.55,-.6),(-.15,-.6),(-.15,.6),(-.55,.6)],[(.15,-.6),(.55,-.6),(.55,.6),(.15,.6)]]);tb('cepat',.0142,.026,.0125,.0115,kt,[TRI(-.45),TRI(.45)])
        tb('play',0,.0105,.0265,.0110,mat('rpl',(.05,.20,.17),.55,bump=.05,bscale=700),[TRI(0)],.0050);tb('volk',-.0165,-.0045,.0100,.0100,kt,[[(-.6,-.14),(.6,-.14),(.6,.14),(-.6,.14)]],.0048);tb('volt',.0165,-.0045,.0100,.0100,kt,[[(-.6,-.14),(.6,-.14),(.6,.14),(-.6,.14)],[(-.14,-.6),(.14,-.6),(.14,-.15),(-.14,-.15)],[(-.14,.15),(.14,.15),(.14,.6),(-.14,.6)]],.0048);tulis('VOL',(0,-.0045,zt+.0008),.0052,bd,e)
        for i in range(6):tb(f'n{i}',(-.0142,0,.0142)[i%3],-.0205-.0115*(i//3),.0115,.0080,kt,None,.0025,.0028);tulis(str(i+1),(s.b[f'n{i}'].location.x,s.b[f'n{i}'].location.y,zt+.00295),.0050,wh,e)
        # tombol merah + cincin peringatan
        y=-.0585;cyl('cin',(0,y,zt+.0008),.0108,.0020,kn,par=e,bev=.0005,N=48);cyl('cin2',(0,y,zt+.0016),.0092,.0012,bd,par=e,bev=.0003,N=48);q=emp();q.parent=e;q.location=(0,y,zt+.0018);rm=mat('rmr',(.72,.012,.010),.22,coat=.8);bsdf(rm).inputs['Emission Color'].default_value=(1,.03,.02,1);bsdf(rm).inputs['Emission Strength'].default_value=.35;ob('mrh',*ell((0,0,.0008),(.0078,.0078,.0038),36,18),rm,q);s.b['merah']=q
        tulis('JANGAN',(0,-.0745,zt+.0008),.0056,mat('rjg',(.60,.02,.015),.6),e);tulis('WAKTU-9000',(0,.0785,zt+.0008),.0048,bd,e)
        for x in(-1,1):
            for y in(-1,1):cyl('skr',(x*.0200,y*.0800,zt+.0005),.0016,.0010,kn,par=e,bev=.0002,N=16);box('sl',(x*.0200,y*.0800,zt+.00105),(.0022,.0004,.0002),bd,0,rot=(0,0,x+y),par=e)
        # antena & lampu
        cyl('ant0',(.018,L_/2+.004,.002),.0030,.012,kn,rot=(pi/2,0,0),par=e,bev=.0006,N=20)
        for i,(r_,l) in enumerate(((.0020,.022),(.0015,.022),(.0010,.022))):cyl('ant',(.018,L_/2+.019+.021*i,.002),r_,l,mat('rcr',(.8,.8,.8),.12,metal=1),rot=(pi/2,0,0),par=e,bev=0,N=16)
        sph('antk',(.018,L_/2+.074,.002),.0030,kn,par=e);s.led=mat('rled',(1,.12,.02),.2,emit=3.);sph('led',(-.0165,L_/2-.0125,zt+.0006),.0016,s.led,par=e)
        o=ob('ir',*ell((-.006,L_/2,.001),(.012,.0035,.0055),24,12),mat('rir',(.10,.008,.012),.06,coat=1),e);MV.append(e)
    def tekan(s,nm,k):s.b[nm].scale.z=1-.55*k
    def layar(s,a,b=None,on=1.,bat=4):
        s.t.data.body=a
        if b is not None:s.t2.data.body=b
        for o in(s.t,s.t2):o.hide_render=on<.05
        for i,o in enumerate(s.bt):o.hide_render=on<.05 or i>=bat
        s.tm.node_tree.nodes;bsdf(s.tm).inputs['Emission Strength'].default_value=2.6*on;bsdf(s.lm).inputs['Emission Strength'].default_value=.35*on
def genggam(h,rem,q='.R',geser_=(0,0,0),arah=(0,0,1)):   # remote di telapak: panjangnya melintang jari, muka ke arah telapak
    up();w=h.o.matrix_world;g=lambda n:(w@h.pm[n+q]).translation;f2,f5,wr=g('finger2-1'),g('finger5-1'),g('wrist');mid=(f2+f5)*.5;ax=(f2-f5).normalized();fw=(mid-wr).normalized();inn=fw.cross(ax).normalized()*(1 if q=='.L' else -1);inn=-inn if inn.dot(V(arah))<0 else inn
    ax=(ax-inn*ax.dot(inn)).normalized();X_=ax.cross(inn);p=mid+inn*(.0135+rem.H/2+geser_[2])+fw*(-.012+geser_[0])+ax*(.012+geser_[1]);R_=M((X_,ax,inn)).transposed();rem.e.matrix_world=M.Translation(p)@R_.to_4x4();return p,X_,ax,inn
def kucing(warna=0):   # kucing oranye melompat, menghadap -X
    e=emp();mb=bpy.data.metaballs.new('kc');mb.resolution=.012;mb.render_resolution=.010;mb.threshold=.45;o=bpy.data.objects.new('kc',mb);S.collection.objects.link(o)
    def B(p,r,s=(1,1,1),d=None):
        q=mb.elements.new(type='ELLIPSOID');q.co=p;q.radius=r*1.75;q.size_x,q.size_y,q.size_z=[max(.05,x) for x in s]
    def rantai(P,r0,r1,n=9):
        for i in range(n):
            u=i/(n-1)*(len(P)-1);k=min(int(u),len(P)-2);p=V(P[k]).lerp(V(P[k+1]),u-k);q=mb.elements.new(type='BALL');q.co=p;q.radius=(r0+(r1-r0)*i/(n-1))*1.75
    rantai([(-.13,0,.030),(-.02,0,.035),(.13,0,.0)],.060,.064,10);rantai([(-.15,0,.045),(-.215,0,.085)],.050,.046,4)   # badan & leher
    B((-.250,0,.105),.062,(1,.98,.92));B((-.292,0,.088),.030,(1,1.15,.75));[B((-.268,y*.026,.088),.030) for y in(-1,1)]
    for y,dz in((-.036,0),(.036,.022)):rantai([(-.125,y,.0),(-.20,y*1.05,-.028+dz),(-.285,y*1.0,-.010+dz)],.030,.0165,10);B((-.300,y,-.006+dz),.0215,(1.2,1,.8))
    for y,dz in((-.038,0),(.038,-.018)):rantai([(.12,y,-.005),(.150,y*1.1,-.060+dz),(.225,y,-.075+dz),(.300,y,-.110+dz)],.044,.0150,13);B((.318,y,-.116+dz),.0205,(1.3,1,.75))
    rantai([(.170,0,.020),(.235,0,.060),(.290,.012,.120),(.330,.02,.185),(.385,.02,.215)],.024,.0165,15)
    up();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);k=bpy.data.objects.new('kucing',me);S.collection.objects.link(k);k.parent=e;me.shade_smooth()
    import bmesh
    m=mat('bulu',(.62,.26,.06),.9);N=m.node_tree.nodes;L=m.node_tree.links;at=me.attributes.new('wr','FLOAT_COLOR','POINT');a_=(.66,.27,.055);g_=(.33,.105,.018);p_=(.88,.80,.68)
    for i,v in enumerate(me.vertices):
        x,y,z=v.co;st=sn(x*92+3.2*nz.noise(v.co*18)+abs(y)*20);kp=x<-.19
        if kp:st=sn(abs(y)*210+x*30+2*nz.noise(v.co*25)) if z>.115 else -1
        w=max(0,min(1,(st-.15)*2.2));c=[a_[q]*(1-w)+g_[q]*w for q in range(3)];pt=max(0,min(1,(-.028-z)/.02)) if -.13<x<.13 else 0
        if x<-.283 and x>-.33 and z>.05:pt=1-max(0,min(1,(z-.098)/.01))
        if x<-.283 and z<.03 or x>.300 and z<-.08:pt=1
        c=[c[q]*(1-pt)+p_[q]*pt for q in range(3)];at.data[i].color=(*c,1)
    A=N.new('ShaderNodeAttribute');A.attribute_name='wr';L.new(A.outputs['Color'],bsdf(m).inputs['Base Color']);bsdf(m).inputs['Sheen Weight'].default_value=.4;me.materials.clear();me.materials.append(m)
    # bulu halus dari helai digambar (kurva jadi satu mesh tipis)
    bm=me.copy();rg=np.random.default_rng(2);vs=[];fs=[];cl=[];me.calc_loop_triangles();ar=np.array([t.area for t in me.loop_triangles]);pr=ar/ar.sum();T=me.loop_triangles;vn=me.vertices
    for t in rg.choice(len(T),52000,p=pr):
        t=T[int(t)];a,b,c=[vn[i] for i in t.vertices];u,v=rg.random(2);(u,v)=(u,v) if u+v<1 else (1-u,1-v);w=1-u-v;p=a.co*w+b.co*u+c.co*v;n=(a.normal*w+b.normal*u+c.normal*v).normalized();x=p.x
        fl=V((1,0,-.25)) if x<.16 else V((.8,0,-.4)) if p.z<.02 else V((.5,0,.8));fl=fl-n*fl.dot(n);fl=fl.normalized() if fl.length>1e-4 else n;l=(.0095 if x>-.19 else .0055)*(1.5 if x>.2 and p.z>.03 else 1)*rg.uniform(.7,1.3)
        if x<-.285 and p.z>.05:l*=.45
        d=(fl*.86+n*.50+V(rg.normal(size=3)*.16)).normalized();s_=d.cross(n).normalized()*.00052;b0=len(vs);vs+=[p-s_,p+s_,p+d*l*.6-s_*.7,p+d*l*.6+s_*.7,p+d*l+fl*l*.15];fs+=[(b0,b0+1,b0+3,b0+2),(b0+2,b0+3,b0+4)];co=at.data[t.vertices[0]].color;jt=rg.uniform(.82,1.22);cl+=[(co[0]*jt,co[1]*jt,co[2]*jt,1)]*5
    f=ob('helai',vs,fs,m,e);q=f.data.attributes.new('wr','FLOAT_COLOR','POINT');q.data.foreach_set('color',np.array(cl,np.float32).ravel())
    # telinga, mata, hidung, kumis
    pk=mat('kpk',(.70,.30,.26),.6)
    for y in(-1,1):
        P_=[V((-.262,y*.014,.158)),V((-.232,y*.054,.150)),V((-.248,y*.050,.212)),V((-.222,y*.024,.158))];t_=ob('tl',P_,[(0,1,2),(1,3,2),(3,0,2)],m,e);q=t_.data.attributes.new('wr','FLOAT_COLOR','POINT');q.data.foreach_set('color',np.array([(*a_,1),(*a_,1),(*g_,1),(*a_,1)],np.float32).ravel());t_.modifiers.new('U','SUBSURF').levels=2;t_.modifiers['U'].render_levels=2
        d=[P_[0]*.72+P_[1]*.14+P_[2]*.14,P_[1]*.72+P_[0]*.14+P_[2]*.14,P_[2]*.72+P_[0]*.14+P_[1]*.14];ob('tl2',[p+V((-.0025,0,0)) for p in d],[(0,1,2)],pk,e,False)
        c=V((-.300,y*.0265,.117));sph('mt',c,.0150,mat('kmt',(.42,.55,.06),.05,coat=1),(.75,1,1),par=e);sph('mp',c+V((-.0078,y*.0010,.0008)),.0088,mat('kmp',(.004,.004,.005),.05,coat=1),(.55,.95,1.05),par=e);sph('mk',c+V((-.0128,-.003,.0045)),.0020,mat('kmk',(1,1,1),.2,emit=1.5),par=e)
        for j in range(4):
            p=V((-.322,y*.015,.083-.003*j));q=p+V((.010+.01*j,y*(.065+.004*j),.018-.012*j));dd=q-p;o=cyl('ks',(p+q)/2,.00042,dd.length,mat('kks',(.9,.88,.84),.5),r2=.0001,bev=0,N=6,par=e);o.rotation_euler=dd.to_track_quat('Z','Y').to_euler()
    ob('hd',*ell((-.3275,0,.0955),(.0050,.0075,.0048),16,10),pk,e);o=ob('ml',*ell((-.3205,0,.0725),(.0060,.0095,.0070),16,10),mat('kml',(.16,.02,.02),.5),e);MV.append(e);return e
def bakwan(seed=1,par=None):
    m=mat('bkw',(.72,.36,.07),.55,bump=.9,bscale=140,noise=.35,scale=55,coat=.25);e=emp();e.parent=par;sph('bk',(0,0,0),.036,m,(1.1,.9,.42),par=e,noise=.55,seed=seed)
    rg=np.random.default_rng(seed)
    for i in range(22):
        a=rg.uniform(0,2*pi);r=rg.uniform(.004,.034);c=[(.75,.22,.02),(.10,.32,.05),(.80,.70,.40)][i%3];o=box('sy',(r*cs(a)*1.05,r*sn(a)*.85,.0135*(1-(r/.040)**2)+.003),(.013,.0022,.0018),mat(f'bs{i%3}',c,.5),.0006,rot=(rg.uniform(-.5,.5),rg.uniform(-.5,.5),a*3),par=e)
    return e
def sapu(par=None):   # sapu ijuk; z = sepanjang gagang
    e=emp();e.parent=par;cyl('gg',(0,0,.55),.0125,1.05,mat('sgg',(.80,.10,.09),.35,coat=.4),par=e);cyl('kr',(0,0,.03),.075,.07,mat('skr',(.08,.20,.42),.4),r2=.018,par=e);rg=np.random.default_rng(3);vs=[];fs=[]
    for i in range(1500):
        x=rg.uniform(-1,1);y=rg.uniform(-1,1);p=V((x*.085,y*.022,0));q=V((x*.17+rg.normal()*.008,y*.045+rg.normal()*.008,-.23+rg.uniform(-.02,.02)-.02*abs(x)));b=len(vs);vs+=[p-V((.0012,0,0)),p+V((.0012,0,0)),q+V((.0007,0,0)),q-V((.0007,0,0))];fs.append((b,b+1,b+2,b+3))
    ob('ij',vs,fs,mat('sij',(.035,.022,.014),.85),e);MV.append(e);return e
def sandal(warna=(.05,.18,.45),putus=False,par=None,kiri=1):   # sandal jepit
    e=emp();e.parent=par;P_=[]
    for i in range(40):t=2*pi*i/40;y=.130*sn(t);w=.040+.012*sn(t)+.004*sn(2*t);P_.append((w*cs(t)*1.0+kiri*.006*max(0,sn(t))**2,y))
    def lp(n,z0,z1,m,k=1.):N=len(P_);vs=[V((x*k,y*k,z)) for z in(z0,z1) for x,y in P_];o=ob(n,vs,[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)],m,e);b=o.modifiers.new('b','BEVEL');b.width=.002;b.segments=2;b.limit_method='ANGLE';b.angle_limit=.7;return o
    lp('sol',0,.010,mat('sdb'+str(warna),warna,.7,bump=.2,bscale=60));lp('sol2',.010,.019,mat('sdw',(.80,.78,.72),.8,noise=.12,scale=20,bump=.5,bscale=160));tm=mat('sdt'+str(warna),warna,.45);A0=V((0,.082,.019))
    for x in(-1,1):
        E=V((x*.040,-.030,.016));Q=[A0,V((x*.014,.062,.040)),V((x*.036,.015,.046)),E]
        if putus and x>0:Q=[A0,V((.010,.074,.034)),V((.045,.060,.052)),V((.082,.066,.022))]
        d=bpy.data.curves.new('tl','CURVE');d.dimensions='3D';d.bevel_depth=.0042;d.resolution_u=12;s_=d.splines.new('NURBS');s_.points.add(3);s_.use_endpoint_u=True;s_.order_u=4;[setattr(s_.points[i],'co',(*q,1)) for i,q in enumerate(Q)];d.materials.append(tm);o=bpy.data.objects.new('tl',d);S.collection.objects.link(o);o.parent=e
    return e
def bendera(loc,h=2.1,rz=0,par=None):   # bendera kuning di tiang bambu
    e=emp(loc,rz);e.parent=par;cyl('tb',(0,0,h/2),.016,h,mat('bmb',(.52,.40,.16),.6,noise=.2,scale=8),par=e);m=mat('kng',(.95,.62,.015),.85,sheen=.3);n=26;k=14
    vs=[V((.02+.46*i/n,.0,h-.04-.34*j/k)) for j in range(k+1) for i in range(n+1)];fs=[(a,a+1,a+n+2,a+n+1) for j in range(k) for i in range(n) for a in[(n+1)*j+i]];o=ob('bdr',vs,fs,m,e);bs=[v.co.copy() for v in o.data.vertices];tr=o.modifiers.new('S','SOLIDIFY');tr.thickness=.002
    def f(t):
        for v,b in zip(o.data.vertices,bs):u=(b.x-.02)/.46;v.co=V((b.x-.05*u*u,.075*u*sn(5.2*u-5.5*t+b.z*2)+.03*u*sn(9*u-8*t),b.z-.10*u*u+.02*u*sn(4*u-4*t)))
        o.data.update()
    f(0);MV.append(e);return f
def bingkaifoto(par=None,w=.40,h=.52,gbr='/home/user/animasi/remote/foto.png'):
    e=emp();e.parent=par;k=mat('bfk',(.05,.022,.010),.25,coat=.8);g=mat('bfg',(.70,.46,.16),.28,metal=1)
    for x in(-1,1):box('bf',(x*(w/2+.018),0,0),(.040,.030,h+.076),k,.007,par=e);box('bg',(x*(w/2+.0),-.012,0),(.008,.012,h),g,.002,par=e)
    for z in(-1,1):box('bf',(0,0,z*(h/2+.018)),(w+.076,.030,.040),k,.007,par=e);box('bg',(0,-.012,z*(h/2)),(w,.012,.008),g,.002,par=e)
    m=mat('ftm',(.4,.4,.4),.35)
    if os.path.exists(gbr):t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(gbr);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color'])
    o=ob('ft',[V((-w/2,-.004,-h/2)),V((w/2,-.004,-h/2)),V((w/2,-.004,h/2)),V((-w/2,-.004,h/2))],[(0,1,2,3)],m,e,False);d=o.data.uv_layers.new().data
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):d[i].uv=q
    pt=mat('pta',(.012,.012,.014),.55,sheen=.5);ob('pita',[V((w/2-.17,-.020,h/2+.036)),V((w/2-.10,-.020,h/2+.036)),V((w/2+.036,-.020,h/2-.10)),V((w/2+.036,-.020,h/2-.17))],[(0,3,2,1)],pt,e,False);return e
def bunga(loc,n=40,r=.16,c=((.85,.80,.72),(.80,.55,.05),(.70,.10,.14)),seed=1,tb=.16,par=None):   # rangkaian kecil
    rg=np.random.default_rng(seed);e=emp(loc);e.parent=par;dn=mat('dnb',(.04,.14,.03),.7)
    for i in range(n):
        a=rg.uniform(0,2*pi);b=rg.uniform(0,1)**.6*pi/2;p=V((r*sn(b)*cs(a),r*sn(b)*sn(a),tb+r*.75*cs(b)));sph('bn',p,rg.uniform(.018,.030),mat(f'bnm{i%len(c)}',c[i%len(c)],.8,sheen=.3),(1,1,.75),par=e,noise=.5,seed=i)
        if i%2:o=ob('dn',[V((0,0,0)),V((.012,.03,.004)),V((0,.075,-.01)),V((-.012,.03,.004))],[(0,1,2,3)],dn,e);o.location=p*.92;o.rotation_euler=(rg.uniform(-.5,.7),rg.uniform(-.5,.5),a-pi/2)
    cyl('vs',(0,0,tb/2),.05,tb,mat('vsm',(.80,.78,.74),.2,coat=.6),r2=.075,par=e);return e
