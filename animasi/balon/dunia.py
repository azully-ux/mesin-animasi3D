"""Pasar malam, gerbang, gang, kaca warung, mobil, cermin tikungan, rumah, kamar"""
import random
import numpy as np
def _amb(f,*nm):
    s=open('/home/user/animasi/'+f).read().split('\n')
    for n in nm:
        i=next(k for k,l in enumerate(s) if l.startswith('def '+n+'('));j=i+1
        while j<len(s) and (s[j][:1] in(' ','\t','')):j+=1
        exec(compile('\n'.join(s[i:j]),n,'exec'),globals())
import bmesh
HTM=lambda:mat('hitam',(.02,.02,.022),.45)
_amb('kondangan/dunia.py','satu','inst','simpanan','kabel','pohonk','rumahk','gerobak');_amb('remote2/dunia.py','lampujalan');_amb('tetangga/dunia.py','recolor')
_fd=open(RD+'kabut.py').read();exec(compile(_fd,'kabut','exec'))
def hanya(o,kam=1,kaca=1,bay=1):   # siapa yang boleh melihat benda ini: mata langsung / pantulan / bayangan
    for q in [o]+list(o.children_recursive):
        q.visible_camera=bool(kam);q.visible_glossy=bool(kaca);q.visible_shadow=bool(bay)
        if not bay:q.visible_diffuse=False
def hanyakaca(h):   # badut cuma ada di pantulan
    hanya(h.o,0,1,0);[hanya(e,0,1,0) for e,_ in getattr(h,'lc',[])]
# ---------- balon & tali ----------
class Balon:
    def __init__(s,r=.155,kempes=0):
        s.e=emp();s.m=mat('balonm',(.62,.010,.012),.16,coat=1,sss=.0);bsdf(s.m).inputs['Emission Color'].default_value=(.55,.0,.0,1);bsdf(s.m).inputs['Emission Strength'].default_value=.035
        pf=[(0,-1.18)]+[(sn(pi*u)**(.80 if u<.55 else .92)*(1.-.16*u),-cs(pi*u)*(1.12 if u<.5 else .98)) for u in [i/26 for i in range(1,26)]]+[(0,.98)];s.b=bub('bl',[(a*r,b*r) for a,b in pf],s.m,s.e,48);bub('sp',[(0,-1.13*r),(.10*r,-1.27*r),(.13*r,-1.31*r),(.0,-1.24*r)],s.m,s.e,16);s.r=r
        d=bpy.data.curves.new('tali','CURVE');d.dimensions='3D';d.bevel_depth=.0016;d.bevel_resolution=1;s.sp=d.splines.new('POLY');s.sp.points.add(23);d.materials.append(mat('talim',(.80,.76,.68),.7));s.t=bpy.data.objects.new('tali',d);S.collection.objects.link(s.t);MV.append(s.e);MV.append(s.t)
    def simpul(s):return s.e.location+Euler(s.e.rotation_euler).to_matrix()@V((0,0,-1.24*s.r))*s.e.scale.z
    def tali(s,p,sag=.05,q=None,ph=0):   # dari simpul balon ke p, melendut sedikit
        a=s.simpul() if q is None else V(q);p=V(p)
        for i in range(24):u=i/23;c=a.lerp(p,u)+V((sag*sn(pi*u)*.6,sag*sn(pi*u*1.5+ph)*.5,-sag*sn(pi*u)));s.sp.points[i].co=(*c,1)
def balonkempes(p,s=1.):   # layu, keriput, menggantung
    e=emp(p);m=mat('kmps',(.34,.020,.018),.62,noise=.3,scale=30,bump=1.,bscale=60);o=bub('kp',[(0,-.10),(.030,-.095),(.056,-.060),(.060,-.018),(.044,.026),(.020,.055),(.008,.070),(0,.074)],m,e,48)
    for v in o.data.vertices:a=math.atan2(v.co.y,v.co.x);k=1-.22*abs(sn(a*4+v.co.z*30))-.18*nz.noise(v.co*28);v.co.x*=k;v.co.y*=k*.62;v.co.x+=.012*sn(v.co.z*22)
    e.scale=(s,)*3;return e
# ---------- pasar malam ----------
WRN=[(1,.22,.10),(1,.62,.14),(.20,.85,.45),(.22,.55,1),(1,.30,.62)]
BLB=lambda i,e=9:NS('blb%d_%d'%(i%5,e),WRN[i%5],e)
def ikan(P,r,m_):   # banyak bola lampu kecil jadi satu mesh
    vs=[];fs=[]
    a,f=ell((0,0,0),(r,r,r),8,6)
    for p in P:b=len(vs);vs+=[V(q)+V(p) for q in a];fs+=[tuple(b+k for k in q) for q in f]
    o=ob('blp',vs,fs,m_);o.visible_shadow=False;return o
def bianglala(x,y,R=5.6,zc=7.0,te=14):   # menghadap -Y
    e=emp((x,y,zc));bs=mat('bgl',(.50,.52,.55),.4,metal=.5);L=[]
    for yy in(-.55,.55):
        for i in range(12):a=2*pi*i/12;c=cyl('jr',(R/2*cs(a),yy,R/2*sn(a)),.045,R,bs,rot=(0,pi/2-a,0),bev=0,N=8,par=e)
        for rr in(R,R*.62):
            for i in range(36):a=2*pi*(i+.5)/36;cyl('rm',(rr*cs(a),yy,rr*sn(a)),.05,2*pi*rr/36*1.02,bs,rot=(0,-a,0),bev=0,N=6,par=e)
    for c in range(5):ikan([(rr*cs(a),-.68,rr*sn(a)) for rr,n in((R,60),(R*.62,30)) for a in [2*pi*(k+.0)/n for k in range(n) if k%5==c]]+[(R*q/9*cs(2*pi*j/12),-.68,R*q/9*sn(2*pi*j/12)) for j in range(12) for q in range(2,9) if (j+q)%5==c],.085,BLB(c,te)).parent=e
    ikan([(.5*cs(k*.7),-.75,.5*sn(k*.7)) for k in range(9)],.10,BLB(1,16)).parent=e;K=[]
    for i in range(12):
        g=emp();g.parent=e;c=WRN[i%5];m=mat('gd%d'%(i%5),tuple(q*.5 for q in c),.5,coat=.3);box('g',(0,0,-.95),(.95,.85,.55),m,.06,par=g);box('g2',(0,0,-.10),(1.05,.95,.10),m,.04,par=g);[cyl('g3',(q*.42,0,-.5),.02,.9,bs,bev=0,N=6,par=g) for q in(-1,1)];K.append((g,2*pi*i/12))
    for s in(-1,1):
        for yy in(-1.1,1.1):d=V((s*3.0,0,-zc));o=cyl('kk',(x+s*1.5,y+yy,zc/2),.11,d.length,bs,bev=0,N=10);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    def f(t,v=.16):
        e.rotation_euler=(0,t*v,0)
        for g,a in K:g.location=(R*cs(a),0,R*sn(a));g.rotation_euler=(0,-t*v,0)
    return f
def kuda(e,c):
    m=mat('kd%d'%int(c[0]*99+c[2]*9),c,.3,coat=.6);h=mat('kdh',(.60,.42,.12),.35,metal=.6);sph('b',(0,0,0),.20,m,(1.75,.75,.85),par=e);o=sph('l',(.36,0,.22),.11,m,(.9,.75,2.0),par=e);o.rotation_euler=(0,.45,0);o=sph('k',(.54,0,.44),.095,m,(1.75,.72,.85),par=e);o.rotation_euler=(0,.55,0);o=sph('s',(.36,0,.36),.07,h,(.6,.4,2.6),par=e);o.rotation_euler=(0,.45,0);o=sph('e',(-.42,0,-.02),.06,h,(.8,.6,2.6),par=e);o.rotation_euler=(0,.5,0);box('p',(0,0,.17),(.26,.30,.06),mat('pln',(.50,.05,.07),.5),.02,par=e);[sph('em',(.60,q*.058,.48),.016,mat('mthitam',(.002,.002,.002),.08,coat=1),par=e) for q in(-1,1)]
    for q in(-1,1):
        for a,r in((.24,-.7),(-.26,.6)):o=cyl('t',(a+(.12 if a>0 else -.10),q*.09,-.27),.032,.36,m,rot=(0,r,0),par=e,N=10);sph('tp',(a+(.24 if a>0 else -.20),q*.09,-.41),.038,HTM(),par=e)
    cyl('tg',(0,0,.55),.020,2.5,mat('kuningan',(.72,.48,.16),.25,metal=1),par=e,bev=0,N=12)
def komidi(x,y,R=2.5,n=8,naik=1):
    e=emp((x,y,0));mr=mat('kmr',(.42,.03,.04),.5,coat=.4);kr=mat('kmk',(.70,.60,.42),.6);cyl('al',(0,0,.17),R+.30,.34,mr,N=64);cyl('al2',(0,0,.36),R+.24,.05,kr,N=64)
    bpy.data.objects['al'].location=(x,y,.17);[setattr(o,'location',(x,y,o.location.z)) for o in S.objects if o.name.split('.')[0]=='al2']
    vs=[];fs=[];N=48
    for i in range(N):a=2*pi*i/N;r=(R+.42);vs+=[V((r*cs(a),r*sn(a),2.95)),V((r*cs(a),r*sn(a),2.62+.10*abs(sn(a*12)))),V((.12*cs(a),.12*sn(a),4.25))]
    A=[];B_=[]
    for i in range(N):j=(i+1)%N;(A if (i//2)%2 else B_).extend([(3*i,3*j,3*j+2,3*i+2),(3*i+1,3*j+1,3*j,3*i)])
    ob('atp',vs,A,mr,e,False);ob('atp',vs,B_,kr,e,False);cyl('tgh',(0,0,1.6),.42,2.6,mat('kmc',(.55,.50,.38),.35,coat=.6),par=e,N=12);sph('pck',(0,0,4.32),.14,mat('kuningan',(.72,.48,.16),.25,metal=1),par=e)
    for c in range(5):ikan([((R+.44)*cs(a),(R+.44)*sn(a),2.98) for a in [2*pi*k/40 for k in range(40) if k%5==c]],.05,BLB(c if c%2 else 1,12)).parent=e
    H=[]
    for i,(k,p) in enumerate((('bocahk','dadah'),('tw3','ngobrol'),('bocah','dadah'),('tw4','diri'),('bocahp','dadah'),('tw0','ngobrol'),('bocahk','ngobrol'),('tm1','dadah'))[:8 if naik else 0]):a=2*pi*(i+.5)/n;o=inst(_muat(k,p),((R-.35)*cs(a),(R-.35)*sn(a),.385),a+pi/2,.86 if k[:5]=='bocah' else 1.);o.parent=e
    for i in range(n):g=emp();g.parent=e;kuda(g,((.62,.60,.55),(.30,.12,.06),(.08,.08,.09),(.50,.42,.30))[i%4]);H.append((g,2*pi*i/n))
    def f(t,v=.42):
        e.rotation_euler=(0,0,t*v)
        for i,(g,a) in enumerate(H):g.location=((R-.55)*cs(a),(R-.55)*sn(a),1.12+.16*sn(t*1.9+i*2.4));g.rotation_euler=(0,0,a+pi/2)
    return f
def stan(x,y,s,c,nm=None,sd=0,lp=1):   # s=1: di kanan, menghadap -X
    e=emp((x,y,0),0 if s>0 else pi);R=random.Random(sd);k=WOOD();m1=mat('st%d'%int(c[0]*99+c[1]*9),c,.8,sheen=.2);m2=mat('stp',(.68,.62,.50),.85,sheen=.2);box('mj',(0,0,.50),(.62,2.5,1.0),m1,.01,par=e);box('mj2',(0,0,1.02),(.78,2.6,.05),k,.008,par=e);box('blk',(1.35,0,1.3),(.05,2.6,2.6),mat('stb',(.12,.07,.05),.9),0,par=e)
    for q in(-1,1):box('tg',(-.35,q*1.27,1.3),(.06,.06,2.6),k,0,par=e);box('smp',(.6,q*1.29,1.3),(1.5,.04,2.6),m1,0,par=e)
    for i in range(10):yy=-1.35+.27*(i+.5);box('at',(.38,yy,2.72),(2.0,.27,.03),m1 if i%2 else m2,0,rot=(0,.17,0),par=e);cyl('rj',(-.60,yy,2.50),.135,.03,m1 if i%2 else m2,rot=(0,pi/2,0),par=e,bev=0,N=20)
    for r in range(3):
        for i in range(8):
            yy=-1.1+.31*i;z=1.30+.40*r;q=WRN[R.randrange(5)];mm=mat('hd%d'%WRN.index(q),tuple(a*.55 for a in q),.8,sheen=.4);sph('hd',(1.1,yy,z),.105,mm,(.8,.9,1.1),par=e);sph('hk',(1.06,yy,z+.15),.075,mm,par=e);[sph('ht',(1.05,yy+a*.055,z+.215),.028,mm,par=e) for a in(-1,1)]
        box('rk',(1.12,0,1.17+.40*r),(.30,2.5,.03),k,0,par=e)
    for i in range(6):q=WRN[(i+sd)%5];sph('bl',(-.05,-1.0+.4*i,1.13),.075,mat('hb%d'%((i+sd)%5),tuple(a*.6 for a in q),.25,coat=.8),par=e)
    ikan([(-.62,-1.3+.2*i,2.66) for i in range(14)],.032,BLB(1,18)).parent=e;lp and light('AREA',(x+.1*s,y,2.45),(x-.3*s,y,.7),46,1.4,(1,.72,.40));
    if nm:t=teks(nm,(-.66,0,2.98),.30,NS('stn'+nm,(1,.80,.42),3.5),(pi/2,0,-pi/2),e)
    return e
def talilampu(p,q,sag=.45,n=15,w=None,r=.045,e_=None):
    p,q=V(p),V(q);kabel(p,q,sag,HTM(),.007)
    for c in range(5):
        P=[p.lerp(q,(i+.5)/n)+V((0,0,-sag*4*((i+.5)/n)*(1-(i+.5)/n)-.05)) for i in range(n) if (i%5==c if w is None else c==0)]
        if P:ikan(P,r,BLB(c if w is None else w,16 if e_ is None else e_))
def tanahpasar():
    m=mat('tnhp',(.095,.070,.050),.80,noise=.35,scale=2.2,bump=1.,bscale=18);box('tnh',(0,14,-.05),(60,90,.1),m,0)
def _warnaacak(m):   # tiap orang beda warna baju walau mesh-nya sama
    if m.get('acak') or not any(q in m.name for q in('baju','shirt','kaos','hj','hijab','rok','daster','bw','pants')):return
    m['acak']=1;t=m.node_tree;b=bsdf(m).inputs['Base Color'];h=t.nodes.new('ShaderNodeHueSaturation');o=t.nodes.new('ShaderNodeObjectInfo');r=t.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=.33;r.inputs[4].default_value=.66;t.links.new(o.outputs['Random'],r.inputs[0]);t.links.new(r.outputs[0],h.inputs['Hue'])
    if b.links:t.links.new(b.links[0].from_socket,h.inputs['Color'])
    else:h.inputs['Color'].default_value=b.default_value
    t.links.new(h.outputs[0],b)
def _muat(n,p):   # mesh hasil panggang, dimuat sekali; telapak kaki dijadikan sepatu
    k=f'{n}_{p}'
    if k not in bpy.data.meshes:
        with bpy.data.libraries.load(RD+f'orang_{n}.blend',link=False) as(a_,b_):b_.meshes=[q for q in a_.meshes if q in(k,n+'_diri') or (p[0]=='j' and q.startswith(n+'_j'))]
        d=bpy.data.meshes[n+'_diri'];z=np.zeros(len(d.vertices)*3,np.float32);d.vertices.foreach_get('co',z);z=z[2::3];tg=.062*z.max()/1.6;ls=np.zeros(len(d.polygons),np.int32);d.polygons.foreach_get('loop_start',ls);lv=np.zeros(len(d.loops),np.int32);d.loops.foreach_get('vertex_index',lv);kk=z[lv[ls]]<tg
        for me in b_.meshes:
            if len(me.polygons)!=len(kk) or me.get('sp'):continue
            me['sp']=1;me.materials.append(mat('sptw',(.045,.035,.03),.55));ix=np.zeros(len(kk),np.int32);me.polygons.foreach_get('material_index',ix);km=np.array(['bw_' in(q.name if q else '') or 'rok' in(q.name if q else '') for q in me.materials]);ix[kk]=len(me.materials)-1;me.polygons.foreach_set('material_index',ix);[_warnaacak(q) for q in me.materials if q]
    return bpy.data.meshes[k]
class Warga:   # orang berdiri: bergoyang pelan; p = diri/ngobrol/dadah
    def __init__(s,n,x,y,r,k=1.,p='diri'):s.o=inst(_muat(n,p),(x,y,0),r,k);s.b=(x,y,r);s.ph=x*3+y;s.p=p
    def __call__(s,t,k=1.):x,y,r=s.b;s.o.rotation_euler=(.014*k*sn(t*2.1+s.ph),(.016 if s.p!='dadah' else .05)*k*sn(t*(1.7 if s.p!='dadah' else 5)+s.ph*2),r+.05*k*sn(t*.8+s.ph))
class Pejalan:   # orang jalan kaki: 8 fase, tanpa kaki selip
    def __init__(s,n,x,y,r,k=1.,v=.85,ph=0.):
        s.o=inst(_muat(n,'j0'),(x,y,0),r,k);s.m=[_muat(n,f'j{i}') for i in range(8)];s.a=(x,y,r,v,ph);z=max(q.co.z for q in s.m[0].vertices)*k;s.D=.50*(z*.845/1.38)*2
    def __call__(s,t):x,y,r,v,ph=s.a;j=v*t;s.o.data=s.m[int((j/s.D+ph)*8)%8];s.o.location=(x+sn(r)*j,y-cs(r)*j,0)
def balonjual(x,y):   # ikatan balon warna-warni; sengaja tidak ada yang merah
    e=emp((x,y,0));R=random.Random(4);W_=[(.75,.50,.04),(.05,.42,.20),(.55,.12,.50),(.80,.28,.05),(.72,.70,.62)]
    for i in range(16):
        a=i*2.4;q=.12+.30*(i/16)**.5;p=V((q*cs(a),q*sn(a),2.15+.55*R.random()+.18*(1-q)));o=sph('bj',p,.155,mat('bj%d'%(i%5),W_[i%5],.18,coat=1),(1,1,1.18),par=e);kabel(V((x,y,1.15)),V((x,y,0))+p-V((0,0,.18)),.02,mat('talim',(.80,.76,.68),.7),.0015,6)
    return e
class Kembang:   # kembang api jauh di langit
    def __init__(s,x,y,z,t0,c,R=5.):
        s.t0=t0;s.R=R;s.m=mat('kb%d%d'%(int(x*9),int(t0*9)),(0,0,0),1);b=bsdf(s.m);b.inputs['Emission Color'].default_value=(*c,1);s.s=b.inputs['Emission Strength'];s.m.cycles.emission_sampling='NONE';r=random.Random(int(t0*77));P=[]
        for i in range(90):
            d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()
            for q,w in((1,1),(.93,.7),(.86,.45)):P.append(d*q*r.uniform(.85,1))
        s.o=ikan(P,.016,s.m);s.p=V((x,y,z))
    def __call__(s,t):u=(t-s.t0)/1.7;on=0<u<1;k=1-(1-max(0,min(1,u)))**3;s.o.scale=(s.R*k*on+1e-4,)*3;s.o.location=s.p-V((0,0,1.6*max(0,u)**2));q=26*(1-u)**1.5 if on else 0;s.s.default_value=q;bsdf(s.m).inputs['Alpha'].default_value=min(1,q/9)   # memudar jadi tembus, bukan titik hitam
def korakora(x,y):   # perahu ayun
    e=emp((x,y,5.0));bs=mat('bgl',(.50,.52,.55),.4,metal=.5);m=mat('kkm',(.50,.10,.04),.45,coat=.5);k=mat('kkk',(.75,.52,.12),.4,coat=.5)
    for yy in(-1.1,1.1):
        for s in(-1,1):d=V((s*2.4,0,-5.0));o=cyl('kr',(x+s*1.2,y+yy,2.5),.09,d.length,bs,bev=0,N=10);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        for s in(-1,1):o=cyl('kl',(s*.8,yy*.6,-1.65),.05,3.6,k,rot=(0,-s*.45,0),bev=0,N=8,par=e)
    vs=[];fs=[]
    for i in range(21):
        u=-1+i/10;xx=2.3*u;zz=-3.55+.95*abs(u)**2.4;w=.75*(1-abs(u)**3)+.06;vs+=[V((xx,-w,zz+.42)),V((xx,-w*.55,zz-.12)),V((xx,w*.55,zz-.12)),V((xx,w,zz+.42))]
        if i:fs+=[(4*i-4+j,4*i-3+j,4*i+1+j,4*i+j) for j in range(3)]
    o=ob('prh',vs,fs,m,e);o.modifiers.new('s','SOLIDIFY').thickness=.05;ikan([(2.3*(-1+i/12),-.80*(1-abs(-1+i/12)**3)-.08,-3.10+.95*abs(-1+i/12)**2.4) for i in range(25)],.055,BLB(1,16)).parent=e
    for i in range(8):q=(-1.4+.4*i);sph('kp',(q,-.2+.4*(i%2),-3.0+.2*abs(q/2)),.11,mat('rmb',(.03,.022,.02),.6),(1,1,1.2),par=e);sph('bd',(q,-.2+.4*(i%2),-3.32+.2*abs(q/2)),.17,mat('bdn%d'%(i%4),((.7,.5,.1),(.6,.15,.3),(.1,.45,.25),(.6,.6,.55))[i%4],.8),(1,.8,1.2),par=e)
    def f(t):e.rotation_euler=(0,.62*sn(t*1.25),0)
    return f
def ramai(sd=0,kosong=.62,y0=1.6,y1=22,n=34):   # kerumunan di dua sisi jalan + pejalan hilir mudik; tengah agak lega
    R=random.Random(sd);O=('tm0','tw1','bocahk','tw0','tm3','tw2','bocah','tm1','tw3','tm3','bocahp','tw4');W=[];P_=[]
    for i in range(n):
        y=y0+(y1-y0)*(i+.4*R.random())/n;s=1 if i%2 else -1
        for _ in range(20):
            x=s*R.uniform(kosong+.10*(y>9)*0+.38,1.95)
            if all((x-a)**2+(y-b)**2>.55**2 for a,b in P_):break
        P_.append((x,y));k=O[(i*5+sd)%12];W.append(Warga(k,x,y,R.choice((s*pi/2,s*pi/2+.5,-s*pi/2,.2,pi-.3))+R.uniform(-.3,.3),R.uniform(.96,1.04)*(.86 if k[:5]=='bocah' else 1),R.choice(('diri','ngobrol','ngobrol','dadah') if k[:5]=='bocah' else ('diri','ngobrol'))))
    for i,(n_,x,y,r,v,k) in enumerate((('tm1',.62,9.5,.0,.75,1.),('bocahp',.98,9.3,.0,.75,.86),('tw3',-.55,12.5,.02,.70,1.),('tm3',-.25,3.6+3.2*(sd>0),pi-.02,.95,1.),('bocahk',-.62,3.9+3.2*(sd>0),pi-.02,.95,.86),('tw4',.45,16.,.0,.7,1.),('tw2',.50,5.2,pi,.72,1.),('tm3',-.35,18.,0,.8,1.),('tm0',.1,13.,pi,.8,1.),('bocah',-1.0,7.5,pi,1.1,.86))):W.append(Pejalan(n_,x,y,r,k,v,i*.37))
    return W
_STN=((1,.6,'ES KRIM'),(1,3.4,'GULALI'),(1,6.2,'LEMPAR BOLA'),(1,9.0,'BONEKA'),(1,11.8,'SOSIS'),(-1,1.8,'BAKSO'),(-1,4.6,'JAGUNG'),(-1,7.4,'TEMBAK'),(-1,10.2,'MARTABAK'))
def _pasarA():   # semua yang diam di pasar malam jadi satu mesh
    a0=set(S.objects);cs_=[(.55,.05,.06),(.05,.24,.42),(.07,.36,.20),(.60,.34,.05),(.45,.10,.35)]
    for i,(s,y,n) in enumerate(_STN):stan(s*2.75,y,s,cs_[i%5],n,i,0)
    for i in range(10):y=1.2+1.75*i;talilampu((-3.3,y,3.5),(3.3,y+.5*(-1)**i,3.5),.50,17,None if i%2 else 1,.05,4.5)
    for x in(-3.3,3.3):[cyl('tg',(x,1.2+3.5*i,1.75),.035,3.5,HTM(),bev=0,N=8) for i in range(5)]
    balonjual(-1.55,5.6);balonjual(1.7,12.6);up();return [o for o in S.objects if o not in a0 and o.parent is None]
def pasar(ramai_=1,sd=0):
    tanahpasar();bpy.data.materials['tnhp'].node_tree;G={'bg':bianglala(1.0,25,te=5)};G['km']=komidi(-5.0,16.5);G['kk']=korakora(5.4,18.);cs_=[(.55,.05,.06),(.05,.24,.42),(.07,.36,.20),(.60,.34,.05),(.45,.10,.35)]
    inst(simpanan('pasar',_pasarA))
    for q in _STN:light('AREA',(q[0]*2.85,q[1],2.45),(q[0]*2.45,q[1],.7),46,1.4,(1,.72,.40))
    G['w']=ramai(sd);G['w']+=[Kembang(-4.5,60,30,.6,(1,.62,.20),7),Kembang(6,64,34,2.2,(.35,.75,1),7),Kembang(-1,62,37,3.8,(1,.35,.55),8),Kembang(-7,62,33,5.2,(.45,1,.5),6)]
    langitmalam(1.,cerah=1);dunia((.42,.36,.46),.42)
    for y in(2.5,8,14):light('AREA',(0,y,4.2),(0,y,0),190,3.6,(1,.80,.56))
    light('AREA',(0,-3.,3.2),(0,5,1.2),150,3.,(1,.80,.58));light('AREA',(1,22,9),(0,10,0),900,6,(1,.66,.40));return G
def langitmalam(k=1.,bin=1,cerah=0):   # cerah: senja ungu-hangat untuk pasar malam
    m=mat('langitm',(0,0,0),1,emit=1);t=m.node_tree;g=t.nodes.new('ShaderNodeNewGeometry');sp=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');q=t.nodes.new('ShaderNodeMapRange');q.inputs[2].default_value=24;t.links.new(g.outputs['Position'],sp.inputs[0]);t.links.new(sp.outputs[2],q.inputs[0]);t.links.new(q.outputs[0],r.inputs[0]);r.color_ramp.elements[0].color=(.030*k,.032*k,.052*k,1);r.color_ramp.elements[1].color=(.004,.007,.020,1)
    if cerah:r.color_ramp.elements[0].color=(.34*cerah,.15*cerah,.15*cerah,1);r.color_ramp.elements[1].color=(.016*cerah,.024*cerah,.095*cerah,1);r.color_ramp.elements.new(.38).color=(.085*cerah,.060*cerah,.165*cerah,1);q.inputs[2].default_value=52
    t.links.new(r.outputs[0],bsdf(m).inputs['Emission Color']);m.cycles.emission_sampling='NONE'
    for y,w in((75,1),(-75,1)):o=box('lgt',(0,y,30),(300,.02,400),m,0);o.visible_shadow=False
    dunia((.10,.14,.30),.10*k)
# ---------- gang malam ----------
CAT=[(.42,.30,.19),(.22,.31,.30),(.40,.24,.18),(.34,.35,.25),(.44,.40,.31),(.28,.25,.33),(.42,.33,.20)]
XG=2.75   # setengah lebar gang
def _gangA():   # sisi kiri & kanan; kanan y 6.6..11.2 dikosongkan untuk warung kaca
    A=[];k=0
    for s in(-1,1):
        y=-30.
        for i in range(14):
            L=4.4+.5*((i*3+(s>0))%3);yc=y+L/2
            if s>0 and y<11.0 and y+L>6.7:y+=L+.1;continue
            A+=rumahk(s,yc,L,i*2+(s>0),1+((i+(s>0))%4==1),CAT[(i*2+(s>0)*3)%7],None,XG);y+=L+(.5 if i%2 else .08)
    for i,(x,y,h,r_) in enumerate(((-3.6,-20,5.2,1.5),(3.7,-9,5.,1.4),(-3.8,2.6,5.6,1.5),(3.9,18,5.4,1.6),(-3.7,27,5.6,1.7),(1,40,7,3.2),(-3,41,7,3.))):A+=pohonk(x,y,h,r_,i)
    return A
LMP=((-2.25,3.2),(2.25,14.5),(-2.25,25),(2.25,-8.5),(-2.25,-20))
def gangm(nyala=LMP,warungkaca=1,pas=1,basah=.34,e=230,bl=1.):
    asp=mat('aspm',(.040,.041,.045),basah,noise=.35,scale=2.2,bump=.55,bscale=45);box('jln',(0,4,-.05),(XG*2,84,.1),asp,0);inst(simpanan('gang',_gangA))
    gn=mat('gng',(.10,.095,.09),.85,noise=.2,scale=4);[box('sl',(q*(XG-.38),4,.012),(.30,84,.03),gn,0) for q in(-1,1)]
    for x,y in LMP:
        on=(x,y) in nyala;s=1 if x<0 else -1;b=mat('tlm',(.10,.11,.12),.5,metal=.6);cyl('tl',(x,y,2.35),.05,4.7,b,bev=0,N=14);cyl('tl2',(x+s*.42,y,4.62),.028,.9,b,rot=(0,pi/2,0),bev=0,N=10);bub('tlk',[(0,.10),(.05,.09),(.19,0),(.17,0),(0,.06)],b,emp((x+s*.86,y,4.52)),24);sph('tlp',(x+s*.86,y,4.52),.075,NS('tlpm' if on else 'tlpx',(1,.66,.30),30 if on else .1))
        if on:l=light('SPOT',(x+s*.86,y,4.36),(x+s*.95,y+.04,0),e*2.6,.07,(1,.64,.30));l.data.spot_size=1.95;l.data.spot_blend=.9
    for a,b_ in zip(sorted(LMP,key=lambda q:q[1]),sorted(LMP,key=lambda q:q[1])[1:]):[kabel((a[0],a[1],4.9-.15*q),(b_[0],b_[1],4.9-.15*q),.5,HTM(),.010) for q in(0,1,2)]
    jm=NS('jdn',(1,.60,.24),1.5)
    for s,y,z in((-1,12.6,1.6),(1,21.4,1.6),(-1,-14.2,1.6),(1,-17.,4.4),(-1,20.7,4.4)):box('jd',(s*(XG-.075),y,z),(.02,.95,.9),jm,0)
    langitmalam(.8*bl)
    light('AREA',(0,2,12),(0,2,0),240*bl,9,(.36,.48,1))
    if warungkaca:kacawarung(XG,8.9)
    if pas:   # cahaya pasar malam jauh di ujung belakang
        G=bianglala(-1.2,-52,7.,9.5);G(0);light('AREA',(0,-40,6),(0,-24,0),1500,6,(1,.52,.26))
        for x in range(-2,3):ikan([(x*1.1,-38+.3*x,3.+.3*(x%2))],.12,BLB(x+2,12))
        return G
def kacawarung(X,y,L=4.1):   # muka warung tutup; kaca lebar memantulkan jalan
    k=mat('kwr',(.12,.15,.15),.5,coat=.3);w=mat('wrt',(.30,.25,.17),.9,noise=.1,scale=3,bump=.4,bscale=25);box('b',(X+.1,y,.33),(.2,L+.4,.66),w,0);box('b',(X+.1,y,3.05),(.2,L+.4,1.1),w,0);[box('t',(X+.05,y+q*(L/2+.1),1.5),(.3,.22,3.0),w,0) for q in(-1,1)]
    g=mat('kaca_w',(.60,.66,.70),.0,metal=1);bsdf(g).inputs['Specular IOR Level'].default_value=0;box('kc',(X+.06,y,1.58),(.02,L,1.86),g,0)
    for q in(-.5,0,.5):box('kk',(X+.03,y+q*L,1.58),(.07,.055,1.90),k,.006)
    for z in(.66,2.52):box('kk',(X+.03,y,z),(.07,L+.05,.06),k,.006)
    box('kan',(X-.35,y,2.72),(1.0,L+.3,.05),mat('knp',(.25,.06,.05),.8),0,rot=(0,-.22,0))
    e=emp((X+.02,y+1.35,1.95));box('tt',(0,0,0),(.012,.46,.20),mat('ttp',(.62,.58,.48),.7),.004,par=e);t=teks('TUTUP',(-.011,0,0),.115,mat('ttx',(.45,.03,.03),.6),(pi/2,0,-pi/2),e);t.data.extrude=.001
def mobilparkir(x,y,s=-1):   # sisi mobil gelap; kaca samping memantulkan jalan. s=-1: di kiri, sisi menghadap +X
    e=emp((x,y,0),0 if s<0 else pi);b=mat('mbd',(.022,.030,.034),.16,coat=1);h=HTM();kr=mat('krom',(.70,.70,.70),.15,metal=1);g=mat('kaca_m',(.52,.58,.62),.0,metal=1);bsdf(g).inputs['Specular IOR Level'].default_value=0
    n=60;P=[]   # penampang samping (y,z): atap -> kap
    at=[(-2.05,.92),(-1.95,1.02),(-1.55,1.08),(-1.10,1.44),(-.65,1.52),(.35,1.53),(.75,1.46),(1.25,1.06),(2.0,.95),(2.15,.80),(2.18,.45),(-2.12,.45)]
    vs=[V((-.0,a,z)) for a,z in at]+[V((-1.65,a,z)) for a,z in at];m_=len(at);o=ob('bd',vs,[tuple(range(m_)),tuple(range(2*m_-1,m_-1,-1))]+[(i,i+m_,(i+1)%m_+m_,(i+1)%m_) for i in range(m_)],b,e,False);d=o.modifiers.new('b','BEVEL');d.width=.05;d.segments=4;d.limit_method='ANGLE';o.data.shade_smooth();o.modifiers.new('w','WEIGHTED_NORMAL')
    def jdl(q):   # kaca + bingkai
        ob('kc',[V((.006,a,z)) for a,z in q],[tuple(range(len(q)))],g,e,False);c=sum((V((0,a,z)) for a,z in q),V((0,0,0)))/len(q);k_=[V((0,a,z)) for a,z in q];u=[c+(p-c)*1.0+(p-c).normalized()*.035 for p in k_];vv=[p+V((.012,0,0)) for p in k_]+[p+V((.012,0,0)) for p in u];r_=len(q);ob('bk',vv,[(i,(i+1)%r_,(i+1)%r_+r_,i+r_) for i in range(r_)],h,e,False)
    jdl([(-1.05,1.06),(-1.02,1.38),(-.62,1.46),(-.10,1.47),(-.10,1.05)]);jdl([(.0,1.05),(.0,1.47),(.34,1.47),(.70,1.40),(1.05,1.07)])
    for a in(-.22,-1.0):box('gg',(.022,a+.12,.93),(.03,.20,.035),kr,.012,par=e)
    for a in(-.05,1.15,-1.18):box('gr',(.002,a,.75),(.006,.008,.58),h,0,par=e)
    box('ls',(.010,.05,.60),(.012,3.3,.03),kr,.004,par=e);sm=sph('sp',(.13,.86,1.12),.10,b,(.6,1.0,.75),par=e)
    for a in(-1.32,1.36):cyl('bn',(-.10,a,.33),.33,.24,h,rot=(0,pi/2,0),bev=.03,par=e,N=48);cyl('vl',(.0,a,.33),.20,.06,kr,rot=(0,pi/2,0),par=e,N=10);cyl('rg',(-.02,a,.36),.385,.06,mat('rgm',(.004,.004,.004),.9),rot=(0,pi/2,0),bev=0,par=e,N=48)
    return e
def cermintikungan(x,y,z,arah,r=.42,R=1.35):   # cermin cembung jalan; arah = titik yang dihadap
    e=emp((x,y,z));e.rotation_euler=(V(arah)-V((x,y,z))).to_track_quat('Z','Y').to_euler();vs=[V((0,0,0))];fs=[];n=72;m_=24;zz=lambda q:(R*R-q*q)**.5-R
    for j in range(1,m_+1):
        q=r*j/m_
        for i in range(n):a=2*pi*i/n;vs.append(V((q*cs(a),q*sn(a),zz(q))))
        for i in range(n):fs.append((0,1+i,1+(i+1)%n) if j==1 else (1+(j-2)*n+i,1+(j-1)*n+i,1+(j-1)*n+(i+1)%n,1+(j-2)*n+(i+1)%n))
    g=mat('kaca_c',(.72,.75,.76),.0,metal=1);ob('cm',vs,fs,g,e);oj=mat('orn',(.72,.16,.02),.45,coat=.4,noise=.15,scale=12)
    bub('bk',[(r-.004,zz(r)-.01),(r+.004,zz(r)+.03),(r+.055,zz(r)+.02),(r+.065,zz(r)-.05),(r,zz(r)-.07)],oj,e,72);cyl('blk',(0,0,zz(r)-.05),r,.03,oj,par=e,N=48);cyl('tg',(x,y+.34,z/2-.05),.045,z-.1,oj,bev=0,N=16);cyl('tg2',(x,y+.17,z+.02),.025,.36,oj,rot=(pi/2,0,0),bev=0,N=12);return e
# ---------- gerbang keluar ----------
def gerbang(cerah=0):   # pasar di y<0, jalan gelap di y>0
    tanahpasar();G={'bg':bianglala(-2.4,-24,5.6,7.)};k=mat('gbk',(.30,.05,.05),.6,noise=.2,scale=5)
    for s in(-1,1):box('tg',(s*2.0,0,1.75),(.34,.34,3.5),k,.02);ikan([(s*2.0,-.20*q,.4+.32*i) for i in range(10) for q in(-1,1)],.045,BLB(1,14));box('pgr',(s*5.2,0,.8),(6.0,.06,1.6),mat('sngp',(.16,.17,.18),.5,metal=.5,noise=.3,scale=6),0)
    box('pp',(0,0,3.62),(4.6,.24,.72),k,.03);ikan([(-2.2+.31*i,q*.14,3.62+z) for i in range(15) for z in(-.33,.33) for q in(-1,1)],.042,BLB(1,14))
    for rz,yy in((pi,.135),(0,-.135)):teks('KELUAR' if rz==0 else 'PASAR MALAM',(0,yy,3.62),.42,NS('gbt',(1,.72,.36),3.),(pi/2,0,rz))
    for i in range(4):y=-2.4-2.7*i;talilampu((-3.3,y,3.5),(3.3,y,3.5),.55,15,None if i%2 else 1)
    for s,y,n in((1,-4.0,'GULALI'),(-1,-5.0,'TEMBAK'),(1,-8.2,'BONEKA')):stan(s*2.95,y,s,(.40,.04,.05) if s>0 else (.05,.16,.30),n,3)
    box('jl',(0,20,-.03),(7,40,.1),mat('aspm',(.040,.041,.045),.38,noise=.35,scale=2.2,bump=.6,bscale=45),0)
    for i,(x,y,h,r_) in enumerate(((-4.6,7,5.6,1.7),(4.7,8.5,6.,1.8),(-5,14,6.4,2.),(5,16,6.2,2.),(-4.6,22,6,2.),(4.4,25,6.4,2.2),(0,38,8,4.),(-6,34,8,3.5),(6,35,8,3.6))):pohonk(x,y,h,r_,i)
    langitmalam(.9,cerah=cerah);cerah and (dunia((.36,.32,.46),.24*cerah),cerah>.6 and light('AREA',(0,-1.5,3.2),(0,3,0),100,3.,(1,.74,.48)));light('AREA',(0,-14,8),(0,-3,0),700,6,(1,.60,.33));kabut(24,1.,30,6,.5,(.20,.24,.34),2.,0,.5,.4);kabut(13,1.,18,2.6,.45,(.26,.27,.32),6.,0,.45,.6);return G
def lampubadut(x,y,e=420,col=(1,.72,.40),z=4.9):
    b=mat('tlm',(.10,.11,.12),.5,metal=.6);cyl('tl',(x-.95,y+.35,z/2),.05,z,b,bev=0,N=14);cyl('tl2',(x-.45,y+.35,z-.05),.028,1.0,b,rot=(0,pi/2,0),bev=0,N=10);bub('tlk',[(0,.10),(.05,.09),(.19,0),(.17,0),(0,.06)],b,emp((x,y+.35,z-.12)),24);sph('tlp',(x,y+.35,z-.12),.08,NS('tlpm',(1,.66,.30),30));l=light('SPOT',(x,y+.10,z-.2),(x,y-.05,0),e,.06,col);l.data.spot_size=1.25;l.data.spot_blend=.85;return l
# ---------- kamar ----------
def kamaranak(lampu=1.):   # jendela di +Y (x -.72..+.72, z .85..2.05), kasur menempel jendela, pintu di -Y
    dg=mat('dkm',(.20,.22,.25),.92,noise=.08,scale=2,bump=.3,bscale=30);k=wood('kym',(.10,.05,.025),(.18,.09,.04));w=mat('pthk',(.42,.40,.36),.6);yb=1.8;box('lt',(0,0,-.03),(4.2,4.4,.06),wood('ltk',(.10,.055,.030),(.16,.09,.045),.4,(2,14,2)),0)
    for a,b,c,d in((-2.1,-.72,0,2.8),(.72,2.1,0,2.8),(-.72,.72,0,.85),(-.72,.72,2.05,2.8)):box('d',((a+b)/2,yb+.06,(c+d)/2),(b-a,.12,d-c),dg,0)
    for s in(-1,1):box('ds',(s*2.05,0,1.4),(.1,4.4,2.8),dg,0)
    box('db',(0,-2.15,1.4),(4.2,.1,2.8),dg,0);box('pf',(0,0,2.80),(4.2,4.4,.05),w,0);bx=lambda n,p,q:box(n,p,q,w,.006)
    for x in(-.74,0,.74):bx('kj',(x,yb-.01,1.45),(.055,.10,1.26))
    for z in(.84,2.06):bx('kj',(0,yb-.01,z),(1.54,.12,.06))
    g=mat('kaca_k',(.34,.38,.44),.0,metal=1);bsdf(g).inputs['Specular IOR Level'].default_value=0;box('kc',(0,yb+.03,1.45),(1.46,.012,1.2),g,0)
    gd=mat('gdk',(.13,.15,.24),.9,sheen=.4);curtain(-.98,yb-.12,.55,2.25,.46,gd,4);curtain(.98,yb-.12,.55,2.25,.46,gd,4);cyl('rl',(0,yb-.12,2.27),.012,2.6,k,rot=(0,pi/2,0))
    # kasur
    box('dp',(-.55,-.55,.20),(1.02,2.02,.22),k,.015);box('kp',(-.55,-1.58,.52),(1.06,.06,.95),k,.02);box('kk',(-.55,.50,.38),(1.06,.05,.60),k,.02);[cyl('ts',(q,.50,.47),.030,.94,k,N=16) for q in(-1.06,-.04)];[sph('tb',(q,.50,.97),.045,k) for q in(-1.06,-.04)];box('ks',(-.55,-.55,.41),(.98,1.94,.20),mat('sprk',(.36,.38,.42),.95,bump=.2,bscale=14),.05)
    # selimut bergelombang
    vs=[];fs=[];nx,ny=50,50
    for j in range(ny+1):
        for i in range(nx+1):
            x=-1.10+1.10*i/nx;y=-.95+1.40*j/ny;u=(x+.55)/.55;ka=.085*math.exp(-((x+.68)/.075)**2)+.085*math.exp(-((x+.42)/.075)**2);z=.525+ka*(1 if j<ny*.88 else .8)+.030*nz.fractal(V((x*5,y*4,1)),.7,2,4)-.42*max(0,abs(u)-.93)**.8;vs.append(V((x,y,z)))
            if i and j:q=j*(nx+1)+i;fs.append((q-nx-2,q-nx-1,q,q-1))
    o=ob('slm',vs,fs,pattern(mat('slmk',(.16,.10,.20),.95,sheen=.4),(.12,.085,.19),(.30,.24,.30),5));o.modifiers.new('U','SUBSURF').levels=1
    # meja kecil + lampu tidur, boneka, gambar di dinding
    box('mt',(-1.62,-1.35,.28),(.44,.42,.56),k,.012);e=emp((-1.62,-1.35,.56));bub('lt',[(0,0),(.07,0),(.07,.015),(.015,.03),(.012,.17),(0,.17)],w,e,24);bub('kp',[(.05,.29),(.10,.15),(.097,.15),(.047,.29)],NS('kplt',(1,.62,.28),2.6*lampu),e,32);bpy.context.view_layer.update();[setattr(o,'visible_shadow',False) for o in e.children];light('POINT',(-1.60,-1.30,.80),(0,0,0),20*lampu,.07,(1,.60,.28))
    e=emp((1.62,1.40,.0));bn=mat('bnk',(.24,.13,.07),.95,sheen=.6,bump=.8,bscale=90);sph('b',(0,0,.20),.17,bn,(1,.85,1.1),par=e);sph('b',(0,-.03,.46),.125,bn,par=e);[sph('b',(q*.10,-.02,.56),.048,bn,par=e) for q in(-1,1)];[sph('b',(q*.16,-.10,.24),.06,bn,(1,1.5,1),par=e) for q in(-1,1)];[sph('b',(q*.10,-.17,.07),.075,bn,(1,1.5,1),par=e) for q in(-1,1)];[sph('m',(q*.045,-.145,.485),.013,mat('mthitam',(.002,.002,.002),.08,coat=1),par=e) for q in(-1,1)];e.rotation_euler=(0,0,-.5)
    dunia((.10,.14,.28),.10);light('AREA',(.2,-.4,2.7),(0,.2,.6),9,1.6,(.42,.55,1));light('AREA',(.55,1.62,1.75),(-.1,.1,.7),6.5,.6,(.50,.64,1));return yb
# ---------- badan kamu ----------
def anak(nm='anak',kepala=1):   # anak perempuan 9 tahun, kaos biru langit lengan panjang
    X=[('head/head-oval',.5),('head/head-age-decr',.35),('neck/neck-double-decr',1.)]+D2('eyes/eye-scale-incr',1.3);Tokoh.lgn=.86;Tokoh.cv=.62;h=Tokoh(nm,age='child',female=True,skin=(.42,.25,.17),shirt=WARNA_MC(),pants=(.05,.075,.13),hair=None,long=True,extra=X,weight=-.3);Tokoh.lgn=1.05;buang(h,'bulu');kulit_(h,'young_lightskinned_female_diffuse3',(.70,.58,.50),sat=.75);h.cm0,h.nk0=.2,.3;h.lid0=0;h.u=0
    if kepala:pakai(h,'ramb','hair/bob01/bob01',helai_(nm+'_ramb','hair/bob01/bob01_diffuse.png',(.09,.075,.07),.42),sub=1);cekung(h,.25,1.1)
    HM.append(h);return h
def POV(z=1.20,x=0,y=0,rz=0,sk=1.0):   # badan tepat di bawah kamera; kepala tidak terlihat
    h=anak('pov',0);h.o.scale=(sk,)*3;h.o.rotation_euler=(0,0,rz)
    for o in list(h.o.children):
        if any(q in o.name for q in('ramb','alis','mata','gigi','lidah')):o.hide_render=True
    import bmesh;bm=bmesh.new();bm.from_mesh(h.body.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>h.H['neck01'].z+.005 and abs(v.co.x)<.12],context='VERTS');bm.to_mesh(h.body.data);bm.free();pindah(h,x,y,z,rz);return h
MAJU=.15   # badan digeser ke depan supaya lengan pendek anak masuk layar
def pindah(h,x,y,z,rz=0):   # mata di (x,y,z)
    s=h.o.scale[0];e=(h.eyeC[0]+h.eyeC[1])*.5;h.o.rotation_euler=(0,0,rz);q=Euler((0,0,rz)).to_matrix()@V((0,e.y-.05+MAJU,e.z))*s;h.o.location=V((x,y,z))-q
def tgn(h,q,p,pol,arah,tlp):bpy.context.view_layer.update();M_=h.o.matrix_basis.inverted();r=M_.to_3x3();return {'hand'+q:(tuple(M_@V(p)),tuple(r@V(pol)),tuple((r@V(arah)).normalized()),tuple((r@V(tlp)).normalized()))}
def kepal(h,q='.R'):   # titik tengah kepalan
    up();o=h.o.matrix_world;a=(o@h.pm['finger2-1'+q]).translation;b=(o@h.pm['finger4-1'+q]).translation;w=(o@h.pm['wrist'+q]).translation;m=(a+b)*.5;f=(m-w).normalized();c=(o@h.pm['finger3-2'+q]).translation;return m*.55+c*.45
def pegangtali(h,p,q='.R',f=(0,.92,.38),g=.0,**k):   # kepalan tangan memegang tali tegak
    s=-1 if q=='.R' else 1;return {**tgn(h,q,p,(s,.1,-.9),(-s*.38,f[1],f[2]),(-s,-.30,.0)),'curl'+q:(1.05,.88,.92,.95,.98)}
