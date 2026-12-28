"""Tokyo 1920-an: stasiun Shibuya kayu, jalan toko, kereta, rumah, kantor, Shibuya sekarang"""
FJ=HK+'font/jp.ttf'
def tulis(s,loc,size,m,rot=(pi/2,0,0),par=None,ex=.012):
    c=bpy.data.curves.new('tls','FONT');c.body=s;c.font=bpy.data.fonts.load(FJ,check_existing=True);c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=ex;o=bpy.data.objects.new('tls',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.data.materials.append(m);o.parent=par;return o
WK_.update(
 salju=dict(L=[(0,(.62,.60,.66)),(.10,(.50,.52,.62)),(.3,(.36,.40,.54)),(.6,(.24,.29,.44)),(1,(.16,.21,.36))],k=.95,isi=1.55,sun=(1.6,(1,.80,.66)),el=16,aw=.6,halo=.15),
 fajar=dict(L=[(0,(1.,.60,.34)),(.08,(.95,.52,.42)),(.2,(.66,.44,.52)),(.4,(.36,.36,.58)),(.7,(.17,.23,.48)),(1,(.10,.15,.38))],k=1.0,isi=1.5,sun=(5.5,(1,.66,.40)),el=10,aw=.7,halo=.8),
 cerah=dict(L=[(0,(.80,.82,.86)),(.08,(.62,.74,.88)),(.25,(.32,.54,.84)),(.55,(.14,.34,.72)),(1,(.07,.20,.54))],k=1.05,isi=1.5,sun=(8,(1,.90,.74)),el=48,aw=.95,halo=.3),
 hujan=dict(L=[(0,(.40,.42,.48)),(.1,(.31,.34,.41)),(.3,(.21,.24,.32)),(.6,(.14,.165,.24)),(1,(.09,.11,.18))],k=.9,isi=1.5,sun=(0,(1,1,1)),el=20,aw=.7,halo=.05),
 mlmsalju=dict(L=[(0,(.24,.20,.32)),(.08,(.15,.145,.27)),(.2,(.085,.095,.21)),(.5,(.04,.05,.14)),(1,(.02,.03,.09))],k=1.0,isi=3.6,sun=(0,(1,1,1)),el=5,aw=.4,halo=.05),
 emas=dict(L=[(0,(1.25,.80,.36)),(.12,(1.15,.66,.30)),(.3,(.90,.46,.28)),(.6,(.50,.30,.32)),(1,(.24,.19,.30))],k=1.1,isi=2.1,sun=(7,(1,.70,.36)),el=12,aw=.5,halo=1.))
SAL=lambda:mat('saljum',(.80,.84,.92),.75,sss=0,noise=.05,scale=3,bump=.35,bscale=9,sheen=.2)
KY=lambda:mat('kygl',(.105,.055,.030),.75,noise=.25,scale=7,bump=.2,bscale=30);PL=lambda:mat('plst',(.60,.50,.37),.9,noise=.10,scale=2.5,bump=.12,bscale=25)
def gtabu(sal=0):
    if sal:return SAL()
    m=bpy.data.materials.get('gtab')
    if m:return m
    m=mat('gtab',(.085,.095,.115),.6,noise=.2,scale=5);q=Simpul(m);t=q('ShaderNodeTexCoord',out=3);bp=m.node_tree.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.05;q.L.new(q('ShaderNodeTexWave',{'Vector':t,'Scale':1.5},bands_direction='X',out=1),bp.inputs['Height']);q.L.new(bp.outputs[0],bsdf(m).inputs['Normal']);return m
def lantai(musim='biasa',n=1):   # tanah depan stasiun
    if musim=='salju':
        m=SAL();tanahh(m,70,34,-30,24,.05,.5);return
    c=dict(biasa=((.36,.27,.19),(.27,.20,.145),.9),basah=((.10,.095,.10),(.065,.062,.07),.16),kini=((.30,.29,.28),(.25,.24,.235),.75))[musim];m=mat('ltk'+musim,c[0],c[2]);q=Simpul(m);g=q('ShaderNodeNewGeometry',out=0);b=m.node_tree.nodes.new('ShaderNodeTexBrick');b.offset=.5;q.L.new(g,b.inputs['Vector']);b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=.62;b.inputs['Row Height'].default_value=.36;b.inputs['Mortar Size'].default_value=.012;b.inputs['Mortar Smooth'].default_value=.6
    for k,v in(('Color1',c[0]),('Color2',c[1]),('Mortar',tuple(x*.62 for x in c[1]))):b.inputs[k].default_value=(*v,1)
    n1=q('ShaderNodeTexNoise',{'Vector':g,'Scale':1.1,'Detail':5.});q.warna(q.campur(q('ShaderNodeMapRange',{0:n1,1:.35,2:.7,3:0.,4:.55}),b.outputs[0],tuple(x*.6 for x in c[0])))
    if musim=='basah':q.hub(q('ShaderNodeMapRange',{0:n1,1:.42,2:.58,3:.05,4:.35}),bsdf(m).inputs['Roughness'])
    bp=m.node_tree.nodes.new('ShaderNodeBump');bp.invert=True;bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.01;q.L.new(b.outputs[1],bp.inputs['Height']);q.L.new(bp.outputs[0],bsdf(m).inputs['Normal']);box('lt',(0,-4,-.05),(80,64,.1),m,0)
def lampugas(x,y,on=1,e=90,h=2.9):
    b=mat('besi',(.035,.045,.045),.45,metal=.6);bub('tg',[(.13,0),(.13,.10),(.075,.22),(.045,.40),(.036,h-.4),(.06,h-.36),(.03,h-.30),(.03,h-.10)],b,emp((x,y,0)),16);bub('lk',[(.06,h-.10),(.13,h+.24),(.17,h+.25),(.05,h+.38),(.02,h+.46)],b,emp((x,y,0)),6);sph('lb',(x,y,h+.07),.10,NS('lbg%d'%on,(1,.66,.28),14 if on else .3),(1,1,1.3))
    for k in range(4):a=k*pi/2+pi/4;cyl('jr',(x+.105*cs(a),y+.105*sn(a),h+.07),.008,.34,b,bev=0,N=6)
    if on:l=light('POINT',(x,y,h-.16),(0,0,0),e,.12,(1,.62,.28));l.data.shadow_soft_size=.12
def lampion(x,y,z,s=1.,on=1,c=(1,.30,.10),par=None):bub('lp',[(.05*s,-.17*s),(.11*s,-.12*s),(.135*s,0),(.11*s,.12*s),(.05*s,.17*s)],NS('lpn%d%.1f'%(on,c[1]),c,2.6 if on else .25),emp((x,y,z)) if not par else par,18)
WTK=[(.62,.10,.07),(.05,.12,.28),(.10,.22,.13),(.45,.30,.10),(.22,.09,.24)];HRF='茶酒本米薬花麦宿'
def toko(x,y,rz,i,ny=1.2,sal=0,w=4.6):   # rumah toko dua lantai, muka ke -y lokal
    e=emp((x,y,0),rz);k=KY();p=PL();g=gtabu(sal);gl=NS('jt%.1f'%ny,(1,.52,.17),ny) if ny else mat('jtg',(.10,.09,.08),.3);r=random.Random(i);t2=2.75
    box('b',(0,2,2.6),(w,4,5.2),p if i%2 else k,0,par=e);box('g1',(0,-.03,1.18),(w-.5,.05,2.1),gl,0,par=e)
    for a in np.linspace(-w/2+.2,w/2-.2,6):box('t',(a,-.07,1.2),(.09,.10,2.4),k,0,par=e)
    for z in(.35,1.25):box('t',(0,-.075,z),(w-.3,.05,.05),k,0,par=e)
    box('t',(0,-.10,2.42),(w,.18,.20),k,0,par=e);box('kn',(0,-.55,t2),(w+.4,1.35,.09),g,0,rot=(.26,0,0),par=e)
    box('g2',(0,-.03,3.85),(w-.8,.05,1.1),gl if i%3 else mat('jtg',(.10,.09,.08),.3),0,par=e);[box('js',(a,-.07,3.85),(.035,.05,1.15),k,0,par=e) for a in np.linspace(-w/2+.4,w/2-.4,17)];[box('js',(0,-.075,z),(w-.7,.06,.08),k,0,par=e) for z in(3.28,4.42)]
    for s in(-1,1):box('at',(0,2+s*1.35,5.55),(w+.6,3.1,.12),g,0,rot=(-s*.42,0,0),par=e)
    box('nk',(0,2,6.16),(w+.6,.25,.2),g,.02,par=e);c=WTK[i%5];nm=mat(f'nrn{i%5}',c,.9,sheen=.2)
    for j in range(5):   # noren
        q=-1.35+j*.54;vs=[(q-.25+.5*a/4,-.16+.018*sn(a*2+j),2.28-.62*b_) for b_ in(0,1) for a in range(5)];ob('nr',vs,[(a,a+1,a+6,a+5) for a in range(4)],nm,e)
    pn=mat('ppn',(.50,.36,.20),.8,noise=.15,scale=9);box('pp',(w/2-.35,-.62,3.75),(.10,.62,1.6),pn,.01,par=e)
    for s in(-1,1):tulis(HRF[i%8],(w/2-.35+s*.056,-.62,3.75),.52,mat('tnt',(.02,.015,.012),.8),(pi/2,0,s*pi/2),e,.002)
    tulis(HRF[(i+3)%8]+HRF[(i+5)%8],(0,-.21,2.44),.26,mat('tnt2',(.75,.62,.38),.7),(pi/2,0,0),e,.004)
    for s in(-1.9,1.9):q=emp((s,-.75,2.2));q.parent=e;lampion(0,0,0,1.1,1 if ny else 0,par=q)
    for j in range(5):q=(r.uniform(-1.9,1.9),r.uniform(-.75,-.35));s=r.uniform(.28,.5);box('pt',(*q,s/2),(s*1.2,s,s),mat(f'ptk{j%3}',[(.30,.17,.08),(.38,.25,.13),(.16,.09,.05)][j%3],.85,noise=.2,scale=9),.008,rot=(0,0,r.uniform(-.2,.2)),par=e)
def kota(ny=1.2,sal=0,n=4,tiang_=1):   # jalan toko di belakang (arah -y)
    for i in range(n):y=-7.5-i*5.0;toko(-5.0,y,pi/2,i,ny,sal);toko(5.0,y-1.2,-pi/2,i+4,ny,sal)
    if tiang_:
        T=[]
        for y in(-6,-14,-22,-30):T.append(tiang(-3.4,y,6.2))
        [kabelh(a,b) for a,b in zip(T,T[1:])]
    e=emp((1.5,-46,0));k=mat('pgd',(.16,.06,.045),.9);g=gtabu(sal)   # pagoda jauh
    for i in range(4):z=3+i*3.4;s=1-.13*i;box('p',(0,0,z),(5*s,5*s,2.6),k,0,par=e);bub('pa',[(5.2*s,z+1.3),(4.7*s,z+1.55),(2.6*s,z+2.3)],g,e,4).rotation_euler=(0,0,pi/4)
    cyl('ps',(0,0,18.5),.14,5,k,par=e);hj=mat('bkt',(.10,.09,.13),1) if not sal else mat('bkts',(.42,.46,.58),1);[sph('jh',(x,-74+3*sn(x),-1),9+2*sn(x*1.7),hj,(1.7,.4,.8),noise=.2,seed=int(x)) for x in range(-60,61,14)]
def kabelh(A,B_,tn=.35):
    m=mat('kblh',(.02,.018,.02),.6)
    for o in(-.45,0,.45):batang(lengkung((A[0]+o,A[1],A[2]),(B_[0]+o,B_[1],B_[2]),-tn,10),.02,.02,m,6)
def kereta(x,y,rz=0,ny=2.2,n=3,pintu=0,sal=0,isi=1):   # gerbong kayu cokelat, sisi menghadap -y; pintu 0 tutup..1 buka. kembali: induk, daun pintu
    e=emp((x,y,0),rz);k=mat('grb',(.15,.055,.030),.45,noise=.12,scale=5,coat=.25);k2=mat('grb2',(.085,.032,.020),.5,coat=.2);gl=NS('jkr%.1f'%ny,(1,.62,.26),ny);bs=mat('bsk',(.03,.03,.032),.6,metal=.4);D=[];W_=9.2
    for c in range(n):
        o=(c-(n-1)/2)*W_
        box('dd',(o,1.3,1.35),(W_-.35,2.5,1.1),k,.02,par=e);box('da',(o,1.3,3.0),(W_-.35,2.5,.5),k,.02,par=e);box('ls',(o,.04,1.92),(W_-.3,.04,.06),mat('kng',(.70,.48,.18),.35,metal=.8),0,par=e);bub('at',[(.001,0)],bs,e) if 0 else box('at',(o,1.3,3.32),(W_-.25,2.7,.22),SAL() if sal else mat('atk',(.10,.10,.11),.7),.09,par=e)
        box('dl',(o,1.5,2.35),(W_-.6,1.9,.85),NS('dlk%.1f'%ny,(.95,.52,.20),ny*.45),0,par=e)
        for a in np.linspace(-W_/2+.55,W_/2-.55,9):
            if abs(a)<.5:continue
            box('jn',(o+a,.075,2.36),(.74,.02,.80),gl if isi else gl,0,par=e);[box('tg',(o+a+s*.44,.05,2.36),(.14,.06,.92),k,0,par=e) for s in(-1,1)]
        p=emp((o,0,0));p.parent=e;box('pt',(0,.0,1.72),(1.0,.05,2.0),k2,.01,par=p);box('ptj',(0,-.03,2.30),(.62,.02,.62),gl,0,par=p);box('ptg',(.36,-.045,1.75),(.03,.03,.22),mat('kng',(.70,.48,.18),.35,metal=.8),.005,par=p);D.append(p);box('pd',(o,.10,1.75),(1.0,.05,2.0),NS('pdl%.1f'%ny,(1,.66,.32),ny*1.4),0,par=e);box('rl',(o,-.02,2.78),(3.,.05,.10),bs,0,par=e)
        for a in(-3.1,-2.2,2.2,3.1):cyl('rd',(o+a,.3,.45),.42,.10,bs,rot=(pi/2,0,0),par=e,N=22)
        box('ss',(o,1.3,.70),(W_-.6,2.0,.25),bs,0,par=e)
    def buka(u):
        for p in D:p.location.x=p.get('x0',p.location.x);p['x0']=p.location.x;p.location.x+=1.02*u
    D0=[p.location.x for p in D]
    def buka(u):
        for p,a in zip(D,D0):p.location.x=a+1.02*u
    buka(pintu);return e,buka
def stasiun(ny=1.3,sal=0,dalam=1.,kr=1):   # muka stasiun di y=7.5 menghadap -y
    k=KY();p=PL();g=gtabu(sal);y=7.5;gl=NS('jt%.1f'%ny,(1,.52,.17),ny) if ny else mat('jtg',(.16,.18,.20),.25,coat=.5);kr_=mat('krm',(.66,.56,.42),.85,noise=.08,scale=3)
    for s in(-1,1):
        box('dn',(s*4.5,y+.2,1.95),(4.4,.4,3.9),kr_,0);box('dk',(s*4.5,y-.02,.45),(4.42,.10,.9),k,.01)
        for a in(3.2,4.5,5.8):box('jd',(s*a,y-.02,2.05),(.86,.08,1.45),k,.01);box('jn',(s*a,y-.05,2.05),(.70,.06,1.28),gl,0);box('jt',(s*a,y-.09,2.05),(.035,.03,1.3),k,0);box('jt',(s*a,y-.09,2.2),(.72,.03,.035),k,0)
        for a in(2.36,6.62):box('tg',(s*a,y-.06,1.95),(.20,.26,3.9),k,.01)
        for a in(1.95,):cyl('kl',(s*a,y-1.5,1.5),.10,3.0,k,bev=0,N=14);box('klb',(s*a,y-1.5,.14),(.34,.34,.28),mat('btu',(.35,.33,.31),.9,noise=.15,scale=8),.02)
    box('lt',(0,y-.06,3.55),(13.4,.28,.34),k,.01);box('lp',(0,y+.2,3.35),(4.8,.4,.9),kr_,0)
    box('kn',(0,y-.95,3.22),(5.0,2.1,.12),g,0,rot=(.14,0,0));box('kn2',(0,y-1.93,3.02),(5.0,.10,.20),k,.01)
    for s in(-1,1):box('at',(0,y+2.4+s*1.7,4.72),(14.4,3.9,.16),g,0,rot=(-s*.42,0,0))
    ob('gb',[(-2.7,y-.12,3.7),(2.7,y-.12,3.7),(0,y-.12,5.75)],[(0,1,2)],kr_,None,False);ob('gb2',[(-2.7,y+3,3.7),(2.7,y+3,3.7),(0,y+3,5.75),(-2.7,y-.12,3.7),(2.7,y-.12,3.7),(0,y-.12,5.75)],[(0,2,5,3),(1,4,5,2)],g,None,False)
    for s in(-1,1):a=math.atan2(2.05,2.7);box('ga',(s*1.42,y+1.2,4.86),(3.6,3.0,.14),g,0,rot=(0,s*a,0));box('gl',(s*1.40,y-.22,4.78),(3.5,.12,.22),k,.01,rot=(0,s*a,0))
    cyl('jm',(0,y-.18,4.62),.44,.10,k,rot=(pi/2,0,0),N=40);cyl('jm2',(0,y-.24,4.62),.385,.03,NS('jam',(1,.86,.62),.9 if ny else .55),rot=(pi/2,0,0),N=40);it=mat('tnt',(.02,.015,.012),.8);[box('jr',(.30*sn(i*pi/6),y-.262,4.62+.30*cs(i*pi/6)),(.022,.01,.06),it,0,rot=(0,i*pi/6,0)) for i in range(12)];box('jj',(.06,y-.27,4.53),(.035,.01,.24),it,0,rot=(0,2.5,0));box('jp',(0,y-.275,4.76),(.024,.01,.30),it,0)
    box('pn',(0,y-2.02,3.36),(2.9,.08,.62),mat('ppn2',(.13,.065,.035),.7,noise=.2,scale=6),.02);tulis('澁谷驛',(0,y-2.075,3.36),.50,mat('tntk',(.85,.70,.42),.6),ex=.012)
    # dalam: gerbang tiket, peron, kereta
    box('dl',(0,y+2.6,-.02),(6,5.5,.08),mat('ltd',(.30,.25,.20),.6),0);box('pf',(0,y+2.6,3.6),(6,5,.1),k,0);[box('ds',(s*2.75,y+2.6,1.8),(.1,5,3.6),kr_,0) for s in(-1,1)]
    for a in(-1.65,-.55,.55,1.65):box('gt',(a,y+2.0,.55),(.12,.9,1.1),k,.01);box('gt2',(a,y+2.0,1.12),(.18,1.0,.06),mat('kng2',(.35,.20,.10),.4,coat=.3),.01)
    for a in(-1.2,1.2):sph('ld',(a,y+1.2,2.95),.13,NS('ldl',(1,.64,.28),9 if ny else 2))
    if dalam:light('AREA',(0,y+1.6,2.9),(0,y-2.5,0),130*dalam,1.8,(1,.60,.27),1.);light('AREA',(0,y+3.4,2.7),(0,y+6,.8),70*dalam,2.,(1,.68,.36),1.)
    box('pr',(0,y+8.5,.0),(40,2.4,.1),mat('prn',(.22,.20,.18),.8),0);box('blk',(0,y+16,2.5),(60,.2,5),mat('blk',(.05,.05,.07),1),0)
    return kereta(0,y+7.2,0,2.2 if ny else 1.0,4,sal=sal) if kr else None
SKR=((.62,.22,.27),(.95,.62,.66));MPL=((.42,.035,.012),(.85,.22,.03));HJU=((.045,.12,.025),(.20,.36,.06))
def pohonm(x,y,musim,s=1.,sd=1,n=9000):   # sakura / daun merah / hijau / gundul bersalju
    k=mat('btp',(.085,.052,.038),.95,noise=.3,scale=7,bump=.8,bscale=18);rg=random.Random(sd);batang([(x,y,-.1),(x+.06*s,y,.8*s),(x-.05*s,y,1.6*s),(x+.05*s,y,2.4*s)],.20*s,.12*s,k,12);P=[]
    for i in range(9):
        a=i*2.399+rg.random();r=rg.uniform(1.0,1.9)*s;z=rg.uniform(2.9,4.6)*s;q=(x+r*cs(a),y+r*sn(a),z);batang(lengkung((x+.02,y,rg.uniform(1.7,2.4)*s),q,.25*s,7),.07*s,.018*s,k,8);P.append((*q,rg.uniform(.75,1.05)*s))
        for j in range(3):b=a+rg.uniform(-.9,.9);q2=(q[0]+.6*s*cs(b),q[1]+.6*s*sn(b),q[2]+rg.uniform(-.1,.6)*s);batang(lengkung(V(q).lerp(V((x,y,2.2*s)),.35),q2,.05,5),.022*s,.006,k,6)
    P.append((x,y,4.7*s,1.25*s))
    if musim=='gundul':
        m=SAL();[sph('sl',(p[0],p[1],p[2]+.02),.10*s,m,(2.0,2.0,.35),noise=.3,seed=i) for i,p in enumerate(P)];return
    c=dict(sakura=SKR,merah=MPL,hijau=HJU)[musim];daunan(P,1.05 if musim!='sakura' else .75,n if musim!='sakura' else int(n*1.6),daunm('dn'+musim,*c,tr=.5),sd)
class Tabur:   # butiran jatuh: salju / sakura / daun / hujan; pusat kotak mengikuti c
    def __init__(s,jenis,n,c=(0,1.5,1.6),b=(3.2,4.2,2.6),sd=1,k=1.):
        s.j=jenis;s.n=n;s.c=np.array(c);s.b=np.array(b);r=np.random.default_rng(sd);s.p=r.random((n,3));s.h=r.random((n,4));u=dict(salju=.0095,sakura=.020,daun=.045,hujan=.0016)[jenis]*k;s.u=u*r.uniform(.6,1.3,n);s.v=dict(salju=.55,sakura=.55,daun=.85,hujan=8.5)[jenis]*r.uniform(.8,1.2,n)
        if jenis=='salju':m=mat('slj',(.95,.97,1),.7,emit=.22)
        elif jenis=='hujan':m=mat('hjn',(.6,.68,.8),.2,emit=.30);bsdf(m).inputs['Alpha'].default_value=.35
        else:m=daunm('jt'+jenis,*(SKR if jenis=='sakura' else MPL),tr=.5)
        f=np.array([[0,1,2,3]]) if jenis!='salju' else np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]);s.k=4 if jenis!='salju' else 6;s.o=jala('tb'+jenis,np.zeros((n*s.k,3)),np.concatenate([np.arange(n)[:,None]*s.k+q for q in f]),m,col=np.repeat(s.h[:,0],s.k));s.beku=0;s(0)
    def __call__(s,t,angin=.25,beku=None):
        h=s.h;w=2*pi;z=(s.p[:,2]*2*s.b[2]-s.v*t)%(2*s.b[2]);x=s.p[:,0]*2*s.b[0]+angin*t*(.7+.6*h[:,1]);A=.0 if s.j=='hujan' else .16;x=(x+A*np.sin(t*1.7+h[:,0]*w))%(2*s.b[0]);y=(s.p[:,1]*2*s.b[1]+A*np.cos(t*1.3+h[:,1]*w))%(2*s.b[1]);P=np.stack([x,y,z],1)-s.b+s.c;u=s.u[:,None]
        if s.j=='salju':X=np.concatenate([np.eye(3)*1.,-np.eye(3)])[[0,3,1,4,2,5]];V_=P[:,None]+X[None]*u[:,None]
        elif s.j=='hujan':d=np.array([angin*.02,0,-.30]);V_=np.stack([P-[1,0,0]*u,P+[1,0,0]*u,P+[1,0,0]*u-d,P-[1,0,0]*u-d],1)
        else:
            a=t*(1.5+2*h[:,2])+h[:,0]*w;b=t*(1.1+1.6*h[:,3])+h[:,1]*w;e1=np.stack([np.cos(a),np.sin(a),.4*np.sin(b)],1);e2=np.stack([-np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),np.sin(b)],1);V_=np.stack([P-e1*u,P-e2*u*.55,P+e1*u,P+e2*u*.55],1)
        s.o.data.vertices.foreach_set('co',V_.astype(np.float32).ravel());s.o.data.update()
def taburan(jenis,n,R_=(-5,5,-4,7),sd=3):   # yang sudah jatuh di tanah
    r=np.random.default_rng(sd);P=np.stack([r.uniform(R_[0],R_[1],n),r.uniform(R_[2],R_[3],n),r.uniform(.006,.014,n)],1);a=r.uniform(0,6.3,n);u=(.020 if jenis=='sakura' else .045)*r.uniform(.6,1.2,n);e1=np.stack([np.cos(a),np.sin(a),r.normal(size=n)*.15],1)*u[:,None];e2=np.stack([-np.sin(a),np.cos(a),r.normal(size=n)*.15],1)*u[:,None]*.6;jala('jth',np.stack([P-e1,P-e2,P+e1,P+e2],1).reshape(-1,3),np.arange(n*4).reshape(-1,4),daunm('jt'+jenis,*(SKR if jenis=='sakura' else MPL),tr=.5),col=np.repeat(r.random(n),4))
class Rame:   # kerumunan berjalan: L=[(jenis,no,x0,y0,arah,laju,fase)]
    def __init__(s,L,det=0):s.L=[(warga(n,j,det),x,y,a,v,f) for j,n,x,y,a,v,f in L]
    def __call__(s,t):
        for h,x,y,a,v,f in s.L:
            if v==0:tegak(h,(x,y,0),a,t+f)
            else:langkah(h,f+t*v/(1.2*h.H['neck01'].z/1.35),(x+sn(a)*v*t,y-cs(a)*v*t,0),a,L=.30)
LSR=lambda k:NS('lsr',(1,.7,.35),k)
