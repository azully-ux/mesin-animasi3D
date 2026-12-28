"""Adegan Hachiko. LAPS[shot]() membangun dunia lalu mengembalikan upd(t)"""
WKT=json.load(open(HK+'waktu.json'));_VO=json.load(open(HK+'suara_pakai.json'));WW=lambda k:WKT[k];LAPS={}
def shotnya(n):
    def d(f):LAPS[n]=f;return f
    return d
_mc={}
def mulutx(k,t):   # bukaan mulut dari suara asli
    if k not in _mc:x,sr=_sf.read(_VO[k][0]);x=x[int(_VO[k][1]*sr):];n=sr//50;e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')[::n//2]);_mc[k]=np.convolve(e/np.percentile(e,96),np.ones(5)/5,'same')
    i=int((t-WW(k))*100);e=_mc[k];return float(min(1,max(0,e[i]-.08)))*.75 if 0<=i<len(e) else 0.
import soundfile as _sf
sg_=lambda t,a,b:ez(min(1,max(0,(t-a)/(b-a))))
kd_=lambda t,L:max([0]+[1-abs(t-x)/.09 for x in L if abs(t-x)<.09])   # kedip
kbs=lambda t,a=.5,f=2.2:a*sn(2*pi*f*t)
npx=lambda t,a=.012,f=.45:(-.12+a*sn(2*pi*f*t),0,0)
def duduk_h(h,t,ekr=0,kp=(0,0,0),**k):   # duduk hidup: napas, kuping berkedut, ekor
    b=duduk_a(h);q=k.pop('kpx',None);tw=.35*max(0,sn(t*1.9+1))**24;d=dict(sp=(b['sp'][0]+.012*sn(t*2.6),0,0),kp=tuple(a+c for a,c in zip(b['kp'],kp)),ek=(b['ek'][0],ekr),kuL=k.pop('ku',0)+tw,kuR=k.pop('kuR',0));d.update(k);return duduk_a(h,**d)
def goyang(t,k=1.,f=3.2):   # ekor + pantat ikut goyang
    a=sn(2*pi*f*t);return dict(ek=(-.2,.95*k*a),yw=.16*k*a,sp=(-.06,0,-.20*k*a),rol=.05*k*a)
def miring(t,L=((.5,1),(1.5,-1))):   # kepala miring penasaran; L=[(waktu,arah)]
    r=0
    for x,s_ in L:r=r*(1-ez(min(1,max(0,(t-x)/.22))))+.42*s_*ez(min(1,max(0,(t-x)/.22)))
    return r
def lonjak(t,t0,d=.32,h=.10):u=(t-t0)/d;return h*4*u*(1-u) if 0<u<1 else 0.
RMX=[]
def pasangcam(p0,p1,q0,q1,u,lens,dof,f,t=0,g=.004):geser(p0,p1,q0,q1,u,lens,dof,f,t,g)
def uap(n=1,c=(.85,.85,.9),k=.35,nm='uap'):   # kepulan lembut: bidang bergradasi menghadap kamera
    m=bpy.data.materials.get(nm)
    if not m:
        m=mat(nm,c,1);q=Simpul(m);x=q('ShaderNodeTexCoord',out=3);ln=m.node_tree.nodes.new('ShaderNodeVectorMath');ln.operation='LENGTH';q.L.new(x,ln.inputs[0]);no=q('ShaderNodeTexNoise',{'Vector':x,'Scale':2.2,'Detail':4.});oi=q('ShaderNodeObjectInfo',out=1);a=q('ShaderNodeMapRange',{0:ln.outputs['Value'],1:.12,2:.95,3:1.,4:0.},interpolation_type='SMOOTHSTEP');a=q.mt('MULTIPLY',a,q('ShaderNodeMapRange',{0:no,1:.32,2:.68}));a=q.mt('MULTIPLY',a,q.mt('MULTIPLY',oi,k));out=next(n_ for n_ in m.node_tree.nodes if n_.type=='OUTPUT_MATERIAL');em=q('ShaderNodeEmission',{0:(*c,1),1:1.});tr=q('ShaderNodeBsdfTransparent');mx=m.node_tree.nodes.new('ShaderNodeMixShader');q.L.new(a,mx.inputs[0]);q.L.new(tr,mx.inputs[1]);q.L.new(em,mx.inputs[2]);q.L.new(mx.outputs[0],out.inputs[0]);m.cycles.emission_sampling='NONE'
    L=[]
    for i in range(n):o=ob('uap',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],m,None,False);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False;L.append(o)
    return L
def taruhuap(o,p,s,a,put=0):
    o.location=p;o.scale=(s,)*3;o.color=(1,1,1,1);o.rotation_euler=((V(S.camera.location) if S.camera else V((0,-2.6,.9)))-V(p)).to_track_quat('Z','Y').to_euler();o.rotation_euler.rotate_axis('Z',put);o.color=(a,a,a,a)
def napasuap(h,L,t,k=.5,T=1.9):   # uap napas di hidung
    for i,o in enumerate(L):
        u=((t/T+i/len(L))%1);p=h.K@V((0,-.24*h.q['hs']*max(.75,h.q['mz']),-.02));d=(h.K.to_3x3()@V((0,-1,-.25))).normalized();taruhuap(o,p+d*(.02+.16*u)+V((0,0,.07*u)),(.03+.10*u)*h.sk/.96,k*(1-u)**1.5*min(1,u*8),i+u)
# ---- pose Profesor
def pjongkok(h,t=0,cond=.18,lebar=1.,**k):   # satu lutut turun
    fz=h.H['foot.L'].z;r=dict(root=((0,.10,-.50+.003*sn(t*2)),(.10,0,0)),spine=(cond,0,0),neck=(.05,0,0),head=(.05,0,0));r['foot.L']=((.13,-.17,fz),(.12,-1,0),(0,0,.12));r['foot.R']=((-.12,.40,fz+.045),(-.10,-1,-.15),(.95,0,0));r.update(k);h.pose(r)
def tgn(p,pol,d,tl):return (tuple(p),tuple(pol),tuple(d),tuple(tl))
def ekspresi(t,**k):return {**dict(lid=kd_(t,(.7,2.9,5.1)),senyum=.35),**k}
def kantong(h,c=(0,-.165,1.12)):   # gumpalan mantel berisi anak anjing
    m=bpy.data.materials['mantel'];o,f=ell((0,0,0),(1,1,1),28,18);vs=[]
    for p in o:x,y,z=p;w=1.0-.25*max(0,z);vs.append((c[0]+x*.150*w,c[1]+y*.110*(1-.3*max(0,z)),c[2]+z*.205+.018*sn(x*4+1)*(z<0)))
    pasang(h,'ktg',(vs,f),m,'spine01')
    for g in(-1,1):   # tepi kerah melingkari
        L=[(g*(.012+.105*sn(u*pi/2)),c[1]-.105*cs(u*pi/2)**.7-.010,c[2]+.215-.17*(1-u)**1.5+.0) for u in np.linspace(0,1,9)];v=[];fs=[]
        for i,p in enumerate(L):
            for a in range(10):e=2*pi*a/10;v.append((p[0]+.026*cs(e)*g,p[1]+.012*sn(e),p[2]+.022*sn(e+1)))
            if i:fs+=[((i-1)*10+a,(i-1)*10+(a+1)%10,i*10+(a+1)%10,i*10+a) for a in range(10)]
        pasang(h,'ktk%d'%g,(v,fs),bpy.data.materials['mantelk'],'spine01')
def peluklengan(h,z=1.0):   # dua tangan menopang kantong
    return {'hand.L':tgn((.035,-.332,z),(.9,.2,-.5),(-.95,-.25,.12),(0,1,.15)),'hand.R':tgn((-.055,-.337,z+.09),(-.9,.2,-.5),(.95,-.25,.10),(0,1,.1)),'curl.L':(.3,.35,.38,.42,.46),'curl.R':(.3,.35,.38,.42,.46)}
def anjdalam(h,d,t,naik=1.,**k):   # anak anjing di dalam mantel: kepala keluar dari kerah
    T=h.o.matrix_world@h.pm['spine01']@h.rest['spine01'].inverted();p={**duduk_a(d),'rz':h.o.rotation_euler.z};p.update(k);d.pose({**p,'pos':(0,0,0)});a=d.K.translation;q=T@V((0,-.200,1.165+.10*naik+.002*sn(t*3)));p['pos']=tuple(q-a);d.pose(p)
# ---- perangkat dunia
def suasana(w,az,lt='biasa',ny=1.5,sal=0,sts=1,kt=1,dl=1.,n=4,rm=1):
    AZ[0]=az;langit(w);lantai(lt);r=None
    if sts:r=stasiun(ny,sal,dl)
    if kt:kota(ny,sal,n)
    if not rm:return r
    J=['kimono','putri','jas','kimono','putri','murid'];RMX.append(Rame([(J[i],i+7,[-2.3,1.9,-.9,2.5,-1.6,1.1][i],-4.2-1.9*i,(0 if i%2 else pi)+.04*sn(i*3),.85+.12*(i%3),i*.37) for i in range(6)] if kt else [('jas',8,-2.3,6.9,1.2,.7,.1),('putri',11,2.5,6.5,-1.3,.7,.5),('kimono',9,.35,8.6,pi/2,.6,.3)]))
    return r
MNS=lambda *a:Rame([('kimono',0,-1.6,5.5,.1,1.1,0),('putri',1,1.7,4.6,pi+.1,1.0,.3),('jas',1,.9,6.2,-.1,1.15,.5),('murid',3,-2.3,3.2,pi,1.2,.2)][:a[0] if a else 4])
def tepilampu(on=1,e=90):lampugas(-2.9,3.2,on,e);lampugas(2.9,3.2,on,e)
# ================= A: pembuka
@shotnya('A1')
def _():
    suasana('mlmsalju',pi,'salju',1.9,1,0,1);lampugas(-2.0,-2.6,1,130);lampugas(2.3,-5.2,1,130);d=anjing('tua');salju(d,.18);R_=Rame([('jas',1,-1.15,1.6,-.05,-.0,.1)] if 0 else [('jas',2,1.5,1.9,-.12,1.05,.1),('putri',1,-1.7,.4,.05,.95,.6),('kimono',4,-1.0,-6.5,pi,.9,.3),('kimono',0,1.6,-9,pi,.8,.7)]);sj=Tabur('salju',1000,(0,-1.2,1.5),(2.6,3.4,2.2));U=uap(3);light('AREA',(1.2,2.6,2.6),(0,0,.4),75,1.6,(1,.66,.36));pohonm(-3.0,-3.4,'gundul',.9)
    def upd(t):
        L=WW('L_A1');h=sg_(t,.3,.8);j=sg_(t,3.6,4.9);k=h*(1-j);R_(t);sj(t);d.pose(duduk_h(d,t,ekr=kbs(t,.55,2.3)*k,kp=(.17-.12*k+.10*j,.10*k-.12*j,.10*sn(t*.9)*(1-j)),rz=pi,ku=.45-.35*k,lpR=.75,lid=max(kd_(t,(2.3,)),.04+.16*j),sedih=.3+.4*j,belo=.6,lk=(0,.12*k)))
        pasangcam((.16,1.75,.50),(.09,1.22,.55),(0,-.2,.50),(0,-.16,.60),sg_(t,0,L),38,d.W('kepala'),2.2,t);napasuap(d,U,t,.40)
    return upd
# ================= B: karung
def lokomotif(x,y):
    e=emp((x,y,0));b=mat('lok',(.020,.021,.024),.35,metal=.5,coat=.3);cyl('bl',(-1.6,1.3,2.0),.78,4.6,b,rot=(0,pi/2,0),par=e);cyl('bl2',(-4.0,1.3,2.0),.84,.5,b,rot=(0,pi/2,0),par=e);cyl('cr',(-3.5,1.3,3.1),.20,.9,b,r2=.30,par=e);sph('km',(-1.7,1.3,2.8),.36,b,(1,1,.9),par=e);box('kb',(1.5,1.3,2.25),(1.7,2.3,2.4),b,.03,par=e);box('at',(1.5,1.3,3.52),(2.1,2.6,.14),b,.05,par=e);box('jn',(1.5,.13,2.75),(.7,.04,.7),NS('jkl',(1,.42,.10),6),0,par=e);box('td',(4.2,1.3,1.75),(3.0,2.3,1.6),b,.04,par=e);box('ss',(-.5,1.3,.95),(8.2,2.0,.25),b,0,par=e);R_=[]
    for a in(-2.7,-1.35,0):w=cyl('rd',(a,.25,.72),.70,.12,b,rot=(pi/2,0,0),par=e,N=28);R_.append(w)
    box('btg',(-1.35,.14,.72),(3.0,.05,.10),mat('besi2',(.45,.45,.47),.3,metal=.9),.01,par=e);sph('lp',(-4.35,1.3,2.55),.17,NS('lpk',(1,.86,.55),40),par=e);return e
@shotnya('B1')
def _():
    AZ[0]=.5;langit('mlmsalju');lantai('salju');e=lokomotif(0,6);g,_b=kereta(19.7,6,0,2.4,3,sal=1);g.parent=e;g.location=(19.8,0,0);sj=Tabur('salju',1500,(0,2.2,2.6),(4.5,4.5,3.2),k=1.2);U=uap(9,(.62,.60,.70),.8,'uapk');rl=mat('besi2',(.45,.45,.47),.3,metal=.9);[box('rl',(0,y,.05),(160,.07,.12),rl,0) for y in(6.6,8.0)]
    for i in range(16):
        x=-40+i*5.5+2*sn(i*3);y=14+5*abs(sn(i*7));cyl('cm',(x,y,1),.12,2,KY(),bev=0,N=8);[bub('cmr',[(1.5-.38*j,1.0+1.2*j),(.10,2.7+1.2*j)],mat('cmr',(.10,.14,.17),.9) if j%2 else SAL(),emp((x,y,0)),10) for j in range(3)]
    sp=light('SPOT',(-4.4,7.3,2.55),(-14,7.3,.8),900,.2,(1,.80,.48));sp.parent=e;sp.location=(-4.4,1.3,2.55);sp.data.spot_size=.7
    def upd(t):
        x=1.5-7.4*t;e.location.x=x;sj(t,1.4);sj.o.location.x=-5.6*t;pasangcam((-6.4-5.6*t,-6.6,1.5),(-6.4-5.6*t,-6.6,1.7),(-2.0-6.6*t,6,2.5),(-2.0-6.6*t,6,2.6),0,30,14.,4,t,.02)
        for i,o in enumerate(U):u=((t*.55+i/9)%1);taruhuap(o,(x-3.5+u*7.5,7.3+.4*sn(i),3.7+1.8*u**.7),.5+1.9*u,.85*(1-u)*min(1,u*7),i)
    return upd
def karung(par=None):
    m=mat('krg',(.40,.27,.13),.95,bump=.6,bscale=160,noise=.18,scale=14,sheen=.2);q=Simpul(m);w=q('ShaderNodeTexWave',{'Vector':q('ShaderNodeTexCoord',out=3),'Scale':26.},out=1);w2=q('ShaderNodeTexWave',{'Vector':q('ShaderNodeTexCoord',out=3),'Scale':26.},bands_direction='Z',out=1);q.warna(q.campur(q.mt('MULTIPLY',q.mt('ADD',w,w2),.42),(.22,.14,.065),(.50,.35,.17)));return m
@shotnya('B2')
def _():
    k=KY();dunia((.10,.13,.24),.55);k2=mat('kyd',(.12,.065,.035),.8,noise=.35,scale=5,bump=.4,bscale=22);box('lt',(0,0,-.03),(4,4,.06),k2,0)
    for i in range(9):box('dd',(-1.8+i*.42,1.25,1.1),(.38,.05,2.3),k2,.006)
    for s in(-1,1):box('ds',(s*1.5,0,1.1),(.05,4,2.3),k2,0)
    m=karung()
    for x,y,z,s in((-.62,.62,.26,1.),(.66,.70,.28,1.05),(.05,.95,.28,1.),(-.35,.95,.76,.9),(.5,1.0,.78,.9)):o=sph('kr',(x,y,z),.32*s,m,(1.1,.85,.95),noise=.10,seed=int(x*9));cyl('tl',(x,y-.02,z+.30*s),.075*s,.12,m,r2=.12*s)
    d=anjing('kecil');o_,f_=ell((0,0,0),(1,1,1),40,28);vs=[(x*.200*(1-.12*max(0,z)),y*.215,z*.165+.014*sn(x*5+z*3)+.010*sn(y*8)) for x,y,z in o_];fs=[f for f in f_ if not (sum(vs[i][1] for i in f)/len(f)<-.120 and sum(vs[i][2] for i in f)/len(f)>.0 and abs(sum(vs[i][0] for i in f)/len(f))<.098)];kr=ob('krb',vs,fs,m);kr.modifiers.new('s','SOLIDIFY').thickness=.008;kr.location=(0,.02,.150)
    bb=[]
    for i in range(26):a=2*pi*i/26;x=.105*cs(a);z=.150+.050+.080*sn(a)+.0;y=.02-.215*math.sqrt(max(0,1-(x/.2)**2-((z-.150)/.165)**2))-.004;bb.append(V((x,y,z)))
    batang(bb+[bb[0]],.013,.013,m,7);sl=light('AREA',(-.8,-1.4,1.7),(0,-.1,.2),26,.35,(.62,.74,1));l2=light('AREA',(.9,-1.3,.8),(0,0,.2),15,.5,(1,.66,.36));U=uap(3)
    def upd(t):
        gc=.006*sn(t*17)+.004*sn(t*11);g=.0022*sn(t*60);ng=sg_(t,1.9,2.6);d.pose({**rebah(d),'pos':(g,.060,.085+gc*.4),'kp':(-.40-.10*ng,0,.10*sn(t*.8)),'lid':max(.05-.05*ng,kd_(t,(1.0,2.9))),'sedih':1.7,'ku':.35,'belo':2.2});kr.rotation_euler=(gc,gc*.6,0);sl.data.energy=16+20*max(0,sn(t*5.2))**2
        pasangcam((.12,-1.02,.33),(.05,-.72,.27),(0,-.1,.205),(0,-.12,.200),sg_(t,0,WW('L_B2')),44,d.W('kepala'),2.4,t,.006);napasuap(d,U,t,.55,1.3)
    return upd
def kamarhangat(w=0):   # ruang tatami + shoji
    dunia((.20,.16,.13) if not w else (.30,.30,.34),.6);tt=mat('ttm',(.40,.36,.18),.85,noise=.12,scale=30,bump=.2,bscale=140);hj=mat('ttp',(.035,.06,.035),.8);k=KY()
    for i in range(-2,3):
        for j in range(-2,3):box('tt',(i*.92,j*1.82,-.03),(.91,1.81,.06),tt,.003);box('tp',(i*.92+.46,j*1.82,.002),(.05,1.81,.004),hj,0)
    kt=NS('shj',(1,.80,.52),.75 if not w else 1.5);yb=2.1;box('sj',(0,yb,1.1),(4.6,.02,2.2),kt,0);[box('k',(x,yb-.03,1.1),(.030 if i%4 else .07,.04,2.2),k,0) for i,x in enumerate(np.linspace(-2.2,2.2,17))];[box('k',(0,yb-.03,z),(4.6,.04,.026),k,0) for z in np.linspace(.35,2.0,7)];box('kb',(0,yb-.04,.13),(4.6,.05,.28),k,0);box('ds',(0,yb+.05,2.75),(5,.1,1.1),PL(),0);box('bl',(0,yb-.05,2.24),(5,.14,.12),k,0)
    for s in(-1,1):box('dk',(s*2.3,0,1.6),(.08,5,3.2),PL(),0);box('tg',(s*2.24,yb-.1,1.6),(.14,.14,3.2),k,0)
def lampuminyak(p,e=26):
    kg=mat('kng3',(.62,.42,.16),.3,metal=.9);bub('lm',[(.07,0),(.072,.012),(.03,.03),(.025,.07),(.06,.10),(.055,.14),(.02,.15)],kg,emp(p),24);bub('lk',[(.030,.155),(.048,.20),(.040,.27),(.026,.36)],NS('lmk',(1,.70,.34),7),emp(p),20);l=light('POINT',(p[0],p[1],p[2]+.24),(0,0,0),e,.05,(1,.62,.30));l.data.shadow_soft_size=.06;return l
@shotnya('B3')
def _():
    kamarhangat();h=profesor(topi=0);d=anjing('kecil');lampuminyak((-.75,.55,.42),34);box('mj',(-.75,.55,.20),(.5,.4,.42),KY(),.01);light('AREA',(.9,-1.6,1.9),(0,0,.9),34,1.0,(1,.72,.44));light('AREA',(1.2,1.4,2.0),(0,.1,1.),26,.6,(.55,.68,1));m=karung();o=sph('kr',(.62,-.02,.06),.24,m,(1.2,.9,.32),noise=.2,seed=3)
    def upd(t):
        up_=sg_(t,.15,1.1);z=.53+.11*up_;c=sg_(t,1.5,2.4);pjongkok(h,t,.20,**{'head':(.20,0,.05*sn(t)),'neck':(.10,0,0),'cemas':1,'naik':.6,'lid':.10+kd_(t,(1.3,)),'jaw':.10*c,'hand.L':tgn((.155,-.36,z-.045),(.9,.3,-.5),(-.80,-.45,.10),(.05,.10,1)),'hand.R':tgn((-.155,-.36,z-.045),(-.9,.3,-.5),(.80,-.45,.10),(.05,.10,1)),'curl.L':.32,'curl.R':.32});q=(h.o.matrix_world@h.pm['wrist.L'].translation+h.o.matrix_world@h.pm['wrist.R'].translation)*.5
        d.pose({**rebah(d),'rz':pi/2-.25,'pos':(q.x+.02,q.y-.045,q.z-.030),'lh':(.95,0,0),'kp':(.35,.25,0),'lid':1.,'ku':1.,'ek':(3.0,0),'sp':(.20+.01*sn(t*2),0,0),'dL':((.05,-.20,.00),.9),'dR':((-.05,-.17,.02),.8)})
        pasangcam((.55,-1.95,1.12),(.40,-1.55,1.10),(0,-.15,.86),(0,-.2,.88),sg_(t,0,2.7),42,V((0,-.25,1.0)),2.8,t)
    return upd
def _pelukan(emas=0):
    h=profesor(topi=emas);kantong(h);d=anjing('kecil');kepalasaja(d);return h,d
@shotnya('B4')
def _():
    kamarhangat();h,d=_pelukan();lampuminyak((-.75,.75,.92),30);box('mj',(-.75,.75,.45),(.5,.4,.92),KY(),.01);light('AREA',(.8,-1.6,2.0),(0,0,1.3),30,.9,(1,.74,.46));light('AREA',(1.1,1.4,2.2),(0,.1,1.4),30,.6,(.55,.68,1))
    def upd(t):
        n=sg_(t,WW('nongol'),WW('nongol')+.45);k=sn(min(1,max(0,(t-WW('nongol')-.25)/.5))*pi)*.12;s=sg_(t,1.0,1.7);j=mulutx('P1',t);h.pose({**dict(root=((0,0,-.012),(0,0,0)),spine=(.03,0,0),neck=(.14,0,0),head=(.20-.02*s,.10*s,.03*sn(t))),**{q:((g*.10,0,h.H['foot.L'].z),(0,-1,0)) for q,g in(('foot.L',1),('foot.R',-1))},**peluklengan(h),'jaw':j*.55,'senyum':.75*s,'cemas':1-.7*s,'naik':.4+.3*s,'lid':.22+kd_(t,(2.6,)),'look':(0,-.20)})
        anjdalam(h,d,t,n+k-.9*(1-n),kp=(-.20*s+.05-.05*abs(sn(t*9))*sg_(t,3.0,3.2),.42*sg_(t,1.75,2.0)*(1-sg_(t,2.7,2.9))-.36*sg_(t,2.9,3.1),.10*s),lid=max(1-sg_(t,1.1,1.5),kd_(t,(1.72,2.4,3.6))),kuL=.6-.5*s+.5*max(0,sn(t*7))**12,kuR=.6-.55*s,belo=1,rh=.35*sg_(t,2.9,3.1),ldh=1.1*sg_(t,2.9,3.1));pasangcam((.46,-1.42,1.36),(.34,-1.12,1.35),(0,-.1,1.375),(0,-.12,1.385),sg_(t,0,WW('L_B4')),50,d.W('kepala'),2.8,t)
    return upd
# ================= C: keluarga
def zori(par):o=sandalj((.50,.06,.05),1.05,(.62,.47,.28));o.parent=par;return o
@shotnya('C1')
def _():
    suasana('fajar',pi+.5,'biasa',.0,0,0,1);d=anjing('kecil');h=profesor(jaket=0,topi=0);s=zori(d.ek);s.location=(0,-.225*d.q['hs']*.80,-.045);s.rotation_euler=(.15,.2,pi/2);pohonm(-3.0,-4.6,'sakura',1.);p=Tabur('sakura',130,(0,-1.5,1.2),(2.4,3.4,1.9));taburan('sakura',900,(-4,4,-9,2));light('AREA',(1.6,1.6,2.4),(0,-1,.5),60,1.5,(1,.82,.62))
    def upd(t):
        v=1.55;y=-2.6+v*t;f=t*3.1;p(t);d.pose({**jalan_a(d,f,lari=1,L=.20),'rz':pi,'pos':(.10*sn(t*3.5),y,.03*abs(sn(2*pi*f))),'kuL':.5+.35*sn(4*pi*f),'kuR':.5+.35*sn(4*pi*f+.5),'kp':(-.24,.22*sn(2*pi*f),.10*sn(2*pi*f+1)),'ek':(-.2,.9*sn(2*pi*t*4)),'yw':.16*sn(2*pi*f),'rol':.10*sn(2*pi*f+.6),'belo':1,'lid':0});w=2*pi*t*1.55
        lari2(h,w,.85,senyum=.9,jaw=.45+.1*sn(t*9),cemas=.2,naik=.8,**{'hand.L':tgn((.22,-.52,1.18+.04*sn(w)),(.8,.3,-.6),(.05,-1,.1),(-.3,0,-1)),'curl.L':.2});h.o.location=(.42,-5.3+1.95*t,0);h.o.rotation_euler=(0,0,pi+.04)
        pasangcam((-.18,y+1.45,.24),(-.12,y+1.30,.26),(.08,y-.4,.40),(.06,y-.4,.38),sg_(t,0,2.3),30,d.W('kepala'),2.6,t,.012)
    return upd
def buku(x,y,z,w=.17,h=.24,t=.035,c=(.30,.06,.05),rz=0,par=None):e=emp((x,y,z),rz);e.parent=par;box('bs',(0,0,t/2),(w,h,t),mat('bk%.2f'%c[0],c,.7),.003,par=e);box('bh',(.004,0,t/2),(w-.002,h-.012,t-.010),mat('krt',(.72,.64,.48),.9),0,par=e);return e
@shotnya('C2')
def _():
    kamarhangat();k=KY();box('mj',(0,0,.32),(1.3,.66,.05),mat('mjk',(.20,.095,.045),.35,noise=.2,scale=6,coat=.4),.008);[box('kk',(a,b,.15),(.07,.07,.30),k,.005) for a in(-.58,.58) for b in(-.26,.26)];lampuminyak((-.44,.12,.345),17);r=random.Random(2)
    for i,(x,y,n) in enumerate(((.46,.10,5),(.52,-.16,2))):[buku(x+r.uniform(-.01,.01),y,.345+j*.036,c=[(.30,.06,.05),(.06,.12,.22),(.10,.18,.10),(.35,.24,.08)][(i+j)%4],rz=r.uniform(-.2,.2)) for j in range(n)]
    kt=mat('krt2',(.80,.73,.58),.9);nl=30;vs=[];fs=[]
    for i in range(nl+1):
        u=-1+2*i/nl;z=.345+.022*(1-abs(u))**.4*(abs(u)>.02)+.006;vs+=[(u*.24,-.17,z),(u*.24,.15,z)]
        if i:fs.append((2*i-2,2*i,2*i+1,2*i-1))
    ob('bkb',vs,fs,kt);tn=mat('tnt3',(.10,.08,.07),.9);[box('br',(s*.12+a*.0,-.15+j*.026,.374),(.17*(.7+.3*abs(sn(j*3+s))),.006,.001),tn,0) for s in(-1,1) for j in range(11) for a in(0,)]
    d=anjing('kecil');h=profesor(jaket=0,topi=0);light('AREA',(.9,-1.4,1.5),(0,0,.5),46,.8,(1,.74,.46));light('AREA',(1.2,1.5,1.8),(0,.3,.7),34,.6,(.5,.64,1));fz=h.H['foot.L'].z
    def upd(t):
        b=sn(t*2.4);d.pose({**rebah(d),'rz':-.55,'pos':(.02,.0,.372),'lh':(.70,0,0),'kp':(-.50+.02*b,.22,0),'sp':(.03+.03*b,0,0),'lid':1.,'ku':.55,'ek':(.4,.8),'kuL':.3+.6*max(0,sn(t*4.2))**10,'rh':.12+.10*b,'dL':((.075,d.J['tpkL'][1]-.18*d.q['b']-.018*sn(t*19)*sg_(t,.7,.9),.032),1.35)})
        e=sg_(t,.35,1.2);h.pose({'root':((0,.0,-.62),(.12,0,0)),'spine':(.32,0,0),'neck':(.18,0,0),'head':(.28,.05,0),'senyum':.85,'lid':.45,'naik':.3,'foot.L':((.16,-.02,fz+.05),(.35,-1,.2),(1.,0,0)),'foot.R':((-.16,-.02,fz+.05),(-.35,-1,.2),(1.,0,0)),'hand.L':((.33,-.46,.325),(.9,.3,-.1),(-.45,-.9,-.02),(0,0,-1)),'hand.R':((-.16+.07*e,-.50-.10*e+.03*sn(t*3)*e,.56-.055*e),(-.9,.3,.1),(.45,-.85,-.25),(-.1,0,-1)),'curl.L':.3,'curl.R':.25});h.o.location=(.02,.78,.08)
        pasangcam((-.22,-1.22,.74),(-.12,-1.02,.68),(0,.05,.53),(0,.05,.52),sg_(t,0,1.75),44,d.W('kepala'),3.2,t)
    return upd
def payung(par=None,buka=1):   # wagasa merah
    e=emp();e.parent=par;m=mat('wgs',(.55,.045,.035),.55,sheen=.1);q=Simpul(m);t=q('ShaderNodeBsdfTranslucent',{0:(.75,.08,.05,1)});x=m.node_tree.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.4;out=next(n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL');q.L.new(bsdf(m).outputs[0],x.inputs[1]);q.L.new(t,x.inputs[2]);q.L.new(x.outputs[0],out.inputs[0]);R_,H_=(.56,.17) if buka else (.055,.62);n=32;vs=[(0,0,0)]+[(R_*cs(2*pi*i/n)*(1 if buka or i%2 else .7),R_*sn(2*pi*i/n)*(1 if buka or i%2 else .7),-H_) for i in range(n)];ob('py',vs,[(0,i+1,(i+1)%n+1) for i in range(n)],m,e,False);b=mat('bmb',(.42,.27,.11),.5);cyl('gg',(0,0,-.42),.011,.92,b,par=e,N=10);[batang([(0,0,-.005),(R_*cs(2*pi*i/n),R_*sn(2*pi*i/n),-H_-.004)],.004,.003,b,4,e) for i in range(0,n,2)] if buka else None;cyl('uj',(0,0,.02),.022,.05,mat('hitam',(.02,.02,.022),.45),par=e);return e
@shotnya('C3')
def _():
    suasana('hujan',pi+.3,'basah',1.9,0,0,1);h=profesor(topi=0);d=anjing('muda');basah(d,.72);hj=Tabur('hujan',1500,(0,-.8,1.6),(2.4,3.0,2.4));p=payung(None,0);lampugas(-1.9,-3.2,1,150);light('AREA',(1.6,1.8,2.4),(0,-.6,.9),52,1.4,(1,.78,.52));light('AREA',(-2,-3,2.6),(0,-.6,1),70,1.,(.62,.74,1))
    def upd(t):
        hj(t);f=t*2.3;y=-.35+.40*t;d.pose({**jalan_a(d,f,L=.15,H=.05),'rz':pi+.10,'pos':(-.10+.05*t,y,0),'kp':(-.22,.14*sn(2*pi*t*1.7),.10*sn(2*pi*t*1.7)),'rh':.38,**goyang(t,.9,3.4),'kuL':.15,'belo':1,'lid':0});mu=d.K@V((0,-.135*d.q['hs'],-.040*d.q['hs']));p.matrix_world=M.Translation(mu)@_rz(d.K.to_euler().z+.10).to_4x4()@_ry(pi/2+.05).to_4x4()@M.Translation((0,0,.30));k=abs(sn(t*8.5))*.02
        tegak(h,(.40,-1.75+.10*t,0),pi+.12,t,**{'root':((0,0,-.012+k*.5),(.05,0,0)),'spine':(.06-.22*sg_(t,.3,1.),0,0),'neck':(-.05,0,0),'head':(-.20*sg_(t,.3,1.)-k,.08,0),'jaw':.55*sg_(t,.2,.7)*(.7+.3*sn(t*16)),'senyum':1.,'lid':.5*sg_(t,.4,.9),'naik':.6,'hand.L':((.44,-.30,1.16+k),(.8,.6,-.6),(.45,-.6,.65),(-.2,-.4,1)),'hand.R':((-.44,-.30,1.12+k),(-.8,.6,-.6),(-.45,-.6,.65),(.2,-.4,1)),'curl.L':.25,'curl.R':.25})
        pasangcam((.05,2.25,.80),(.02,2.05,.84),(.02,-.5,.88),(.02,-.5,.90),sg_(t,0,2.3),34,V((0,-.4,.9)),3.2,t,.01)
    return upd
# ================= D: tiap hari
@shotnya('D1')
def _():
    suasana('fajar',.45,'biasa',.0,0,1,0,.5);tepilampu(0);pohonm(-3.5,3.8,'sakura',1.);pohonm(4.1,1.2,'sakura',.95,3);h=profesor();d=anjing('dewasa');R_=Rame([('kimono',0,-1.7,6.6,0,1.1,0),('putri',1,1.5,2.2,pi,1.0,.3),('murid',3,-1.4,1.4,pi,1.25,.2),('jas',1,.5,8.2,0,1.0,.5)]);p=Tabur('sakura',170,(0,-.5,1.5),(2.8,3.6,2.));taburan('sakura',900,(-4,4,-5,6))
    def upd(t):
        v=1.0;y=-1.4+v*t;R_(t);p(t);langkah(h,t*v/1.2,(.38,y,0),pi,head=(.18*sg_(t,.5,1.),0,-.55*sg_(t,.5,1.)+.45*sg_(t,2.1,2.7)),senyum=.7);f=t*1.55;d.pose({**jalan_a(d,f),'rz':pi,'pos':(-.30,y-.05,0),**goyang(t,.55,2.6),'kp':(-.34*sg_(t,.6,1.1)+.1,.12*sn(t*6),-.45*sg_(t,.6,1.1)),'rh':.45,'ldh':.9})
        pasangcam((-.05,-4.15,.62),(.0,-3.05,.72),(.02,1.2,1.08),(.0,2.2,1.18),sg_(t,0,2.9),32,V((0,y,.7)),2.8,t,.008)
    return upd
@shotnya('D2')
def _():
    e,b=suasana('sore',.40,'biasa',1.6,0,1,0,1.2);tepilampu(1);pohonm(-3.7,4.4,'hijau',.95);d=anjing('dewasa');R_=Rame([('kimono',0,-1.3,7.6,.05,1.15,0),('putri',1,1.0,8.3,-.08,1.0,.3),('jas',1,.2,9.4,-.05,1.1,.5),('murid',3,-.5,8.9,.1,1.3,.2)])
    def upd(t):
        e.location.x=-9*(1-sg_(t,-1.4,1.3))**2-.0;R_(t);k=sg_(t,.7,1.2);d.pose(duduk_h(d,t,ekr=kbs(t,.25+.55*k,2.6),kp=(-.10*k,0,.22*sn(t*1.8)*(1-k)),rz=pi,ku=.0));pasangcam((.85,-2.35,.55),(.45,-1.95,.62),(.05,2,1.22),(.0,2,1.12),sg_(t,0,2.75),30,V((0,-.1,.6)),2.4,t)
    return upd
@shotnya('D2b')
def _():
    suasana('sore',pi+.35,'biasa',1.6,0,0,1);lampugas(-2.0,-2.6);d=anjing('dewasa');R_=Rame([('jas',2,1.35,.5,.0,1.1,.1),('kimono',4,-1.5,-1.0,0,1.0,.6),('putri',5,-.9,-6,pi,.9,.3),('murid',3,1.1,-8,pi,1.1,.7)]);light('AREA',(-1.0,2.6,2.2),(0,0,.5),70,1.6,(1,.70,.40))
    def upd(t):
        R_(t);k=sg_(t,1.45,1.6);b=sg_(t,1.65,2.1);p=duduk_h(d,t,ekr=kbs(t,.45+.4*k,3.),kp=(-.02-.10*k,miring(t,((.25,1),(.85,-1)))*(1-k),.10*sn(t*1.7)*(1-k)),rz=pi,rh=.45*sg_(t,1.5,1.7),ldh=.8,belo=k);q={**berdiri(d),'rz':pi,'ek':(0,kbs(t,.8,3.4)),'kp':(-.05,0,0),'lh':(0,0,0),'sp':(0,0,0),'pit':0,'root':(0,0,0),'rh':.6,'ldh':.9,'belo':1};J=d.J
        for n in 'LR':q['d'+n]=(tuple(J['tpk'+n]),0.,0.);q['b'+n]=(tuple(J['tpb'+n]),0.,0.)
        if b>0:
            for x in('root','lh','kp','sp','ek'):p[x]=tuple(a*(1-b)+c*b for a,c in zip(p[x],q[x]))
            p['pit']*=1-b
            for x in('dL','dR','bL','bR'):u=p[x]+((0.,) if len(p[x])<3 else ());p[x]=(tuple(a*(1-b)+c*b for a,c in zip(u[0],q[x][0])),u[1]*(1-b),u[2]*(1-b))
        p['pos']=(0,0,lonjak(t,2.02,.30,.10));p['yw']=.12*b*sn(t*21);d.pose(p);pasangcam((.20,1.75,.50),(.12,1.35,.56),(0,-.1,.55),(0,-.1,.62),sg_(t,0,2.5),36,d.W('kepala'),2.2,t)
    return upd
def berdiri2(d,p,rz,t,h=1.05,**k):   # berdiri dua kaki, kaki depan bersandar
    J=d.J;q={'pos':p,'rz':rz,'pit':-h,'root':(0,-.02,-.02),'lh':(.55,0,0),'kp':(.10,0,0),'ek':(-.2,kbs(t,.8,3.6)),'dL':((.10,-.32,.93),-1.1),'dR':((-.10,-.32,.93),-1.1),'bL':((.11,J['tpbL'][1]-.10,.034),-.15),'bR':((-.11,J['tpbR'][1]-.10,.034),-.15)};q.update(k);return q
@shotnya('D3')
def _():
    suasana('sore',.75,'biasa',1.8,0,1,0,1.4);tepilampu(1);h=profesor(jaket=2);d=anjing('dewasa');R_=Rame([('kimono',0,-1.9,6.8,.1,1.0,0),('putri',1,1.9,5.2,-.1,.9,.3),('murid',3,.9,8.2,.1,1.2,.2)]);light('AREA',(-1.8,-2.2,2.3),(0,.4,.9),64,1.4,(1,.74,.46))
    def upd(t):
        R_(t);l=sg_(t,.0,.62);g=sn(min(1,t/.62)*pi)*.10;k=.5+.5*sn(t*13);w=sg_(t,.45,.9)
        pjongkok(h,t,.02-.10*w+.02*k*w,**{'head':(-.04-.12*w,.16*w,.10*w),'senyum':1.,'jaw':.35*w+.12*k*w,'lid':.22+.53*w,'naik':.6,'hand.L':tgn((.40-.14*w,-.42-.02*w,.64+.06*w),(.9,.4,-.4),(-.35*w,-.9,.15),(-.9,.2,-.2)),'hand.R':tgn((-.40+.14*w,-.42-.02*w,.66+.10*w),(-.9,.4,-.4),(.35*w,-.9,.15),(.9,.2,-.2)),'curl.L':.3,'curl.R':.3});h.o.location=(.05,.80,0);h.o.rotation_euler=(0,0,.10)
        d.pose(berdiri2(d,(0,-1.25+1.40*l,g),pi,t,.25+.52*l,kp=(.05+.30*w,.18*sn(t*9)*w,.14*sn(t*7)*w),rh=.35+.2*abs(sn(t*11)),dL=((.10,-.44-.04*l,.42+.24*l+.012*k),-.75),dR=((-.10,-.41-.04*l,.40+.24*l-.012*k),-.75),ldh=1.+.6*abs(sn(t*11))*w,lid=.45*w,ku=.6*w,yw=.10*sn(t*22),ek=(-.2,.9*sn(t*22))));pasangcam((1.95,-.70,.98),(1.66,-.40,.96),(.0,.42,.80),(.0,.46,.84),sg_(t,0,2.35),36,V((0,.5,.9)),2.8,t,.008)
    return upd
# ================= E: hari itu
@shotnya('E1')
def _():
    suasana('fajar',.55,'biasa',.0,0,1,0,.5);tepilampu(0);pohonm(-3.6,4.2,'hijau',1.);h=profesor();d=anjing('dewasa');R_=Rame([('kimono',4,-1.6,5.0,pi,.9,0),('putri',5,1.7,6.8,0,.9,.3),('jas',1,.8,4.6,pi,1.0,.5)]);light('AREA',(-1.7,-2.0,2.3),(0,.2,.9),50,1.4,(1,.84,.66))
    def upd(t):
        R_(t);e=sg_(t,.0,.55);u=.018*sn(t*7.5);j=mulutx('P2',t);d.pose(duduk_h(d,t,ekr=kbs(t,.5,2.4),kp=(-.18+.6*u,.06*sn(t*3.7),.0),rz=pi,ku=.75*e,lid=max(.55*e*(.5+.5*sn(t*3.)),kd_(t,(1.6,)))));_hp=V((-.04+u,.66,0));_w=d.W('kepala',(0,-.035*d.q['hs'],-.085*d.q['hs']));_hp=(_w.x+u-.03,_w.y-.66+.012*sn(t*9),_w.z-.030+.010*sn(t*9))
        pjongkok(h,t,.16,**{'head':(.12,.05,.0),'neck':(.10,0,0),'senyum':.8*(1-.4*j),'jaw':j*.6,'lid':.16+kd_(t,(.9,2.3)),'naik':.35,'look':(0,-.12),'hand.L':tgn((.20,-.40,.42),(.9,.2,.0),(-.2,-.8,-.5),(0,.3,-1)),'hand.R':tgn(_hp,(-.95,.3,-.1),(.10,-.95,.25),(0,.15,1)),'curl.L':.3,'curl.R':(.15,.22,.24,.26,.28)});h.o.location=(.04,.66,0)
        pasangcam((1.80,-.20,.92),(1.50,-.05,.92),(.0,.42,.76),(.0,.43,.82),sg_(t,0,2.8),40,V((0,.2,.8)),2.8,t)
    return upd
@shotnya('E1b')
def _():
    suasana('fajar',.35,'biasa',.0,0,1,0,.8);tepilampu(0);pohonm(-3.6,4.2,'hijau',1.);h=profesor();d=anjing('dewasa');R_=Rame([('kimono',4,-1.9,6.6,pi,.9,0),('putri',5,1.8,5.4,0,.9,.3)])
    def upd(t):
        R_(t);v=1.0;y=3.6+v*t;w=sg_(t,.5,.8)*(1-sg_(t,1.65,1.95));langkah(h,t*v/1.2,(.12,y,0),pi+.0,head=(0,0,-.75*w),neck=(0,0,-.55*w),spine=(0,0,-.35*w),senyum=.8,**({'hand.R':((-.42*w-.25*(1-w),-.05,.95+.70*w),(-.9,.4,-.4),(-.12+.22*sn(t*11),-.05,1),(0,-1,0)),'curl.R':.15} if w>.02 else {}));d.pose(duduk_h(d,t,ekr=kbs(t,.55,2.2),rz=pi,kp=(-.06,0,-.05)));pasangcam((.42,-2.0,.62),(.34,-1.75,.66),(.05,3,1.20),(.05,3,1.18),sg_(t,0,2.1),36,V((0,3.2,1.0)) if 0 else V((0,.0,.6)).lerp(V((0,4.4,1)),sg_(t,.2,.6)),3.2,t)
    return upd
@shotnya('E2')
def _():
    dunia((.26,.27,.33),.5);k=mat('kyk',(.17,.08,.04),.4,noise=.2,scale=5,coat=.35);k2=KY();box('lt',(0,0,-.03),(6,6,.06),mat('ltk2',(.16,.085,.045),.45,noise=.25,scale=4,coat=.2),0);box('dd',(0,2.0,1.5),(6,.1,3.2),mat('ddh',(.30,.34,.27),.9,noise=.06),0);box('dd2',(0,1.94,.5),(6,.05,1.0),k2,0);box('dk',(-2.2,0,1.5),(.1,6,3.2),mat('ddh',(.3,.34,.27),.9),0)
    box('mj',(0,0,.74),(1.6,.80,.05),k,.01);[box('mk',(s*.55,.02,.37),(.42,.68,.70),k,.01) for s in(-1,1)];r=random.Random(5)
    for x,n in((-.60,5),(.62,3)):[buku(x+r.uniform(-.015,.015),.20,.765+j*.036,c=[(.30,.06,.05),(.06,.12,.22),(.10,.18,.10),(.35,.24,.08)][(n+j)%4],rz=r.uniform(-.25,.25)) for j in range(n)]
    box('kr',(.02,-.12,.767),(.21,.29,.003),mat('krt2',(.80,.73,.58),.9),0,rot=(0,0,.12));[box('br',(.02+.0*j,-.22+j*.022,.7695),(.15,.004,.001),mat('tnt3',(.10,.08,.07),.9),0,rot=(0,0,.12)) for j in range(9)];cyl('pn',(.16,-.10,.772),.005,.15,mat('hitam',(.02,.02,.022),.45),rot=(pi/2,0,.6))
    kc=mat('krk',(.62,.66,.62),.2,coat=.6);bub('ck',[(.0,0),(.024,.002),(.036,.03),(.040,.072),(.036,.071),(.033,.03),(.0,.012)],kc,emp((-.24,-.14,.766)),28);cyl('th',(-.24,-.14,.822),.035,.002,mat('teh',(.20,.22,.05),.08,coat=.8),bev=0);cyl('tt',(-.24,-.14,.768),.062,.008,k2,N=28)
    # kursi kosong
    e=emp((.05,.72,0),.18);box('ks',(0,0,.46),(.46,.44,.05),k,.015,par=e);[cyl('kk',(a,b,.23),.020,.46,k,par=e,N=12) for a in(-.19,.19) for b in(-.18,.18)];[cyl('sd',(a,.20,.74),.018,.56,k,par=e,N=12) for a in(-.20,.20)];box('sn',(0,.20,.98),(.46,.035,.12),k,.015,par=e);[cyl('jr',(a,.20,.72),.010,.46,k,par=e,N=8) for a in(-.10,0,.10)]
    # topi di meja
    tp=topiprof(None);tp.location=(.30,-.08,.775);tp.rotation_euler=(0,0,.4);tp.scale=(1.17,)*3
    # jendela
    box('jd',(-1.0,1.93,1.75),(1.15,.06,1.35),k2,.01);box('jn',(-1.0,1.89,1.75),(1.0,.03,1.2),NS('jnd',(1,.80,.55),2.3),0);[box('jt',(-1.0,1.86,z),(1.0,.03,.03),k2,0) for z in(1.75,)];box('jt',(-1.0,1.86,1.75),(.03,.03,1.2),k2,0);l=light('AREA',(-2.0,-.6,2.3),(.1,.0,.7),105,.5,(1,.76,.48));light('AREA',(-1.0,1.7,1.9),(.1,-.2,.7),80,.9,(1,.80,.55));U=uap(5,(.9,.88,.84),.5);jm=cyl('jm',(.95,1.92,1.95),.17,.05,k2,rot=(pi/2,0,0),N=32);cyl('jm2',(.95,1.885,1.95),.145,.02,mat('jmp',(.75,.70,.58),.5),rot=(pi/2,0,0),N=32);it=mat('hitam',(.02,.02,.022),.45);box('j1',(.95,1.870,2.0),(.010,.006,.10),it,0);j2=box('j2',(.92,1.870,1.93),(.012,.006,.075),it,0,rot=(0,.9,0));jt=emp((.95,1.865,1.95));box('j3',(0,0,.06),(.004,.004,.12),mat('mrh',(.5,.03,.02),.5),0,par=jt)
    def upd(t):
        jt.rotation_euler=(0,int(t*1.0+.4)*pi/30*1.,0);pasangcam((-.52,-1.70,1.30),(-.42,-1.48,1.22),(.10,.14,.88),(.10,.14,.88),sg_(t,0,2.7),40,V((.02,.0,.84)),3.0,t)
        for i,o in enumerate(U):u=(t*.42+i/5)%1;taruhuap(o,(-.24+.02*sn(u*7+i),-.14,.85+.24*u),.022+.05*u,.55*(1-u)*min(1,u*6),i+u)
    return upd
@shotnya('E3')
def _():
    suasana('senja',pi+.35,'biasa',1.9,0,0,1);lampugas(-2.0,-2.6);lampugas(2.4,-4.4);d=anjing('dewasa');R_=Rame([('jas',2,1.1,1.0,.05,1.0,.1),('putri',1,-1.25,.6,-.05,.95,.4),('kimono',0,-1.0,3.4,0,1.0,.6),('murid',3,1.35,3.9,.05,1.15,.2),('kimono',4,.9,-5.5,0,.8,.3)]);light('AREA',(.8,2.8,2.4),(0,0,.5),70,1.5,(1,.66,.36))
    def upd(t):
        R_(t);s=sg_(t,2.7,4.2);g=(1-s);d.pose(duduk_h(d,t,ekr=kbs(t,.55,2.3)*g,kp=(-.08*g+.10*s,.05*sn(t*2),(.42*sn(t*1.55))*g),lk=(.25*sn(t*1.55),0),rz=pi,ku=.35*s,sedih=s*.8,lid=max(kd_(t,(1.5,3.4)),.10*s)));pasangcam((.22,1.95,.48),(.10,1.18,.56),(0,-.1,.52),(0,-.12,.64),sg_(t,0,WW('L_E3')),36,d.W('kepala'),2.1,t)
    return upd
@shotnya('E4')
def _():
    e,b=suasana('senja',.30,'biasa',1.9,0,1,0,1.1);tepilampu(1);pohonm(-3.7,4.4,'hijau',.95);d=anjing('dewasa');R_=Rame([('kimono',4,1.7,4.2,.45,.8,0)]);p=Tabur('daun',24,(0,1.5,1.4),(3,3.5,2.2))
    def upd(t):
        R_(t);p(t*.7);b(1-sg_(t,.15,.9));e.location.x=16*sg_(t,1.0,4.6)**1.5+.0;d.pose(duduk_h(d,t,ekr=kbs(t,.18,1.2),kp=(-.02,0,-.35*sg_(t,1.2,3.6)),rz=pi,ku=.15));pasangcam((.12,-1.75,.62),(.10,-3.3,1.05),(0,2.4,1.18),(0,2.4,1.45),sg_(t,0,WW('L_E4')),30,V((0,0,.6)),2.6,t)
    return upd
@shotnya('E5')
def _():
    suasana('senja',.55,'biasa',2.0,0,1,0,1.1);tepilampu(1,130);a=warga(4,'kimono',1);c=warga(5,'putri',1);d=anjing('dewasa');light('AREA',(-1.2,-.6,2.4),(0,2,1.2),55,1.2,(1,.72,.42))
    def upd(t):
        s=sg_(t,.5,1.6);tegak(a,(-.40,2.35,0),.12,t,**{'neck':(.16*s,0,0),'head':(.22*s,0,.05),'cemas':1,'lid':.15+kd_(t,(1.2,)),'hand.L':((.10,-.20,.98),(.8,.4,-.5),(-.9,-.2,.2),(0,1,0)),'hand.R':((-.10,-.21,1.0),(-.8,.4,-.5),(.9,-.2,.2),(0,1,0))});tegak(c,(.42,2.45,0),-.14,t+1,**{'neck':(.12*s,0,.10),'head':(.20*s,.06*s,-.05),'cemas':1,'lid':.2+kd_(t,(1.8,)),'hand.R':((-.03,-.24,1.22+.02*s),(-.9,.3,-.6),(.35,-.1,.95),(0,1,.1)),'curl.R':.35});d.pose(duduk_h(d,t,ekr=kbs(t,.4,2.),rz=0.15 if 0 else pi*.98,pos=(.05,.55,0)));pasangcam((.50,-1.05,.92),(.30,-.90,1.0),(.02,2.3,1.12),(.02,2.3,1.16),sg_(t,0,2.85),38,V((0,2.3,1.3)),2.4,t)
    return upd
@shotnya('E6')
def _():
    suasana('senja',pi+.45,'biasa',2.0,0,0,1);lampugas(-1.9,-2.4);lampugas(2.2,-4.0);d=anjing('dewasa');light('AREA',(.7,2.6,2.0),(0,0,.6),58,1.3,(1,.66,.36))
    def upd(t):
        k=sg_(t,1.2,1.7);d.pose(duduk_h(d,t,ekr=kbs(t,.55,2.1),kp=(.06,.24*k*(1-.2*sn(t)),-.10+.05*sn(t*1.1)),rz=pi,belo=1,sedih=.35,lid=kd_(t,(.9,2.5)),ku=-.05,lk=(0,.10)));c=d.W('kepala');pasangcam((.16,1.25,.78),(.10,.98,.79),(0,-.1,.70),(0,-.1,.715),sg_(t,0,3.1),44,d.W('kepala',(.03,-.1,0)),2.2,t)
    return upd
def _lagi(w,az,lt,ny,mus,R0,tb=None):
    suasana(w,az,lt,ny,0,1,0,.9);tepilampu(ny>0);pohonm(3.7,4.2,mus,1.);d=anjing('dewasa');R_=Rame(R0);tb=tb and tb();light('AREA',(-2.,-1.6,2.3),(0,0,.5),42,1.4,(1,.80,.58) if w!='hujan' else (.72,.82,1));return d,R_,tb
@shotnya('E7a')
def _():
    d,R_,_b=_lagi('cerah',.6,'biasa',0,'hijau',[('putri',1,1.4,4.0,pi,1.,.2),('jas',1,-1.2,5.6,0,1.1,.5),('kimono',0,.4,7.2,.1,1.0,.1)])
    def upd(t):
        R_(t);u=min(1,t/1.35);j=sg_(t,1.35,1.85);y=-1.15+1.15*u;f=t*1.6;p=jalan_a(d,f) if j<=0 else None
        if p is None:
            q=duduk_h(d,t,ekr=kbs(t,.4,2.),rz=pi);J=d.J;a={'root':(0,0,0),'pit':0.,'sp':(0,0,0),'lh':(.05,0,0),'kp':(0,0,0),'ek':(0,0)};[a.update({'d'+n:(tuple(J['tpk'+n]),0.,0.),'b'+n:(tuple(J['tpb'+n]),0.,0.)}) for n in 'LR'];p=dict(q)
            for x in('root','sp','lh','kp','ek'):p[x]=tuple(m*(1-j)+n*j for m,n in zip(a[x],q[x]))
            p['pit']=q['pit']*j
            for x in('dL','dR','bL','bR'):v=q[x]+((0.,) if len(q[x])<3 else ());p[x]=(tuple(m*(1-j)+n*j for m,n in zip(a[x][0],v[0])),v[1]*j,v[2]*j)
        d.pose({**p,'rz':pi,'pos':(0,y,0)});pasangcam((-1.55,-1.75,.72),(-1.30,-1.50,.74),(-.0,.5,.78),(.06,.6,.82),sg_(t,0,2.6),32,V((0,y,.5)),2.6,t)
    return upd
@shotnya('E7b')
def _():
    d,R_,hj=_lagi('hujan',.6,'basah',1.9,'hijau',[('jas',2,-1.2,5.0,0,1.3,.5),('kimono',4,1.2,6.2,0,1.2,.1)],lambda:Tabur('hujan',1500,(0,.6,1.6),(2.6,3.2,2.4)));basah(d,.60)
    def upd(t):R_(t);hj(t);d.pose(duduk_h(d,t+2,ekr=kbs(t,.25,1.6),rz=pi,ku=.7,kp=(.04,.30*sn(t*24)*sg_(t,.5,.6)*(1-sg_(t,.9,1.05)),0),lid=.3));pasangcam((-1.40,-1.60,.70),(-1.30,-1.50,.70),(.02,.8,.84),(.02,.8,.84),sg_(t,0,1.4),32,V((0,0,.5)),2.6,t)
    return upd
@shotnya('E7c')
def _():
    d,R_,p=_lagi('sore',.6,'biasa',1.9,'merah',[('putri',5,1.3,5.6,0,.9,.2)],lambda:Tabur('daun',60,(0,.8,1.5),(2.6,3.4,2.2)));taburan('daun',240,(-4,4,-3,7));taburan
    def upd(t):R_(t);p(t);d.pose(duduk_h(d,t+4,ekr=kbs(t,.4,1.7)*(1-sg_(t,.9,1.9)),rz=pi,ku=.15+.2*sg_(t,1,2),kp=(-.06+.10*sg_(t,1,2),0,-.25*sg_(t,.2,1.)+.25*sg_(t,1.3,2.))));pasangcam((-1.38,-1.58,.70),(-.55,-2.35,.74),(.02,.8,.84),(.04,2.0,1.10),sg_(t,0,2.5),32,V((0,0,.5)),2.6,t)
    return upd
# ================= F: beat 3:33, kamera dari belakang
def _F(i,w,lt='biasa',ny=1.7,sal=0,mus='hijau',um='dewasa',R0=(),tb=None,ex=None,ku=0,pal=0,kp=(0,0,0),kr=0,ph=1):
    @shotnya(f'F{i}')
    def _():
        e,b=suasana(w,(.42,-.38,.30)[i%3],lt,ny,sal,1,0,1.25 if ny else .6,rm=i!=11);tepilampu(ny>0,110);ph and pohonm(-3.7,4.6,mus,1.);ph and pohonm(4.4,2.6,mus,.9,4);d=anjing(um);sal and salju(d,.35);lt=='basah' and basah(d,.62);R_=Rame(list(R0));p=tb and tb();x=ex and ex(d);light('AREA',(-1.4,-2.4,2.3),(0,0,.5),44 if w in('malam','mlmsalju') else 24,1.3,(1,.82,.62) if ny else (.9,.92,1))
        if um=='tua':light('AREA',(1.3,1.6,1.9),(0,0,.5),20,.8,(1,.64,.34))
        def upd(t):
            T=t+(i-1)*.833;R_(t);p and p(t+i*3.3);kr and setattr(e.location,'x',-14+kr*t if kr>0 else 6-kr*t*-1);u=T/9.2
            if i<11:d.pose(duduk_h(d,T,ekr=kbs(T,.34*(1-.8*u),1.5),rz=pi,ku=ku+.25*u,lpR=.75*(um=='tua'),kp=tuple(a+c for a,c in zip(kp,(.10*u,0,.10*sn(T*2.1))))))
            else:d.pose({**rebah(d),'rz':pi-.75,'pos':(0,.10,0),'lpR':.75,'ku':.5,'kp':(-.34,0,0),'lid':.5,'sp':(.02*sn(t*2.4),0,0),'ek':(2.9,.5)})
            x and x(t);pasangcam((.20,-2.62,.86),(.10,-1.80,.80),(.02,2.5,1.34),(.0,2.5,1.20),u,30,V((0,-.1,.5)),2.2,T,.003)
        return upd
_o=lambda *a:list(a)
_F(1,'sore',mus='hijau',R0=_o(('kimono',0,-1.5,5.5,.1,1.1,0),('putri',1,1.5,4.6,pi,1.0,.3),('jas',1,.8,7.6,0,1.1,.5)))
_F(2,'malam',ny=2.4,mus='hijau',R0=_o(('jas',2,-1.4,5.2,.0,1.0,.4)))
_F(3,'cerah',ny=0,mus='hijau',kp=(.02,0,.1),kr=9,R0=_o(('kimono',4,-1.7,6.5,.1,1.3,0),('putri',5,1.5,3.6,pi,1.2,.3),('jas',1,.7,5.9,0,1.3,.5),('murid',3,-1.0,4.0,pi,1.5,.2),('kimono',0,1.9,7.6,-.1,1.2,.6)))
_F(4,'hujan','basah',2.2,mus='hijau',ku=.55,kp=(.12,0,0),tb=lambda:Tabur('hujan',1900,(0,.8,1.7),(2.8,4,2.6)),R0=_o(('jas',1,1.4,5.2,0,1.6,.5)))
_F(5,'fajar',ny=0,mus='sakura',tb=lambda:(taburan('sakura',1500,(-4,4,-3,6.5)),Tabur('sakura',420,(0,1.2,1.6),(2.8,4,2.3)))[1],R0=_o(('putri',1,1.3,5.4,0,.9,.3),('murid',3,-1.5,5.0,.1,1.1,.2)))
def _kun(d):g=kunang(46,5);return lambda t:g(t+3)
_F(6,'malam',ny=2.0,mus='hijau',ex=_kun,R0=_o(('putri',5,1.6,6.2,0,.7,.3)))
_F(7,'sore',ny=1.8,mus='merah',tb=lambda:(taburan('daun',420,(-4,4,-3,6.5)),Tabur('daun',130,(0,1.2,1.6),(2.8,4,2.3)))[1],R0=_o(('kimono',4,-1.4,5.4,0,.9,.3),('jas',2,1.4,6.4,.0,1.0,.1)))
def _mkn(d):   # ada yang menaruh makanan
    kabut=uap(7,(.80,.72,.68),.55,'kbt');h=warga(5,'putri',1);bub('mk',[(.0,0),(.07,.005),(.095,.055),(.088,.055),(.065,.015),(0,.014)],mat('mkk',(.20,.32,.42),.25,coat=.5),emp((.30,.55,0)),28);sph('ns',(.30,.55,.045),.072,mat('nsi',(.85,.82,.74),.8,bump=.8,bscale=120),(1,1,.55))
    def f(t):
        pjongkok(h,t,.42-.10*sg_(t,.2,.8),**{'root':((0,.08,-.46),(.12,0,0)),'head':(.15,0,0),'senyum':.6,'lid':.2,'hand.L':((.14,-.44,.30+.18*sg_(t,.1,.8)),(.9,.2,0),(-.1,-1,.0),(0,.2,-1)),'hand.R':((-.06,-.46,.24+.20*sg_(t,.1,.8)),(-.9,.2,0),(.1,-1,.0),(0,.2,-1))});h.o.location=(.46,1.12,0);h.o.rotation_euler=(0,0,.1)
        for i,o in enumerate(kabut):taruhuap(o,(-3+i*1.0+.3*t,3.2+.6*(i%3),.35+.12*(i%2)),1.5,.6,i)
    return f
_F(8,'fajar',ny=1.2,mus='gundul',um='tua',ex=_mkn,ph=0,R0=_o(('jas',1,-1.5,6.4,0,1.0,.3)))
def _krn(d):   # membaca koran tentang dia
    h=warga(2,'jas',1);k=emp();m=mat('krn',(.66,.62,.52),.9);tn=mat('tnt3',(.10,.08,.07),.9)
    for s in(-1,1):box('kr',(s*.14,0,0),(.28,.004,.40),m,0,rot=(0,0,s*.18),par=k);[box('gr',(s*.14+(j%2)*.10-.05,.012,.12-.05*j),(.09,.002,.03),tn,0,rot=(0,0,s*.18),par=k) for j in range(6)]
    box('ft',(.13,.014,.08),(.12,.003,.11),mat('ftk',(.25,.22,.19),.9),0,rot=(0,0,.18),par=k)
    def f(t):
        tegak(h,(.82,1.25,0),.55,t,**{'neck':(.12,0,-.25),'head':(.16,0,-.40*sg_(t,.1,.7)),'cemas':.8,'hand.L':((.20,-.38,1.10),(.8,.4,-.6),(-.1,-.6,.7),(-.9,0,0)),'hand.R':((-.20,-.38,1.10),(-.8,.4,-.6),(.1,-.6,.7),(.9,0,0)),'curl.L':.6,'curl.R':.6});k.matrix_world=h.o.matrix_basis@M.Translation((0,-.47,1.20))@_rx(-.35).to_4x4()
    return f
_F(9,'salju','salju',1.5,1,mus='gundul',um='tua',ex=_krn,tb=lambda:Tabur('salju',700,(0,1.2,1.7),(2.8,4,2.4)),R0=_o(('kimono',0,-1.5,5.6,0,.9,.3)))
def _slm(d):   # diselimuti
    h=warga(4,'kimono',1);m=mat('slmt',(.42,.10,.08),.95,noise=.1,scale=30,bump=.4,bscale=220,sheen=.4);o,fs=ell((0,0,0),(1,1,1),30,20);vs=[]
    for x,y,z in o:vs.append((x*.170*(1.0+.55*max(0,-z)+.03*sn(z*9)),y*.160*(1+.50*max(0,-z)),z*.31))
    fs=[f for f in fs if sum(vs[i][1] for i in f)/len(f)>-.085 or 0];b=ob('slm',vs,fs,m);b.modifiers.new('s','SOLIDIFY').thickness=.012
    def f(t):
        c=d.W('dada');u=sg_(t,0,.6);b.location=c+V((0,-.01,-.08+.10*(1-u)));b.rotation_euler=(.62,0,pi);pjongkok(h,t,.30,**{'head':(.12,0,0),'cemas':1,'lid':.2,'hand.L':((.24-.05*u,-.46,.66-.08*u),(.9,.3,-.2),(-.3,-1,.10),(0,.2,-1)),'hand.R':((-.12,-.52,.70-.08*u),(-.9,.3,-.2),(.1,-1,.10),(0,.2,-1))});h.o.location=(.52,.34,0);h.o.rotation_euler=(0,0,-.60)
    return f
_F(10,'hujan','salju',2.2,2,mus='gundul',um='tua',ex=_slm,ku=.4,kp=(.12,0,0),tb=lambda:(lambda s:lambda t:s(t,1.9))(Tabur('salju',2600,(0,1.0,1.7),(2.8,4,2.4))))
_F(11,'mlmsalju','salju',2.0,2,mus='gundul',um='tua',tb=lambda:Tabur('salju',600,(0,1.2,1.7),(2.8,4,2.4)))
# ================= G: kereta terakhir
def _emas(sts=1,kt=0):
    e=suasana('mlmsalju',.2,'salju',2.4,1,sts,kt,3.2,rm=0);tepilampu(1,110) if sts else None;return e
SJB=lambda c=(0,.8,1.5),n=850,b=(2.6,3.6,2.2):Tabur('salju',n,c,b)
@shotnya('G1')
def _():
    e,b=_emas();d=anjing('tua');salju(d,.12);sj=SJB();lm=light('AREA',(0,9.2,1.7),(0,0,.6),0,3.2,(1,.66,.30),2.6);lm.visible_camera=False;pohonm(-3.7,4.6,'gundul',1.);U=uap(6,(1,.72,.40),.7,'uape');g=box('chy',(0,12.8,1.7),(5.4,.05,3.4),NS('chye',(1,.72,.36),0.01),0);em=bsdf(bpy.data.materials['chye']);light('AREA',(-1.4,-2.2,2.2),(0,0,.4),44,1.3,(1,.84,.68))
    def upd(t):
        u=sg_(t,.0,.55);sj(min(t,.5)+.12*max(0,t-.5));lm.data.energy=1500*u;em.inputs['Emission Strength'].default_value=7*u;e.location.x=-12*(1-sg_(t,-.2,1.5));b(sg_(t,1.7,2.4));k=sg_(t,.7,1.5);d.pose({**rebah(d),'rz':pi-.75,'pos':(0,.10,0),'lpR':.75-.35*k,'ku':.5-.45*k,'lh':(.62-.55*k,0,0),'kp':(-.34+.30*k,0,0),'lid':1-k,'ek':(2.9,.5+kbs(t,.35,2.2)*sg_(t,2.,2.6)),'sp':(-.12*k,0,0)})
        pasangcam((.10,-1.80,.80),(.05,-1.45,.62),(0,2.5,1.20),(0,2.5,1.12),sg_(t,0,3.3),30,V((0,0,.4)),2.4,t)
        for i,o in enumerate(U):taruhuap(o,(-2.2+i*.9+.2*sn(t+i),6.4-.3*t,.35+.1*(i%2)),1.2+.2*t,.5*u,i)
    return upd
@shotnya('G2')
def _():
    e,b=_emas();b(1);e.location.x=0;h=profesor(jaket=2);sj=SJB((0,1.0,1.5));lm=light('AREA',(.4,8.6,2.2),(0,1.5,1.0),1500,3.0,(1,.66,.30),2.6);lm.visible_camera=False;box('chy',(0,12.8,1.7),(5.4,.05,3.4),NS('chye',(1,.72,.36),6.5),0);light('AREA',(-.9,-1.5,1.0),(0,1.6,1.1),190,1.4,(1,.76,.48));U=uap(6,(1,.72,.40),.7,'uape');d=anjing('tua');salju(d,.35)
    def upd(t):
        sj(.6+t*.12);T0=1.55;v=1.15;w=min(t,T0);k=sg_(t,T0-.15,T0+.65);o=sg_(t,2.6,3.5);y=3.75-v*w;r=1.7
        if k<=0:langkah(h,.1+w*v/1.2,(0,y,0),0,head=(.10,0,0),senyum=.7,lid=.12);
        else:
            j=mulutx('P3',t);pjongkok(h,t,.10*k,**{'root':((0,.10*k,-.50*k-.01*(1-k)),(.06*k,0,0)),'foot.L':((.09+.04*k,-.17*k,h.H['foot.L'].z),(.12,-1,0),(0,0,.12*k)),'foot.R':((-.09-.03*k,.40*k,h.H['foot.L'].z+.045*k),(-.10,-1,-.15),(.95*k,0,0)),'head':(.04,.05*sn(t*.9),0),'neck':(.06,0,0),'senyum':.75-.25*sg_(t,WW('P3')+2.2,WW('P3')+2.6),'cemas':.9,'naik':.3,'jaw':j*.6,'lid':.16+kd_(t,(3.4,5.0)),'look':(0,-.06),'hand.L':tgn((.24+.16*o,-.30-.10*o,1.05-.17*o),(.9,.4,-.4),(-.35+.65*o,-.75,.3),(-.7,.45,.25)),'hand.R':tgn((-.24-.16*o,-.30-.10*o,1.05-.17*o),(-.9,.4,-.4),(.35-.65*o,-.75,.3),(.7,.45,.25)),'curl.L':.42-.22*o,'curl.R':.42-.22*o});h.o.location=(0,y,0)
        d.pose(duduk_h(d,t,rz=pi,pos=(-.34,.20,-.10),ekr=kbs(t,.4*sg_(t,1,2),2.4),lpR=.5,ku=.1,kp=(-.05,0,-.12)));q=sg_(t,1.3,4.6);pasangcam((.34,-.95,.72),(.26,-.25,.80),(.02,2.4,1.18),(.03,1.9,1.02),q,36,V((0,y-.1,1.1)),2.5,t)
        for i,u in enumerate(U):taruhuap(u,(-2.2+i*.9+.2*sn(t+i),5.6-.1*t,.35+.1*(i%2)),1.4,.45,i)
    return upd
def _lari(n,um,v,sal):
    @shotnya(n)
    def _():
        AZ[0]=pi;langit('emas' if um=='kecil' else 'mlmsalju');lantai('salju');kota(2.4,1,3);d=anjing(um);sal and salju(d,sal);sj=SJB((0,-.8,1.2),700,(2.4,3.4,1.9));light('AREA',(.5,4.2,2.2),(0,0,.5),330,2.4,(1,.68,.34));light('AREA',(-1.6,-3.0,2.2),(0,0,.5),120,1.6,(1,.72,.42));U=uap(5,(1,.78,.50),.6,'uape');K=.22 if um!='kecil' else .20
        def upd(t):
            T=t;sj(1+T*.15);f=T*(1.9 if um=='tua' else 2.2 if um=='dewasa' else 2.9);y=-1.7+v*T;z=.07*abs(sn(pi*f))*d.sk;d.pose({**jalan_a(d,f,L=K,lari=1),'rz':pi,'pos':(0,y,z),'rh':.55,'ldh':.9,'kuL':.5+.3*sn(2*pi*f),'kuR':.5+.3*sn(2*pi*f+.4),'lpR':.45 if um=='tua' else 0,'ek':(.3,.4*sn(2*pi*f)),'belo':1,'lid':0 if um!='tua' else .1});c=.62 if um=='kecil' else 1.;pasangcam((.32*c,y+1.95*c,.36*c+.06),(.24*c,y+1.75*c,.38*c+.06),(.0,y-.3,.50*c),(.0,y-.3,.50*c),sg_(t,0,1.2),34,d.W('kepala'),2.4,t,.010)
            for i,o in enumerate(U):q=(T*1.1+i/5)%1;taruhuap(o,(.25*sn(i*3)*d.sk,y+.1-.9*q*d.sk,.06+.14*q),(.10+.26*q)*d.sk**.5,.55*(1-q),i)
        return upd
_lari('G3a','tua',1.5,.35);_lari('G3b','dewasa',2.0,.10);_lari('G3c','kecil',1.35,0)
@shotnya('G4')
def _():
    AZ[0]=-.3;langit('emas');lantai('salju');stasiun(2.4,1,2.);h,d=_pelukan(1);sj=SJB((0,.5,1.7),900,(2.,3.,1.6));lm=light('AREA',(.6,4.6,2.6),(0,0,1.4),520,2.2,(1,.68,.34));light('AREA',(-1.1,-2.0,2.1),(0,0,1.4),58,1.3,(1,.78,.52))
    def upd(t):
        sj(2+t*.15);n=sg_(t,.10,.5);b=.012*sn(t*2.2);w=sg_(t,.6,1.3);h.pose({**dict(root=((0,0,-.012),(0,0,.05*sn(t*1.1))),spine=(.02+b,0,0),neck=(.12,0,0),head=(.14+.08*w,.20*w,.03)),**{q:((g*.10,0,h.H['foot.L'].z),(0,-1,0)) for q,g in(('foot.L',1),('foot.R',-1))},**peluklengan(h),'jaw':.12*w,'senyum':1.,'cemas':.7,'naik':.2,'lid':.35+.45*w,'look':(0,-.15)});anjdalam(h,d,t,n+.12*sn(min(1,max(0,(t-.35)/.5))*pi)-.8*(1-n),kp=(-.06*w,.16*sn(t*2.1),.10*sn(t*1.4)),lid=max(.9*sg_(t,1.9,2.6),kd_(t,(1.3,))),ku=.15+.5*w,rh=.25*w,ldh=.5,belo=1)
        pasangcam((.30,-1.10,1.43),(.42,-1.75,1.46),(0,-.1,1.42),(0,0,1.36),sg_(t,0,3.5),48,d.W('kepala'),2.8,t)
    return upd
# ================= H: pagi sepi
@shotnya('H1')
def _():
    suasana('fajar',.42,'salju',.6,1,1,0,.7,rm=0);tepilampu(0);pohonm(-3.7,4.6,'gundul',1.);pohonm(4.4,2.6,'gundul',.9,4);sj=Tabur('salju',330,(0,1.2,1.7),(2.8,4,2.4));m=mat('jjk',(.42,.47,.60),.9);r=random.Random(3)
    for i in range(15):   # jejak kaki
        y=-2.6+i*.19;s=.075*(1 if i%2 else -1);o=sph('jj',(s+.02*sn(i),y,.050*nz.fractal(V((s*.5,y*.5,2)),.8,2,5)+.004),.036,m,(1,1.25,.10));[sph('jj',(s+.02*sn(i)+a*.026,y+.052,.050*nz.fractal(V((s*.5,y*.5,2)),.8,2,5)+.006),.014,m,(1,1.2,.15)) for a in(-1,0,1)]
    sph('lk',(0,.20,-.012),.26,m,(1.,1.15,.10),noise=.06);h=warga(4,'kimono',1);c=warga(5,'putri',1);a=warga(2,'jas',1);kl=mat('klp2',(.85,.80,.82),.7,sheen=.2);kn=mat('kng4',(.80,.55,.10),.7);bt=mat('bth',(.10,.22,.06),.7);B_=emp((.0,.22,.03),.4)
    for i in range(7):   # krisan putih
        g=(i-3)*.035;batang([(-.16,g*.3,.0),(.10,g,.012+.006*(i%2))],.004,.003,bt,5,B_);[ob('kl',[(.12,g,.02),(.12+.030*cs(q)-.006*sn(q),g+.030*sn(q)+.006*cs(q),.034),(.12+.042*cs(q),g+.042*sn(q),.030),(.12+.030*cs(q)+.006*sn(q),g+.030*sn(q)-.006*cs(q),.034)],[(0,1,2,3)],kl,B_,False) for q in np.linspace(0,2*pi,14)[:-1]];sph('kt',(.12,g,.030),.011,kn,par=B_)
    light('AREA',(-1.6,-2.4,2.3),(0,.4,.6),38,1.4,(1,.84,.68))
    def upd(t):
        sj(t*.8);s=sg_(t,2.2,3.8);tegak(h,(-1.25,1.75,0),.62,t,**{'neck':(.16*s,0,0),'head':(.24*s,0,0),'spine':(.18*s,0,0),'lid':.2+.6*s,'cemas':1,'hand.L':((.05,-.24,.95),(.8,.4,-.5),(-.9,-.2,-.2),(0,1,0)),'hand.R':((-.05,-.25,.97),(-.8,.4,-.5),(.9,-.2,-.2),(0,1,0))});tegak(c,(1.05,2.0,0),-.55,t+1,**{'neck':(.14*s,0,0),'head':(.22*s,0,0),'spine':(.14*s,0,0),'lid':.2+.6*s,'cemas':1,'hand.L':((.03,-.26,1.02),(.8,.4,-.5),(-.6,-.3,.6),(0,1,0)),'hand.R':((-.03,-.26,1.02),(-.8,.4,-.5),(.6,-.3,.6),(0,1,0))});tegak(a,(1.75,3.1,0),-.35,t+2,**{'neck':(.12*s,0,0),'head':(.2*s,0,0),'lid':.5*s,'cemas':1});pasangcam((.10,-1.95,.62),(.05,-2.55,1.15),(0,1.4,.62),(0,2.2,1.05),sg_(t,0,WW('L_H1')),30,V((0,.2,.05)).lerp(V((0,1.2,.6)),sg_(t,2.,4.)),3.0,t)
    return upd
# ================= I: patung
def gedung(x,y,w,d,h,i,rz=0):
    e=emp((x,y,0),rz);r=random.Random(i);c=[(.30,.32,.36),(.42,.40,.38),(.20,.24,.30),(.50,.48,.45),(.26,.22,.22)][i%5];m=mat(f'gd{i%5}',c,.55);nm=f'gdj{i%4}';j=bpy.data.materials.get(nm)
    if not j:
        j=mat(nm,(.08,.11,.15),.15,coat=.6);q=Simpul(j);g=q('ShaderNodeTexCoord',out=3);b=j.node_tree.nodes.new('ShaderNodeTexBrick');b.offset=0;mp=q('ShaderNodeCombineXYZ');sp=j.node_tree.nodes.new('ShaderNodeSeparateXYZ');q.L.new(g,sp.inputs[0]);q.L.new(sp.outputs[0],mp.node.inputs[0]);q.L.new(sp.outputs[2],mp.node.inputs[1]);q.L.new(mp,b.inputs['Vector']);b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=1.1;b.inputs['Row Height'].default_value=.95;b.inputs['Mortar Size'].default_value=.10;b.inputs['Color1'].default_value=(1,.72,.40,1);b.inputs['Color2'].default_value=(.10,.16,.26,1);b.inputs['Mortar'].default_value=(.02,.02,.025,1);b.inputs['Bias'].default_value=.05;q.L.new(b.outputs[0],bsdf(j).inputs['Emission Color']);bsdf(j).inputs['Emission Strength'].default_value=.85;j.cycles.emission_sampling='NONE'
    box('gd',(0,d/2,h/2),(w,d,h),m,0,par=e);box('gj',(0,-.03,h/2+1.6),(w*.9,.05,h-4.4),j,0,par=e)
    return e
def layar(e,w,h,z,c,s,ts):
    m=NS('lyr%.2f%.2f'%(c[0],c[2]),c,1.7);box('ly',(0,-.14,z),(w,.12,h),m,0,par=e);tulis(ts,(0,-.24,z),s,NS('lyp',(1,1,1),2.2),par=e)
def shibuya():
    AZ[0]=.45;langit('senja');lantai('kini')
    for i,(x,y,w,h,rz) in enumerate(((-9.5,15,8,15,.45),(-1.8,21,7.5,19,.1),(6.2,18,7,14,-.15),(12.5,11,7,17,-.7),(-14.5,7,7,13,.9),(2.5,34,12,28,0),(-9,32,10,24,.1),(14,28,10,25,-.2))):
        e=gedung(x,y,w,6,h,i,rz)
        if i<5:layar(e,w*.62,h*.24,h*.62,[(.05,.30,.85),(.85,.10,.22),(.02,.50,.42),(.70,.30,.04),(.30,.12,.70)][i],h*.13,['渋谷','日本','東京','犬','愛'][i]);[box('pp',(-w/2-.35,-.3,3+j*1.9),(.5,.7,1.6),NS(f'pn{(i+j)%5}',[(.9,.12,.10),(.1,.45,.9),(.95,.55,.08),(.1,.7,.35),(.85,.2,.6)][(i+j)%5],1.6),.02,par=e) for j in range(3)];box('tk',(0,-.06,1.4),(w*.94,.08,2.3),NS('tkk',(1,.82,.58),1.1),0,par=e);[box('tkm',(x_,-.12,1.4),(.10,.05,2.3),mat('tkm',(.05,.05,.06),.5),0,par=e) for x_ in np.linspace(-w*.46,w*.46,8)]
    z=mat('zbr',(.66,.66,.64),.7);[box('zb',(-5+i*1.05,9.0,.004),(.52,4.4,.008),z,0) for i in range(11)]
    for x,y in((-3.9,5.2),(4.2,6.0)):b=mat('besi3',(.12,.13,.14),.4,metal=.6);cyl('tl',(x,y,1.9),.06,3.8,b);box('lt',(x,y-.1,3.6),(.28,.18,.8),b,.03);sph('lm',(x,y-.21,3.82),.085,NS('lm1',(.9,.08,.05),.6));sph('lh',(x,y-.21,3.36),.085,NS('lm2',(.10,.95,.55),7))
PRG=lambda:mat('prg',(.33,.215,.115),.36,metal=.88,noise=.22,scale=9,bump=.25,bscale=60)
@shotnya('I1')
def _():
    shibuya();m=PRG();d=anjing('tua');d.pose(duduk_a(d,rz=0,pos=(0,0,1.10),lpL=.95,kp=(.78,0,0)));perunggu(d,m);b=mat('btu2',(.34,.32,.31),.45,noise=.22,scale=22,coat=.25);box('ds',(0,.0,.08),(1.5,1.35,.16),b,.03);box('ds2',(0,0,.62),(.86,.92,.95),b,.05);box('pl',(0,-.475,.66),(.58,.03,.30),m,.008);tulis('忠犬ハチ公',(0,-.497,.66),.105,mat('ems',(.75,.55,.25),.3,metal=.9),ex=.004);pohonm(-3.3,3.4,'sakura',.95);a=warga(23,'kinic',1);bc=warga(21,'murid',1) if 0 else warga(22,'kini',1);bc.o.scale=(.64,)*3;R_=Rame([('kini',20,-1.9,2.6,.3,1.0,0),('kinic',21,1.9,4.0,pi,1.0,.4),('kini',24,-2.4,6.6,pi/2,1.2,.2),('kinic',26,3.0,8.2,-pi/2,1.1,.6),('kini',25,.8,9.6,pi/2,1.1,.8)]);light('AREA',(-2.0,-2.4,2.9),(0,0,1.4),300,1.5,(1,.84,.66));light('AREA',(2.2,1.6,3.0),(0,0,1.5),110,1.2,(1,.56,.36));p=Tabur('sakura',90,(0,.5,1.8),(2.6,3.,2.2))
    def upd(t):
        R_(t);p(t);w=sg_(t,1.6,2.5);tegak(bc,(-.72,-.30,0),2.05 if 0 else pi*.62,t,**{'head':(-.42,0,0),'neck':(-.22,0,0),'senyum':.9,'hand.L':((.10,-.42-.06*w,1.45+.42*w),(.8,.4,-.5),(0,-.6,.8),(0,-1,-.3)),'curl.L':.15});tegak(a,(-1.12,.10,0),pi*.60,t+1,**{'head':(-.05,0,-.1),'senyum':.7,'hand.R':((-.16,-.24,1.02),(-.8,.4,-.5),(.4,-.7,0),(0,0,-1))});pasangcam((.95,-2.9,1.25),(.60,-3.5,1.45),(-.05,.0,1.42),(-.05,.4,1.62),sg_(t,0,WW('L_I1')),31,V((0,-.1,1.6)),3.2,t)
    return upd
@shotnya('I2')
def _():
    AZ[0]=.5;langit('emas');lantai('kini');m=PRG();h=profesor(jaket=1);d=anjing('dewasa');b=mat('btu2',(.34,.32,.31),.45,noise=.22,scale=22,coat=.25);box('ds',(0,.0,.10),(2.0,1.3,.20),b,.04);box('ds2',(0,0,.30),(1.7,1.05,.24),b,.04)
    fz=h.H['foot.L'].z;h.pose({'root':((0,.02,-.05),(.20,0,0)),'spine':(.26,0,0),'neck':(.10,0,0),'head':(.10,0,0),'senyum':1.,'lid':.3,'foot.L':((.12,-.12,fz),(.1,-1,0)),'foot.R':((-.11,.20,fz+.01),(-.1,-1,0),(.15,0,0)),'hand.L':((.22,-.50,1.0),(.9,.4,-.3),(-.3,-.9,-.1),(-.4,.2,-.9)),'hand.R':((-.22,-.50,1.02),(-.9,.4,-.3),(.3,-.9,-.1),(.4,.2,-.9)),'curl.L':.3,'curl.R':.3});h.o.location=(.46,0,.42);h.o.rotation_euler=(0,0,-pi/2);d.pose(berdiri2(d,(-.37,.0,.42),pi/2,.12,.86,rh=.5,ldh=.7,kp=(-.12,0,0),dL=((.10,-.46,.70),-.75),dR=((-.10,-.43,.66),-.75)));perunggu(d,m)
    for o in h.o.children:
        if o.type=='MESH':
            if any(x in o.name for x in('bulu','mata','gigi','lidah')) and 'mata' not in o.name:o.hide_render=True;continue
            o.data.materials.clear();o.data.materials.append(m)
    for o in h.kpl.e.children_recursive:   # kepala Profesor ikut perunggu
        if o.type=='MESH':
            for q in o.material_slots:q.material=m
            if not o.data.materials:o.data.materials.append(m)
    for i,(x,y,s) in enumerate(((-4.2,5,1.25),(4.0,5.6,1.3),(-1.2,9.5,1.4),(2.4,11,1.5),(-5.8,1.5,1.2),(5.6,1.8,1.2))):pohonm(x,y,'sakura' if i%3 else 'hijau',s,i+1,6000)
    e=emp((0,17,0));bt=mat('btm',(.42,.20,.12),.85,noise=.15,scale=6);box('gd',(0,2,4),(18,4,8),bt,0,par=e);[box('jd',(x,-.03,z),(.9,.06,1.7),NS('jdk',(1,.74,.42),1.1),.0,par=e) for x in np.linspace(-7.5,7.5,9) for z in(2.,5.2)];R_=Rame([('kinic',26,-2.6,5.0,pi/2,.7,.2),('kini',25,3.2,7.2,-pi/2,.8,.6)]);taburan('sakura',1400,(-5,5,-4,8));p=Tabur('sakura',300,(0,.6,1.9),(2.8,3.4,2.3));light('AREA',(-1.9,-2.6,2.9),(0,0,1.2),250,1.5,(1,.82,.60));light('AREA',(2.2,2.0,3.2),(0,0,1.4),190,1.4,(1,.62,.34))
    def upd(t):R_(t);p(t);u=sg_(t,0,WW('L_I2'));a=-.42+.55*u;r=3.05+.75*u;pasangcam((r*sn(a),-r*cs(a),1.35),(r*sn(a),-r*cs(a),1.35),(0,0,1.22),(0,0,1.36),u,36,V((0,0,1.4)),3.0,t)
    return upd
shot=sys.argv[1];_up=LAPS[shot]()
def upd(t):
    for r_ in RMX:r_(t)
    _up(t)
