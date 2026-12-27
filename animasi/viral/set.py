"""Viral Dulu. python3 set.py SHOT awal akhir folder (env sama dengan parkir/set.py)"""
_k=open('/home/user/animasi/kurir/set.py').read();exec(compile(_k.split("\nif shot=='A0':")[0],'kurir','exec'))
NS=lambda n,c,e:nosamp(mat(n,c,1,emit=e))
def strip(h,obj,dasar,pita):   # pita pantul: pita=fungsi(mt,x,y,z)->topeng
    at=obj.data.attributes.new('rp','FLOAT_VECTOR','POINT')
    for k,q in enumerate(obj.data.vertices):at.data[k].vector=q.co
    m=obj.data.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;A_=N.new('ShaderNodeAttribute');A_.attribute_name='rp';X_=N.new('ShaderNodeSeparateXYZ');L.new(A_.outputs['Vector'],X_.inputs[0])
    def mt(op,p,q=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i_,u in enumerate((p,q)):
            if u is None:continue
            if isinstance(u,(int,float)):n.inputs[i_].default_value=u
            else:L.new(u,n.inputs[i_])
        return n.outputs[0]
    f=pita(mt,*X_.outputs);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(f,x.inputs[0]);x.inputs[6].default_value=(*dasar,1);x.inputs[7].default_value=(.95,.80,.10,1);L.new(x.outputs[2],bsdf(m).inputs['Base Color']);L.new(x.outputs[2],bsdf(m).inputs['Emission Color']);e=mt('MULTIPLY',f,.25);L.new(e,bsdf(m).inputs['Emission Strength'])
def petugas(nm='ptg',kumis=0):
    q=lambda d,n,w:[(f'{d}/{p}-{n}',w) for p in 'lr'];bj=(.50,.035,.02);h=Human(nm,age='old' if kumis else 'young',weight=.55,skin=(.44,.23,.13),shirt=bj,pants=bj,long=True,extra=[('head/head-round',.8),('head/head-fat-incr',.6),('nose/nose-scale-horiz-incr',.6),('mouth/mouth-scale-horiz-incr',.5),('chin/chin-width-incr',.4)]+q('ears','ear-scale-incr',.5));buang(h,'helai');nk=h.H['neck01'].z;wr=abs(h.H['wrist.L'].x)
    pt=lambda mt,v,c,w:mt('LESS_THAN',mt('ABSOLUTE',mt('SUBTRACT',v,c)),w);strip(h,h.shirt,bj,lambda mt,x,y,z:mt('MAXIMUM',mt('MULTIPLY',mt('MAXIMUM',pt(mt,z,nk-.26,.024),pt(mt,z,nk-.42,.024)),mt('LESS_THAN',mt('ABSOLUTE',x),.215)),pt(mt,mt('ABSOLUTE',x),wr-.07,.022)))
    sepatu(h,mat('spbt',(.02,.02,.022),.35,coat=.5),1.12);z0=h.eyeC[0].z+.050;Q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=Q[:,1].min(),Q[:,1].max();c=(y0+y1)/2;ry=(y1-y0)/2+.020;rx=np.abs(Q[:,0]).max()+.020;top=h.top+.040-z0;hm=mat('helmk',(.95,.62,.02),.22,coat=1);vs=[];fs=[];n=48
    pr=[(1.34,-.020),(1.36,-.012),(1.04,.012)]+[(abs(cs(u))**.6 if u<1.56 else .01,top*sn(u)+.012*(1-u/1.57)) for u in [i/10*1.5708 for i in range(11)]]
    for j,(k,dz) in enumerate(pr):
        for i in range(n):f=2*pi*i/n;e_=1+(.12*max(0,sn(f)) if j<2 else 0);vs.append(V((rx*k*cs(f),c+ry*k*e_*sn(f),z0+dz)))
        if j:
            for i in range(n):p=(j-1)*n+i;w=(j-1)*n+(i+1)%n;fs.append((p,w,w+n,p+n))
    h.headobj('helmk',vs,fs,hm,0);h.headobj('jbl',*ell((0,c,z0+top*.55),(.012,ry*1.02,top*.56),20,16),hm,0);h.headobj('lbg2',*ell((0,c-ry*1.0,z0+top*.42),(.034,.012,.040),20,14),mat('perak',(.8,.8,.82),.25,metal=.9),0);HM.append(h);return h
def ibu():
    h=Human('ibu',female=True,age='old',weight=.75,skin=(.46,.245,.14),shirt=(.10,.34,.30),pants=(.10,.34,.30),hair=(.80,.30,.36),long=True,extra=[('head/head-round',.7)]);nk=h.H['neck01'].z
    rokk(h,(.10,.34,.30),.16,1.25);bm=bpy.data.materials.get('ibu_rokm');B_=bsdf(bm);B_.inputs['Roughness'].default_value=.85;B_.inputs['Coat Weight'].default_value=0
    for m in(bm,h.shirt.data.materials[0],bpy.data.materials['ibu_celana']):pattern(m,(.10,.34,.30),(.95,.70,.25),13)
    HM.append(h);return h
def warga(i):
    c=[((.10,.22,.45),(.08,.08,.09)),((.55,.10,.09),(.12,.10,.08)),((.12,.35,.14),(.05,.07,.12)),((.75,.72,.66),(.10,.09,.08))][i%4];h=Human(f'wg{i}',weight=[.5,-.35,.1,.3][i%4],age='old' if i==0 else 'young',skin=[(.38,.19,.10),(.55,.31,.19),(.46,.24,.14),(.42,.21,.12)][i%4],shirt=c[0],pants=c[1],tipis=True,extra=[('head/'+['head-square','head-triangular','head-round','head-rectangular'][i%4],.8)]);sepatu(h,mat('sdl',(.10,.06,.04),.7),.95);HM.append(h);return h
# --- api: lidah api yang berulang mulus tiap TT detik
API=[];TT=20/24
AM=[(1.,(1,.055,.0),.95),(.70,(1,.23,.0),1.35),(.42,(1,.62,.03),2.0)]
def api(x,y,z,w,h,sd=0,par=None):
    for i,(k,c,e) in enumerate(AM):
        n=14;m=16;vs=[V((0,0,0))]*(m*(n+1));fs=[((j-1)*m+q,(j-1)*m+(q+1)%m,j*m+(q+1)%m,j*m+q) for j in range(1,n+1) for q in range(m)];o=ob('api',vs,fs,NS(f'api_{i}',c,e),par);o.location=(x,y-.09*i,z+.03*i);API.append((o,w*k,h*(.45+.55*k),sd,n,m))
def nyala(t,g=1.):
    ph=2*pi*t/TT
    for o,w,h,sd,n,m in API:
        H_=h*g*(1+.13*sn(ph+sd*9)+.09*sn(2*ph+sd*5));co=[]
        for j in range(n+1):
            u=j/n;r=w*g*(sn(pi*min(1,u**.55*.93+.07))**.8)*(1-.25*u)*(1+.16*sn(9*u-2*ph+sd*7));dx=w*.55*u**1.3*sn(5.5*u-ph+sd*11)+w*.22*u*sn(11*u-3*ph+sd*3);dy=w*.25*u*sn(6*u-2*ph+sd*4)
            for q in range(m):f=2*pi*q/m;co+=[r*cs(f)+dx,r*.22*sn(f)+dy,H_*u]
        o.data.vertices.foreach_set('co',co);o.data.update()
def rumahk(x=0,y=4.,wrn=(.50,.66,.58),gosong=0):   # rumah kampung satu lantai, muka di y
    e=emp((x,y,0));w=mat(f'dr{x:.0f}',wrn,.85,noise=.08,scale=2);kb=wood('kusenr',(.20,.09,.035),(.32,.16,.06));gt=mat('gent',(.42,.11,.05),.8,noise=.25,scale=9,bump=.5,bscale=14);hk=mat('dalamr',(.05,.012,.004),1,emit=0);bx=lambda *a_,**k:box(*a_,par=e,**k)
    bx('d',(0,1.6,1.35),(4.2,3.2,2.7),w,0);bx('lt',(0,-.5,.09),(4.4,1.1,.18),tile('terasr',(.60,.30,.22),(.56,.27,.20),(.25,.2,.18),.3),.01);bx('dl',(0,-.012,1.05),(.94,.03,2.02),hk,0);[bx('ks',(s*.50,-.03,1.09),(.09,.09,2.1),kb) for s in(-1,1)];bx('ks',(0,-.03,2.14),(1.09,.09,.09),kb)
    pd=box('pd',(.40,-.34,1.05),(.05,.78,1.98),kb,.01,par=e)
    for s in(-1,1):
        bx('jd',(s*1.35,-.012,1.35),(1.0,.03,1.1),hk,0);[bx('kj',(s*1.35+k*.52,-.03,1.35),(.07,.08,1.2),kb) for k in(-1,0,1)];[bx('kj',(s*1.35,-.03,1.35+k*.57),(1.1,.08,.07),kb) for k in(-1,1)];cyl('tg',(s*1.95,-.95,1.35),.065,2.5,mat('tiang',(.82,.80,.74),.6),par=e)
    vs=[V(p) for p in((-2.6,-1.25,2.55),(2.6,-1.25,2.55),(1.75,1.7,4.0),(-1.75,1.7,4.0),(-2.6,3.6,2.6),(2.6,3.6,2.6))];ob('at',vs+[v+V((0,0,-.12)) for v in vs],[(0,1,2,3),(3,2,5,4),(0,3,4),(1,5,2),(7,6,9,8),(6,7,1,0)],gt,e,False)
    for i in range(1,9):u=i/9;bx('gl',(0,-1.25+2.95*u,2.57+1.45*u),(5.2-1.7*u,.05,.035),gt)
    bx('ls',(0,-1.27,2.50),(5.25,.04,.16),kb)
    if gosong:
        sm=mat('jelaga',(.012,.011,.011),1);[ob('jl',*ell((sx*1.35,-.04,2.05),(.62,.02,.62),28,14),sm,e) for sx in(-1,0,1)]
    return e
def bakar(e,k=1.):
    for x,z,w,h,s in((-1.35,.85,.42,1.75,.1),(1.35,.85,.42,1.75,.6),(0,.15,.36,1.7,.35)):api(x,-.15,z,w*k,h*k,s,e)
    for x,y,z,w,h,s in((-1.3,.6,3.2,.55,1.7,.2),(.1,1.2,3.6,.75,2.3,.8),(1.35,.7,3.2,.55,1.6,.5),(-.6,.2,2.9,.38,1.1,.9),(.75,.2,2.95,.36,1.15,.05)):api(x,y,z,w*k,h*k,s,e)
def kampung(malam=.32,bara=1.):
    ap=mat('aspalv',(.075,.078,.085),.55,noise=.25,scale=8,bump=.3,bscale=70);box('lt',(0,4,-.05),(40,40,.1),ap,0);dunia((.055,.085,.20),malam*2.4)
    bp=mat('jauhk',(.035,.05,.09),1);[box('rj',(x,16+R.uniform(0,3),h/2),(2.6,.3,h),bp,0) for x,h in zip(range(-13,14,3),(3.4,5,3.8,6,4.4,3.6,5.4,4.2,5))]
    for i in range(10):x=R.uniform(-11,11);box('jn',(x,15.7,R.uniform(1.4,3)),(.35,.02,.4),NS('jnk',(1,.65,.28),1.1),0)
    if bara:lampu((-1.2,2.5,2.4),(0,-1,1.0),150*bara,1.6,(1,.40,.10));lampu((1.4,2.4,3.0),(0,-2,.4),110*bara,1.6,(1,.33,.07))
def sinar(e=60,x=-1.6,y=-3.2,k=(.62,.75,1)):lampu((x,y,2.7),(0,.3,1.1),e,1.4,k)
def damkar(loc=(0,0,0),rz=0,s=1.):   # muka ke -x
    e=emp(loc,rz);e.scale=(s,)*3;m=mat('damkar',(.70,.018,.012),.22,coat=1);p=mat('damputih',(.88,.88,.85),.3,coat=.6);hk=mat('hitam',(.02,.02,.022),.45);kc=mat('kacam',(.03,.06,.09),.06,coat=1);pr=mat('perak',(.8,.8,.82),.25,metal=.9);bx=lambda n,l,q,mm,b=.02,**k:box(n,l,q,mm,b,par=e,**k)
    bx('kb',(-1.55,0,1.12),(1.15,1.62,1.55),m,.10);bx('bd',(.62,0,1.10),(3.05,1.62,1.40),m,.05);bx('kd',(-2.115,0,1.45),(.04,1.36,.62),kc,.02);[bx('kd2',(-1.55,s_*.815,1.45),(.78,.02,.56),kc,.02) for s_ in(-1,1)];[bx('gr',(0,s_*.818,.80),(4.2,.015,.17),p,.004) for s_ in(-1,1)];bx('bmp',(-2.18,0,.50),(.20,1.66,.26),p,.04);bx('ss',(0,0,.42),(4.2,1.3,.16),hk,.01)
    for x in(-1.5,.55,1.35):
        for s_ in(-1,1):cyl('bn',(x,s_*.70,.40),.40,.26,hk,rot=(pi/2,0,0),bev=.03,par=e);cyl('vl',(x,s_*.835,.40),.20,.02,pr,rot=(pi/2,0,0),par=e)
    for s_ in(-1,1):
        ob('lp',*ell((-2.13,s_*.56,.82),(.05,.13,.10)),NS('lampud',(1,.92,.70),6),e)
        for x in(.0,.72,1.44):bx('rl',(x,s_*.818,1.38),(.62,.012,.60),pr,.01);[bx('rg',(x,s_*.827,1.14+.12*k),(.60,.006,.012),hk,0) for k in range(5)]
        cyl('tgg',(.35,s_*.22+.0,2.03),.025,3.6,pr,rot=(0,pi/2,0),par=e)
    [cyl('ank',(-1.3+.28*k,0,2.03),.016,.44,pr,rot=(pi/2,0,0),par=e) for k in range(13)]
    e['sr']=1;SR_=[]
    for s_,c in((-1,(1,.03,.02)),(1,(.03,.16,1))):
        mm=mat(f'sirine{s_}_{len(bpy.data.materials)}',c,.3,emit=5);nosamp(mm);ob('sr',*ell((-1.55,s_*.36,1.98),(.13,.24,.12)),mm,e);SR_.append(bsdf(mm))
    teks('PEMADAM',(.72,-.830,.80),.17,mat('tpmd',(.70,.018,.012),.5),par=e);teks('PEMADAM',(-2.292,0,.50),.20,mat('tpmd',(.70,.018,.012),.5),(pi/2,0,-pi/2),e);SIR.append(SR_);return e
SIR=[]
def kedip(t,f=2.4):
    for i,(a_,b_) in enumerate(SIR):
        q=sn(2*pi*t*f+i*1.7);a_.inputs['Emission Strength'].default_value=14 if q>0 else .4;b_.inputs['Emission Strength'].default_value=.4 if q>0 else 16
def hape(em=1.6,c=(.55,.75,1)):
    e=emp();box('hp',(0,.006,0),(.080,.010,.164),mat('hpv',(.02,.02,.025),.25,coat=1),.004,par=e);box('ly',(0,0,0),(.072,.0025,.152),NS('lyv',c,em),0,par=e);cyl('km',(.022,.0125,.055),.010,.004,mat('hitam',(.02,.02,.022),.45),rot=(pi/2,0,0),par=e);return e
def pghp(h,e,q='.R',tilt=0):   # hape di telapak, layar menghadap wajah pemegang
    bpy.context.view_layer.update();g=tng(h,q);hd=h.o.matrix_world@h.pm['head'].translation;f=(hd-g).normalized();y=-f;x=V((0,0,1)).cross(y).normalized()*-1;x=y.cross(V((0,0,1))).normalized();z=x.cross(y).normalized();e.matrix_world=M.Translation(g+V((0,0,.055))+f*.030)@M((x,y,z)).transposed().to_4x4()
def cincinl(loc,rz=0):   # ring light di tripod
    e=emp(loc,rz);hk=mat('hitam',(.02,.02,.022),.45);o=bub('rl',[(.24+.035*cs(q*pi/6),.030*sn(q*pi/6)) for q in range(13)],NS('ringl',(1,.93,.82),7),e);o.location=(0,0,1.55);o.rotation_euler=(pi/2,0,0);cyl('tr',(0,.03,.90),.014,.85,hk,par=e)
    for k in range(3):f=2*pi*k/3;cyl('kk',(.17*cs(f),.03+.17*sn(f),.25),.011,.60,hk,rot=(-.62*sn(f),.62*cs(f),0),par=e)
    h_=box('hh',(0,-.01,1.55),(.085,.012,.17),mat('hpv',(.02,.02,.025),.25,coat=1),.004,par=e);return e
def bakso(loc,rz=0):
    e=emp(loc,rz);b=mat('grbk',(.05,.32,.55),.4,coat=.5);k=wood('kayug',(.35,.17,.06),(.48,.26,.10));pr=mat('perak',(.8,.8,.82),.25,metal=.9);bx=lambda n,l,q,mm,b_=.01,**kw:box(n,l,q,mm,b_,par=e,**kw);bx('b',(0,0,.68),(1.25,.62,.62),b);bx('mj',(0,0,1.01),(1.35,.72,.05),k);[bx('t',(x,y,1.45),(.04,.04,.9),k) for x in(-.58,.58) for y in(-.28,.28)];bx('at',(0,0,1.93),(1.5,.86,.07),mat('atgb',(.85,.62,.05),.5));bx('kc',(-.25,-.28,1.27),(.62,.01,.46),kaca('kacag',(.8,.95,1),.15));cyl('pc',(.30,0,1.15),.17,.24,pr,par=e);teks('BAKSO',(0,-.318,.70),.26,mat('tbk',(1,.95,.6),.5,emit=.4),par=e);[cyl('rd',(x,-.34,.28),.27,.05,mat('hitam',(.02,.02,.022),.45),rot=(pi/2,0,0),par=e) for x in(-.42,.42)];return e
def goyang(h,t,j=0,T=24/24):   # joget, berulang tiap T
    w=2*pi*t/T;s=sn(w);c=cs(w);s2=sn(2*w);fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z
    if j==0:p={'hand.L':((.34+.05*s,-.24,1.18+.20*s),(1,.3,-.6),(.1,-.6,1),(-1,-.3,.2)),'hand.R':((-.34+.05*s,-.24,1.18-.20*s),(-1,.3,-.6),(-.1,-.6,1),(1,-.3,.2))}
    else:p={'hand.L':((.24+.16*s,-.34,1.00+.05*s2),(1,.3,-.5),(-.3+.6*s,-1,.2),(-.2,0,-1)),'hand.R':((-.24+.16*s,-.34,1.00-.05*s2),(-1,.3,-.5),(.3+.6*s,-1,.2),(.2,0,-1))}
    h.pose(dict(root=((.075*s,0,-.075-.030*cs(2*w)),(0,.07*s,.14*s)),spine=(.03,-.11*s,-.16*s),neck=(0,.06*s,.05*s),head=(-.03+.04*cs(2*w),.10*s,.05*s),**{'foot.L':((.16,-.03,fz+.05*max(0,-s)),(.25,-1,0)),'foot.R':((-.16,-.03,fz+.05*max(0,s)),(-.25,-1,0)),'curl.L':.25,'curl.R':.25},**p,**(dict(senyum=1.3,naik=.7,jaw=.12,cemas=.5,lid=-.1))))
def nonton(h,t,o,ph=0,k=1.):   # warga merekam pakai hape
    s=sn(2*pi*t/TT+ph);bpy.context.view_layer.update();diri(h,neck=(0,0,.03*s),head=(-.02+.02*s,.04*s,0),senyum=1,naik=.4,jaw=.10,**{'hand.R':((-.07,-.42,1.36+.01*s),(-1,.3,-.7),(.1,-.4,1),(.6,-.8,.1)),'curl.R':(.4,.45,.5,.6,.7)});o is not None and pghp(h,o)
if shot=='A0':
    N1['full']=1;kampung();bakar(rumahk(0,4.2));K=kamu();K.o.location=(0,.2,0);sinar(75);cam((.0,-3.5,1.35),(0,1.6,1.72),34)
    def upd(t):
        s=sn(2*pi*t/TT);s2=sn(4*pi*t/TT);nyala(t);diri(K,root=((.02*s,0,-.03+.012*s2),(0,.03*s,.10*s)),spine=(.04,0,.06*s),neck=(-.02,0,.10*s),head=(-.06,.06*s,.10*s),cemas=1.2,naik=1,lid=-.45,jaw=.55+.12*s2,bahu=.2,**{'hand.L':((.135,-.07,1.60),(1,.1,-.1),(-.45,.25,1),(-1,0,0)),'hand.R':((-.135,-.07,1.60),(-1,.1,-.1),(.45,.25,1),(1,0,0)),'curl.L':.35,'curl.R':.35})
elif shot=='A1':
    N1['full']=1;kampung(.42,0);T_=damkar(s=.92);T_.location=(0,3.3,0);sinar(90,-1.6,-3.4,(1,.80,.62));lampu((2.5,-2,3),(0,2,1),110,1.6,(.6,.75,1));lampu((-3.5,-.5,1.5),(0,1.5,1),120,1.4,(1,.42,.12));w=mat('pgr',(.42,.40,.36),.9,noise=.1,scale=3);box('pg',(0,6.2,1.0),(24,.2,1.7),w,0);rumahk(-3.2,8.5,(.55,.50,.36));rumahk(3.0,8.8,(.42,.52,.62));K=kamu();K.o.location=(-.95,-.10,0);K.o.rotation_euler=(0,0,pi*.80);cam((.05,-4.6,1.45),(.05,1.6,1.42),32)
    def upd(t):
        u=out3(t/.95);T_.location.x=.42+8.5*(1-u);T_.rotation_euler=(0,-.045*pegas((t-.72)/.6)*max(0,1-(t-.72)/.7) if t>.72 else -.03*(1-u),0);kedip(t);s=sn(2*pi*t*2.4);diri(K,root=((0,0,.02*abs(s)),(0,0,0)),neck=(-.05,0,-.2),head=(-.05,.05*s,-.25),cemas=.9,naik=1,jaw=.5,**{'hand.L':((.28+.10*s,-.12,1.98),(1,.2,-.3),(.2*s,-.1,1),(0,-1,0)),'hand.R':((-.28+.10*s,-.12,1.98),(-1,.2,-.3),(.2*s,-.1,1),(0,-1,0)),'curl.L':.1,'curl.R':.1})
elif shot in('A2','A3','B4'):
    N1['full']=1;kampung();e=rumahk(-.2 if shot!='B4' else .2,5.0,(.50,.66,.58) if shot!='B4' else (.72,.52,.40));bakar(e);H=petugas();hp=hape();H.o.location=(.0,.35,0);sinar(38,-1.3,-2.6,(.75,.84,1));lampu((1.5,-1.2,1.9),(0,.3,1.5),22,.8,(1,.62,.32));cam((.06,-1.62,1.50),(0,.35,1.43),38,2.0,4)
    def upd(t):
        nyala(t);s=sn(2*pi*t/TT)
        if shot=='A2':
            diri(H,neck=(.02,0,.05),head=(.02+.03*s,.06,.05),senyum=1.4,naik=.45,lid=.05,jaw=.04+.26*abs(sn(t*2*pi/TT*1.5)),**{'hand.R':((-.13,-.36,1.27+.006*s),(-1,.3,-.6),(.35,-.5,.8),(.6,.5,.3)),'curl.R':(.4,.45,.5,.6,.7),'hand.L':((.27,-.10,.98),(1,.5,0),(-1,-.2,-.1),(0,1,0))})
        elif shot=='A3':
            g=sn(2*pi*t/TT*1);diri(H,neck=(.10,0,.12*g),head=(.10,.03,.26*g),look=(0,-.05),senyum=.2,cemas=.8,naik=.3,lid=.22,jaw=.03+.16*abs(sn(t*2*pi/TT*1.5)),bahu=.06,**{'hand.R':((-.13,-.36,1.27),(-1,.3,-.6),(.35,-.5,.8),(.6,.5,.3)),'curl.R':(.4,.45,.5,.6,.7),'hand.L':((.27,-.10,.98),(1,.5,0),(-1,-.2,-.1),(0,1,0))})
        else:
            u=ez((t-.10)/.60);k=ez((t-.75)/.35);H.o.rotation_euler=(0,0,2.35*(1-u));bpy.context.view_layer.update();diri(H,neck=(.02,.0,.35*(1-u)),head=(.02+.02*s*k,.10*k,.30*(1-u)),senyum=1.4*k,naik=.2+.7*k,lid=.05,jaw=.04+.26*abs(sn(t*2*pi/TT*1.5))*k,**{'hand.R':(tuple(V((-.27,-.06,.86)).lerp(V((-.13,-.36,1.27)),k)),(-1,.3,-.6),(.35,-.5,.8),(.6,.5,.3)),'curl.R':(.4,.45,.5,.6,.7),'hand.L':((.25,-.08,.90),(1,.6,-.2))})
        pghp(H,hp)
elif shot in('B0','B1'):
    N1['full']=1;TT=1.;kampung();bakar(rumahk(0,4.6));K=kamu();K.o.location=(0,.6,0);W0=warga(0);W1=warga(1);W2=warga(2);cincinl((-.80,-1.35,-.22),pi-.35);h0=hape();h1=hape();W0.o.location=(-1.05,1.15,0);W0.o.rotation_euler=(0,0,1.75);W1.o.location=(1.05,-.10,0);W1.o.rotation_euler=(0,0,-1.25);bakso((1.22,2.5,0),-.25);W2.o.location=(1.15,3.15,0);sinar(95,-.9,-3.0,(1,.90,.78));cam((0,-4.6,1.55),(0,.8,1.30),35) if shot=='B0' else cam((.10,-2.1,1.10),(0,.6,1.20),33)
    if shot=='B0':nosamp(bpy.data.materials['ringl'])
    def upd(t):
        nyala(t);goyang(K,t,0 if shot=='B0' else 1);nonton(W0,t,h0,0);nonton(W1,t,h1,2);s=sn(2*pi*t);diri(W2,neck=(0,0,-.2),head=(0,.08*s,-.2),senyum=1.4,**{'hand.R':((-.18,-.34,1.15+.05*s),(-1,.3,-.5),(.2,-1,.1),(0,0,-1)),'hand.L':((.2,-.30,1.1),(1,.3,-.5),(-.2,-1,0),(0,0,-1))})
elif shot=='B2':
    N1['full']=1;kampung(.40);bakar(rumahk(0,8.2));K=kamu();K.o.location=(0,.2,0);TK=[damkar((s*(1.75+.20*i),2.0+1.75*i,0),pi/2+s*.30,.95) for i in range(3) for s in(-1,1)];mk=mat('krpm',(.55,.012,.015),.95,sheen=.5);box('kp',(0,1.6,.006),(1.05,9,.012),mk,0);sinar(110,-1.2,-3.4,(1,.86,.72))
    HL=emp();hm=mat('helim',(.90,.88,.84),.3,coat=.8);ob('hb',*ell((0,0,0),(.42,.85,.45)),hm,HL);ob('hk',*ell((0,-.42,.05),(.34,.48,.32)),mat('kacam',(.03,.06,.09),.06,coat=1),HL);cyl('ek',(0,1.35,.10),.07,1.5,hm,rot=(pi/2,0,0),par=HL);box('es',(0,2.05,.32),(.04,.28,.50),mat('damkar',(.70,.018,.012),.22,coat=1),.01,par=HL);cyl('ms',(0,0,.55),.04,.25,hm,par=HL);RT=emp();RT.parent=HL;RT.location=(0,0,.68);[box('bl',(0,0,0),(3.4,.10,.015),mat('hitam',(.02,.02,.022),.45),0,rot=(0,0,k*pi/2),par=RT) for k in(0,1)];[cyl('kh',(s*.34,0,-.52),.025,1.3,hm,rot=(pi/2,0,0),par=HL) for s in(-1,1)];HL.location=(.35,5.2,5.0)
    sp=light('SPOT',(.35,3.2,5.4),(0,.2,.6),1900,.3,(.85,.92,1));sp.data.spot_size=.42;sp.data.spot_blend=.35;cam((0,-4.5,2.25),(0,2.2,1.98),32)
    def upd(t):
        nyala(t);kedip(t,2.4);s=sn(2*pi*t/TT);HL.location.z=4.95+.06*s;HL.rotation_euler=(.12,.05*s,.35);RT.rotation_euler=(0,0,2*pi*t/TT*2.25);sp.rotation_euler[1]+=0;diri(K,root=((0,0,.0),(-.02,0,.10*s)),neck=(-.05,0,.30*s),head=(-.08,.03*s,.32*s),cemas=.4,naik=1,lid=-.45,jaw=.42,**{'hand.L':((.40,-.20,1.02),(1,.4,-.4),(.7,-.8,.2),(0,0,1)),'hand.R':((-.40,-.20,1.02),(-1,.4,-.4),(-.7,-.8,.2),(0,0,1)),'curl.L':.12,'curl.R':.12})
elif shot=='B3a':
    N1['full']=1;kampung(.40);bakar(rumahk(.55,4.4));H=petugas();H.o.location=(-.62,.55,0);H.o.rotation_euler=(0,0,pi*.80);sinar(80,-1.5,-2.9,(.75,.85,1));cam((.1,-3.3,1.45),(.15,1.8,1.72),34);nz_=emp();cyl('nzl',(0,0,.16),.040,.42,mat('perak',(.8,.8,.82),.25,metal=.9),r2=.022,par=nz_);cyl('nzm',(0,0,0),.045,.16,mat('damkar',(.70,.018,.012),.22,coat=1),par=nz_);wm=mat('airm',(.75,.90,1),.05,coat=1,emit=.35);bsdf(wm).inputs['Alpha'].default_value=.62;n_=26;m_=14;AR=[ob('air',[V((0,0,0))]*(m_*(n_+1)),[((j-1)*m_+q,(j-1)*m_+(q+1)%m_,j*m_+(q+1)%m_,j*m_+q) for j in range(1,n_+1) for q in range(m_)],wm,None) for _ in range(3)];bl=[sph('cp',(0,0,-5),.05,wm) for _ in range(40)];LA=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.color[2]<.2];LE=[l.data.energy for l in LA]
    def upd(t):
        g=1-ez((t-.30)/.85);nyala(t,max(.001,g));[setattr(l.data,'energy',e_*(.10+.90*g)) for l,e_ in zip(LA,LE)];j=.01*sn(t*60);diri(H,root=((0,.05,-.06),(-.05,0,0)),spine=(-.05,0,j),head=(.0,0,0),**{'foot.L':((.16,-.22,H.H['foot.L'].z),(.2,-1,0)),'foot.R':((-.16,.22,H.H['foot.L'].z),(-.3,-1,0)),'hand.R':((-.10,-.34+j,1.12),(-1,.4,-.4),(.5,-1,.1),(0,0,-1)),'hand.L':((.04,-.56+j,1.24),(1,.3,-.5),(-.5,-.9,.2),(-.2,0,1)),'curl.L':.7,'curl.R':.7});bpy.context.view_layer.update();p0=tng(H,'.R');p1=tng(H,'.L');d=(p1-p0).normalized();nz_.matrix_world=M.Translation(p1)@d.to_track_quat('Z','Y').to_matrix().to_4x4();st=p1+d*.36;tj=V((.5+.7*sn(t*5.5),4.5,2.6+.5*sn(t*4)));L_=min(1,t/.22)
        for i,o in enumerate(AR):
            co=[]
            for k in range(n_+1):
                u=k/n_*L_;c=st.lerp(tj,u)+V((0,0,1.15*4*u*(1-u)*.55));c+=V((sn(u*22-t*38+i*2),0,cs(u*19-t*41+i*3)))*(.012+.10*u)*(.4+.6*(i>0));r=(.020+.085*u)*(1-.25*i)*(1+.22*sn(u*40-t*70+i))
                for q in range(m_):f=2*pi*q/m_;co+=[c.x+r*cs(f),c.y,c.z+r*sn(f)]
            o.data.vertices.foreach_set('co',co);o.data.update()
        q_=random.Random(int(t*24))
        for o in bl:o.location=tj+V((q_.uniform(-.7,.7),q_.uniform(-.5,-.1),q_.uniform(-.7,.8))) if L_>=1 else V((0,0,-9));o.scale=(q_.uniform(.4,1.5),)*3
elif shot=='B3':
    N1['full']=0;kampung(.55,0);rumahk(0,4.6,(.30,.36,.33),1);K=kamu();H=petugas();H2=petugas('ptg2',1);W0=warga(1);I_=warga(3);hp=hape();MV.append(hp);sinar(150,-1.0,-3.4,(1,.92,.84));lampu((1.8,-2.4,2.2),(0,.4,1),60,1,(.7,.82,1));K.o.location=(0,.35,0);H.o.location=(-.56,.25,0);H.o.rotation_euler=(0,0,.12);H2.o.location=(.60,.30,0);H2.o.rotation_euler=(0,0,-.12);W0.o.location=(-.285,1.05,0);I_.o.location=(.29,1.05,0);pm=mat('pitam',(.80,.02,.03),.35,sheen=.5);ob('pt',[V((-2.2+4.4*i/40,-.25,.86-.05*sn(pi*i/40)+z)) for z in(0,.10) for i in range(41)],[(i,i+1,i+42,i+41) for i in range(40)],pm);[ob('sm',*ell((s*.13,-.27,.90),(.13,.04,.075)),pm) for s in(-1,1)];ob('sm',*ell((0,-.29,.89),(.04,.04,.045)),pm);cam((0,-3.0,1.35),(0,.4,1.22),35)
    jl2=lambda sx:{'hand.L' if sx>0 else 'hand.R':((sx*.24,-.30,1.42),(sx,.3,-.6),(0,-.2,1),(0,-1,0)),'curl.L' if sx>0 else 'curl.R':(.7,.04,.04,.95,.95)}
    def upd(t):
        s=sn(2*pi*t/TT);g=dict(senyum=1.7,naik=.6,jaw=.16);diri(K,neck=(0,0,.04*s),head=(.0,.03*s,.05*s),senyum=.1,naik=.2,cemas=.7,lid=.10,jaw=.03);diri(H,root=((.008*s,0,0),(0,.02*s,0)),head=(-.03,.10+.02*s,.10),**g,**jl2(1),**{'hand.R':((-.34,-.46,1.50),(-1,.3,-.7),(.2,-.6,1),(.5,.8,.2))});pghp(H,hp);diri(H2,root=((-.008*s,0,0),(0,-.02*s,0)),head=(-.03,-.10,-.08),**g,**jl2(-1));diri(W0,root=((0,0,.05*max(0,s)),(0,0,0)),head=(-.05,.1,.1),**g,**jl2(-1));diri(I_,root=((0,0,.05*max(0,-s)),(0,0,0)),head=(-.05,-.1,-.1),**g,**jl2(1))
elif shot=='B3b':
    N1['full']=1;kampung(.40);bakar(rumahk(.3,5.2,(.72,.52,.40)));I_=ibu();sinar(85,-1.2,-3.0,(.80,.88,1));cam((.0,-3.2,1.30),(0,.8,1.38),35)
    def upd(t):
        nyala(t);w=2*pi*t/TT*2;s=sn(w);I_.o.location=(.03*s,1.5-1.25*t/TT,0);p=dict(root=((0,0,-.04+.03*abs(cs(w))),(.10,0,.06*s)),spine=(.05,0,-.08*s),neck=(-.05,0,0),head=(-.10,.05*s,0),cemas=1.3,naik=1,lid=-.45,jaw=.62+.10*sn(2*w));p.update(jl(I_,w,.20,tinggi=.12));k=.08*s;p.update({'hand.L':((.36+k,-.22,1.72),(1,.3,-.4),(.2+k*3,-.3,1),(0,-1,.1)),'hand.R':((-.36+k,-.22,1.72),(-1,.3,-.4),(-.2+k*3,-.3,1),(0,-1,.1)),'curl.L':.12,'curl.R':.12});I_.pose(p)
elif shot=='C0':
    N1['full']=1;kampung();bakar(rumahk(-.3,5.0,(.72,.52,.40)));K=kamu();K.o.location=(0,.25,0);sinar(45,-1.3,-2.6,(1,.88,.76));lampu((1.3,-1.2,1.9),(0,.2,1.5),16,.8,(1,.50,.20));cam((.05,-1.55,1.48),(0,.3,1.45),36,1.75,5.);hp=emp();box('hp',(0,.008,0),(.118,.012,.236),mat('hpv',(.02,.02,.025),.25,coat=1),.006,par=hp);box('ly',(0,0,0),(.106,.003,.220),NS('lybg',(.93,.95,.98),1.1),0,par=hp);br=NS('lybr',(.03,.35,.95),1.2);vs=[(-.030,-.012),(-.030,.012),(.0,.012),(.0,.032),(.040,0),(.0,-.032),(.0,-.012)];ob('ar',[V((x,-.0025,z+.030)) for x,z in vs],[(0,1,2,6),(3,4,5)],br,hp,False);box('btn',(0,-.0025,-.055),(.084,.002,.034),br,.0,par=hp);teks('SHARE',(0,-.0045,-.055),.026,NS('ptx',(1,1,1),1.6),par=hp)
    def upd(t):
        nyala(t);s=sn(2*pi*t/TT);u=ez(t/.40);bpy.context.view_layer.update();diri(K,neck=(0,0,.02*s),head=(.03+.02*s,-.10*u,-.06),senyum=.75*u,naik=.55*u,lid=.10,jaw=.03+.18*abs(sn(t*2*pi/TT*1.5)),**{'hand.R':(tuple(V((-.22,-.20,1.05)).lerp(V((-.20,-.50,1.27)),u)),(-1,.3,-.6),(.15,-.35,1),(.9,.3,.2)),'curl.R':(.35,.4,.45,.5,.55)});bpy.context.view_layer.update();g=tng(K);hp.matrix_world=M.Translation(g+V((.015,-.045,.10)))@Euler((-.10,.06,.05)).to_matrix().to_4x4()
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_p.split("if not S.camera",1)[1],'akhir','exec'))
