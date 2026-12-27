import bmesh
def _qo(n,bm,m,loc,rot,sc,par,sm=True):
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();me.materials.append(m);sm and me.shade_smooth();o=bpy.data.objects.new(n,me);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=sc;o.parent=par;return o
def qbox(n,loc,size,m,bev=.008,rot=(0,0,0),sub=0,par=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=V((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    bev=min(bev,.45*min(size))
    if bev>.0008:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=2,profile=.5,affect='EDGES')
    o=_qo(n,bm,m,loc,rot,(1,1,1),par,False);return o
def qcyl(n,loc,r,h,m,r2=None,rot=(0,0,0),bev=.004,N=20,par=None):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=N,radius1=r,radius2=r if r2 is None else r2,depth=h);o=_qo(n,bm,m,loc,rot,(1,1,1),par)
    for f in o.data.polygons:
        if len(f.vertices)>4:f.use_smooth=False
    for e_ in o.data.edges:pass
    o.data.set_sharp_from_angle(angle=.7);return o
def qsph(n,loc,r,m,sc=(1,1,1),par=None):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r);return _qo(n,bm,m,loc,(0,0,0),sc,par)
HK=lambda:mat('hitam',(.02,.02,.022),.45);KGN=lambda:mat('kuningan',(.72,.48,.16),.25,metal=1);CR=lambda:mat('krm',(.75,.75,.76),.18,metal=1);PT_=lambda:mat('jpt',(.90,.88,.82),.5)
KAY=lambda:wood('rdk',(.30,.12,.04),(.48,.22,.08),.35)
def terpal(nm,x0,x1,y0,y1,zf,c,nx=26,ny=18):   # lembar terpal: zf(u,v)
    m=mat(nm,c,.42,noise=.22,scale=3,bump=.55,bscale=7,coat=.15);vs=[];fs=[]
    for j in range(ny+1):
        for i in range(nx+1):u,v=i/nx,j/ny;vs.append(V((x0+(x1-x0)*u,y0+(y1-y0)*v,zf(u,v))));i and j and fs.append(((j-1)*(nx+1)+i-1,(j-1)*(nx+1)+i,j*(nx+1)+i,j*(nx+1)+i-1))
    return ob(nm,vs,fs,m)
def brg(k,x,y,z,r=0,s=1,c=(.5,.1,.06),n=0):   # barang bekas; alas di z
    e=emp((x,y,z),r);e.scale=(s,)*3;nm=f'b{k}{n%7}';w=mat(nm+'w',c,.45,noise=.18,scale=6,coat=.2);hk,kg,cr=HK(),KGN(),CR()
    if k=='tv':
        qbox('tv',(0,0,.17),(.42,.34,.34),KAY() if n%2 else w,.02,par=e);qbox('tvl',(-.045,-.172,.18),(.29,.012,.26),hk,.012,par=e);qsph('tvk',(-.045,-.168,.18),.125,mat('tvk',(.05,.075,.07),.06,coat=1),(1,.12,.84),par=e)
        for i in(0,1):qcyl('tvp',(.155,-.176,.25-.075*i),.022,.02,cr,rot=(pi/2,0,0),par=e)
        for i in range(6):qbox('tvs',(.155,-.172,.125-.013*i),(.05,.004,.005),hk,0,par=e)
        for sg in(-1,1):qcyl('tva',(.09*sg,0,.46),.0035,.30,cr,rot=(0,sg*.45,0),par=e,bev=0)
    if k=='kipas':
        qcyl('kf',(0,0,.02),.10,.04,w,par=e);qcyl('kt',(0,0,.14),.014,.22,w,par=e);qcyl('km',(0,.045,.30),.045,.09,w,rot=(pi/2,0,0),par=e)
        for a in range(3):q=qsph('kb',(.062*cs(a*2.094+.4),-.035,.30+.062*sn(a*2.094+.4)),.058,mat('kbl',(.35,.55,.62),.3,coat=.3),(1,.10,.62),par=e);q.rotation_euler=(0,-(a*2.094+.4),0)
        for rr in(.145,.10,.05):q=bub('kr',[(rr+.0028*cs(a*pi/3),.0028*sn(a*pi/3)) for a in range(7)],cr,e,32);q.rotation_euler=(pi/2,0,0);q.location=(0,-.06,.30)
        for a in range(18):q=qcyl('kj',(.073*cs(a*pi/9),-.062,.30+.073*sn(a*pi/9)),.0016,.145,cr,rot=(0,pi/2-a*pi/9,0),par=e,bev=0)
    if k=='radio':
        qbox('rd',(0,0,.12),(.42,.13,.24),KAY() if n%2==0 else w,.018,par=e);qbox('rd2',(-.08,-.067,.12),(.22,.006,.17),mat('rdg',(.65,.55,.36),.9,noise=.3,scale=90,bump=1.,bscale=200),.002,par=e);qcyl('rdj',(.125,-.068,.15),.050,.008,PT_(),rot=(pi/2,0,0),par=e,N=40);qbox('rdn',(.125,-.074,.165),(.003,.002,.05),mat('jmr',(.8,.03,.02),.4),0,par=e);[qcyl('rdp',(.085+.08*i,-.075,.055),.018,.02,kg,rot=(pi/2,0,0),par=e) for i in(0,1)]
    if k=='buku':
        rg=np.random.default_rng(n);h=0
        for i in range(5+n%4):
            t=rg.uniform(.016,.035);cc=[(.55,.10,.07),(.08,.22,.36),(.72,.52,.14),(.12,.30,.18),(.50,.45,.38),(.30,.12,.28)][rg.integers(6)];q=emp((rg.uniform(-.012,.012),rg.uniform(-.01,.01),h+t/2),rg.uniform(-.2,.2));q.parent=e;qbox('bk',(0,0,0),(.15,.21,t),mat('bk%.2f'%cc[0],cc,.6),.002,par=q);qbox('bkk',(0,-.002,0),(.152*.96,.2135,t*.78),mat('kts',(.80,.74,.58),.9),0,par=q);h+=t
    if k=='panci':
        bub('pc',[(0,0),(.095,0),(.105,.012),(.108,.10),(.113,.104)],cr if n%2 else mat('blr',(.30,.46,.42),.3,coat=.6,noise=.35,scale=25),e,40);[qbox('pcg',(sg*.122,0,.085),(.03,.05,.008),hk,.003,par=e) for sg in(-1,1)]
    if k=='jam':jamdinding((x,y,z+.14*s),10+n%3,10+7*n%50,-.3,r=.12*s);[qcyl('jk',(x+a*s,y,z+.02),.008,.05,cr,bev=0) for a in(-.05,.05)];[qsph('jl',(x+a*s,y+.01,z+.285*s),.045*s,cr,(1,.6,.7)) for a in(-.06,.06)]
    if k=='teko':
        bub('kt',[(0,0),(.10,0),(.125,.05),(.115,.11),(.06,.155),(.045,.16),(.05,.17),(.02,.185),(0,.187)],w,e,40);qcyl('cr',(.15,0,.09),.018,.13,w,r2=.010,rot=(0,.8,0),par=e);o=bub('gg',[(.085+.007*cs(q*pi/5),.007*sn(q*pi/5)) for q in range(11)],hk,e,36);o.rotation_euler=(pi/2,0,0);o.location=(0,0,.17)
    if k=='sepatu':
        for sg in(-1,1):qsph('sp',(sg*.055,-.02,.040),.06,w,(.62,1.55,.62),par=e);qsph('sp2',(sg*.055,.045,.062),.045,w,(.75,.85,1.1),par=e);qbox('sps',(sg*.055,-.01,.010),(.075,.20,.02),PT_(),.009,par=e)
    if k=='kamera':
        qbox('kmb',(0,0,.045),(.14,.055,.085),hk,.01,par=e);qbox('kmt',(0,0,.092),(.14,.05,.018),cr,.006,par=e);qbox('kmp',(0,0,.108),(.045,.045,.022),cr,.006,par=e);qcyl('kml',(0,-.045,.045),.030,.04,cr,rot=(pi/2,0,0),par=e);qcyl('kmk',(0,-.066,.045),.023,.003,mat('klm',(.02,.03,.08),.03,coat=1),rot=(pi/2,0,0),par=e)
    if k=='kardus':qbox('kd',(0,0,.13),(.38,.28,.26),mat('kds',(.46,.30,.15),.9,noise=.12,scale=12,bump=.3,bscale=40),.004,par=e);qbox('kdl',(0,-.141,.13),(.38,.002,.045),mat('lkb',(.62,.45,.22),.35),0,par=e)
    if k=='setrika':qsph('st',(0,0,.03),.07,cr,(.75,1.5,.42),par=e);qbox('stg',(0,.01,.085),(.028,.13,.022),hk,.009,par=e);[qbox('stt',(0,.01+a,.065),(.02,.018,.05),hk,.004,par=e) for a in(-.05,.05)]
    if k=='telepon':qbox('tl',(0,0,.04),(.19,.17,.07),w,.022,par=e);qcyl('tlp',(0,-.03,.082),.052,.012,PT_(),rot=(.25,0,0),par=e);[qcyl('tll',(.034*cs(a*.62),-.03+.033*sn(a*.62),.090+.008*sn(a*.62)),.007,.004,hk,rot=(.25,0,0),par=e,bev=0) for a in range(9)];qcyl('tlg',(0,.045,.115),.016,.17,w,rot=(0,pi/2,0),par=e);[qsph('tlu',(sg*.09,.04,.105),.030,w,(1,1,.9),par=e) for sg in(-1,1)]
    if k=='kaset':
        for i in range(3):
            q=emp((.02*i,.015*i,.008+.0145*i),.25*i);q.parent=e;qbox('ks',(0,0,0),(.104,.066,.014),mat(f'kst{(n+i)%4}',[(.72,.10,.06),(.90,.62,.10),(.10,.34,.42),(.08,.08,.09)][(n+i)%4],.4,coat=.3),.002,par=q);qbox('ksl',(0,.005,.0076),(.086,.036,.0008),PT_(),0,par=q);[qcyl('ksb',(a,.004,.0082),.009,.001,hk,bev=0,par=q) for a in(-.021,.021)]
    if k=='gitar':
        g=KAY();qsph('gt1',(0,0,.17),.17,g,(1,.28,.95),par=e);qsph('gt2',(0,0,.40),.13,g,(1,.33,.95),par=e);qcyl('gtl',(0,-.052,.33),.045,.004,hk,rot=(pi/2,0,0),par=e,bev=0);qbox('gtn',(0,-.045,.70),(.045,.02,.50),wood('gtn',(.10,.04,.02),(.16,.07,.03),.4),.004,par=e);qbox('gth',(0,-.045,.99),(.065,.018,.12),hk,.006,par=e)
    return e
def baju(x,y,z,c,n=0):   # kaus gantung menghadap -Y
    m=mat(f'bj{n%6}',c,.95,sheen=.3,noise=.08,bump=.5,bscale=12);o=[(-.05,0),(-.20,-.05),(-.27,-.19),(-.19,-.23),(-.165,-.17),(-.17,-.56),(.17,-.56),(.165,-.17),(.19,-.23),(.27,-.19),(.20,-.05),(.05,0),(0,-.035)];vs=[V((x+a,y+.02*sn(a*40+n),z+b)) for a,b in o]+[V((x+a,y+.035+.02*sn(a*40+n),z+b)) for a,b in o];N=len(o);ob('bj',vs,[tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)],m)
    qcyl('hg',(x,y+.017,z+.05),.003,.11,CR(),bev=0)
def lapak(x,y,w,d,ct,seed,arah=1,h=.62):   # satu lapak: meja, terpal, barang, atap
    rg=np.random.default_rng(seed);qbox('lpm',(x,y,h/2),(w,d,h),mat(f'lp{seed%3}',[(.10,.20,.34),(.44,.13,.07),(.14,.28,.18)][seed%3],.8,noise=.15,scale=6,bump=.4,bscale=9),.012);W=wood('tg',(.22,.12,.06),(.36,.22,.12),.7)
    for a in(-1,1):
        for b in(-1,1):qcyl('tg',(x+a*(w/2+.02),y+b*(d/2+.02),1.18),.020,2.36,W,bev=0)
    terpal(f'atp{seed}',x-w/2-.30,x+w/2+.30,y-d/2-.22,y+d/2+.22,lambda u,v:2.34+.10*arah*(u-.5)*2-.16*sn(pi*u)*sn(pi*v)+.02*sn(u*19+v*7),ct)
    KS=['tv','kipas','radio','buku','panci','teko','sepatu','kardus','telepon','jam'];CS=[(.55,.10,.06),(.08,.26,.36),(.66,.46,.12),(.12,.32,.20),(.42,.38,.32)]
    for i in range(int(w/.36)):
        for j in range(int(d/.36)):brg(KS[rg.integers(len(KS))],x-w/2+.22+.37*i+rg.uniform(-.03,.03),y-d/2+.20+.36*j,h+.002,(pi/2*arah if abs(x)>1.2 else 0)*-1+rg.uniform(-.35,.35),rg.uniform(.72,.95),CS[rg.integers(5)],int(rg.integers(30)))
def bohlam(p,q,n=5,k=.12):
    a,b=V(p),V(q);pr=None;lp=mat('bhl',(1,.75,.38),.3);bsdf(lp).inputs['Emission Color'].default_value=(1,.62,.24,1);bsdf(lp).inputs['Emission Strength'].default_value=9.
    for i in range(n*3+1):
        u=i/(n*3);c=a.lerp(b,u);c.z-=k*4*u*(1-u)
        if pr is not None:d=c-pr;o=qcyl('kbl',(c+pr)*.5,.0045,d.length*1.03,HK(),bev=0);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        if i%3==1:qcyl('ft',c-V((0,0,.035)),.014,.05,HK(),bev=0);qsph('bl',c-V((0,0,.088)),.036,lp,(1,1,1.2))
        pr=c
def satukan(os_):   # gabung semua barang diam jadi satu mesh supaya ringan
    up();dg=bpy.context.evaluated_depsgraph_get();vs=[];mt=[];bm=bmesh.new()
    for o in os_:
        if o.type not in('MESH','FONT'):continue
        e=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(e,depsgraph=dg);me.transform(o.matrix_world);ix=[]
        for m in me.materials:
            if m not in mt:mt.append(m)
            ix.append(mt.index(m))
        n0=len(bm.faces);bm.from_mesh(me);bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]:f.material_index=ix[f.material_index] if f.material_index<len(ix) else 0
    me=bpy.data.meshes.new('pasar');bm.to_mesh(me);bm.free();[me.materials.append(m) for m in mt];o=bpy.data.objects.new('pasar',me);S.collection.objects.link(o)
    for q in os_:
        if q.type in('MESH','FONT','EMPTY'):bpy.data.objects.remove(q)
def pasar():
    global z0,box,cyl
    awal=set(S.objects);b0_,c0_=box,cyl;box,cyl=qbox,qcyl
    dunia((.80,.86,.95),.60);light('SUN',(3,-2,6),(0,3,0),2.6,col=(1,.84,.62));light('AREA',(-.2,-.5,2.25),(0,.35,.8),20,1.0,(1,.93,.82));light('AREA',(0,2.2,2.2),(0,3.6,.6),46,1.4,(1,.82,.58))
    qbox('jln',(0,8,-.02),(16,22,.04),mat('jln',(.21,.185,.16),.92,noise=.35,scale=5,bump=.8,bscale=22),0);rg=np.random.default_rng(3)
    for i in range(26):o=qbox('krts',(rg.uniform(-.8,.8),rg.uniform(1.6,8),.004),(rg.uniform(.05,.14),rg.uniform(.05,.12),.002),mat(f'krt{i%3}',[(.7,.64,.5),(.55,.42,.26),(.6,.6,.58)][i%3],.95),0);o.rotation_euler=(0,0,rg.uniform(0,3))
    # lapak depan (tempat kamu beli)
    qbox('mj',(0,.40,.35),(2.3,.92,.68),mat('mjk',(.30,.19,.10),.8,noise=.2,scale=8,bump=.5,bscale=16),.01);terpal('alas',-1.2,1.2,-.09,.90,lambda u,v:.703+.006*sn(u*23+v*5)*sn(v*17+2)+.004*sn(u*51),(.035,.13,.34));terpal('alasd',-1.2,1.2,-.095,-.085,lambda u,v:.70-.55*(1-v)+.02*sn(u*30),(.035,.13,.34),40,6);z0=.712
    for a in((-.40,.60,.30,'radio',(.5,.1,.06),0,.95),(-.70,.26,.5,'telepon',(.55,.06,.04),1,.95),(.30,.62,-.18,'jam',(.5,.1,.06),0,.85),(.06,.72,.2,'teko',(.10,.32,.20),2,.85),(.31,.36,.35,'kamera',(.5,.1,.06),0,.95),(-.13,.57,-.3,'buku',(.5,.1,.06),9,.62),(-.36,.40,.5,'kaset',(.5,.1,.06),1,1.),(.17,.47,-.3,'kaset',(.5,.1,.06),3,.95),(-.44,.24,.3,'kaset',(.5,.1,.06),0,1.),(.36,.14,-.4,'setrika',(.5,.1,.06),0,.85),(.72,.62,-.4,'buku',(.5,.1,.06),4,.95),(.80,.24,.6,'sepatu',(.34,.16,.07),3,.95),(-.86,.66,.2,'panci',(.5,.1,.06),2,.95),(.60,.12,.9,'kaset',(.5,.1,.06),2,1.)):brg(a[3],a[0],a[1],z0,a[2],a[6],a[4],a[5])
    for i in range(12):qcyl('kn',(.10+.042*(i%4)+.017*sn(i*5),.215+.036*(i//4)+.012*sn(i*9),z0+.003*(1+i%2)),.014,.003,[KGN(),CR()][i%2],bev=.0006)
    q=emp((-.10,.405,z0+.058),.06);q.rotation_euler=(1.12,0,.06);qbox('hg',(0,0,.0),(.22,.13,.004),mat('hgk',(.82,.68,.42),.9,noise=.1,scale=20,bump=.3,bscale=60),0,par=q);teks('SERBA\\n5.000'.replace('\\\\n','\\n').replace('\\n',chr(10)),(0,0,.004),.044,mat('hgt',(.65,.03,.02),.7),(0,0,0),q).data.extrude=.0002
    # rak & jemuran baju di belakang meja
    k=wood('rak',(.24,.13,.06),(.38,.22,.11),.7)
    for zz in(.45,1.0,1.52):qbox('rkp',(-1.12,1.50,zz),(1.0,.42,.03),k,.004)
    for sx in(-1.6,-.64):
        for sy in(1.31,1.69):qbox('rkt',(sx,sy,.95),(.04,.04,1.9),k,.004)
    for i,(kk,x,zz,s,c,n) in enumerate((('tv',-1.36,1.02,.92,(.42,.10,.07),1),('tv',-.90,1.02,.86,(.12,.26,.30),2),('kipas',-1.42,1.54,.92,(.10,.34,.38),1),('radio',-1.0,1.54,.80,(.5,.1,.06),2),('kardus',-1.36,.47,1.0,(.5,.1,.06),0),('panci',-.88,.47,1.1,(.5,.1,.06),2))):brg(kk,x,1.48,zz,.10*sn(i*3),s,c,n)
    qcyl('tb',(1.30,1.75,1.78),.013,1.75,CR(),rot=(0,pi/2,0),bev=0)
    for i,c in enumerate(((.60,.10,.08),(.10,.24,.42),(.74,.56,.16),(.14,.32,.20),(.62,.58,.50))):baju(.72+.30*i,1.74+.02*i,1.70,c,i)
    terpal('atap0',-2.0,2.2,-.25,1.95,lambda u,v:2.42-.10*v-.15*sn(pi*u)*sn(pi*v)+.02*sn(u*21),(.05,.24,.55))
    # lorong pasar
    for i,(x,y,c) in enumerate(((-2.0,3.6,(.75,.24,.05)),(2.0,3.9,(.05,.25,.52)),(-2.0,6.1,(.06,.30,.55)),(2.0,6.5,(.72,.42,.06)),(-2.0,8.6,(.10,.36,.22)),(2.0,9.0,(.72,.20,.06)))):lapak(x,y,1.5,1.7,c,i+2,1 if x<0 else -1)
    for i,(x,y,c) in enumerate(((-1.12,4.4,(.60,.12,.10)),(-1.12,4.0,(.14,.28,.44)),(1.12,5.7,(.70,.50,.14)),(1.12,5.3,(.16,.34,.22)))):baju(x,y,2.02,c,i+2)
    bohlam((-1.3,2.2,2.28),(1.3,2.5,2.30),5);bohlam((-1.3,4.9,2.3),(1.3,5.2,2.3),5);bohlam((-1.3,7.4,2.3),(1.3,7.5,2.3),5)
    for i in range(9):pohon(-5+1.25*i,14.5,1.3,2.6+.4*sn(i*4),60+i)
    qbox('tmb',(0,13.4,1.3),(16,.1,2.6),mat('tmb',(.55,.46,.36),.95,noise=.2,scale=3),0)
    box,cyl=b0_,c0_
    satukan([o for o in S.objects if o not in awal])
    g=[]
    for n,x,y,r in(('tm2',.42,1.30,.05),('tw4',-.55,3.5,-1.9),('tm0',.52,4.9,1.6),('tw3',-.28,6.6,.3)):h=buat(n);h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);g.append(h)
    return g
