"""Badut Lonceng: kerah kipas, lima lonceng perak (yang tengah terbalik), topeng keramik, kepala selalu miring ke kanan."""
UNGU=(.066,.034,.082);KNG=(.31,.225,.095);PRK=lambda:mat('perak',(.80,.80,.78),.32,metal=.75,noise=.25,scale=60,bump=.15,bscale=50)
def tekstopeng():
    m=mat('topeng',(.8,.75,.65),.27,coat=.45,bump=.05,bscale=40);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(RD+'tekstur/topeng.png',check_existing=True);u=m.node_tree.nodes.new('ShaderNodeUVMap');m.node_tree.links.new(u.outputs[0],t.inputs[0]);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color']);return m
def warnabelah(m,a,b,kot=0):   # dua warna: kiri/kanan badan bergantian (atas-bawah dibalik)
    N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);A=N.new('ShaderNodeAttribute');A.attribute_name='sisi';x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(A.outputs['Fac'],x.inputs[0]);x.inputs[6].default_value=(*a,1);x.inputs[7].default_value=(*b,1);i=B.inputs['Base Color'];[L.remove(l) for l in list(i.links)];L.new(x.outputs[2],i)
def sisi_(o,f):
    a=o.data.attributes.new('sisi','FLOAT','POINT');a.data.foreach_set('value',np.array([f(v.co) for v in o.data.vertices],np.float32))
def lonceng(e,s=1.,balik=0):   # lonceng kecil bertangkai; titik asal = gantungan
    p=PRK();q=emp();q.parent=e;q.scale=(s,s,s*(-1 if balik else 1));bub('lc',[(0,-.010),(.010,-.010),(.016,-.016),(.021,-.032),(.024,-.050),(.034,-.066),(.036,-.070),(.033,-.070),(.022,-.052),(.018,-.032),(.0,-.016)],p,q,40);cyl('lt',(0,0,-.004),.0035,.018,p,par=q,bev=0,N=10);sph('ld',(0,0,-.066),.0085,p,par=q);sph('lg',(0,0,.006),.007,p,(1,.5,1),par=q);return q
def badut(bs=1.20):
    X=XK+[('neck/neck-scale-vert-incr',1.),('torso/torso-scale-horiz-decr',1.0)]+D2('armslegs/upperarm-scale-vert-incr',1.5)+D2('armslegs/lowerarm-scale-vert-incr',2.3)+D2('armslegs/hand-fingers-length-incr',3.0)+D2('armslegs/lowerleg-scale-vert-incr',1.2)+D2('armslegs/upperleg-scale-vert-incr',.6)
    h=Tokoh('badut',skin=(.30,.28,.25),shirt=UNGU,pants=KNG,hair=None,long=True,extra=X,weight=-.8);buang(h,'bulu','mata','gigi','lidah','alis');h.br=[];h.cm0=h.nk0=0;h.lid0=0
    import bmesh   # kepala asli dibuang, diganti topeng + tudung
    zc=h.H['jaw'].z-.02;W_={g.index:g.name for g in h.body.vertex_groups};bm=bmesh.new();bm.from_mesh(h.body.data);dl=bm.verts.layers.deform.active;bu=[v for v in bm.verts if v.co.z>h.H['neck02'].z+.02 and abs(v.co.x)<.14];bmesh.ops.delete(bm,geom=bu,context='VERTS');bm.to_mesh(h.body.data);bm.free()
    m=h.body.data.materials[0];N=m.node_tree.nodes;[m.node_tree.links.remove(l) for l in list(bsdf(m).inputs['Base Color'].links)];bsdf(m).inputs['Base Color'].default_value=(.46,.43,.37,1);bsdf(m).inputs['Roughness'].default_value=.85;istirahat(h.body);kusam(m,(.12,.10,.08),9.,.6,.4)   # sarung tangan kusam
    hz=h.H['upperleg01.L'].z;kn=h.H['lowerleg01.L'].z
    # baju & celana longgar berkerut
    for o,kk in((h.shirt,1.),(h.pants,1.35)):
        me=o.data;me.calc_normals_split() if hasattr(me,'calc_normals_split') else None;nr=[v.normal.copy() for v in me.vertices];co=[v.co.copy() for v in me.vertices]
        for v,n,c in zip(me.vertices,nr,co):
            if o is h.shirt:
                ln=abs(c.x)>.19 and c.z<9;d=abs(c.x);wr=max(0,min(1,(d-.20)/.10));uj=max(0,min(1,(h.H['wrist.L'].x+.0-d)/.05));k=(.012 if not ln else .020*uj+.003);k*=max(.25,min(1,(h.H['neck01'].z-c.z)/.10))
            else:k=.026*max(0,min(1,(hz+.10-c.z)/.18))*max(.15,min(1,(c.z-h.H['foot.L'].z-.03)/.09))
            f=nz.fractal(V((c.x*9,c.y*9,c.z*15)),.7,2,4);f2=sn(c.z*(64 if abs(c.x)<.2 else 30)+c.x*46+4*nz.noise(c*7));v.co=c+n*(k+.008*f+.0045*f2)
        istirahat(o)
    sisi_(h.shirt,lambda c:1. if c.x>0 else 0.);sisi_(h.pants,lambda c:0. if c.x>0 else 1.)
    for o in(h.shirt,h.pants):warnabelah(o.data.materials[0],UNGU,KNG);kusam(o.data.materials[0],(.045,.034,.028),5.,.80,.8)
    # kancing pompon
    yf=float(h.P[(abs(h.P[:,0])<.03)&(h.P[:,2]>hz)&(h.P[:,2]<h.H['spine01'].z)][:,1].min());pm=mat('pompon',(.055,.022,.075),.98,sheen=.5,noise=.4,scale=90,bump=1.,bscale=120)
    for i in range(3):
        z=h.H['spine02'].z+.02-.155*i;g=h.shirt;pts=[v.co.y for v in g.data.vertices if abs(v.co.x)<.03 and abs(v.co.z-z)<.03];y=min(pts) if pts else yf;o=pasang(h,'pmp',ell((0,y-.018,z),(.036,.030,.036),20,14),pm,'spine02' if i<1 else 'spine03')
        for v in o.data.vertices:d=V((v.co.x,v.co.y-y+.018,v.co.z-z));v.co+=d*.30*nz.noise(d*160)
    # sepatu panjang
    P=h.P
    for q in('.L','.R'):
        f=P[(h.W['foot'+q]>.5)&(P[:,2]<h.H['foot'+q].z+.02)];lo,hi=f.min(0),f.max(0);c=(lo+hi)/2;sm=mat('sptb',(.032,.020,.026),.38,coat=.4,bump=.3,bscale=30)
        pasang(h,'sp',ell((c[0],c[1]-.05,.052),(.066,.205,.060)),sm,'foot'+q);pasang(h,'sp2',ell((c[0],c[1]-.215,.066),(.088,.095,.072)),sm,'foot'+q);pasang(h,'sl',ell((c[0],c[1]-.075,.012),(.078,.245,.016)),mat('solb',(.36,.29,.17),.8),'foot'+q)
    # tudung + topeng
    HP=h.headP;C0=V((0,float((HP[:,1].min()+HP[:,1].max())/2),h.eyeC[0].z-.012));rx,ry,rz=.090,.108,.142
    sm=mat('tudung',UNGU,.95,sheen=.2,bump=.4,bscale=40);vs,fs=ell(C0+V((0,.012,.004)),(rx*1.02,ry,rz*1.0),48,30);h.headobj('tudung',vs,fs,sm,0);istirahat(h.o.children[-1]);kusam(sm,(.030,.022,.030),7,.7,.6)
    vs=[];fs=[];uv=[];n=150
    ff=lambda x,z,a,b,s,t:math.exp(-((x-a)/s)**2-((z-b)/t)**2)
    for j in range(n+1):
        for i in range(n+1):
            a=-1+2*i/n;b=-1+2*j/n;u=a*math.sqrt(1-b*b/2);v=b*math.sqrt(1-a*a/2);lb=1.03+.03*v-.20*max(0,-v-.25)**1.3;r2=min(1,u*u+v*v);d=(1-r2)**.5
            d=d**.82;dz=.0;dz-=.016*(ff(u,v,-.40,.155,.17,.13)+ff(u,v,.40,.185,.18,.14));dz+=.010*(ff(u,v,-.40,.40,.26,.10)+ff(u,v,.40,.43,.26,.10));dz+=.016*ff(u,v,0,-.10,.085,.17)+.014*ff(u,v,0,-.21,.10,.07);dz+=.009*(ff(u,v,-.52,-.24,.20,.17)+ff(u,v,.52,-.22,.20,.17));dz-=.005*ff(u,v,.05,-.55,.30,.05);dz+=.006*ff(u,v,.05,-.70,.16,.08);dz-=.003*ff(u,v,0,-.36,.05,.05)
            dz*=min(1,(1-r2)*6);vs.append(C0+V((u*rx*1.05*lb,-(ry*.52+.056*d+dz),v*rz*1.02)));uv.append((.5+u/2,.5+v/2))
            if i and j:q=j*(n+1)+i;fs.append((q-n-2,q-n-1,q,q-1))
    # tepi melengkung ke belakang menempel tudung
    for k in range(len(vs)):
        u,v=uv[k][0]*2-1,uv[k][1]*2-1;r2=u*u+v*v
        if r2>.55:w=(r2-.55)/.45;vs[k]+=V((0,.052*w*w,0))
    o=h.headobj('topeng',vs,fs,tekstopeng(),0);dt=o.data.uv_layers.new().data
    for p in o.data.polygons:
        for l,vi in zip(p.loop_indices,p.vertices):dt[l].uv=uv[vi]
    d=o.modifiers.new('S','SOLIDIFY');d.thickness=.006;d.offset=-1
    for q,vz in((-.40,.155),(.40,.185)):   # bola mata hitam basah di balik lubang
        x=q*rx*1.05*1.03;z=C0.z+vz*rz*1.02;y=C0.y-(ry*.52+.056*(1-q*q-vz*vz)**.41-.012);h.headobj('mh',*ell((x,y+.0055,z),(.0125,.0095,.0105),24,16),mat('mthitam',(.001,.001,.0015),.06,coat=1),0)
    # rambut keriting kusam di kedua sisi
    rg=np.random.default_rng(11);vs=[];fs=[]
    for sg in(-1,1):
        for _ in range(520):
            th=rg.uniform(-.9,1.0);p=C0+V((sg*rx*.98*cs(th*.55),.022+rg.uniform(-.034,.050),.030+.062*th));d=V((sg*1.,rg.normal()*.45+.1,.25+.5*th+rg.normal()*.45)).normalized();L=rg.uniform(.05,.115);s1=d.cross(V((0,0,1))).normalized();s2=d.cross(s1);ph=rg.uniform(0,6.3);R_=rg.uniform(.004,.011);w=.0011;b0=len(vs);m_=13;tw=rg.uniform(9,16)
            for k in range(m_):
                t=k/(m_-1);a=ph+t*tw;c=p+d*L*t+(s1*cs(a)+s2*sn(a))*R_*min(1,t*4)+V((0,0,-.030*t*t));vs+=[c-s2*w,c+s1*w,c+s2*w]
                if k:q=b0+3*k;fs+=[(q-3,q-2,q+1,q),(q-2,q-1,q+2,q+1)]
    h.headobj('kriting',vs,fs,mat('kriting',(.20,.125,.045),.75,sheen=.2),0)
    # topi kerucut kecil, ujungnya lunglai
    vs=[];fs=[];n=40;m_=16
    for k in range(m_+1):
        t=k/m_;r_=.062*(1-t)**.9+.002;ax=.030+.10*t*t;z=C0.z+rz-.016+.185*t-.055*t**3
        for i in range(n):a=2*pi*i/n;f=1+.05*sn(a*5+t*9)*t+.04*nz.noise(V((cs(a)*2,sn(a)*2,t*6)));vs.append(V((ax+r_*f*cs(a),C0.y+.018+r_*f*sn(a),z+(-.020*((r_*cs(a))/.062)**2 if k<3 else 0))))
        if k:
            for i in range(n):q=(k-1)*n;fs.append((q+i,q+(i+1)%n,q+n+(i+1)%n,q+n+i))
    tm=mat('topik',KNG,.95,sheen=.2,bump=.3,bscale=50);o=h.headobj('topik',vs,fs,tm,1);istirahat(o);kusam(tm,(.05,.035,.025),8,.8,.6);o=h.headobj('ujungt',*ell((.133,C0.y+.018,C0.z+rz+.118),(.021,.021,.021),18,12),pm,0)
    # kerah kipas berlipit dua lapis
    nk=h.H['neck01'];zk=nk.z+.030;yk=nk.y-.012
    def kerah(R0,R1,lp,am,tilt,z0,c1,c2,nm,sd):
        vs=[];fs=[];m1=lp*10;nr=12;w=[]
        for j in range(nr+1):
            t=j/nr;r_=R0+(R1-R0)*t
            for i in range(m1):
                a=2*pi*i/m1;x=sn(a*lp);lip=am*t**.8*(x*(1.25-.25*x*x));rr=r_*(1+.018*t*nz.noise(V((cs(a)*3,sn(a)*3,sd)))*2)
                y=rr*sn(a);z=lip+tilt*y+.030*t*t-.055*max(0,-sn(a))*t+.018*t*nz.noise(V((cs(a)*2,sn(a)*2,sd+4)));vs.append(V((rr*cs(a),yk+y*.93,z0+z)));w.append(t)
            if j:
                for i in range(m1):q=(j-1)*m1;fs.append((q+i,q+(i+1)%m1,q+m1+(i+1)%m1,q+m1+i))
        mt=mat(nm,c1,.9,sheen=.25,bump=.25,bscale=120);o=pasang(h,nm,(vs,fs),mt,'spine01');istirahat(o);a_=o.data.attributes.new('sisi','FLOAT','POINT');a_.data.foreach_set('value',np.array([1. if t>.90 else 0. for t in w],np.float32));warnabelah(mt,c1,c2);kusam(mt,(.07,.05,.04),6,.75,.5);d=o.modifiers.new('S','SOLIDIFY');d.thickness=.003;return o
    kerah(.060,.355,30,.020,.16,zk-.012,(.46,.39,.27),UNGU,'krh1',1.);kerah(.058,.250,26,.017,.12,zk+.022,(.105,.050,.140),KNG,'krh2',7.)
    # lima lonceng di tepi depan kerah; yang tengah terbalik (menghadap ke atas)
    h.lc=[]
    for i,g in enumerate((-62,-32,0,32,62)):
        a=math.radians(-90+g);R1=.350;y=R1*sn(a);z=.16*y+.030-.055*max(0,-sn(a));e=emp();lonceng(e,1.05 if i!=2 else 1.15,i==2);e.location=(0,0,0);h.lc.append((e,V((R1*cs(a),yk+y*.93-(.006 if i!=2 else .012),zk-.012+z-(.008 if i!=2 else .098)))));[HM and None]
    h.o.scale=(bs,)*3;h.C0=C0;HM.append(h);return h
def lipatlonceng(h,t=0,goyang=(0,0,0,0,0)):   # lonceng menempel di kerah; dipanggil setelah pose
    bpy.context.view_layer.update();M_=h.o.matrix_world@h.pm['spine01']@h.rest['spine01'].inverted()
    for i,(e,p) in enumerate(h.lc):e.matrix_world=M_@MX.Translation(p)@Euler((goyang[i]*sn(t*23),goyang[i]*cs(t*19),0)).to_matrix().to_4x4()
def berdiri(h,t=0,miring=.30,toleh=0.,tunduk=.10,g=(0,)*5,**k):   # diam total; kepala selalu miring ke kanannya
    s=1.;p=dict(root=((0,0,0),(0,0,0)),spine=(.05,0,0),neck=(.12+tunduk*.4,miring*.35,toleh*.4),head=(tunduk*.6-.02,miring*.65,toleh*.6),**{'hand.L':((.235,.0,h.H['upperleg01.L'].z-.17),(.4,1,0),(.02,-.10,-1),(-1,0,0)),'hand.R':((-.235,.0,h.H['upperleg01.L'].z-.17),(-.4,1,0),(-.02,-.10,-1),(1,0,0)),'curl.L':.16,'curl.R':.13});p.update(k);diri(h,**p);lipatlonceng(h,t,g)
