"""Tempat & benda Herlambang Part 2-4. Lapangan upacara: panggung di y=6.4, murid menghadap +y, lorong tengah x=0."""
import bmesh
_kd=open('/home/user/mesin-animasi3d/animasi/kondangan/dunia.py').read();exec(compile('def satu('+_kd.split('def satu(')[1].split('_MS={}')[0],'satu','exec'))   # satu(), inst()
def siswi(i):
    X=[[('head/head-oval',.6),('nose/nose-scale-vert-decr',.3)],[('head/head-round',.7),('mouth/mouth-scale-horiz-incr',.2)]][i];h=emak(f'sw{i}',X+D2('eyes/eye-scale-incr',.9),(.84,.84,.84),'bunga_pink.png',(.16,.17,.20),-.1+.3*i,[(.70,.52,.41),(.60,.44,.34)][i],f'sw{i}',tua=.0)
    for m in bpy.data.materials:   # kemeja putih polos
        if m.name.startswith(f'sw{i}') and 'rok' not in m.name and 'baju' in m.name:
            b=bsdf(m);[m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)];b.inputs['Base Color'].default_value=(.80,.80,.80,1)
    return h
MUR={**{f'mr{i}':(lambda i=i:murid(i)) for i in range(4)},**{f'sw{i}':(lambda i=i:siswi(i)) for i in range(2)}}
def panggang(n):   # simpan pose-pose murid jadi mesh ringan
    h=MUR[n]();R_=[]
    for o in h.o.children:
        for d in o.modifiers:
            if d.type=='SUBSURF' and 'baju' not in o.name:d.levels=d.render_levels=0
    SP=dict(**{'hand.L':((.20,.00,.79),(.25,1,0),(0,-.08,-1),(-1,0,0)),'hand.R':((-.20,.00,.79),(-.25,1,0),(0,-.08,-1),(1,0,0)),'curl.L':.35,'curl.R':.35})
    TJ=lambda s,z=.36:{('hand.R' if s<0 else 'hand.L'):((s*.24,-.14,h.top+z-.22),(s,.2,-.4),(0,-.1,1),(0,-1,0)),('curl.R' if s<0 else 'curl.L'):1.}
    for k,p in dict(diri={},tengok=dict(neck=(0,0,.30),head=(0,0,.40),naik=.9,lid=-.3,jaw=.10),tengokR=dict(neck=(0,0,-.30),head=(0,0,-.40),naik=.9,lid=-.3,jaw=.10),kaget=dict(naik=1.2,cemas=1.0,lid=-.5,jaw=.42),teriak0=dict(jaw=.65,naik=.9,head=(-.10,0,0),**TJ(-1)),teriak1=dict(jaw=.30,naik=.7,head=(-.04,0,0),**TJ(-1,.24))).items():
        diri(h,**{**SP,**p});R_.append(satu([h.o],f'{n}_{k}',1))
    f=f'{RD}murid_{n}.blend';bpy.data.libraries.write(f,set(R_),fake_user=True,compress=False);print('LOG',n,sum(len(m.vertices) for m in R_),os.path.getsize(f)//1000000,'MB')
_TM={}
def muat(n,P):
    q=[p for p in P if (n,p) not in _TM]
    if q:
        with bpy.data.libraries.load(f'{RD}murid_{n}.blend',link=False) as(a,b):b.meshes=[f'{n}_{p}' for p in q]
        for p,m in zip(q,b.meshes):_TM[n,p]=m
    return {p:_TM[n,p] for p in P}
class Baris:   # satu murid latar; pose diganti dengan menukar mesh
    def __init__(s,n,x,y,r,P):s.M=muat(n,P);s.o=inst(s.M[P[0]],(x,y,0),r);s.b=(x,y,r);s.ph=random.random()*7
    def pose(s,p):s.o.data=s.M[p]
def barisan(P=('diri',),y0=3.4,ny=13,nx=6,lorong=.95,syarat=lambda x,y:True):
    random.seed(11);L=[];N=list(MUR)
    for j in range(ny):
        for i in range(nx):
            for s in(-1,1):
                x=s*(lorong+i*.78)+random.uniform(-.05,.05);y=y0-j*1.02+random.uniform(-.06,.06)
                if syarat(x,y):L.append(Baris(N[(i*2+j*5+(s>0)*3+random.randrange(2))%6],x,y,pi+random.uniform(-.07,.07),P))
    return L
KR2=lambda:mat('krom',(.80,.81,.83),.12,metal=1);HT=lambda:mat('hitam',(.02,.02,.022),.45)
def mik(par=None):   # mikrofon panggung; kepala di -z ... pegangan ke +z? kepala di +z
    e=emp();e.parent=par;g=mat('jaring',(.42,.43,.45),.32,metal=1,bump=1.,bscale=900);sph('mk',(0,0,.150),.0240,mat('jrd',(.05,.05,.055),.9),(1,1,1.05),par=e)
    vs=[V((.0255*cs(a)*cs(b),.0255*sn(a)*cs(b),.150+.0268*sn(b))) for b in [(-pi/2+.02)+(pi-.04)*j/26 for j in range(27)] for a in [2*pi*i/52 for i in range(52)]];o=ob('jr',vs,[(j*52+i,j*52+(i+1)%52,(j+1)*52+(i+1)%52,(j+1)*52+i) for j in range(26) for i in range(52)],g,e);d=o.modifiers.new('w','WIREFRAME');d.thickness=.0011;d.use_even_offset=False;cyl('mkr',(0,0,.146),.0262,.006,KR2(),par=e,bev=.001)
    bub('mb',[(0,-.03),(.0100,-.03),(.0115,-.028),(.0125,0),(.0165,.095),(.0225,.128),(0,.13)],mat('mkb',(.035,.036,.04),.42,metal=.3),e,40);box('ms',(0,-.0155,.070),(.010,.004,.022),KR2(),.001,par=e);return e
def kabel(P,r=.0035,m=None):   # kabel lentur lewat titik-titik
    c=bpy.data.curves.new('kb','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('NURBS');s.points.add(len(P)-1)
    for q,p in zip(s.points,P):q.co=(*p,1)
    s.use_endpoint_u=True;s.order_u=4;o=bpy.data.objects.new('kb',c);S.collection.objects.link(o);c.materials.append(m or HT());return o
def tiangmik(x,y,z=0,h=1.42,isi=1):
    cyl('ta',(x,y,z+.015),.15,.03,HT());cyl('tt',(x,y,z+h/2),.011,h,KR2(),bev=0);e=emp((x,y,z+h));e.rotation_euler=(1.05,0,0);cyl('tj',(0,0,0),.018,.05,HT(),par=e);m=None
    if isi:m=mik(e)
    return m or e
PG=(0,6.4,.40)   # panggung
def lapangan(mikada=1):
    F=sekolah();pv=tile('pav',(.47,.45,.42),(.42,.40,.38),(.27,.26,.24),.6,.75);box('pv',(0,-1,.0),(26,24,.012),pv,0);pt=mat('garis',(.82,.82,.78),.8,noise=.2,scale=30)
    for x in(-6.2,6.2):box('gr',(x,-2.5,.008),(.09,17,.006),pt,0)
    for x in(-.62,.62):box('gr',(x,-3.5,.008),(.05,15,.006),pt,0)
    x,y,z=PG;w=mat('pgk',(.62,.60,.55),.8,noise=.1,scale=4);box('pg',(x,y,z/2),(4.4,2.2,z),w,.02);box('pgm',(x,y,z+.006),(4.3,2.1,.014),mat('karpet',(.36,.02,.03),.95,sheen=.4),.004);box('pgt',(x,y-1.28,z/4),(1.4,.40,z/2),w,.015)
    k=KY_();box('mim',(-1.25,y-.35,z+.55),(.62,.42,1.10),k,.012);box('mim2',(-1.25,y-.38,z+1.13),(.74,.52,.05),k,.008,rot=(.22,0,0));box('mim3',(-1.25,y-.565,z+.62),(.34,.02,.34),mat('emas',(.80,.55,.14),.2,metal=1),.01);teks('SMA',(-1.25,y-.578,z+.62),.12,HT())
    G=dict(F=F);G['mik']=tiangmik(0,y-.55,z,isi=mikada)
    return G
def cincin(r,t,a0,a1,m,par,w=1.6,N=40):   # busur borgol, penampang pipih
    vs=[];fs=[];K=10
    for i in range(N+1):
        a=a0+(a1-a0)*i/N
        for k in range(K):b=2*pi*k/K;q=r+t*cs(b);vs.append(V((q*cs(a),q*sn(a),t*w*sn(b))))
        if i:
            for k in range(K):u=(i-1)*K;fs.append((u+k,u+(k+1)%K,u+K+(k+1)%K,u+K+k))
    fs+=[tuple(range(K)),tuple(reversed(range(N*K,N*K+K)))];return ob('cc',vs,fs,m,par)
def borgol():   # satu gelang: rahang tetap + rahang gerak (buka: sudut)
    e=emp();m=mat('borgol',(.72,.73,.75),.16,metal=1);cincin(.036,.0032,pi*.98,2*pi*1.02,m,e);h=emp((.036,0,0));h.parent=e;q=cincin(.036,.0026,0,pi*1.0,m,h,1.2);q.location=(-.036,0,0);cyl('bh',(.036,0,0),.0065,.013,m,par=e,N=20);box('bk',(-.040,-.004,0),(.020,.030,.012),m,.003,par=e);box('bl',(-.040,-.004,.0066),(.004,.010,.001),HT(),0,par=e)
    for i in range(14):a=pi*(.45+.036*i);box('gg',((.0395*cs(a)-.036),.0395*sn(a),0),(.0022,.0022,.0045),m,0,rot=(0,0,a),par=h)
    return e,h
def rantai(P,m=None):   # mata rantai pendek antara dua titik (dipasang ulang tiap gambar)
    m=m or mat('borgol',(.72,.73,.75),.16,metal=1);L=[]
    for i in range(P):e=emp();o=cincin(.0075,.0016,0,2*pi,m,e,1.,20);o.scale=(1.45,1,1);L.append(e)
    def f(a,b):
        d=(b-a)
        for i,e in enumerate(L):u=(i+.5)/len(L);e.location=a.lerp(b,u)+V((0,0,-.012*sn(pi*u)));q=d.to_track_quat('X','Z');e.rotation_euler=(q@Quaternion((1,0,0),(pi/2 if i%2 else 0)+.3)).to_euler()
    return f
from mathutils import Quaternion
def topimeja(loc,rz=0):   # topi hitam sebagai benda
    A,B=topig(.082,.102,0,0,.045);e=emp(loc,rz);ob('tp',[V(p) for p in A[0]],A[1],TM(),e);ob('tpp',[V(p) for p in B[0]],B[1],PT(),e);[setattr(q,'location',(0,0,.012)) for q in e.children];return e
def hape(par=None):   # HP baru; layar bisa retak
    e=emp();e.parent=par;box('hb',(0,0,0),(.076,.158,.0085),mat('hpn',(.03,.03,.035),.12,coat=1,metal=.4),.010,par=e);l=box('hl',(0,0,.0046),(.070,.150,.0006),NS('hpl2',(.20,.28,.40),.55),0,par=e);r=random.Random(8);P=(.012,-.030);vs=[];fs=[]
    def gr(a,b,w):
        d=V((b[0]-a[0],b[1]-a[1],0));n=V((-d.y,d.x,0)).normalized()*w;i=len(vs);vs.extend([V((*a,0))-n,V((*b,0))-n*.6,V((*b,0))+n*.6,V((*a,0))+n]);fs.append((i,i+1,i+2,i+3))
    J=[]
    for i in range(13):
        a=i*2*pi/13+r.uniform(-.15,.15);p=P;q=[p]
        for s in range(6):
            a+=r.uniform(-.28,.28);p=(p[0]+.021*cs(a),p[1]+.021*sn(a));p=(max(-.0345,min(.0345,p[0])),max(-.0745,min(.0745,p[1])));gr(q[-1],p,.00060*(1-.10*s));q.append(p)
        J.append(q)
    for i in range(13):
        for s in(1,2,4):
            if r.random()<.72:gr(J[i][s],J[(i+1)%13][s],.00040)
    k=ob('rt',vs,fs,mat('retak',(1,1,1),.3,emit=1.6),e,False);k.location=(0,0,.0052);return e,l,k
def penghapus():
    p=box('ph',(0,0,0),(.15,.055,.045),mat('phk',(.45,.24,.10),.6),.006);box('phb',(0,0,-.028),(.15,.055,.018),mat('phb',(.10,.10,.11),.95),.004,par=p);return p

def pecahan(n=16,sd=2):   # serpihan kaca kecil terpental
    r=np.random.default_rng(sd);m=mat('kacap',(.80,.85,.88),.08,coat=1);L=[]
    for i in range(n):
        s=r.uniform(.0015,.0045);o=ob('pc',[V((-s,-s*.4,0)),V((s,-s*.2,0)),V((r.uniform(-.5,.5)*s,s,0))],[(0,1,2)],m,None,False);a=r.uniform(0,2*pi);v=r.uniform(.12,.45);L.append((o,V((v*cs(a),v*sn(a),r.uniform(.4,1.1))),r.uniform(5,25,3)))
    def f(t,p):
        for o,v,w in L:
            tl=v.z/4.9;q=min(max(t,0),tl);o.location=p+V((v.x*q,v.y*q,v.z*q-4.9*q*q+.002)) if t>0 else (0,0,-5);o.rotation_euler=tuple(w*q)
    return f
