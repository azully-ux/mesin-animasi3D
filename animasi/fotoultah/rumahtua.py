"""Rumah tua gaya kolonial (baru, khusus video ini): ruang tengah, teras, halaman beringin, lorong, kamar cermin"""
def gbr(nm,f,sk=(1,1),rough=.8,coat=0,sb='xy',em=0,bump=0,sheen=0):   # motif berulang memakai posisi dunia
    m=bpy.data.materials.get(nm)
    if m:return m
    m=mat(nm,(1,1,1),rough,coat=coat,sheen=sheen);N=m.node_tree.nodes;L=m.node_tree.links;g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);c=N.new('ShaderNodeCombineXYZ')
    for i,q in enumerate(sb):k=N.new('ShaderNodeMath');k.operation='DIVIDE';L.new(s.outputs['xyz'.index(q)],k.inputs[0]);k.inputs[1].default_value=sk[i];L.new(k.outputs[0],c.inputs[i])
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(RD+'motif/'+f,check_existing=True);L.new(c.outputs[0],t.inputs[0]);B=bsdf(m);L.new(t.outputs[0],B.inputs['Base Color'])
    if bump:b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.003;L.new(t.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B.inputs['Normal'])
    return m
JT=lambda:wood('jati',(.050,.022,.010),(.115,.050,.020))
JT2=lambda:wood('jati2',(.075,.034,.015),(.165,.075,.030))
KNG=lambda:mat('kng',(.42,.27,.09),.32,metal=1,bump=.2,bscale=60)
TGL=lambda:gbr('tegel','tegel.png',(.62,.62),.28,.35)
def plester(nm='pls',c=(.215,.255,.215),kt=(.085,.080,.060)):   # tembok lama: cat pudar, rembesan air dari atas
    if bpy.data.materials.get(nm):return bpy.data.materials[nm]
    m=mat(nm,c,.93,bump=.5,bscale=18);N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);g=N.new('ShaderNodeNewGeometry');p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(1.7,1.7,.45);L.new(g.outputs['Position'],p.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=.7;L.new(p.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(n.outputs[0],r.inputs[0]);r.inputs[1].default_value=.46;r.inputs[2].default_value=.74;r.inputs[4].default_value=.85;x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(r.outputs[0],x.inputs[0]);x.inputs[6].default_value=(*c,1);x.inputs[7].default_value=(*kt,1);L.new(x.outputs[2],B.inputs['Base Color']);return m
def lambris(x0,x1,y,h=1.02,sm=0):   # panel kayu bawah tembok; sm=1: menghadap samping (x tetap = y)
    k=JT();n=max(1,round((x1-x0)/.52));w=(x1-x0)/n
    def b(a,z,la,lz,d,t,m=k):
        if sm:box('lm',(y+math.copysign(d,-y),a,z),(t,la,lz),m,.004)
        else:box('lm',(a,y-d,z),(la,t,lz),m,.004)
    b((x0+x1)/2,h/2,x1-x0,h,.0,.03);b((x0+x1)/2,h,x1-x0,.05,.022,.05);b((x0+x1)/2,.07,x1-x0,.14,.02,.03)
    for i in range(n):b(x0+w*(i+.5),h*.54,w-.12,h*.62,.022,.016,JT2());b(x0+w*(i+.5),h*.54,w-.20,h*.52,.030,.010)
def daunpintu(par,w,h=2.36,arah=1):   # satu daun: kaca di atas, krepyak di bawah
    k=JT2();j=JT();x=arah*w/2;box('dp',(x,0,h/2),(w,.045,h),j,.004,par=par)
    box('dq',(x,-.026,.50),(w-.14,.02,.72),k,.006,par=par);[box('kr',(x,-.040,.20+.062*i),(w-.20,.014,.044),j,.002,rot=(.5,0,0),par=par) for i in range(11)]
    gl=mat('kcp',(.020,.035,.034),.08,coat=1);box('kc',(x,-.024,1.60),(w-.15,.012,1.16),gl,0,par=par)
    for z in(1.02,1.60,2.18):box('kz',(x,-.032,z),(w-.13,.022,.035),k,.003,par=par)
    box('kz',(x,-.032,1.60),(.030,.022,1.18),k,.003,par=par);[box('kz',(x+q*(w-.13)/2,-.030,1.60),(.03,.024,1.2),k,.003,par=par) for q in(-1,1)];cyl('gg',(arah*(w-.05),-.05,1.10),.011,.17,KNG(),par=par);box('gp',(arah*(w-.05),-.030,1.10),(.045,.012,.24),KNG(),.004,par=par)
def potret(x,y,z,i,w=.30,h=.40,rz=0,ry=0.):
    e=emp((x,y,z),rz);e.rotation_euler=(0,ry,rz);k=[KNG(),JT()][i%2];[box('pg',(q*w/2,-.012,0),(.045,.035,h+.045),k,.008,par=e) for q in(-1,1)];[box('pg',(0,-.012,q*h/2),(w+.045,.035,.045),k,.008,par=e) for q in(-1,1)];lembar(w,h,tekst(f'pt{i}',RD+f'motif/potret{i}.png',.3,.5),e,(0,-.006,0),(pi/2,0,0));return e
def jambandul(x,y,j=0,mn=0):   # jam lemari tinggi
    e=emp((x,y,0));k=JT();k2=JT2();g=KNG();box('jb',(0,0,.22),(.50,.30,.44),k,.01,par=e);box('jb2',(0,0,1.02),(.38,.25,1.22),k,.008,par=e);box('jk',(0,0,1.86),(.48,.29,.52),k,.01,par=e);box('jl',(0,-.02,2.15),(.56,.36,.06),k2,.012,par=e);[cyl('jt',(q*.20,-.135,1.86),.016,.46,k2,par=e) for q in(-1,1)];sph('ju',(0,0,2.25),.055,g,(1,1,1.3),par=e);cyl('jm',(0,-.150,1.87),.185,.012,mat('jmp',(.62,.55,.38),.5,noise=.2,scale=14),rot=(pi/2,0,0),par=e,N=64,bev=0);cyl('jr',(0,-.146,1.87),.200,.012,g,rot=(pi/2,0,0),par=e,N=64)
    hk=mat('jhk',(.02,.018,.015),.5)
    for i in range(12):a=pi/6*i;teks(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][i],(.150*sn(a),-.158,1.87+.150*cs(a)),.040,hk,par=e).data.extrude=.0004
    for l,w,a in((.095,.014,2*pi*(j%12+mn/60)/12),(.140,.009,2*pi*mn/60)):o=box('jj',(l/2*sn(a),-.163,1.87+l/2*cs(a)),(w,.003,l),hk,.0005,par=e);o.rotation_euler=(0,a,0)
    box('jc',(0,-.128,1.02),(.27,.008,1.0),mat('jcd',(.012,.010,.008),.15,coat=1),0,par=e);cyl('bt',(0,-.136,1.16),.004,.58,g,par=e,bev=0);cyl('bd',(0,-.140,.82),.058,.012,g,rot=(pi/2,0,0),par=e,N=40);return e
def lampugantung(x,y,z=2.45,on=1,e=30):
    g=KNG();cyl('rt',(x,y,z+.55),.006,1.0,g,bev=0);bub('lp',[(0,.12),(.05,.11),(.21,.02),(.215,.0),(.20,.005),(.05,.09),(0,.10)],mat('lpk',(.55,.52,.42),.25,coat=.8),None,48).location=(x,y,z);sph('lb',(x,y,z-.03),.048,NS('lbn',(1,.58,.24),13 if on else .05));cyl('lc',(x,y,z+.13),.03,.07,g)
    for i in range(3):a=2.1*i;cyl('lt',(x+.09*cs(a),y+.09*sn(a),z+.20),.003,.24,g,bev=0,rot=(-.0,.0,0))
    if on:light('AREA',(x,y,z-.09),(x,y,0),e,.28,(1,.62,.30))
def beringin(x,y,s=1.,sd=2):   # beringin tua: batang berlilit, akar gantung
    rg=np.random.default_rng(sd);k=mat('kbr',(.060,.048,.036),.95,noise=.4,scale=9,bump=1.,bscale=16);d=mat('dbr',(.018,.045,.022),.8,noise=.5,scale=8,bump=1.,bscale=12)
    def tab(P,r0,r1):
        cv=bpy.data.curves.new('akr','CURVE');cv.dimensions='3D';cv.bevel_depth=1.;cv.bevel_resolution=2;sp=cv.splines.new('NURBS');sp.points.add(len(P)-1);sp.use_endpoint_u=True
        for i,p in enumerate(P):sp.points[i].co=(*p,1);sp.points[i].radius=r0+(r1-r0)*i/(len(P)-1)
        cv.materials.append(k);S.collection.objects.link(bpy.data.objects.new('akr',cv))
    for i in range(13):a=i*.483*2;r=.40*s*(.5+rg.random()*.6);tab([(x+r*1.9*cs(a),y+r*1.9*sn(a),-.05),(x+r*cs(a),y+r*sn(a),.6*s),(x+r*.7*cs(a+.7),y+r*.7*sn(a+.7),1.7*s),(x+r*.9*cs(a+1.2),y+r*.9*sn(a+1.2),2.9*s),(x+r*3.2*cs(a+1.2),y+r*2.2*sn(a+1.2),4.2*s)],.15*s,.07*s)
    for i in range(46):a=rg.uniform(0,6.3);r=rg.uniform(.5,2.7)*s;px,py=x+r*cs(a),y+r*.6*sn(a);l=rg.uniform(.6,2.3)*s;tab([(px,py,3.8*s),(px+rg.normal()*.05,py,3.8*s-l*.5),(px+rg.normal()*.07,py,3.8*s-l)],.013*s,.004)
    for i in range(15):a=rg.uniform(0,6.3);r=rg.uniform(.2,2.6)*s;sph('db',(x+r*cs(a),y+r*.6*sn(a),(4.2+rg.random()*1.0)*s),rg.uniform(.7,1.2)*s,d,(1,1,.62),noise=.7,seed=i)
def halaman():   # teras, tangga, halaman berkabut, gerbang besi
    k=JT();b=mat('batu',(.16,.155,.14),.95,noise=.35,scale=5,bump=.9,bscale=22);ct=mat('pilar',(.33,.32,.27),.9,noise=.25,scale=4,bump=.4,bscale=20);box('tr',(0,3.75,-.03),(6.4,2.2,.06),TGL(),0);box('tg',(0,5.0,-.12),(6.4,.36,.12),b,.01);box('tn',(0,12,-.22),(40,14.5,.06),mat('tnh',(.050,.056,.036),1,noise=.6,scale=3,bump=1,bscale=26),0);[box('jl',(-.75+.05*sn(i*3),5.6+.62*i,-.18),(.95,.50,.04),b,.02,rot=(0,0,.06*sn(i*7))) for i in range(6)]
    for x in(-2.15,1.0,3.0):cyl('pl',(x,4.62,1.5),.105,3.0,ct,.085,N=32);box('pb',(x,4.62,.12),(.32,.32,.26),ct,.02);box('pa',(x,4.62,2.86),(.30,.30,.14),ct,.02)
    box('ls',(0,4.62,3.0),(6.6,.16,.18),k,.01);[box('gg',(x,4.62,2.86),(.30,.05,.10),k,.01) for x in np.arange(-3,3.2,.38)]
    for x in(-1.55,.12):box('pg',(x,9.0,.75),(.42,.42,2.0),b,.03);box('pg2',(x,9.0,1.80),(.54,.54,.12),b,.03);sph('pgb',(x,9.0,2.0),.17,b)
    bs=mat('bsi',(.016,.017,.018),.5,metal=.6)
    for x in np.arange(-6.5,6.5,.17):
        if -1.75<x<.32 and x>-.55 or -1.8<x<-1.3:continue
        cyl('bj',(x,9.05,.60),.011,1.55,bs,bev=0,N=8);sph('bu',(x,9.05,1.42),.022,bs,(1,1,2.2))
    [box('bh',(0,9.05,z),(13,.02,.035),bs,0) for z in(.12,1.18)];beringin(1.7,11.5,1.12);beringin(-4.6,13.,1.0,7)
    box('lgt',(0,30,8),(80,.02,40),NS('lgm',(.018,.034,.062),1.),0).visible_shadow=False
    for x,y in((-1.62,6.6),):box('lt1',(x,y,.10),(.20,.20,.56),b,.02);box('lt2',(x,y,.50),(.17,.17,.20),NS('ltn',(1,.48,.16),7),.01);box('lt3',(x,y,.65),(.34,.34,.07),b,.02);light('AREA',(x+.1,y-.25,.55),(x+.7,y-1.2,.3),8,.18,(1,.52,.20))
def ruangtua(jam=(0,0),buka=0.,meja=0,lampu=1.,luar=1,sisi=1):   # pintu ganda di x -1.24..-.04
    G={};yb=2.6;w=plester();k=JT();H_=3.4;a,b=-1.24,-.04;c=(a+b)/2
    box('lt',(0,0,-.03),(5.2,5.4,.06),TGL(),0)
    for x0,x1,z0,z1 in((-2.5,a,0,H_),(b,2.5,0,H_),(a,b,3.02,H_)):box('td',((x0+x1)/2,yb+.10,(z0+z1)/2),(x1-x0,.20,z1-z0),w,0)
    for s in(-1,1):box('ts',(s*2.5,0,H_/2),(.1,5.4,H_),w,0);lambris(-2.7,2.6,s*2.44,sm=1)
    box('tb',(0,-2.75,H_/2),(5.2,.1,H_),w,0);lambris(-2.5,a-.09,yb-.015);lambris(b+.09,2.5,yb-.015)
    box('pf',(0,0,H_+.02),(5.2,5.6,.04),mat('plf',(.10,.075,.05),.9,noise=.3,scale=3),0);[box('bl',(0,y,H_-.07),(5.2,.14,.16),k,.01) for y in(-2.,-.7,.6,1.9)];box('ci',(0,yb-.03,H_-.10),(5.,.09,.09),k,.01)
    for q,x in((-1,a),(1,b)):box('ks',(x+q*.04,yb+.08,1.52),(.10,.28,3.04),k,.008)
    box('ks',(c,yb+.08,2.42),(1.3,.26,.08),k,.006);box('ks',(c,yb+.08,3.06),(1.42,.30,.10),k,.008);lembar(1.18,.55,tekst('ptr',RD+'motif/patri.png',.2,.6),None,(c,yb+.05,2.74),(pi/2,0,0));light('AREA',(c,yb+.5,2.74),(c,yb-.5,2.5),3,.5,(.4,.6,.8))
    pw=(b-a)/2
    for q,x in((1,a),(-1,b)):e=emp((x,yb+.02,0));daunpintu(e,pw-.004,arah=q);e.rotation_euler=(0,0,-q*buka);G['pt%d'%q]=e
    G['jam']=jambandul(.98,yb-.19,*jam)
    if sisi:
        for i,(x,z,wd,h) in enumerate(((.42,1.88,.30,.40),(1.62,1.95,.34,.46),(1.62,1.38,.24,.30),(-1.72,1.80,.34,.46))):potret(x,yb-.02,z,i,wd,h,ry=.0 if i!=2 else .05)
        e=emp((-2.10,1.9,0));box('nk',(0,0,.40),(.62,.50,.80),k,.012,par=e);[box('nl',(0,-.255,z),(.52,.02,.30),JT2(),.008,par=e) for z in(.22,.58)];cyl('vs',(0,0,.90),.05,.22,mat('vas',(.10,.17,.20),.2,coat=1),.075,par=e);rg=np.random.default_rng(4)
        for i in range(12):a_=rg.uniform(0,6.3);l=rg.uniform(.18,.42);o=cyl('rg',(.10*cs(a_)*l*3*.5,.10*sn(a_)*l*3*.5,1.0+l/2),.003,l,mat('rtk',(.09,.06,.035),.9),bev=0,par=e,N=6);o.rotation_euler=(-.55*sn(a_),.55*cs(a_),0)
    if meja:
        m=gbr('kbt_','parang.png',(.17,.17),.92,sheen=.3);m2=gbr('kbt2','parang.png',(.17,.17),.92,sb='xz',sheen=.3);box('mj',(0,.05,.705),(1.50,.86,.03),m,.012);box('mk',(0,-.372,.44),(1.49,.008,.54),m2,0);box('mk',(0,.472,.44),(1.49,.008,.54),m2,0);[box('mk',(q*.745,.05,.44),(.008,.85,.54),m,0) for q in(-1,1)]
    if luar:halaman()
    dunia((.10,.15,.24),.10)
    if lampu:lampugantung(.0,.15,2.35,1,34*lampu)
    return G
def pestafoto(n=4):   # foto jam 00:00: lilin + kilat kamera lemah, pintu terbuka ke halaman berkabut
    G=ruangtua((0,0),buka=1.42,lampu=0);k=JT2();box('mjk',(.18,.36,.60),(.98,.56,.04),k,.012);[box('mjx',(.18+a*.42,.36+b*.22,.29),(.06,.06,.58),k,.012) for a in(-1,1) for b in(-1,1)];box('mjr',(.18,.12,.545),(.86,.03,.09),JT(),.006);kue(.18,.30,.62,n)
    vs=[(.42,2.45,2.42),(1.62,2.42,2.5)]
    for i in range(15):   # bendera segitiga kertas
        u=i/14;x=-.1+2.2*u;z=2.62-.20*sn(pi*u);c=[(.34,.06,.05),(.44,.29,.07),(.10,.20,.17)][i%3];ob('bdr',[V((x-.055,2.40,z)),V((x+.055,2.40,z)),V((x,2.395,z-.15))],[(0,1,2)],mat('bd%d'%(i%3),c,.8),None,False)
    light('AREA',(.18,.05,1.05),(.18,.9,1.25),5,.12,(1,.50,.18));light('AREA',(.05,-1.45,1.85),(.1,1.2,1.15),16,.10,(1,.90,.78));light('AREA',(-3.2,7.6,4.),(-.7,4.6,.8),190,1.2,(.42,.62,1));light('AREA',(.4,13,6.),(-.7,7,.5),500,2.5,(.40,.60,.95))
    kabut(10.4,1.0,22,4.2,.85,sd=3.,col=(.20,.31,.42),e=.55);kabut(7.4,.92,14,2.8,.60,sd=1.,col=(.22,.33,.44),e=.5);kabut(4.9,.95,9,1.9,.45,sd=5.,col=(.24,.34,.44),e=.42);kabut(2.2,1.0,5,1.1,.22,sd=8.,col=(.30,.30,.30),e=.3);return G
def ruangmalam(meja=1,terang=1.):   # malam ulang tahun ke-16 di ruang yang sama
    G=ruangtua((23,40),buka=0.,meja=meja,lampu=terang);light('AREA',(1.9,-.6,1.5),(0,1.0,1.0),5*terang,.5,(1,.55,.24));light('AREA',(-2.1,.2,2.3),(0,1.,1.2),4,.6,(.40,.58,1));kabut(2.2,1.0,5,1.5,.16,sd=4.,col=(.26,.23,.19),e=.3);kabut(1.45,1.0,5,1.0,.10,sd=9.,col=(.26,.23,.19),e=.3);return G
def lorong():   # lorong gelap ke kamar Mamah
    w=plester();k=JT();yb=2.2;box('lt',(0,1.0,-.03),(2.2,7,.06),TGL(),0)
    for s in(-1,1):box('d',(s*.95,1.,1.7),(.1,7,3.4),w,0);lambris(-2.4,yb,s*.885,sm=1)
    box('pf',(0,1,3.1),(2.2,7,.05),k,0);[box('db',(q*.76,yb+.08,1.6),(.50,.16,3.2),w,0) for q in(-1,1)];box('db',(0,yb+.08,2.85),(1.04,.16,.7),w,0);[box('ks',(q*.50,yb+.02,1.24),(.09,.22,2.48),k,.008) for q in(-1,1)];box('ks',(0,yb+.02,2.46),(1.12,.24,.10),k,.008)
    e=emp((-.455,yb+.04,0));j=JT2();box('pt',(.455,0,1.20),(.91,.05,2.40),k,.004,par=e)
    for z,h in((.50,.76),(1.42,.84),(2.12,.36)):box('pn',(.455,-.032,z),(.70,.02,h),j,.010,par=e);box('pn',(.455,-.046,z),(.54,.018,h-.14),k,.012,par=e);sph('uk',(.455,-.058,z),.055,j,(1.5,.35,1),par=e) if h>.5 else None
    cyl('gg',(.83,-.075,1.08),.012,.10,KNG(),rot=(pi/2,0,0),par=e);cyl('gg2',(.77,-.125,1.08),.011,.15,KNG(),rot=(0,pi/2,0),par=e);box('gp',(.83,-.030,1.05),(.055,.012,.26),KNG(),.004,par=e)
    potret(-.895,1.35,1.62,1,.28,.38,rz=pi/2);potret(.895,1.0,1.66,2,.30,.40,rz=-pi/2);box('sl',(0,yb+.07,.012),(.90,.02,.020),NS('slt',(1,.55,.20),14),0);light('AREA',(0,yb-.08,.06),(0,yb-1.3,0),3.2,.6,(1,.52,.20));dunia((.10,.15,.26),.06);light('AREA',(-.2,-.6,2.8),(0,1.8,1.3),5,.4,(.42,.58,.95))
    kabut(1.75,1.0,2.,1.1,.30,sd=2.,col=(.20,.26,.32),e=.32);return yb
def kamarcermin():   # isi bingkai = pantulan; ruang di baliknya dibangun terbalik
    w=gbr('wpp','dinding.png',(.46,.69),.9,sb='xz',bump=.15);k=JT();g=KNG();a,b0,b1=.46,.56,2.26;yb=1.1
    for x0,x1,z0,z1 in((-3,-a,0,3.4),(a,3,0,3.4),(-a,a,0,b0),(-a,a,b1,3.4)):box('dc',((x0+x1)/2,yb,(z0+z1)/2),(x1-x0,.06,z1-z0),w,0)
    for q in(-1,1):box('bk',(q*(a+.05),yb-.05,(b0+b1)/2),(.13,.08,b1-b0+.24),k,.018);box('bk2',(q*(a-.012),yb-.085,(b0+b1)/2),(.020,.03,b1-b0),g,.006);[sph('uk',(q*(a+.05),yb-.095,b0+.16+.30*i),.030,g,(.8,.5,1.8)) for i in range(5)]
    for z in(b0-.05,b1+.05):box('bk',(0,yb-.05,z),(2*a+.24,.08,.13),k,.018);box('bk2',(0,yb-.085,z+(.062 if z<1 else -.062)),(2*a,.03,.020),g,.006)
    for i in range(9):   # mahkota ukiran
        u=i/8*2-1;sph('mk',(u*.40,yb-.07,b1+.14+.17*(1-u*u)),.062-.018*abs(u),g if i%2 else k,(1.1,.55,1.3))
    [sph('uk',(q*(a+.05),yb-.09,z),.065,g,(1,.55,1)) for q in(-1,1) for z in(b0-.05,b1+.05)]
    box('lt',(0,2,-.03),(8,8,.06),TGL(),0);w2=plester();box('blk',(0,4.6,1.7),(8,.1,3.4),w2,0);lambris(-2.2,2.2,4.52);box('pf',(0,2,3.3),(8,8,.05),k,0);[box('sm',(q*2.2,3,1.7),(.1,4,3.4),w2,0) for q in(-1,1)];potret(-.62,4.53,1.85,0,.34,.46);potret(.66,4.53,1.80,3,.34,.46)
    kabut(3.6,1.0,4.4,1.9,.55,sd=2.,col=(.17,.24,.32),e=.42);kabut(2.6,1.0,4.4,1.3,.28,sd=6.,col=(.17,.24,.32),e=.36);dunia((.10,.14,.26),.05);return yb
