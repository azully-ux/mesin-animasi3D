"""Hotel. python3 set.py SHOT awal akhir folder (env sama dengan parkir/set.py)"""
_p=open('/home/user/animasi/parkir/set.py').read();exec(compile(_p.split("if shot=='A0':")[0],'awal','exec'));HT='/home/user/animasi/hotel/'
KM=.0
def lampu(loc,tgt,e,size,col=(1,.93,.70),sy=None):return light('AREA',loc,tgt,e,size,col,sy)
def nosamp(m):m.cycles.emission_sampling='NONE';return m
def garis(name,c1,c2,ax,per,rough=.9,mix=.5):   # wallpaper bergaris, pakai posisi dunia
    m=mat(name,c1,rough);N=m.node_tree.nodes;L=m.node_tree.links;g=N.new('ShaderNodeNewGeometry');x=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],x.inputs[0]);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=6.2832/per;L.new(x.outputs[ax],k.inputs[0]);s=N.new('ShaderNodeMath');s.operation='SINE';L.new(k.outputs[0],s.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);r.color_ramp.elements[1].position=mix;L.new(s.outputs[0],r.inputs[0])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=6;L.new(g.outputs['Position'],n.inputs['Vector']);q=N.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type='MULTIPLY';q.inputs[0].default_value=.30;L.new(r.outputs[0],q.inputs[6]);L.new(n.outputs[0],q.inputs[7]);L.new(q.outputs[2],bsdf(m).inputs['Base Color']);return m
def gb(m,f,em=0):
    t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(HT+f);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color'])
    if em:m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Emission Color']);bsdf(m).inputs['Emission Strength'].default_value=em
    return m
def lembar(n,w,h,m,par=None):   # bidang bergambar menghadap -y
    o=ob(n,[V((-w/2,0,-h/2)),V((w/2,0,-h/2)),V((w/2,0,h/2)),V((-w/2,0,h/2))],[(0,1,2,3)],m,par,False);u=o.data.uv_layers.new().data
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):u[i].uv=q
    return o
CK=lambda:(mat('wpx',(.30,.40,.40),.85,noise=.05,scale=2,bump=.15,bscale=40),)*2
KRM=lambda:mat('krem',(.70,.64,.54),.6)
MRM=lambda:tile('marmer',(.70,.66,.60),(.60,.56,.50),(.34,.30,.26),.9,.12)
def plafon(x0,x1,y0,y1,z,step=2.4,xs=(0,),nyala=lambda i:1):   # langit-langit polos + lampu bola
    box('plf',((x0+x1)/2,(y0+y1)/2,z+.05),(x1-x0,y1-y0,.1),mat('plfm',(.70,.67,.61),.9),0);on=nosamp(mat('bola',(1,.86,.62),1,emit=3.0));br=mat('kuningan',(.78,.52,.18),.25,metal=1);y=y0+step/2
    while y<y1:
        for x in xs:cyl('dud',(x,y,z-.02),.13,.05,br,bev=0);sph('bola',(x,y,z-.14),.15,on)
        y+=step
def dinjen(yb,X,H_,n,lw,z0,z1,m,sky,kus):   # dinding belakang dengan jendela tinggi yang benar-benar bolong
    jr=2*X/n;xs=[-X+jr*(i+.5) for i in range(n)];e=[-X]+[q for x in xs for q in(x-lw/2,x+lw/2)]+[X]
    for i in range(0,len(e),2):box('dj',((e[i]+e[i+1])/2,yb,H_/2),(e[i+1]-e[i],.16,H_),m,0)
    for x in xs:
        box('dj',(x,yb,z0/2),(lw,.16,z0),m,0);box('dj',(x,yb,(z1+H_)/2),(lw,.16,H_-z1),m,0)
        for q in(-lw/2,0,lw/2):box('ks',(x+q,yb-.05,(z0+z1)/2),(.06,.10,z1-z0+.06),kus,0)
        for z in(z0,z0+(z1-z0)*.7,z1):box('ks',(x,yb-.05,z),(lw+.06,.10,.06),kus,0)
    if sky:o=box('sky',(0,yb+9,5),(60,.1,30),nosamp(sky),0);o.visible_shadow=False
def karpet(n='krp',a=(.26,.045,.035),b=(.44,.25,.07),s=2.6):return pattern(mat(n,a,.98,sheen=.4),a,b,s)
def pintu(par,no,buka=0,lebar=.92,H_=2.08):   # pintu menghadap -y lokal, engsel kiri
    k=mat('kusenm',(.30,.13,.05),.5);d=wood('daunp',(.20,.075,.025),(.33,.14,.05));br=mat('kuningan',(.78,.52,.18),.25,metal=1)
    for x in(-lebar/2-.045,lebar/2+.045):box('ks',(x,-.02,H_/2),(.09,.14,H_+.09),k,par=par)
    box('ks',(0,-.02,H_+.045),(lebar+.18,.14,.09),k,par=par);e=emp((-lebar/2,0,0),buka);e.parent=par
    box('dn',(lebar/2,0,H_/2),(lebar,.05,H_),d,par=e)
    for z,h in((.55,.72),(1.45,.80)):box('pn',(lebar/2,-.03,z),(lebar-.26,.025,h),d,.014,par=e)
    sph('gg',(lebar-.09,-.085,1.0),.034,br,par=e);cyl('gg2',(lebar-.09,-.045,1.0),.018,.07,br,rot=(pi/2,0,0),par=e);cyl('gg3',(lebar-.09,-.03,1.0),.042,.012,br,rot=(pi/2,0,0),par=e)
    box('plt',(lebar/2,-.05,1.56),(.27,.018,.13),mat('plat2',(.85,.55,.13),.45,coat=.4),.012,par=e);teks(no,(lebar/2,-.062,1.56),.098,mat('nom',(.05,.02,.01),.5),par=e);return e
def lorong(buka=None,L_=30):
    wx,wy=CK();W2=1.35;H_=2.7;kr=KRM();box('lt',(0,L_/2-5,-.05),(W2*2,L_,.1),wood('lantaik',(.16,.07,.03),(.26,.12,.05),.35),0);box('rn',(0,L_/2-5,.004),(1.75,L_,.012),mat('runner',(.20,.018,.035),.98,noise=.1,scale=6,sheen=.5),0)
    for s in(-1,1):box('rng',(s*.78,L_/2-5,.0115),(.035,L_,.002),mat('emasr',(.62,.40,.14),.8),0)
    for s in(-1,1):
        gap=[] if not(buka and s==1) else [(buka[0]-.46,buka[0]+.46)];ys=[-5]+[q for g in gap for q in g]+[L_-5]
        for i in range(0,len(ys),2):
            c=(ys[i]+ys[i+1])/2;w=ys[i+1]-ys[i];box('dd',(s*(W2+.05),c,H_/2),(.1,w,H_),wy,0);box('wn',(s*(W2-.006),c,.46),(.016,w,.92),kr,0);box('wn2',(s*(W2-.016),c,.93),(.035,w,.045),kr,.005);box('pl',(s*(W2-.016),c,.07),(.03,w,.14),kr,0);box('cr',(s*(W2-.03),c,H_-.05),(.06,w,.10),kr,.01)
        if gap:box('dd',(s*(W2+.05),buka[0],2.39),(.1,.92,.62),wy,0)
    yb=L_-5;box('ujg',(0,yb,1.35),(3,.1,2.8),wx,0);box('jd',(0,yb-.06,1.45),(1.5,.02,1.9),nosamp(mat('senja',(.62,.60,.95),1,emit=2.4)),0);[box('jk',(x,yb-.09,1.45),(.06,.05,1.96),kr,0) for x in(-.75,0,.75)];[box('jk',(0,yb-.09,z),(1.56,.05,.06),kr,0) for z in(.5,1.6,2.4)]
    plafon(-W2,W2,-5,L_-5,H_,3.0);k=100
    for i in range(9):
        for s in(-1,1):
            y=.9+i*3.0+(0 if s==1 else 1.5);k+=1;no={(0,1):str(KN[0]),(0,-1):str(KN[1]),(1,1):str(KN[2])}.get((i,s),str(200+k%90))
            if y>yb-.6:continue
            e=emp((s*(W2-.03),y,0),-s*pi/2)
            if not(buka and s==1 and i==0):pintu(e,no)
            if i<7:q=mat('kn',(.7,.46,.16),.3,metal=.9);ly=y+1.5;box('sk',(s*(W2-.03),ly,1.72),(.05,.09,.16),q);cyl('skl',(s*(W2-.12),ly,1.84),.055,.17,nosamp(mat('kap',(1,.74,.42),.8,emit=1.8)),r2=.085,bev=0)
    dunia((.50,.52,.66),.13);[lampu((0,y,2.55),(0,y,0),e,.9,(1,.84,.64)) for y,e in((-2,36),(1.6,46),(5.2,38),(9,40),(14,50))];lampu((0,yb-.4,1.5),(0,0,.4),90,1.5,(.62,.64,1))
KN=(107,108,109)
def jas(h,jk,km=(.85,.84,.80),ds=(.45,.02,.02),lebar=.35,vb=.27,kancing=None,lp=None):
    o=h.shirt;at=o.data.attributes.new('rp','FLOAT_VECTOR','POINT')
    for k,q in enumerate(o.data.vertices):at.data[k].vector=q.co
    m=o.data.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;A_=N.new('ShaderNodeAttribute');A_.attribute_name='rp';X_=N.new('ShaderNodeSeparateXYZ');L.new(A_.outputs['Vector'],X_.inputs[0]);nk=h.H['neck01'].z
    def mt(op,p,q=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i_,u in enumerate((p,q)):
            if u is None:continue
            if isinstance(u,(int,float)):n.inputs[i_].default_value=u
            else:L.new(u,n.inputs[i_])
        return n.outputs[0]
    def mx(f,a,b):
        n=N.new('ShaderNodeMix');n.data_type='RGBA';L.new(f,n.inputs[0])
        for i_,u in((6,a),(7,b)):
            if isinstance(u,tuple):n.inputs[i_].default_value=(*u,1)
            else:L.new(u,n.inputs[i_])
        return n.outputs[2]
    x,y,z=X_.outputs;ax=mt('ABSOLUTE',x);dp=mt('LESS_THAN',y,float(h.H['spine02'].y)-.02);tg=mt('MULTIPLY',mt('MAXIMUM',mt('SUBTRACT',z,nk-vb),0.),lebar)
    v=mt('MULTIPLY',dp,mt('LESS_THAN',ax,tg));kr=mt('MULTIPLY',dp,mt('LESS_THAN',ax,mt('MULTIPLY',tg,1.55)));bl=mt('MULTIPLY',mt('MULTIPLY',dp,mt('LESS_THAN',ax,.0035)),mt('LESS_THAN',z,nk-vb));col=mx(kr,jk,lp or tuple(q*.45 for q in jk));col=mx(bl,col,tuple(q*.3 for q in jk));col=mx(v,col,km)
    if ds:col=mx(mt('MULTIPLY',v,mt('LESS_THAN',ax,.021)),col,ds)
    L.new(col,bsdf(m).inputs['Base Color'])
    if kancing:
        q=mat('kcg',kancing,.25,metal=.9);P=[]
        for i in range(3):
            for s in(-1,1):
                xx=s*.05;zz=nk-vb-.03-.075*i;r=h.bv.ray_cast(V((xx,-.6,zz)),V((0,1,0)))[0]
                if r:pasang(h,'kc',ell((xx,r.y-.026,zz),(.011,.007,.011),12,8),q,'spine03')
def topidome(h,col,naik,tg,pom=None,pita=None,miring=0):
    z0=h.eyeC[0].z+naik;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();c=(y0+y1)/2;ry=(y1-y0)/2+.012;rx=np.abs(q[:,0]).max()+.012;top=h.top+tg-z0;n=40;m=mat('tpd',col,.9,bump=.5,bscale=70,sheen=.4)
    def kulit(pf,mm,nm):
        vs=[];fs=[]
        for j,(k,z) in enumerate(pf):
            for i in range(n):f=2*pi*i/n;vs.append(V((rx*k*cs(f),c+ry*k*sn(f),z0+z-.016*sn(f))))
            if j:
                for i in range(n):p=(j-1)*n+i;w=(j-1)*n+(i+1)%n;fs.append((p,w,w+n,p+n))
        h.headobj(nm,vs,fs,mm,0)
    kulit([(max(.01,abs(cs(j/8*1.5708))**.55),top*sn(j/8*1.5708)) for j in range(9)],m,'dome');kulit([(1.0,-.012),(1.07,-.012),(1.09,.012),(1.07,.036),(1.0,.036)],mat('pitat',pita or tuple(q*.7 for q in col),.9,bump=.5,bscale=70),'pita')
    if pom:h.headobj('pom',*ell((0,c,z0+top+.02),(.036,.036,.034)),mat('pomm',pom,.95,bump=.8,bscale=40),0)
def resep():   # resepsionis: kakek gemuk, kumis putih melintir, kacamata bulat
    q=lambda d,n,w:[(f'{d}/{p}-{n}',w) for p in 'lr'];X=[('macrodetails/asian-male-old',-1.),('macrodetails/caucasian-male-old',1.),('head/head-round',.7),('head/head-fat-incr',.7),('nose/nose-volume-incr',.8),('nose/nose-scale-horiz-incr',.6),('nose/nose-hump-incr',.6),('nose/nose-point-down',.5),('chin/chin-width-incr',.7),('chin/chin-jaw-drop-incr',.6),('mouth/mouth-scale-horiz-incr',.4)]+q('cheek','cheek-volume-incr',.8)+q('eyes','eye-bag-incr',.6)+q('ears','ear-scale-incr',.6)
    h=Human('resep',age='old',weight=.75,skin=(.62,.37,.27),shirt=(.24,.012,.02),pants=(.035,.02,.025),long=True,hair='pendek',hairc=(.62,.60,.57),tipis=True,extra=X)
    for o in list(h.o.children):
        if 'helai' in o.name:bpy.data.objects.remove(o)
    jas(h,(.24,.012,.02),(.86,.82,.74),(.03,.02,.02),kancing=(.9,.62,.2),lp=(.10,.006,.01));sepatu(h,mat('sptresep',(.02,.015,.015),.3));h.peci();o=[c for c in h.o.children if 'peci' in c.name][0];o.data.materials[0]=mat('pillm',(.28,.012,.022),.8,sheen=.5)
    mc=h.P[:13380][h.L[:13380]>.6].mean(0);wt=mat('kumisp',(.80,.78,.74),.8,bump=.6,bscale=60);n=14   # kumis melintir
    for sg in(-1,1):
        vs=[];fs=[]
        for i in range(n+1):
            u=i/n;x=sg*(.002+.060*u);z=mc[2]+.0175-.016*sn(u*2.2)+.030*max(0,u-.55)**1.2*1.6;rr=.0098*(1-u)**.6*(.7+.6*sn(min(1,u*2.2)*1.57))+.0012;r_=h.bv.ray_cast(V((min(.045,abs(x))*sg,-.6,mc[2]+.014)),V((0,1,0)))[0];y=(r_.y if r_ else mc[1])-.006
            for j in range(10):f=j*.6283;vs.append(V((x,y+rr*.8*cs(f),z+rr*sn(f))))
            if i:
                for j in range(10):p=(i-1)*10+j;w=(i-1)*10+(j+1)%10;fs.append((p,w,w+10,p+10))
        h.headobj('kms',vs,fs,wt,1)
    gm=mat('gagangk',(.80,.55,.18),.25,metal=.9);e0,e1=h.eyeC;fy=min(e0.y,e1.y)-.030   # kacamata
    def cincin(c,r1,r2):
        vs=[];fs=[];N=36
        for i in range(N):
            f=2*pi*i/N
            for j in range(6):g=j*1.0472;vs.append(V((c.x+(r1+r2*cs(g))*cs(f),fy+r2*sn(g),c.z-.004+(r1+r2*cs(g))*sn(f))))
            for j in range(6):a_=i*6+j;b_=i*6+(j+1)%6;c_=((i+1)%N)*6;fs.append((a_,b_,c_+(j+1)%6,c_+j))
        h.headobj('kcm',vs,fs,gm,0)
    for c in(e0,e1):cincin(c,.0265,.0020)
    h.headobj('jbt',*ell((0,fy,e0.z+.002),(abs(e0.x)-.024,.0022,.0022),12,8),gm,0)
    for sg in(-1,1):x=sg*(abs(e0.x)+.026);vs=[V((x+sg*a_*.012+dx,fy+a_*.10,e0.z+.002+dz)) for a_ in(0,1) for dx,dz in((-.0015,-.0015),(.0015,-.0015),(.0015,.0015),(-.0015,.0015))];h.headobj('tgk',vs,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],gm,0)
    HM.append(h);return h
SK=(.52,.285,.165)
def kaya():h=Human('kaya',skin=SK,shirt=(.012,.018,.05),pants=(.012,.016,.04),long=True);jas(h,(.012,.018,.05),(.82,.82,.80),(.55,.02,.025));sepatu(h,mat('sptkaya',(.02,.012,.01),.2,coat=1));HM.append(h);return h
def putus():h=Human('putus',skin=SK,shirt=(.05,.16,.12),pants=(.10,.085,.07),long=True);jas(h,(.05,.16,.12),(.80,.76,.66),None);sepatu(h,mat('sptputus',(.12,.05,.02),.4));HM.append(h);return h
def jauh():
    h=Human('jauh',skin=SK,shirt=(.40,.20,.065),pants=(.05,.055,.075),long=True);sepatu(h,mat('sptjauh',(.10,.05,.025),.7),1.1);topidome(h,(.50,.05,.04),.050,.028,(.85,.82,.75));nk=h.H['neck01'];m=mat('syal',(.50,.05,.04),.95,bump=.8,bscale=50,sheen=.4);vs=[];fs=[];n=36
    for j in range(13):
        a_=2*pi*j/12
        for i in range(n):f=2*pi*i/n;rr=.092+.030*cs(a_);vs.append(V((rr*cs(f),nk.y-.012+rr*1.08*sn(f),nk.z+.028+.036*sn(a_)-.018*(sn(f)<0)*abs(sn(f)))))
        if j:
            for i in range(n):p=(j-1)*n+i;w=(j-1)*n+(i+1)%n;fs.append((p,w,w+n,p+n))
    pasang(h,'syal',(vs,fs),m,'spine01');y=float(h.P[(np.abs(h.P[:,0]-.06)<.02)&(np.abs(h.P[:,2]-nk.z+.18)<.02)][:,1].min())-.040;pasang(h,'syal2',ell((.055,y+.01,nk.z-.13),(.040,.020,.15)),m,'spine02');HM.append(h);return h
def bingkai(par=None):
    e=emp();e.parent=par;box('fr',(0,.006,0),(.225,.014,.275),mat('frm',(.42,.20,.06),.4,coat=.4),.006,par=e);o=lembar('ft',.185,.235,gb(mat('fotom',(1,1,1),.5),'foto.png',.12),e);o.location=(0,-.004,0);return e
def ponsel():
    e=emp();box('hpb',(0,.006,0),(.076,.010,.156),mat('hpbm',(.02,.02,.025),.25,coat=1),.004,par=e);o=lembar('lyr',.070,.146,gb(mat('lyrm',(.02,.02,.02),.2),'hp.png',1.6),e);o.location=(0,-.0012,0);return e
def kunci():
    e=emp();br=mat('kuningan',(.78,.52,.18),.25,metal=1);cyl('cc',(0,0,-.03),.016,.004,br,rot=(pi/2,0,0),par=e);box('gt',(0,0,-.075),(.044,.012,.075),mat('gtm',(.42,.02,.03),.35,coat=.8),.006,par=e);teks('107',(0,-.0068,-.075),.022,mat('gtt',(1,.85,.5),.4),par=e)
    box('bt',(.030,.004,-.065),(.007,.005,.07),br,.001,rot=(0,-.25,0),par=e);box('bt2',(.044,.004,-.092),(.018,.005,.006),br,.001,rot=(0,-.25,0),par=e);return e
li=lambda h,p:h.o.matrix_world.inverted()@V(p);ld=lambda h,d:h.o.matrix_world.inverted().to_3x3()@V(d)
tng=lambda h,q='.R':(h.o.matrix_world@h.pm['finger2-1'+q]).translation*.5+(h.o.matrix_world@h.pm['finger3-1'+q]).translation*.5
def lobi():
    wx,wy=CK();box('lt',(0,6,-.05),(16,24,.1),MRM(),0);box('blk',(0,4.2,1.7),(9,.1,3.4),wx,0)
    for s in(-1,1):box('smp',(s*7.8,6,1.7),(.1,24,3.4),wy,0)
    box('blk2',(0,16,1.7),(16,.1,3.4),wx,0);plafon(-8,8,-6,16,3.2,2.4,(-2.4,0,2.4));pl=KRM()
    for x in(-2.0,2.0):
        for y in(2.7,6.5):box('plr',(x,y,1.6),(.42,.42,3.2),pl,.01);box('plr2',(x,y,.09),(.50,.50,.18),pl,.01)
    k=wood('meja',(.16,.06,.022),(.28,.12,.045));br=mat('kuningan',(.78,.52,.18),.25,metal=1);box('mj',(0,1.62,.50),(2.5,.6,1.0),k,.015);box('mj2',(0,1.58,1.02),(2.66,.74,.05),mat('marm',(.62,.56,.44),.15,noise=.3,scale=4,coat=.6),.012);box('lis',(0,1.312,.92),(2.5,.012,.03),br,.003);box('lis',(0,1.312,.10),(2.5,.012,.03),br,.003)
    for x in(-.8,0,.8):box('pnl',(x,1.31,.50),(.66,.02,.62),k,.012)
    ob('bel',*ell((.62,1.42,1.06),(.055,.055,.045)),br);sph('bel2',(.62,1.42,1.112),.010,br)
    teks('HOTEL SEANDAINYA',(0,4.13,2.50),.27,mat('emas3',(.95,.66,.22),.3,metal=.5,emit=.35));rk=wood('rkk',(.20,.08,.03),(.30,.13,.05));box('rk',(0,4.10,1.55),(2.6,.10,1.15),rk,.01)
    for i in range(8):
        for j in range(4):box('lb',(-1.10+i*.314,4.045,1.14+j*.27),(.26,.02,.21),mat('lubg',(.03,.015,.01),.9),0);(i*3+j)%4 and box('kc',(-1.10+i*.314,4.02,1.12+j*.27),(.035,.02,.09),mat('gtm',(.42,.02,.03),.35,coat=.8),.004)
    dunia((.52,.52,.62),.17);box('prm',(0,-.6,.004),(2.2,3.0,.012),mat('runner',(.20,.018,.035),.98,noise=.1,scale=6,sheen=.5),0)
    for x,y,e in((0,-1.2,70),(-2.6,1.2,60),(2.6,1.2,60),(0,3.0,34),(-4,8,80),(4,8,80)):lampu((x,y,3.0),(x,y,0),e,1.3,(1,.86,.68))
def besar(wn,wk,lt,X=6,Y=16,H_=3.6,kol=None,xs=(-2.4,0,2.4)):
    box('lt',(0,Y/2-4,-.05),(2*X,Y+4,.1),lt,0);box('blk',(0,Y-2,H_/2),(2*X,.1,H_),wn,0)
    for s in(-1,1):box('smp',(s*X,Y/2-4,H_/2),(.1,Y+4,H_),wk,0)
    plafon(-X,X,-6,Y-2,H_,2.4,xs)
    if kol:
        for x in(-3.0,3.0):
            for y in(1.8,5.2,8.6,12):box('plr',(x,y,H_/2),(.55,.55,H_),kol,.01)
def berdiri(h,**k):diri(h,**k)
def rumah():
    mat('dinding',(.74,.47,.28),.9,noise=.07,scale=2.2,bump=.35,bscale=30);kamar();light('POINT',(-.9,-.5,2.3),(0,0,0),34,.3,(1,.58,.26));light('POINT',(1.5,.2,1.9),(0,0,0),16,.2,(1,.58,.26))
    for l in bpy.data.lights:
        if l.type=='AREA':l.energy*=.62;l.color=(1,.80,.58)
if shot=='A0':
    lobi();K=kamu();A=resep();A.o.location=(.12,2.35,0);K.o.location=(-.42,.55,0);K.o.rotation_euler=(0,0,pi-.30);cam((.62,-3.9,1.62),(.02,1.6,1.28),33)
    def upd(t):
        s=sn(t*pi-pi/2);diri(A,root=((0,0,0),(.0,0,0)),neck=(0,0,-.10),head=(-.02,.03*s,-.12),senyum=1.0,lid=-.45,naik=.5,jaw=0,**{'hand.L':((.16,-.42,1.09),(1,.4,-.4),(-.5,-1,0),(0,0,-1)),'hand.R':((-.16,-.42,1.09),(-1,.4,-.4),(.5,-1,0),(0,0,-1)),'curl.L':.2,'curl.R':.2})
        diri(K,root=((.01*s,0,0),(0,0,0)),spine=(0,.01*s,0),neck=(-.05,0,.30*s),head=(-.08,0,.36*s),bahu=.05,naik=.6)
elif shot=='A1':
    lobi();A=resep();A.o.location=(-.02,2.12,0);kc=kunci();MV.append(kc);cam((.06,.35,1.52),(.04,2.05,1.38),40,1.65,4)
    def upd(t):
        s=sn(t*7.54);bpy.context.view_layer.update();diri(A,root=((0,0,0),(.05,0,0)),spine=(.05,.012*s,0),neck=(0,.04,0),head=(-.03+.02*s,.05+.03*s,0),senyum=.9,lid=-.42,naik=.55,jaw=.05+.30*abs(sn(t*11.31)),**{'hand.R':((-.12,-.50,1.40+.006*s),(-1,.3,-.8),(.35,-1,.25),(.6,.1,-1)),'curl.R':(.5,.75,.8,.85,.85),'hand.L':((.17,-.40,1.10),(1,.4,-.4),(-.5,-1,0),(0,0,-1)),'curl.L':.2})
        bpy.context.view_layer.update();p=tng(A);kc.location=p+V((.045,-.055,-.03));kc.rotation_euler=(0,.10*s,.05*s);kc.scale=(1.35,)*3
elif shot=='B':
    KN=(201,202,203);lorong();K=kamu();K.o.location=(.66,.93,0);K.o.rotation_euler=(0,0,pi/2-.45);cam((-.62,-2.15,1.50),(.36,1.35,1.16),33)
    def upd(t):
        s=sn(t*pi-pi/2);l=max(-1,min(1,1.6*s));bpy.context.view_layer.update();H_=li(K,(1.17,1.18,1.00));diri(K,root=((.0,.02,-.03),(.10,0,0)),spine=(.10,0,.05*l),neck=(-.06,0,-.25+.42*l),head=(-.06,0,-.22+.42*l),look=(.10*l,0),lid=-.15,naik=.5,cemas=.4,jaw=.06,bahu=.25,senyum=.4,**{'hand.L':(H_,(.4,.6,-1),ld(K,(1,.2,.05)),ld(K,(0,.2,-1))),'curl.L':.75,'hand.R':((-.17,-.28,1.18),(-1,.4,-.6),(.5,-.5,.7),(.3,1,0)),'curl.R':.5})
elif shot in('P1','P2','P3'):
    KN=dict(P1=(201,),P2=(305,),P3=(412,))[shot]+(1,2);wx,wy=CK();e=emp((0,0,0));e2=pintu(e,str(KN[0]));box('dd',(0,.12,1.3),(3,.1,3),wx,0);dunia((.55,.52,.6),.25);lampu((-.7,-1.5,2.4),(0,0,1.2),58,.9);cam((0,-1.0,1.27),(0,0,1.27),34)
    def upd(t):pass
    N1['full']=1
elif shot=='C':
    kr=KRM();nv=mat('biru2',(.045,.07,.15),.8);box('lt',(0,4,-.05),(13,20,.1),MRM(),0);[box('smp',(s*5.4,4,2.6),(.1,20,5.2),nv,0) for s in(-1,1)];box('plf',(0,4,5.2),(13,20,.1),kr,0);dinjen(9.5,5.4,5.2,5,1.35,.5,4.3,nv,mat('malam',(.05,.09,.26),1,emit=1.3),mat('kusg',(.62,.42,.16),.35,metal=.6));box('rn',(0,2,.004),(1.7,14,.012),mat('runner',(.20,.018,.035),.98,noise=.1,scale=6,sheen=.5),0)
    for i in range(34):
        x=-11+i*.68;h_=R.uniform(1.0,4.6);box('gdg',(x,17,h_/2),(.6,.4,h_),mat('gdgm',(.012,.018,.05),.9),0)
        for q in range(7):box('jdl',(x+R.uniform(-.22,.22),16.75,R.uniform(.4,h_-.1)),(.06,.02,.09),nosamp(mat('jdm',(1,.72,.32),1,emit=3)),0)
    br=mat('kuningan',(.78,.52,.18),.25,metal=1);on=nosamp(mat('bola',(1,.86,.62),1,emit=3.0));cyl('rt',(0,3.4,4.6),.012,1.3,br,bev=0)
    for r_,z,n_ in((.75,3.75,12),(.42,4.05,7)):
        bub('gl',[(r_-.02,-.02),(r_+.02,-.02),(r_+.02,.02),(r_-.02,.02)],br).location=(0,3.4,z)
        for i in range(n_):f=2*pi*i/n_;sph('bl2',(r_*cs(f),3.4+r_*sn(f),z+.09),.055,on)
    for s in(-1,1):
        for y in(3.2,7.4):cyl('plr',(s*3.4,y,2.6),.26,5.2,kr,bev=0)
    dunia((.35,.42,.75),.16);[lampu((x,y,z),g,e,1.2,c) for x,y,z,g,e,c in((-1.8,-2.6,3.6,(0,.3,1),120,(1,.84,.62)),(0,3.4,3.4,(0,3.4,0),70,(1,.80,.55)),(2.6,-1.2,2.6,(0,.4,1),45,(.6,.72,1)))]
    K=kaya();e=emp((0,.35,0));gd=mat('emask',(.85,.55,.14),.28,metal=.85);bd=mat('beludru',(.30,.015,.03),.8,sheen=.6);box('dd',(0,.05,.40),(.70,.66,.16),bd,.05,par=e);box('sd',(0,.40,1.05),(.72,.14,1.3),bd,.06,par=e);box('sdg',(0,.44,1.08),(.84,.10,1.42),gd,.05,par=e)
    for s in(-1,1):box('ar',(s*.41,.05,.62),(.12,.70,.10),gd,.04,par=e);box('ar2',(s*.41,-.26,.34),(.09,.09,.60),gd,.03,par=e);sph('bl',(s*.38,.44,1.86),.07,gd,par=e)
    um=mat('uang',(1,1,1),.7);tx=um.node_tree.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load('/home/user/animasi/parkir/uang.png');um.node_tree.links.new(tx.outputs[0],bsdf(um).inputs['Base Color'])
    for i in range(46):
        a_=R.uniform(0,6.28);rr=R.uniform(.75,2.6);o=lembar('ul',.30,.13,um);o.location=(rr*cs(a_),.2+rr*sn(a_)*.8,.012+.004*(i%5));o.rotation_euler=(-pi/2,0,R.uniform(0,6.28))
    for sx in(-1,1):
        for i in range(3):
            for j in range(4-i):box('btg',(sx*(1.0+.0*j)+(j-(3-i)/2)*.20,.75,.05+.10*i),(.17,.32,.09),gd,.015)
    ul=[(lembar('uj',.26,.113,um),R.uniform(-1.5,1.5),R.uniform(-.7,1.3),R.uniform(0,1),R.uniform(0,6)) for _ in range(26)];cam((.10,-3.5,1.35),(0,.4,1.12),35);N1['full']=1
    def upd(t):
        s=sn(t*7.54);u=t/(20/24);hz=K.H['upperleg01.L'].z;fz=K.H['foot.L'].z;K.o.location=(0,.34,0);K.pose(dict(root=((0,.02,.60-hz),(-.10,0,0)),spine=(-.05,.03*s,0),neck=(-.05,0,.05*s),head=(-.10,.07*s,0),senyum=1.5,jaw=.40+.1*s,lid=.45,naik=.8,**{'foot.L':((.15,-.46,fz),(.35,-1,.3)),'foot.R':((-.15,-.46,fz),(-.35,-1,.3)),'hand.L':((.46,-.20,1.42+.06*s),(1,.4,-.4),(.4,-.2,1),(0,-1,.1)),'hand.R':((-.46,-.20,1.42-.06*s),(-1,.4,-.4),(-.4,-.2,1),(0,-1,.1)),'curl.L':.15,'curl.R':.15}))
        for o,x,y,p,f in ul:q=(p+u)%1;o.location=(x+.10*sn(6.283*q*2+f),y,2.9-2.9*q);o.rotation_euler=(.9*sn(6.283*q*2+f),.7*cs(6.283*q*2+f),f+6.283*u*(1 if f>3 else 0)*0)
elif shot=='D':
    pk=mat('merahm',(.46,.27,.26),.85,noise=.05,scale=2);kr=KRM();box('lt',(0,4,-.05),(13,20,.1),wood('parket',(.22,.10,.04),(.36,.18,.075),.22,(1.2,9,9)),0);[box('smp',(s*5.0,4,2.3),(.1,20,4.6),pk,0) for s in(-1,1)];box('plf',(0,1.5,4.65),(13,15.6,.1),kr,0);dinjen(8.8,5.0,4.6,4,1.55,.35,3.9,pk,mat('senja2',(1,.42,.16),1,emit=1.7),kr)
    gd=mat('gordenp',(.78,.66,.58),.9,sheen=.4);[curtain(x+q*.92,8.62,.03,4.15,.42,gd,5) for x in(-3.75,-1.25,1.25,3.75) for q in(-1,1)];[cyl('awn',(x,16.5,y),.01,.01,kr) for x,y in()]
    box('lantai2',(-4.3,6.9,.24),(.44,.44,.04),wood('kayu',(.16,.062,.022),(.34,.15,.06)),.01);[box('kki',(-4.3+a_,6.9+b_,.12),(.04,.04,.24),bpy.data.materials['kayu'],0) for a_ in(-.18,.18) for b_ in(-.18,.18)]
    light('SUN',(-1.6,9,3.6),(0,0,0),7.5,col=(1,.50,.22));dunia((.75,.55,.60),.30);[lampu(l,g,e,1.6,c) for l,g,e,c in(((-1.8,-3,2.8),(0,.2,1),95,(1,.78,.62)),((2.2,-2.4,2),(0,.2,1),30,(.75,.75,1)))]
    K=putus();W_=Human('dia',female=True,skin=(.56,.32,.20),shirt=(.62,.20,.20),pants=(.62,.20,.20),hair=(.80,.60,.54),long=True);HM.append(W_);wz=W_.H['upperleg01.L'].z;g=[(.128,wz+.12),(.185,wz+.02),(.215,wz-.18),(.27,wz-.5),(.34,.07),(.335,.06)];vs=[];fs=[];n=48
    for j,(r_,z) in enumerate(g):
        for i in range(n):f=2*pi*i/n;q=1+.07*sn(f*9)*(j/5)**1.2;vs.append(V((r_*q*cs(f),W_.H['spine05'].y+r_*q*(.80+.024*j)*sn(f),z)))
        if j:
            for i in range(n):p=(j-1)*n+i;w=(j-1)*n+(i+1)%n;fs.append((p,w,w+n,p+n))
    pasang(W_,'rok',(vs,fs),mat('rokm',(.62,.20,.20),.85,sheen=.4),'spine05');cam((.12,-3.3,1.40),(0,.2,1.14),36)
    def upd(t):
        s=sn(t*7.54);a_=.16*s+.10;c_,q_=cs(a_),sn(a_);rt=lambda x,y,z:V((x*c_-y*q_,.15+x*q_+y*c_,z));K.o.location=rt(-.25,0,0);K.o.rotation_euler=(0,0,pi/2+a_-.18);W_.o.location=rt(.25,0,0);W_.o.rotation_euler=(0,0,-pi/2+a_+.18);bpy.context.view_layer.update();J_=rt(0,.40,1.12);z=.025*abs(s)
        diri(K,root=((0,.02,-z),(0,.03*s,0)),neck=(0,0,-.05),head=(.10,.05*s,-.10),senyum=1.3,lid=.35,naik=.3,**{'hand.L':(li(K,J_),(1,.3,-.7),ld(K,rt(0,.75,1.3)-rt(0,.3,1.15)),ld(K,(1,0,0))),'hand.R':(li(K,rt(.17,-.17,.99)),(-1,.4,-.6),ld(K,(1,.15,.1)),ld(K,(-.1,1,0))),'curl.L':.4,'curl.R':.25})
        diri(W_,root=((0,.02,-z),(0,-.03*s,0)),neck=(0,0,.05),head=(-.08,.08*s,.10),senyum=1.4,lid=.45,naik=.3,**{'hand.R':(li(W_,J_+V((.03,0,.0))),(-1,.3,-.7),ld(W_,rt(0,.75,1.3)-rt(0,.3,1.15)),ld(W_,(-1,0,0))),'hand.L':(li(W_,rt(-.20,-.13,1.37)),(1,.4,-.6),ld(W_,(-1,.1,.25)),ld(W_,(.1,.6,-1))),'curl.L':.25,'curl.R':.4})
elif shot=='E':
    tanahh(mat('salju',(.66,.72,.84),.9,noise=.06,scale=3,bump=.35,bscale=25),70,14,-4,24,.16,.45);dunia((.13,.20,.42),.62);box('lg',(0,30,8),(60,.1,30),nosamp(mat('lgs',(.07,.11,.24),1,emit=.9)),0);light('SUN',(3,2,5),(0,0,0),.9,col=(.55,.68,1))
    pm=mat('tiang',(.03,.035,.04),.5,metal=.5);cyl('tg',(.95,1.5,1.4),.035,2.9,pm);cyl('tg2',(.95,1.5,.12),.09,.3,pm,r2=.05);box('lp1',(.95,1.5,2.98),(.24,.24,.32),nosamp(mat('lpm',(1,.70,.30),.6,emit=6)),.03);cyl('lp2',(.95,1.5,3.19),.21,.12,pm,r2=.03);light('POINT',(.95,1.38,2.75),(0,0,0),150,.15,(1,.66,.32));lampu((-2.2,-3,2.4),(0,0,1.2),44,2,(.75,.85,1))
    e=emp((-1.25,3.6,.02),.38);pintu(e,'412',.0);KT=[]
    for i in range(26):
        x=-13+i*1.05;h=R.uniform(1.2,4.2);box('gdg',(x,24+R.uniform(-1,1),h/2),(.9,.6,h),mat('gdgm',(.035,.05,.11),.9),0)
        for q in range(7):box('jd',(x+R.uniform(-.33,.33),22.6,R.uniform(.5,h-.1)),(.07,.02,.10),nosamp(mat('jdm',(1,.72,.32),1,emit=2.5)),0)
    K=jauh();cam((-.02,-3.5,1.15),(.02,.3,1.24),35);K.o.location=(-.08,.1,.02)
    def upd(t):
        s=sn(t*7.54);K.o.rotation_euler=(0,0,.12+.05*s);diri(K,root=((.02*s,0,0),(-.05,0,0)),spine=(-.14,.03*s,0),neck=(-.12,0,0),head=(-.16,.06*s,0),senyum=1.4,jaw=.30,lid=.55,naik=.8,**{'hand.L':((.56,-.10,1.36+.05*s),(1,.5,-.5),(1,-.15,.35),(0,-.6,1)),'hand.R':((-.56,-.10,1.36-.05*s),(-1,.5,-.5),(-1,-.15,.35),(0,-.6,1)),'curl.L':.12,'curl.R':.12})
elif shot=='F':
    KN=(309,310,311);lorong();K=kamu();K.o.location=(-.98,1.25,0);K.o.rotation_euler=(0,0,.62);cam((.55,-1.85,1.02),(-.36,1.55,.86),31)
    def upd(t):
        s=sn(t*7.54*.5*2);hz=K.H['upperleg01.L'].z;fz=K.H['foot.L'].z;K.pose(dict(root=((0,.0,.13-hz),(-.12,0,0)),spine=(.26+.01*s,0,0),neck=(.18,0,.10),head=(.20+.015*s,.08,.12),cemas=1,naik=.2,lid=.30,jaw=.04,look=(0,-.1),bahu=.04,**{'foot.L':((.13,-.50,fz),(.25,-1,.8)),'foot.R':((-.13,-.42,fz),(-.25,-1,.8)),'hand.L':((.16,-.46,.52),(1,.2,-.3),(-.3,-1,-.5),(0,.3,-1)),'hand.R':((-.16,-.40,.55),(-1,.2,-.3),(.3,-1,-.5),(0,.3,-1)),'curl.L':.35,'curl.R':.35}))
elif shot=='G':
    KN=(107,106,105);lorong(buka=(1.9,));e=emp((1.32,1.9,0),-pi/2);pintu(e,'107',1.0);wr=mat('dkr',(.74,.47,.28),.9);box('dkm',(3.2,1.9,1.3),(.1,4,2.8),wr,0);box('dkl',(2.3,1.9,-.03),(1.9,3,.06),mat('ltk',(.36,.18,.08),.6),0);[box('dks',(2.3,y,1.3),(1.9,.1,2.8),wr,0) for y in(.4,3.4)]
    lampu((2.7,1.7,2.0),(.6,1.9,.5),330,.7,(1,.50,.16));K=kamu();cam((-.72,-1.95,1.42),(.30,1.9,1.14),32)
    def upd(t):
        T_=40/24;u=min(1,t/T_);y=4.6-2.45*u;k=ez((t-T_+.1)/.28);K.o.location=(-.30,y,0);K.o.rotation_euler=(0,0,.10+.55*k);w=t*2*pi*1.2;am=(1-k)*.24;fz=K.H['foot.L'].z;ph=lambda q:(q/(2*pi))%1
        def kk(q):
            p=ph(q);return (-am+2*am*(p/.6),0) if p<.6 else (am-2*am*((p-.6)/.4),.10*sn((p-.6)/.4*pi)*(1-k))
        a1,h1=kk(w);a2,h2=kk(w+pi);s=sn(w);j=.02*sn(t*40)*k
        diri(K,root=((0,.05*k,-.035*(1-k)-.01*abs(s)*(1-k)),(.05-.10*k,0,.05*s*(1-k))),spine=(.16*(1-k)-.05*k,0,.10*k),neck=(.14*(1-k),0,.22*k),head=(.14*(1-k)-.03*k,j,.28*k),lid=.25-.70*k,naik=.2+.8*k,cemas=1,jaw=.03+.42*k,bahu=.05+.30*k,**{'foot.L':((.09,a1,fz+h1),(.12,-1,0),(h1*3,0,0)),'foot.R':((-.09,a2,fz+h2),(-.12,-1,0),(h2*3,0,0)),'hand.L':(V((.25,-.06+.13*s,.84)).lerp(V((.19,-.23,1.27)),k),(1,.5,-.5),V((0,-1,-.3)).lerp(V((.25,-.25,1)),k),V((-1,.1,0)).lerp(V((-.1,-1,.2)),k)),'hand.R':(V((-.25,-.06-.13*s,.84)).lerp(V((-.19,-.23,1.23)),k),(-1,.5,-.5),V((0,-1,-.3)).lerp(V((-.25,-.25,1)),k),V((1,.1,0)).lerp(V((.1,-1,.2)),k)),'curl.L':.35,'curl.R':.35})
elif shot=='H':
    rumah();Q=[kaya(),putus(),jauh()];ps=[((.30,.35,0),-.10),((-.32,.55,0),.55),((.86,.75,0),-.60)];fo=bingkai();MV.append(fo);cam((.18,-3.0,1.42),(.16,.4,1.16),36)
    for h,(p,r_) in zip(Q,ps):h.o.location=p;h.o.rotation_euler=(0,0,r_)
    def upd(t):
        bpy.context.view_layer.update();X=V((.27,-.02,1.10+.004*sn(t*7.54)))
        for i,h in enumerate(Q):
            k=ez((t-.62-.09*i)/.20);d=h.o.location;yaw=lambda p:max(-1.1,min(1.1,(math.atan2(p[1]-d.y,p[0]-d.x)+pi/2-ps[i][1]+pi)%(2*pi)-pi));y=yaw(X)*(1-k)+yaw((.18,-3.0))*k;s=sn(t*7.54+i*2)
            p=dict(neck=(.16*(1-k),0,y*.45),head=(.26*(1-k)-.03*k,(.10*(i-1)+.02*s)*(1-k),y*.5),lid=.20*(1-k)-.30*k,naik=.3+.6*k,cemas=1,senyum=.5*(1-k),jaw=.02+.05*k,spine=(.08*(1-k)+.008*s,0,0))
            if i==0:p.update({'hand.L':(li(h,X+V((.115,.0,-.05))),(1,.4,-.8),ld(h,(-.1,.1,1)),ld(h,(-1,0,0))),'hand.R':(li(h,X+V((-.115,.0,-.05))),(-1,.4,-.8),ld(h,(.1,.1,1)),ld(h,(1,0,0))),'curl.L':.5,'curl.R':.5})
            if i==1:p.update({'hand.L':(li(h,(.02,.22,1.10)),(1,.3,-.7),ld(h,(.5,-.5,.2)),ld(h,(0,.3,-1))),'curl.L':.3})
            if i==2:p.update({'hand.R':(li(h,(.52,.42,1.36)),(-1,.4,-.7),ld(h,(-1,-.1,.1)),ld(h,(0,.0,-1))),'curl.R':.3})
            diri(h,**p)
        fo.location=X;fo.rotation_euler=(-.42,0,-.10)
elif shot=='I':
    rumah();K=kaya();K.o.location=(.10,.45,0);K.o.rotation_euler=(0,0,.10);fo=bingkai();MV.append(fo);cam((.22,-1.10,1.50),(.12,.4,1.40),43,1.5,4);tr=[sph('air',(0,0,-9),.0040,mat('air',(.75,.9,1),.03,coat=1),(1,.7,1.6)) for _ in range(4)]
    def upd(t):
        s=sn(t*7.54);bpy.context.view_layer.update();X=V((.13,.10,1.16+.003*s));diri(K,neck=(.03,0,0),head=(-.04+.02*s,.10+.02*s,.03),cemas=1.15,naik=.55,lid=.12,jaw=.04+.24*abs(sn(t*11.31)),spine=(.05+.006*s,0,0),bahu=.08,**{'hand.L':(li(K,X+V((.115,.0,-.05))),(1,.4,-.8),ld(K,(-.1,.1,1)),ld(K,(-1,0,0))),'hand.R':(li(K,X+V((-.115,.0,-.05))),(-1,.4,-.8),ld(K,(.1,.1,1)),ld(K,(1,0,0))),'curl.L':.5,'curl.R':.5});fo.location=X;fo.rotation_euler=(-.20,0,.04)
        for i,o in enumerate(tr):
            u=(t/(20/24)*1+i*.25)%1;c=K.eyeC[i%2];z=c.z-.018-.065*u;x=c.x*(1.05+.1*u);r=K.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0]
            if r:o.location=K.o.matrix_world@(K.pm['head']@(K.rest['head'].inverted()@(r+V((0,-.003,0)))))
elif shot=='J':
    sp=pattern(mat('sprei',(.1,.2,.5),.9,sheen=.2),(.07,.16,.42),(.60,.66,.72),9);tanahh(sp,60,1.4,-1.2,1.8,.045,2.2);bt_=box('bantal',(-.30,.62,.10),(.8,.42,.20),mat('bantal',(.8,.76,.68),.9,bump=.3,bscale=12),.09);bt_.rotation_euler=(.1,0,.12);dunia((1,.75,.5),.20);lampu((-1.4,.8,1.3),(0,0,0),16,.7,(1,.68,.38));lampu((1.3,-.8,1.4),(0,0,0),5,.9,(.6,.72,1));ph=ponsel();ph.scale=(1.9,)*3;MV.append(ph);cam((.05,-.50,.92),(.0,.05,.05),40);gl=light('POINT',(0,0,.2),(0,0,0),.6,.06,(.6,.72,1))
    def upd(t):s=sn(t*56.5);ph.location=(.004*s,.0,.085);ph.rotation_euler=(-pi/2+.13,0,0);ph.rotation_euler=Euler((-pi/2+.13,0,0)).to_matrix().to_euler();ph.rotation_euler.rotate_axis('Y',.10+.010*s)
elif shot=='Z':
    rumah();K=kamu();Q=[kaya(),putus(),jauh()];ps=[((-.70,.80,0),.30),((-.27,1.12,0),.15),((.17,.86,0),.05)];K.o.location=(.40,-.55,0);K.o.rotation_euler=(0,0,-.10);ph=ponsel();MV.append(ph);cam((.10,-2.55,1.44),(.12,.2,1.30),37,2.2,5)
    for h,(p,r_) in zip(Q,ps):h.o.location=p;h.o.rotation_euler=(0,0,r_)
    tr=[sph('air',(0,0,-9),.0040,mat('air',(.75,.9,1),.03,coat=1),(1,.7,1.6)) for _ in range(4)]
    def upd(t):
        s=sn(t*2*pi);bpy.context.view_layer.update();diri(K,neck=(.02,.06,.04),head=(-.02+.02*s,.14,.05),senyum=1.5,cemas=1,naik=.6,lid=.50,jaw=.16+.10*max(0,sn(t*4*pi)),bahu=.10,spine=(.03+.008*s,0,0),**{'hand.R':((-.150,-.070,1.385),(-1,.1,-.7),(.10,.12,1),(1,-.15,0)),'curl.R':(.4,.55,.6,.6,.6),'hand.L':((.05,-.21,1.20),(1,.3,-.7),(-1,.0,.25),(0,1,0)),'curl.L':.25});bpy.context.view_layer.update()
        hd=K.o.matrix_world@K.pm['head']@K.rest['head'].inverted();e=K.eyeC[0];p=hd@V((-.094,e.y+.070,e.z-.060));ph.matrix_world=M.Translation(p)@(hd.to_3x3()@Euler((.22,0,-pi/2)).to_matrix()).to_4x4()
        for i,h in enumerate(Q):q=sn(t*2*pi+i*1.4);diri(h,neck=(.02,.03*q,.02),head=(.03,(.09,-.07,-.12)[i]+.02*q,-(.0)),senyum=(.7,1.0,.9)[i],cemas=1,naik=.5,lid=.25,jaw=.03,spine=(.02+.008*q,0,0),**({'hand.L':((.08,-.17,1.24),(1,.4,-.6),(-1,.1,.4),(0,1,0))} if i==1 else {}))
        for i,o in enumerate(tr):
            u=(t+i*.25)%1;c=K.eyeC[i%2];z=c.z-.018-.065*u;x=c.x*(1.05+.1*u);r=K.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0]
            if r:o.location=hd@(r+V((0,-.003,0)))
exec(compile("if not S.camera"+_p.split("if not S.camera",1)[1],'akhir','exec'))
