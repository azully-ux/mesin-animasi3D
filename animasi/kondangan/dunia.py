"""Tenda kondangan, gang, got, dan semua barang yang dibawa kabur. +Y = pelaminan, gerbang di y=-6."""
import random,bmesh
XT,YT,ZT,ZB=4.3,6.0,2.95,4.25   # setengah lebar, setengah panjang, tinggi pinggir, tinggi bubungan
def satu(os_,nm,simpan=0):   # gabung benda (beserta anaknya) jadi satu mesh; asal koordinat = dunia
    A=[]
    for o in os_:A+=[o]+list(o.children_recursive)
    up();dg=bpy.context.evaluated_depsgraph_get();mt=[];bm=bmesh.new()
    for o in A:
        if o.type not in('MESH','FONT','CURVE') or o.hide_render:continue
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg);me.transform(o.matrix_world);ix=[]
        for m in me.materials:
            if m not in mt:mt.append(m)
            ix.append(mt.index(m))
        n0=len(bm.faces);bm.from_mesh(me);bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]:f.material_index=ix[f.material_index] if f.material_index<len(ix) else 0
        bpy.data.meshes.remove(me)
    me=bpy.data.meshes.new(nm);bm.to_mesh(me);bm.free();[me.materials.append(m) for m in mt]
    if not simpan:[bpy.data.objects.remove(o) for o in set(A)]
    return me
def inst(me,loc=(0,0,0),rot=(0,0,0),s=1.,par=None):
    o=bpy.data.objects.new(me.name,me);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot if isinstance(rot,tuple) else (0,0,rot);o.scale=(s,)*3 if not isinstance(s,tuple) else s;o.parent=par;return o
_MS={}
def sekali(f):   # benda dibuat sekali, selanjutnya digandakan
    def g(*a):
        k=(f.__name__,)+a
        if k not in _MS:_MS[k]=f(*a)
        return _MS[k]
    return g
KP=lambda:mat('kainp',(.82,.80,.76),.92,sheen=.4);KR=lambda:mat('kaink',(.78,.64,.40),.90,sheen=.4);UG=lambda:mat('kainu',(.46,.28,.62),.9,sheen=.4);BSI=lambda:mat('besit',(.55,.56,.58),.35,metal=.8);HTM=lambda:mat('hitam',(.02,.02,.022),.45);STN=lambda:mat('sten',(.70,.71,.73),.20,metal=1)
def kain(p,q,m,arah=(0,0,-1),L=2.7,rapat=9.,dalam=.045,n=None,bw=0):   # tirai lipit dari garis p-q, jatuh sepanjang L
    p,q=V(p),V(q);d=q-p;w=d.length;d.normalize();a=V(arah);nr=d.cross(a).normalized();n=n or int(w*rapat*7);vs=[];fs=[]
    for i in range(n+1):
        u=i/n*w
        for j in range(5):v=j/4;am=dalam*(.55+.45*v);vs.append(p+d*u+a*L*v+nr*(am*sn(u*rapat*6.283+.8*sn(u*2.1))+.4*am*sn(u*rapat*2.7+v*1.5)))
        if i:
            for j in range(4):b=(i-1)*5+j;fs.append((b,b+5,b+6,b+1))
    return ob('tirai',vs,fs,m)
def plafon(y0,y1,m,s):   # kain atap berlipit, dari bubungan turun ke pinggir
    n=int((y1-y0)*42);vs=[];fs=[]
    for i in range(n+1):
        y=y0+(y1-y0)*i/n
        for j in range(9):v=j/8;vs.append(V((s*XT*v,y,ZB+(ZT-ZB)*v-.10*sn(pi*v)+.016*sn(y*62+1.2*sn(v*5))*(.5+.5*v))))
        if i:
            for j in range(8):b=(i-1)*9+j;fs.append((b,b+9,b+10,b+1))
    return ob('plf',vs,fs,m)
def juntai(p,q,sag,m,lb=.34,n=26):   # selendang kain menjuntai di antara dua titik
    p,q=V(p),V(q);d=(q-p).normalized();s=d.cross(V((0,0,1))).normalized();vs=[];fs=[];K=12
    for i in range(n+1):
        u=i/n;c=p.lerp(q,u)+V((0,0,-sag*4*u*(1-u)));w=lb*(.35+.65*sn(pi*u))
        for k in range(K+1):v=k/K-.5;vs.append(c+s*w*v*1.0+V((0,0,-.22*w*(1-4*v*v)*1.4+.018*sn(k*2.6+u*3))))
        if i:
            for k in range(K):b=(i-1)*(K+1)+k;fs.append((b,b+K+1,b+K+2,b+1))
    return ob('jnt',vs,fs,m)
@sekali
def mawar(c,sd):   # satu bunga: kelopak melingkar
    rg=np.random.default_rng(sd);vs=[];fs=[];m=mat('mwr%s'%(c,),c,.75,sheen=.4)
    for r,(n,R_,t) in enumerate(((3,.010,1.35),(5,.021,1.0),(6,.034,.62),(7,.044,.30))):
        for i in range(n):
            a=2*pi*(i+.5*(r%2)+rg.uniform(-.1,.1))/n;d=V((cs(a),sn(a),0));e_=V((-sn(a),cs(a),0));b=len(vs);w=R_*.95+.006
            for v in(0,.5,1):
                p=d*(R_*(.25+.75*v*cs(t)*1.2))+V((0,0,.030*v*sn(t)*1.4+.004))
                for s in(-1,0,1):vs.append(p+e_*s*w*(.45+.55*sn(pi*(.15+.7*v)))-d*.006*abs(s)*v*(-1)+V((0,0,.004*abs(s))))
            for j in(0,1):
                for k in(0,1):q=b+j*3+k;fs.append((q,q+1,q+4,q+3))
    o=ob('mwr',vs,fs,m);me=o.data;bpy.data.objects.remove(o);return me
@sekali
def daunb(k):
    m=mat('dnb%d'%k,((.05,.17,.045),(.20,.30,.16))[k],.7);o=ob('dn',[V((0,0,0)),V((.018,.045,.008)),V((0,.10,-.01)),V((-.018,.045,.008)),V((0,.05,-.004))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],m);me=o.data;bpy.data.objects.remove(o);return me
WB=((.86,.82,.74),(.84,.55,.50),(.80,.40,.10),(.88,.74,.45));WB2=((.86,.82,.74),(.88,.80,.62),(.72,.10,.16))
def rangkai(c,r,n,sd=1,arah=(0,-1,0),pal=WB,s=1.25):   # gerombol bunga; r=(rx,ry,rz)
    rg=np.random.default_rng(sd);c=V(c);L=[]
    for i in range(n):
        d=V(rg.normal(size=3)).normalized();a=V(arah)
        if d.dot(a)<-.15:d=d-a*2*d.dot(a)
        p=c+V((d.x*r[0],d.y*r[1],d.z*r[2]))*rg.uniform(.72,1.);o=inst(mawar(pal[rg.integers(len(pal))],int(rg.integers(3))),p,(0,0,0),s*rg.uniform(.7,1.25));o.rotation_euler=(d*.8+a*.4).to_track_quat('Z','Y').to_euler();L.append(o)
        if i%2:q=inst(daunb(i%4//2),p-d*.02,(0,0,0),s*rg.uniform(.9,1.6));q.rotation_euler=(d+V(rg.normal(size=3))*.6).to_track_quat('Y','Z').to_euler();L.append(q)
    return L
@sekali
def kursih():   # kursi plastik hijau, sandaran berjeruji
    m=mat('krsh',(.015,.33,.20),.38,coat=.25);A=[box('d',(0,0,.44),(.42,.40,.022),m,.010),box('d',(0,-.195,.425),(.42,.02,.05),m,.008)]
    for a in(-1,1):A+=[box('k',(a*.185,-.165,.215),(.045,.04,.43),m,.010,rot=(-.06,-a*.07,0)),box('k',(a*.185,.18,.215),(.045,.04,.43),m,.010,rot=(.09,-a*.07,0)),box('t',(a*.185,.205,.655),(.040,.028,.42),m,.010,rot=(-.10,0,0))]
    for i in range(4):A.append(box('j',(-.099+.066*i,.206,.64),(.030,.016,.36),m,.006,rot=(-.10,0,0)))
    vs=[];fs=[]
    for i in range(17):   # tepi atas melengkung
        u=i/16*2-1;x=.207*u;z=.86-.045*u*u
        for y,dz in((.212,-.045),(.212,.012),(.240,.012),(.240,-.045)):vs.append(V((x,y+.008*(1-u*u),z+dz)))
        if i:b=4*i;fs+=[(b-4+k,b-4+(k+1)%4,b+(k+1)%4,b+k) for k in range(4)]
    fs+=[(0,1,2,3),(64,67,66,65)];A.append(ob('ta',vs,fs,m,None,False));A+=[box('p',(0,-.17,.27),(.34,.018,.03),m,.005),box('p',(0,.17,.27),(.34,.018,.03),m,.005)];return satu(A,'kursih')
def rr(x,y,cx,cy,a,b,r):qx=max(abs(x-cx)-a+r,0);qy=max(abs(y-cy)-b+r,0);return math.hypot(qx,qy)+min(max(abs(x-cx)-a,abs(y-cy)-b),0)*(qx==0 and qy==0)-r*(not(qx==0 and qy==0))
@sekali
def ompreng(isi=1):   # nampan baja lima sekat
    SK=[(-.072,.052,.088,.052,.040),(.098,.052,.056,.052,.052),(-.110,-.065,.050,.052,.036),(0,-.065,.052,.052,.030),(.108,-.065,.048,.052,.036)];NX,NY=112,84;vs=[];fs=[];LX,LY=.185,.140
    for j in range(NY+1):
        for i in range(NX+1):
            x=(i/NX-.5)*2*LX;y=(j/NY-.5)*2*LY;z=.034
            for c in SK:d=rr(x,y,*c);z=min(z,.034-.031*ez((-d+.002)/.012))
            e=-rr(x,y,0,0,LX,LY,.03);z+=.004*ez((.009-e)/.006)*(e>0)
            if e<0:z=.030
            vs.append(V((x,y,z)))
            if i and j and e>-.004:a=j*(NX+1)+i;fs.append((a-NX-2,a-NX-1,a,a-1))
    A=[ob('omp',vs,fs,STN())];o=A[0].modifiers.new('T','SOLIDIFY');o.thickness=.0012
    if isi:A+=lauk_ompreng(SK)
    return satu(A,'ompreng')
NAS=lambda:mat('nasi',(.93,.92,.87),.7,noise=.05,scale=90,bump=1.,bscale=130);RDG=lambda:mat('rendang',(.13,.040,.012),.34,noise=.5,scale=45,bump=1.,bscale=70,coat=.5);SBL=lambda:mat('sbl',(.50,.03,.008),.3,noise=.4,scale=70,bump=.8,bscale=90,coat=.6)
AYG=lambda:mat('aygg',(.62,.28,.05),.45,noise=.35,scale=40,bump=.9,bscale=60,coat=.3);SYR=lambda:mat('syrr',(.07,.30,.04),.45,noise=.4,scale=40,coat=.3);KRPK=lambda:mat('krpk',(.88,.72,.50),.75,bump=1,bscale=70);KNG=lambda:mat('kngg',(.85,.55,.06),.5,coat=.2)
def daging(p,s,sd):return sph('rd',p,s,RDG(),(1.25,.9,.62),noise=.45,seed=sd)
def paha(p,s,r=0):e=emp(p,r);e.scale=(s,)*3;sph('ph',(0,0,.018),.03,AYG(),(1.35,.85,.7),noise=.25,seed=2,par=e);cyl('tl',(.055,0,.016),.006,.05,mat('tlg',(.86,.80,.68),.5),rot=(0,pi/2,0),par=e);sph('tu',(.08,0,.016),.009,mat('tlg',(.86,.80,.68),.5),par=e);return e
def lauk_ompreng(SK):
    A=[sph('ns',(SK[0][0],SK[0][1],.012),.055,NAS(),(1.35,.80,.62),noise=.12,seed=4),paha((SK[1][0]-.018,SK[1][1],.006),1.05,.5)];rg=np.random.default_rng(1)
    for i in range(12):A.append(sph('sy',(SK[2][0]+rg.uniform(-.032,.032),SK[2][1]+rg.uniform(-.034,.034),.018+.008*rg.random()),.015,SYR(),(1.3,.6,.4),noise=.4,seed=i))
    for i in range(3):A.append(box('tp',(SK[3][0]-.018+.018*i,SK[3][1],.017+.006*i),(.05,.055,.013),mat('tmp',(.60,.33,.09),.7,noise=.35,scale=45,bump=.9,bscale=70),.004,rot=(.1,.2,.3*i)))
    A.append(sph('jr',(SK[4][0],SK[4][1],.030),.029,mat('jrk',(.92,.36,.02),.45,bump=.3,bscale=300),(1,1,.88)));return A
def piringm(par=None):return bub('pr',[(0,.005),(.066,.005),(.112,.021),(.116,.019),(.068,-.001),(0,-.001)],mat('piring',(.90,.89,.85),.15,coat=.7),par,44)
@sekali
def piringk(sd):   # piring kotor bekas makan
    A=[piringm()];rg=np.random.default_rng(sd)
    for i in range(5):A.append(sph('nd',(rg.uniform(-.055,.055),rg.uniform(-.055,.055),.006),rg.uniform(.010,.022),SBL() if i%2 else RDG(),(1.3,1,.12),noise=.3,seed=i))
    A.append(cyl('tl',(.02,.03,.011),.0055,.055,mat('tlg',(.86,.80,.68),.5),rot=(0,pi/2,sd*1.3)));return satu(A,'piringk')
@sekali
def piringp(tinggi,sd):   # piring penuh; tinggi 0..1 = gunungan
    A=[piringm()];h=.035+.12*tinggi;o_=sph('ns',(0,0,.012),.075,NAS(),(1.05,1.05,h/.075),noise=.12,seed=sd);A.append(o_)
    for v in o_.data.vertices:v.co.z=max(v.co.z,-.004)
    rg=np.random.default_rng(sd+5);n=4+int(8*tinggi)
    for i in range(n):a=i*2.4+sd;v=(i+.5)/n;r=.070*(1-v*.85);A.append(daging((r*cs(a),r*sn(a),.022+h*v*.95),.024+.006*rg.random(),i))
    if tinggi>.5:A+=[paha((.01,-.03,h*.80),1.1,.4),paha((-.03,.02,h*.92),1.,2.6)]
    for i in range(2+int(3*tinggi)):o=cyl('kp',(.055*cs(i*2.1+1),.055*sn(i*2.1+1),.055+h*.75),.042,.006,KRPK(),N=18);o.rotation_euler=(1.15+.2*sn(i),.3*i,i*2.1);A.append(o)
    A.append(sph('sb',(.045,.045,.03),.022,SBL(),(1,1,.5),noise=.3,seed=1));return satu(A,'piringp')
@sekali
def galon():
    m=mat('gln',(.18,.50,.86),.08,coat=1);bsdf(m).inputs['Alpha'].default_value=.55;P=[(0,.0),(.120,.0),(.134,.012)]
    for i in range(5):z=.03+.062*i;P+=[(.135,z),(.135,z+.036),(.126,z+.046),(.126,z+.052)]
    P+=[(.135,.345),(.120,.385),(.060,.425),(.030,.440),(.028,.475),(0,.476)];A=[bub('gl',P,m,None,48),cyl('ai',(0,0,.165),.122,.32,mat('airg',(.40,.68,.90),.05,coat=1),bev=0),cyl('tt',(0,0,.480),.032,.030,mat('ttg',(.05,.20,.65),.35),N=24),cyl('lb',(0,0,.20),.1365,.10,mat('lbg',(.90,.90,.88),.5),N=48,bev=0)];return satu(A,'galon')
@sekali
def kardusair():
    k=mat('kda',(.60,.42,.24),.9,noise=.08,scale=9,bump=.25,bscale=60);b=mat('kdb',(.03,.24,.66),.6);w=mat('kdw',(.90,.92,.94),.6);A=[box('kd',(0,0,.135),(.40,.30,.27),k,.004),box('lk',(0,0,.271),(.40,.05,.002),mat('lkb',(.75,.62,.40),.35),0)]
    for s in(-1,1):A+=[box('bi',(0,s*.151,.15),(.37,.002,.15),b,0)];t=teks('AIRKU',(0,s*.153,.165),.088,w,(pi/2,0,0 if s<0 else pi));u=teks('AIR MINERAL 48 GELAS',(0,s*.153,.105),.022,w,(pi/2,0,0 if s<0 else pi));A+=[t,u]
    for s in(-1,1):A+=[box('bi',(s*.201,0,.15),(.002,.27,.15),b,0),teks('AIRKU',(s*.203,0,.15),.066,w,(pi/2,0,s*pi/2))]
    return satu(A,'kardusair')
@sekali
def sapum():e=sapu();MV.remove(e);return satu([e],'sapu')
@sekali
def kipasb():   # kipas tinggi: badan biru-hitam (tanpa baling)
    b=mat('kpb',(.03,.11,.52),.32,coat=.5);h=mat('kph',(.012,.012,.015),.22,coat=.6);A=[cyl('al',(0,0,.022),.235,.030,h,r2=.215,N=56,bev=.008),bub('kk',[(.072,.03),(.046,.10),(.034,.22),(.032,.36)],h,None,32),cyl('mr',(0,0,.375),.034,.04,b),cyl('tg',(0,0,.50),.013,.26,STN(),bev=0),box('bd',(0,0,.72),(.095,.075,.30),h,.014),box('bd2',(0,-.034,.80),(.060,.018,.14),b,.008),cyl('mt',(0,.045,.98),.062,.13,h,rot=(pi/2,0,0),r2=.05)]
    for i,c in enumerate(((.03,.11,.52),(.03,.11,.52),(.20,.45,.85),(.9,.9,.9))):A.append(cyl('tb',(0,-.040,.70-.024*i),.008,.010,mat('kt%d'%i,c,.4),rot=(pi/2,0,0),bev=.002,N=16))
    def cc(r,y,w,m):o=bub('cc',[(r+w*cs(a*pi/4),w*sn(a*pi/4)) for a in range(9)],m,None,64);o.rotation_euler=(pi/2,0,0);o.location=(0,y,.98);return o
    A+=[cc(.250,-.045,.007,b),cc(.215,-.088,.0025,h),cc(.215,.0,.0025,h)]
    for i in range(72):   # jeruji depan-belakang
        a=2*pi*i/72
        for y0,y1 in((-.108,-.045),(.022,-.045)):
            p,q=V((.05*cs(a),y0,.98+.05*sn(a))),V((.215*cs(a+.06),y0*.75+y1*.25,.98+.215*sn(a+.06)));r=V((.250*cs(a+.08),y1,.98+.250*sn(a+.08)))
            for u,v in((p,q),(q,r)):d=v-u;o=cyl('jr',(u+v)/2,.0011,d.length,h,bev=0,N=5);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();A.append(o)
    A+=[cyl('hb',(0,-.106,.98),.056,.014,h,rot=(pi/2,0,0),N=40),teks('TAIMSON',(0,-.115,.985),.018,mat('kdw',(.90,.92,.94),.6))];return satu(A,'kipasb')
@sekali
def baling():
    b=mat('blg',(.10,.24,.72),.25,coat=.5);bsdf(b).inputs['Alpha'].default_value=.80;vs=[];fs=[]
    for k in range(3):
        a0=k*2.094;b0=len(vs)
        for i in range(7):
            r=.04+.155*i/6;w=.75*sn(pi*min(1,.22+.62*i/6))
            for j in range(6):f=a0+w*(j/5-.35);vs.append(V((r*cs(f),.012*(j/5-.5)*2,r*sn(f))))
            if i:
                for j in range(5):q=b0+(i-1)*6+j;fs.append((q,q+6,q+7,q+1))
    o=ob('blg',vs,fs,b);me=o.data;bpy.data.objects.remove(o);return me
def kipas(loc=(0,0,0),rz=0):
    e=emp(loc,rz);inst(kipasb(),par=e);q=inst(baling(),(0,-.045,.98),par=e);e2=Bnd(e);e2.q=q;return e2
class Bnd:   # empty + atribut
    def __init__(s,o):s.__dict__['o']=o
    def __getattr__(s,k):return getattr(s.__dict__['o'],k)
    def __setattr__(s,k,v):setattr(s.o,k,v) if k in('location','rotation_euler','scale','parent') else s.__dict__.__setitem__(k,v)
@sekali
def mikm():
    h=HTM();o=[cyl('gg',(0,0,.075),.013,.15,h,r2=.017),cyl('cc',(0,0,.153),.021,.012,mat('mkc',(.75,.60,.20),.3,metal=1)),sph('kp',(0,0,.180),.027,mat('mkk',(.30,.31,.33),.45,metal=.7,bump=1,bscale=500),(1,1,1.1))];return satu(o,'mik')
@sekali
def sepiker():
    h=mat('spk',(.02,.02,.022),.7,bump=.3,bscale=200);A=[box('sp',(0,0,.50),(.42,.36,1.0),h,.02)]
    for z,r in((.30,.15),(.70,.12)):A+=[cyl('c1',(0,-.182,z),r,.02,mat('spg',(.10,.10,.11),.5),rot=(pi/2,0,0),N=40),cyl('c2',(0,-.194,z),r*.8,.012,mat('spc',(.03,.03,.032),.6),r2=r*.35,rot=(pi/2,0,0),N=40),sph('c3',(0,-.194,z),r*.28,mat('spb',(.35,.35,.37),.3,metal=.6),(1,.4,1))]
    A.append(box('gr',(0,-.183,.92),(.30,.01,.07),mat('spg',(.10,.10,.11),.5),.004));return satu(A,'sepiker')
@sekali
def pemanas(k):   # wadah prasmanan
    A=[box('wd',(0,0,.13),(.46,.32,.10),STN(),.015),box('wr',(0,0,.184),(.48,.34,.012),STN(),.005)]
    for a in(-1,1):A+=[cyl('kk',(a*.20,b*.13,.04),.008,.09,STN(),bev=0,N=10) for b in(-1,1)]
    rg=np.random.default_rng(k)
    if k==0:A+=[daging((rg.uniform(-.18,.18),rg.uniform(-.11,.11),.195+.03*rg.random()),.034,i) for i in range(26)]
    elif k==1:A.append(sph('ns',(0,0,.175),.16,NAS(),(1.25,.88,.62),noise=.10,seed=3))
    elif k==2:A+=[sph('sy',(rg.uniform(-.18,.18),rg.uniform(-.11,.11),.192+.02*rg.random()),.03,SYR() if i%3 else mat('wrt',(.85,.28,.02),.4),(1.3,.6,.4),noise=.4,seed=i) for i in range(30)]
    else:A+=[paha((rg.uniform(-.16,.14),rg.uniform(-.10,.10),.185+.02*(i%3)),1.2,i*1.3) for i in range(12)]
    return satu(A,'pemanas%d'%k)
@sekali
def tutupw():
    vs=[];fs=[]
    for i in range(15):
        a=pi*i/14
        for j,x in enumerate((-.235,-.225,.225,.235)):k=.94 if j in(0,3) else 1.;vs.append(V((x,-.165*cs(a)*k,.165*sn(a)*k)))
        if i:b=4*i;fs+=[(b-4+j,b-3+j,b+1+j,b+j) for j in range(3)]
    A=[ob('tt',vs,fs,STN())];A.append(cyl('gg',(0,-.14,.11),.01,.16,HTM(),rot=(0,pi/2,0)));return satu(A,'tutupw')
@sekali
def toples():
    k=mat('tpk',(.75,.85,.90),.05,coat=1);bsdf(k).inputs['Alpha'].default_value=.16;A=[bub('tp',[(0,0),(.12,0),(.125,.02),(.125,.26),(.10,.29)],k,None,40),cyl('tt',(0,0,.305),.105,.035,mat('ttm',(.72,.05,.04),.35,coat=.4),N=40)];rg=np.random.default_rng(3)
    for i in range(26):o=cyl('kp',(rg.uniform(-.07,.07),rg.uniform(-.07,.07),.03+.0085*i),.040,.007,KRPK(),N=16);o.rotation_euler=(rg.uniform(-.9,.9),rg.uniform(-.9,.9),0);A.append(o)
    return satu(A,'toples')
def lampug(x,y,z,k=0):   # lampu gantung kristal
    e=emp((x,y,z));g=EMS();c=mat('krst',(.92,.95,1),.02,coat=1);bsdf(c).inputs['Alpha'].default_value=.55;n=NS('bhl2',(1,.72,.38),11);cyl('kb',(0,0,.35),.006,.7,g,bev=0,N=8,par=e)
    for r,zz in((.20,0),(.13,-.12),(.07,-.22)):
        o=bub('cc',[(r+.008*cs(a*pi/3),.012*sn(a*pi/3)) for a in range(7)],g,e,36);o.location=(0,0,zz);N=int(r*110)
        for i in range(N):a=2*pi*i/N;sph('kr',(r*cs(a),r*sn(a),zz-.045),.010,c,(1,1,2.4),par=e)
    for i in range(6):a=i*pi/3;sph('bh',(.20*cs(a),.20*sn(a),.055),.022,n,(1,1,1.4),par=e)
    me=satu([e],'lampug');return inst(me)
def rumahgang(x0,x1,y,s,c,sd):   # rumah di belakang; muka menghadap y
    pass
def langit(*ys):   # langit biru + awan tipis
    m=NS('langit3',(.13,.36,.90),.95);T=m.node_tree;e=next(n for n in T.nodes if n.type=='EMISSION') if any(n.type=='EMISSION' for n in T.nodes) else bsdf(m)
    if not any(n.type=='TEX_NOISE' for n in T.nodes):
        g=T.nodes.new('ShaderNodeNewGeometry');p=T.nodes.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(.045,.045,.13);n=T.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.;n.inputs['Detail'].default_value=6;k=T.nodes.new('ShaderNodeValToRGB');k.color_ramp.elements[0].position=.47;k.color_ramp.elements[1].position=.68;k.color_ramp.elements[0].color=(.13,.36,.90,1);k.color_ramp.elements[1].color=(.92,.95,1,1)
        T.links.new(g.outputs['Position'],p.inputs[0]);T.links.new(p.outputs[0],n.inputs['Vector']);T.links.new(n.outputs[0],k.inputs[0]);T.links.new(k.outputs[0],e.inputs['Emission Color' if e.type=='BSDF_PRINCIPLED' else 'Color'])
    for y in ys:o=box('lgt',(0,y,45),(160,.02,150),m,0);o.visible_shadow=False
    for x in(-48,48):o=box('lgs',(x,-12,45),(.02,160,150),m,0);o.visible_shadow=False
def tenda(isi=1,luar=1):
    N1['full']=1;G={}
    tn=mat('tnk',(.30,.21,.14),.95,noise=.3,scale=2.2,bump=.8,bscale=45);box('tnk',(0,0,-.05),(XT*2+.6,YT*2+.4,.1),tn,0);kr=mat('krpt',(.42,.035,.045),.98,bump=.6,bscale=500,sheen=.6);box('krp',(0,-1.0,.004),(1.05,9.8,.010),kr,.003)
    A=[]
    for i in range(8):
        y0=-YT+i*1.5
        for s in(-1,1):A.append(plafon(y0,y0+1.5,KP() if i%2 else KR(),s))
    for i in range(9):   # rangka & selendang
        y=-YT+i*1.5
        for s in(-1,1):A.append(cyl('tg',(s*(XT-.03),y,ZT/2),.024,ZT,BSI(),bev=0,N=12));i%2==0 and A.append(juntai((0,y,ZB-.03),(s*XT,y,ZT-.02),.42,KP() if i%4 else KR(),.46))
        if i<8:
            for s in(-1,1):A.append(juntai((s*(XT-.09),y,ZT-.02),(s*(XT-.09),y+1.5,ZT-.02),.30,KR(),.42))
    for s in(-1,1):
        for i in range(4):A.append(kain((s*(XT-.02),-YT+3*i,ZT),(s*(XT-.02),-YT+3*i+3,ZT),(KP(),UG() if 0 else KR())[i%2],L=ZT,rapat=5.5))
    A.append(kain((-XT,YT,ZB),(XT,YT,ZB),KP(),L=ZB,rapat=5.));[A.append(kain((a,-YT,ZT+.3),(b,-YT,ZT+.3),KP(),L=ZT+.3,rapat=5.5)) for a,b in((-XT,-1.25),(1.25,XT))];A.append(kain((-1.25,-YT,ZB),(1.25,-YT,ZB),KP(),L=1.25,rapat=5.5))
    inst(satu(A,'tenda'));[lampug(0,y,ZB-.75) for y in(-3.,1.2)]
    if isi:pelaminan(G);prasmanan(G)
    A=[ob('gbl',[V((-XT,-YT+.02,2.45)),V((XT,-YT+.02,2.45)),V((XT,-YT+.02,ZT)),V((0,-YT+.02,ZB+.02)),V((-XT,-YT+.02,ZT))],[(0,1,2,3,4)],KP())];inst(satu(A,'gbl'))
    if not luar:light('AREA',(0,-2.6,3.0),(0,-2.6,0),120,3.2,(1,.90,.74));return G
    box('gg',(0,-26,-.05),(16.,39.6,.1),mat('aspg',(.23,.225,.215),.92,noise=.22,scale=2.4,bump=.7,bscale=60),0);kota(0);langit(-52);light('SUN',(4,-7,9),(0,0,0),3.4,col=(1,.91,.76))
    W_=(1,.90,.74);light('AREA',(0,-2.6,3.0),(0,-2.6,0),170,3.2,W_);light('AREA',(0,2.0,3.0),(0,2.2,0),150,3.2,W_);dunia((.95,.90,.84),.85);return G
def pelaminan(G):
    A=[box('pgg',(0,5.0,.14),(5.4,2.0,.28),KP(),.01),box('pgk',(0,5.0,.285),(5.4,2.0,.012),mat('krpt',(.42,.035,.045),.98,bump=.6,bscale=500,sheen=.6),0),box('tga',(0,3.80,.07),(1.6,.42,.14),mat('krpt',(.42,.035,.045),.98),.01)]
    A.append(kain((-2.7,5.86,3.05),(2.7,5.86,3.05),mat('kainpl',(.62,.40,.36),.9,sheen=.4),L=2.8,rapat=4.5));g=EMS()
    for x,r,h in((0,.95,2.75),(-1.75,.62,2.25),(1.75,.62,2.25)):   # gapura lengkung
        n=36;vs=[];fs=[];P=[]
        for i in range(n+1):
            a=pi*i/n;P.append(V((x-r*cs(a),5.72,.28+(h-.28-r)+r*sn(a))))
        P=[V((x-r,5.72,.28))]+P+[V((x+r,5.72,.28))]
        for q,w in enumerate(P):
            d=(P[min(len(P)-1,q+1)]-P[max(0,q-1)]).normalized();nn=V((0,1,0)).cross(d);vs+=[w+nn*.035+V((0,-.03,0)),w-nn*.035+V((0,-.03,0)),w-nn*.035+V((0,.03,0)),w+nn*.035+V((0,.03,0))]
            if q:b=4*q;fs+=[(b-4+k,b-4+(k+1)%4,b+(k+1)%4,b+k) for k in range(4)]
        A.append(ob('gp',vs,fs,g,None,False))
        vs=[P[0]+V((0,.05,0))]+[p+V((0,.05,0)) for p in P[1:]];A.append(ob('gpi',vs,[tuple(range(len(vs)))],mat('gpi%d'%(x==0),(.50,.27,.27) if x else (.58,.33,.31),.9,bump=.4,bscale=9),None,False))
    inst(satu(A,'pelaminan'));L=[]
    for x,z,r,n in((-.95,2.25,(.24,.14,.42),60),(.95,2.25,(.24,.14,.42),60),(0,2.78,(.60,.14,.16),70),(-1.75,2.25,(.42,.12,.15),44),(1.75,2.25,(.42,.12,.15),44),(-2.45,.62,(.24,.20,.34),50),(2.45,.62,(.24,.20,.34),50),(-1.05,.50,(.20,.16,.24),36),(1.05,.50,(.20,.16,.24),36)):L+=rangkai((x,5.62 if z>1 else 5.35,z),r,n,int(abs(x)*10+z*7),pal=WB2)
    inst(satu(L,'bungap'))
    p=mat('sfp',(.86,.80,.68),.85,bump=.4,bscale=14,sheen=.5);A=[box('dd',(0,5.42,.62),(1.42,.52,.16),p,.06),box('sd',(0,5.66,1.02),(1.42,.12,.74),p,.06)]   # kursi pengantin
    for s in(-1,1):A+=[box('ln',(s*.74,5.40,.76),(.12,.56,.40),p,.05),sph('ub',(s*.74,5.14,.96),.055,g),cyl('kk',(s*.66,5.20,.42),.025,.27,g)]
    A+=[bub('mh',[(.0,0),(.12,.02),(.05,.10),(.02,.20),(0,.22)],g)];A[-1].location=(0,5.66,1.38);G['sofa']=inst(satu(A,'sofa'))
    light('AREA',(0,2.9,2.7),(0,5.3,1.3),58,1.8,(1,.92,.80))
def prasmanan(G,x=3.70,y0=-2.6,y1=1.8):
    A=[box('mj',(x,(y0+y1)/2,.80),(.72,y1-y0,.04),KP(),.01)];A.append(kain((x-.36,y0,.81),(x-.36,y1,.81),KP(),L=.80,rapat=9,dalam=.018));A.append(kain((x-.36,y0,.81),(x+.36,y0,.81),KP(),L=.80,rapat=9,dalam=.018));inst(satu(A,'mejap'))
    for i in range(4):inst(pemanas((1,0,3,2)[i]),(x,y0+.45+.72*i,.82),pi/2);q=inst(tutupw(),(x+.17,y0+.45+.72*i,1.02),(0,0,pi/2));q.rotation_euler=(-1.15,0,pi/2)
    for i in range(2):inst(toples(),(x-.05+.20*i,y0+3.30+.10*i,.82),0)
    for i in range(14):inst(piringk(0) if 0 else pbersih(),(x-.12,y1-.25,.825+.011*i),0)
@sekali
def pbersih():return satu([piringm()],'pbersih')
def kursikan(P_,skip=()):[inst(kursih(),(x,y,0),r) for i,(x,y,r) in enumerate(P_) if i not in skip]
def got(x=2.55,y0=-34,y1=-6.6,w=.95,d=.62):   # got air abu-abu di pinggir gang
    sm=mat('smg',(.42,.41,.38),.95,noise=.22,scale=4,bump=.6,bscale=40);L=y1-y0;yc=(y0+y1)/2;[box('gt',(x+s*(w/2+.06),yc,-.28),(.12,L,.66),sm,.012) for s in(-1,1)];box('gtb',(x,yc,-d-.05),(w,L,.1),sm,0)
    a=mat('airgt',(.20,.205,.20),.09,noise=.18,scale=1.6,bump=.25,bscale=9,coat=1);n,k=16,int(L*5);vs=[V((x-w/2+w*i/n,y0+L*j/k,-.24)) for j in range(k+1) for i in range(n+1)];fs=[(q,q+1,q+n+2,q+n+1) for j in range(k) for i in range(n) for q in[j*(n+1)+i]];return ob('airgt',vs,fs,a)
def simpanan(nm,bikin):   # mesh statis besar: dibangun sekali, lalu dimuat dari berkas
    p=f'{RD}benda_{nm}.blend'
    if not os.path.exists(p):me=satu(bikin(),nm);bpy.data.libraries.write(p+'.tmp',{me},fake_user=True,compress=False);os.replace(p+'.tmp',p);return me
    with bpy.data.libraries.load(p,link=False) as(a_,b_):b_.meshes=[nm]
    return b_.meshes[0]
WRG=[]   # warga di luar, digerakkan dari km_
def kabel(p,q,sag,m,r=.012,n=14):
    p,q=V(p),V(q);vs=[];fs=[]
    for i in range(n+1):
        u=i/n;c=p.lerp(q,u)+V((0,0,-sag*4*u*(1-u)))
        for k in range(4):vs.append(c+V((r*cs(k*pi/2)*(abs((q-p).y)>abs((q-p).x)),r*cs(k*pi/2)*(abs((q-p).y)<=abs((q-p).x)),r*sn(k*pi/2))))
        if i:b=4*i;fs+=[(b-4+k,b-4+(k+1)%4,b+(k+1)%4,b+k) for k in range(4)]
    return ob('kbl',vs,fs,m)
def umbul(p,q,sag,n=22):   # bendera segitiga warna-warni melintang gang
    p,q=V(p),V(q);C=[(.75,.06,.06),(.92,.62,.05),(.05,.35,.65),(.10,.48,.18),(.90,.88,.82)];A=[kabel(p,q,sag,HTM(),.006)];d=(q-p).normalized()
    for i in range(n):
        u=(i+.5)/n;c=p.lerp(q,u)+V((0,0,-sag*4*u*(1-u)));A.append(ob('bd',[c-d*.10,c+d*.10,c+V((0,.03*sn(i*2.),-.26))],[(0,1,2)],mat('ubl%d'%(i%5),C[i%5],.8)))
    return A
def pohonk(x,y,h,r,sd):   # pohon utuh: batang + beberapa gumpal daun
    rg=np.random.default_rng(sd);A=[cyl('bt',(x,y,h*.38),.13,h*.78,mat('btg',(.15,.085,.045),.95,noise=.3,scale=9,bump=.8,bscale=20),r2=.07,bev=0,N=10)];dn=mat('daunk%d'%(sd%3),((.05,.17,.03),(.09,.22,.035),(.035,.13,.045))[sd%3],.85,noise=.5,scale=9,bump=.9,bscale=16)
    for i in range(6):a=i*2.4+sd;q=0 if i==0 else r*.62;A.append(sph('dk',(x+q*cs(a),y+q*sn(a),h*.86+rg.uniform(-.25,.35)*r),r*rg.uniform(.55,.8),dn,(1,1,.85),noise=.55,seed=sd*7+i))
    return A
def rumahk(s,yc,L,sd,lt,cat,toko=None,xf=3.75):   # rumah warga; s=-1 kiri, 1 kanan; muka ke gang
    w=mat('rk%d'%sd,cat,.95,noise=.10,scale=2,bump=.4,bscale=25);pu=mat('kusenp',(.80,.78,.72),.5);jn=mat('jnd',(.05,.08,.11),.1,coat=1);pn=mat('pntr%d'%(sd%3),((.26,.11,.05),(.10,.22,.30),(.30,.20,.09))[sd%3],.5,coat=.3);gt=mat('gtk%d'%(sd%2),((.40,.12,.05),(.24,.09,.06))[sd%2],.85,noise=.25,scale=6,bump=.7,bscale=9);kr=mat('kkr%d'%(sd%2),((.30,.19,.13),(.20,.24,.25))[sd%2],.6);bs=mat('besih',(.05,.05,.055),.4)
    f=s*xf;D=3.6;X=f+s*D/2;H=2.95*lt;A=[box('rm',(X,yc,H/2),(D,L-.16,H),w,0),box('kk',(f-s*.03,yc,.32),(.08,L-.16,.64),kr,0)];o=lambda y,z,a,b,m,dx=.03,t=.07:A.append(box('q',(f-s*dx,y,z),(t,a,b),m,.006))
    for k in range(lt):
        z=2.95*k
        if k==0:
            if toko:o(yc,1.22,L*.66,2.1,mat('dalamt',(.13,.10,.07),.8));[o(yc-L*.30+L*.6*i/7,.55+.52*j,.20,.26,mat('dgg%d'%((i*3+j+sd)%6),((.70,.08,.05),(.05,.30,.60),(.88,.62,.05),(.08,.42,.16),(.85,.82,.75),(.75,.32,.05))[(i*3+j+sd)%6],.45),.09,.12) for i in range(8) for j in range(3)]
            else:o(yc+L*.22,1.06,.88,2.10,pn,.05);o(yc+L*.22,1.09,1.02,2.22,pu)
        for y in((yc-L*.20,) if k==0 else (yc-L*.22,yc+L*.22)):
            if k==0 and toko:continue
            o(y,z+1.60,1.34,1.22,pu);o(y,z+1.60,1.18,1.06,jn,.05);o(y,z+1.60,.05,1.06,pu,.065);o(y,z+1.60,1.18,.05,pu,.065)
            if k==0:[o(y-.5+.2*i,z+1.60,.018,1.1,bs,.10,.018) for i in range(6)]
        if k:   # balkon + jemuran
            A.append(box('bl',(f-s*.45,yc,z+.02),(.95,L-.3,.12),pu,.01));A.append(box('blr',(f-s*.90,yc,z+.92),(.05,L-.3,.05),bs,0));[A.append(box('blj',(f-s*.90,yc-(L-.34)/2+(L-.34)*i/16,z+.48),(.022,.022,.86),bs,0)) for i in range(17)]
            for i in range(4):A.append(box('jm',(f-s*.93,yc-L*.28+i*.42,z+.66),(.02,.34,.52),mat('jm%d'%((i+sd)%5),((.62,.10,.12),(.85,.82,.74),(.10,.28,.52),(.80,.55,.10),(.30,.46,.32))[(i+sd)%5],.9),.004))
    if sd%2:   # atap datar + toren air
        A.append(box('dk',(X,yc,H+.10),(D+.5,L,.22),pu,.01));A.append(cyl('tr',(X-s*.6,yc+L*.2,H+.95),.46,1.15,mat('toren',(.85,.33,.04),.5),N=28,bev=.05));A.append(cyl('trk',(X-s*.6,yc+L*.2,H+.3),.40,.3,bs,bev=0,N=8))
    else:
        for e_ in(-1,1):A.append(box('at',(X+e_*(D/4+.12),yc,H+.52),(D/2+.62,L+.1,.09),gt,0,rot=(0,e_*.42,0)))
        A.append(ob('gvl',[V((X+a*D/2,yc+b*(L/2-.09),H)) for b in(-1,1) for a in(-1,1)]+[V((X,yc+b*(L/2-.09),H+.80)) for b in(-1,1)],[(0,1,4),(2,3,5)],w))
    if toko:
        c1,c2=((.72,.07,.05),(.05,.30,.55),(.08,.42,.20))[sd%3],(.92,.90,.84);n=int(L/.34);A+=[box('tnd',(f-s*.62,yc-(L-.2)/2+(L-.2)*(i+.5)/n,2.42),(1.35,(L-.2)/n,.03),mat('tn%d%d'%(sd%3,i%2),c1 if i%2 else c2,.8),0,rot=(0,s*.26,0)) for i in range(n)]
        A.append(box('pp',(f-s*.10,yc,2.86),(.10,L*.78,.48),mat('ppn%d'%(sd%3),c1,.5,coat=.3),.01));A.append(teks(toko,(f-s*.165,yc,2.78),.24,mat('ppt',(.95,.93,.86),.5),(pi/2,0,-s*pi/2)))
    else:   # pagar
        A.append(box('pg',(f-s*.34,yc-L*.16,.36),(.09,L*.52,.72),kr,.01));A.append(pot(f-s*.30,yc+L*.42,sd,1.2))
    return A
def gerobak(x,y,rz):   # gerobak bakso di pinggir jalan
    e=emp((x,y,0),rz);b=mat('grb',(.06,.30,.52),.5,coat=.3);k=mat('grk',(.75,.85,.90),.05,coat=1);bsdf(k).inputs['Alpha'].default_value=.25;w=mat('ppt',(.95,.93,.86),.5);box('b',(0,0,.62),(1.15,.55,.62),b,.015,par=e);box('m',(0,0,.95),(1.25,.62,.04),w,.006,par=e);box('kc',(-.25,0,1.24),(.62,.48,.54),k,.005,par=e);box('at',(0,0,1.92),(1.5,.90,.05),mat('gra',(.72,.07,.05),.6),.01,par=e);[box('t',(a*.58,c*.26,1.43),(.03,.03,.95),w,0,par=e) for a in(-1,1) for c in(-1,1)];cyl('pn',(.34,0,1.06),.17,.22,STN(),par=e);[cyl('rd',(a*.35,-.27,.24),.24,.05,HTM(),rot=(pi/2,0,0),par=e) for a in(-1,1)];o=teks('BAKSO',(0,-.29,.60),.22,w);o.parent=e;return [e]
def kotaA():
    C=[(.72,.50,.30),(.38,.58,.56),(.74,.42,.32),(.60,.65,.44),(.82,.74,.56),(.56,.48,.66),(.80,.62,.36)];TK={(-1,1):'WARUNG BU TINI',(1,2):'PANGKAS RAMBUT',(-1,4):'TOKO SEMBAKO',(1,5):'LAUNDRY KILAT',(1,0):'WARUNG KOPI'};A=[];k=0
    for s in(-1,1):
        y=-6.9 if s<0 else -7.3
        for i in range(7):
            L=4.3+.5*((i*3+(s>0))%3);A+=rumahk(s,y-L/2,L,i*2+(s>0),1+((i+(s>0))%3==1)+((i*2+(s>0))%7==4),C[(i*2+(s>0)*3)%7],TK.get((s,i)),3.75 if s<0 else 4.55);y-=L+(.9 if i%2 else .15)
    for i,(x,y,h,r_) in enumerate(((-4.4,-15.9,4.6,1.25),(5.6,-16.6,5.0,1.35),(-4.5,-25.8,5.2,1.4),(3.65,-12.3,3.2,.75),(5.2,-27.,5.2,1.4),(-2.6,-44,5.5,1.9),(2.8,-46,6.,2.1),(.2,-47,5.,1.8))):A+=pohonk(x,y,h,r_,i)
    gd=mat('gdg',(.50,.56,.62),.8);gj=mat('gdj',(.20,.30,.40),.25,coat=.6)
    def gedung(x,y,a,h,n):
        A.append(box('gd',(x,y,h/2),(a,3.,h),gd,0));sg=-1 if y>0 else 1
        for q in range(int(h/1.3)):A.append(box('gj',(x,y+sg*1.51,.9+1.3*q),(a*.86,.04,.62),gj,0))
    for x,y,a,h in((-9,-49,5,13),(-3.6,-50,4,9),(1.6,-50.2,4.5,15),(7.5,-49,5,11)):gedung(x,y,a,h,0)
    tk=mat('tlk',(.40,.38,.35),.9);TI=[(-3.05,-9.4),(-3.05,-19.2),(-3.05,-29.)]
    for x,y in TI:A+=[cyl('tl',(x,y,3.2),.085,6.4,tk,bev=0,N=12),box('tla',(x,y,5.9),(1.1,.09,.09),tk,0),cyl('trf',(x+.2,y,5.2),.17,.5,mat('abu2',(.35,.36,.38),.5),N=16)]
    for (a,b),(c,e) in zip([(-3.05,2.)]+TI,TI+[(-3.05,-40.)]):A+=[kabel((a+q,b,5.96),(c+q,e,5.96),.35,HTM()) for q in(-.45,0,.45)]
    for y,z in((-11.2,4.3),(-15.6,4.5),(-21.5,4.6)):A+=umbul((-3.7,y,z),(4.5,y-.5,z+.1),.5)
    return A
def kotaB():
    C=[(.72,.50,.30),(.38,.58,.56),(.74,.42,.32),(.60,.65,.44),(.82,.74,.56),(.56,.48,.66),(.80,.62,.36)]
    A=[]
    gd=mat('gdg',(.50,.56,.62),.8);gj=mat('gdj',(.20,.30,.40),.25,coat=.6)
    def gedung(x,y,a,h,n):
        A.append(box('gd',(x,y,h/2),(a,3.,h),gd,0));sg=-1 if y>0 else 1
        for q in range(int(h/1.3)):A.append(box('gj',(x,y+sg*1.51,.9+1.3*q),(a*.86,.04,.62),gj,0))
    B=[]   # di belakang tenda juga ada rumah, pohon, gedung
    for s in(-1,1):
        for i in range(3):B+=rumahk(s,9.-i*6.2,5.6,20+i*2+(s>0),(2,3,2)[(i+(s>0))%3],C[(i*2+(s>0)+2)%7],None,5.6)
    for i,(x,y,h,r_) in enumerate(((-4.9,1.5,6.2,1.5),(5.0,-1.,6.4,1.5),(-2.8,10,6.8,1.8),(2.4,11,7.2,1.9),(0,14,6.5,2.))):B+=pohonk(x,y,h,r_,i+11)
    A=B
    for x,y,a,h in((-8.5,21,5,15),(-3,22,4,11),(2.6,21.5,4.6,17),(8.4,21,5,12)):gedung(x,y,a,h,0)
    return B
def kota(depan):   # pinggiran kota: rumah warga, warung, pohon, tiang listrik, gedung di kejauhan
    box('ggl',(0,-14,-.17),(60,90,.1),mat('tnhg',(.20,.21,.13),.95,noise=.4,scale=2),0)
    inst(simpanan('kota',kotaA));inst(satu(gerobak(-3.33,-13.4,pi/2),'gerobak'))
    for x,y,rz in((-3.15,-11.3,.35),(-3.12,-23.6,-.2)):motor((x,y,0),rz,False)
    if depan:
        inst(simpanan('kota2',kotaB))
        # papan bunga ucapan
        e=emp((-2.92,-8.35,0),.95);box('pb',(0,.03,1.15),(1.45,.05,1.0),mat('pbg',(.62,.05,.14),.7),.01,par=e);[box('pk',(a*.6,.10,.60),(.04,.04,1.2),WOOD(),0,par=e) for a in(-1,1)];w=mat('ppt',(.95,.93,.86),.5)
        for tx,z,sz in(('SELAMAT &',1.38,.15),('SUKSES',1.18,.19),('dari: Warga RT 05',.93,.10)):o=teks(tx,(0,-.005,z),sz,w);o.parent=e
        L=rangkai((0,0,1.66),(.72,.06,.08),46,3,s=1.3)+rangkai((0,0,.66),(.72,.06,.07),40,4,s=1.3);[setattr(o,'parent',e) for o in L];inst(satu([e],'papanb'))
    for i,(n,x,y,rz,p,k) in enumerate(((('tm3',-2.75,-10.2,1.1,'diri',0),('tw2',-2.45,-14.3,-2.0,'piring',0),('lat2',-2.35,-12.6,-.9,'piring',0),('tw0',1.55,-9.3,-1.2,'diri',0),('lat1',1.60,-11.6,-1.4,'duduk',1),('tm0',1.60,-12.6,-1.7,'duduk',1),('tw4',3.55,-14.3,-1.0,'diri',0),('tm2',3.70,-18.7,-1.9,'diri',0),('lat0',3.60,-16.0,-1.4,'diri',0),('tw3',-2.95,-20.6,1.2,'diri',0),('tm3',-2.55,-21.5,2.0,'diri',0),('tw1',-2.9,-25.,1.,'diri',0),('lat2',1.5,-24.5,-1.3,'diri',0),('tm0',-.9,-30.,.3,'diri',0),('tw4',.6,-32.,-.2,'diri',0),('lat0',-1.9,-34.,.2,'diri',0)) if depan or 1 else ())):
        if shot[0] in'HJ' and x<3 and y>-26 and x>-2.6 or shot in('B0',) and y>-10 or shot[0]=='A' and -21<y<-13 and x<3:continue
        if shot in('J4','J5') and x>3 and y>-17:continue
        if k:inst(kursih(),(x,y,0),rz)
        WRG.append(Latar(n,x,y,rz,(p,)))
def gang(depan=1,rumah_=1):   # gang di depan tenda, tenda di utara; lihat dari luar
    N1['full']=1;G=tenda(1,0) if depan else {};as_=mat('aspg',(.23,.225,.215),.92,noise=.22,scale=2.4,bump=.7,bscale=60);box('gg',(-1.97,-26,-.05),(8.,40,.1),as_,0);box('gg2',(5.6,-26,-.05),(5.,40,.1),mat('rmpg',(.16,.24,.08),.95,noise=.5,scale=6,bump=1.,bscale=90),0);G['air']=got()
    if depan:gerbang(G)
    if rumah_:kota(1)
    langit(26,-52)
    light('SUN',(4,-7,9),(0,0,0),3.4,col=(1,.91,.76));dunia((.62,.78,1),.65);return G
def gerbang(G,y=-6.5):   # gapura kain putih penuh bunga + pigura foto
    A=[];wd=2.5;p=KP();vs=[];fs=[]
    A+=[kain((s*1.05,y,2.75),(s*1.72,y,2.75),p,L=2.75,rapat=8) for s in(-1,1)]+[kain((s*1.05,y,2.75),(s*1.05,y+.7,2.75),p,L=2.75,rapat=8) for s in(-1,1)]+[kain((s*1.75,y,2.75),(s*1.75,y+.6,2.75),p,L=2.75,rapat=8) for s in(-1,1)]
    A.append(kain((-1.75,y,3.5),(1.75,y,3.5),p,L=.95,rapat=7));[A.append(juntai((a,y-.10,3.42),(b,y-.10,3.42),.55,q,.55)) for a,b,q in((-1.72,0,KP()),(0,1.72,KP()),(-1.0,1.0,KR()))]
    for s in(-1,1):   # tirai dibuka ke samping
        vs=[];fs=[]
        for j in range(22):
            v=j/21;z=2.55-2.45*v;w=.95*(1-ez(v/.62))+.12+.18*max(0,v-.62)
            for i in range(30):u=i/29;vs.append(V((s*(1.05-w*u),y+.16+.035*sn(u*46+v*2),z)))
            if j:fs+=[((j-1)*30+i,(j-1)*30+i+1,j*30+i+1,j*30+i) for i in range(29)]
        A.append(ob('trb',vs,fs,p))
    inst(satu(A,'gerbang'));L=[]
    for x,z,r,n,sd in((-1.42,2.35,(.40,.20,.55),95,1),(1.42,2.35,(.40,.20,.55),95,2),(-.55,2.78,(.55,.16,.18),60,3),(.65,2.78,(.50,.16,.18),60,4),(-1.45,.75,(.32,.22,.60),80,5),(1.45,.75,(.32,.22,.60),80,6)):L+=rangkai((x,y-.10,z),r,n,sd,s=1.7)
    inst(satu(L,'bungag'))
    B=[kain((-XT-.05,-6.05,3.3),(-1.7,-6.05,3.3),p,L=3.3,rapat=5.),kain((1.7,-6.05,3.3),(XT+.05,-6.05,3.3),p,L=3.3,rapat=5.)]   # sisi luar tenda
    for s in(-1,1):B.append(ob('atl',[V((0,-6.3,ZB+.12)),V((s*(XT+.25),-6.3,ZT+.12)),V((s*(XT+.25),6.2,ZT+.12)),V((0,6.2,ZB+.12))],[(0,1,2,3)],mat('trpl',(.05,.16,.40),.55,noise=.1,scale=3,bump=.4,bscale=8,coat=.2)));B.append(kain((s*(XT+.06),-6,2.8),(s*(XT+.06),6,2.8),p,L=2.8,rapat=4))
    B.append(ob('sgt',[V((-XT-.1,-6.08,ZT+.1)),V((XT+.1,-6.08,ZT+.1)),V((0,-6.08,ZB+.12))],[(0,1,2)],p));inst(satu(B,'luart'))
    e=emp((-2.35,-7.0,0),.18);w=WHITE();[box('kk',(s*.24,-.10,.62),(.04,.03,1.28),w,.004,rot=(-.14,0,0),par=e) for s in(-1,1)];box('kk',(0,.24,.60),(.04,.03,1.25),w,.004,rot=(.22,0,0),par=e);box('kk',(0,-.13,.52),(.62,.05,.03),w,.004,par=e);q=emp((0,-.10,.96));q.parent=e;q.rotation_euler=(-.14,0,0);bingkaifoto(q,.52,.72,RD+'foto_nikah.png');G['pigura']=e
    return G
def mejatamu(x,y,rz=0):   # meja buku tamu + kotak amplop
    e=emp((x,y,0),rz);box('mj',(0,0,.74),(1.1,.5,.04),KP(),.008,par=e);o=[kain((-.55,-.25,.75),(.55,-.25,.75),KP(),L=.74,rapat=9,dalam=.016),kain((-.55,-.25,.75),(-.55,.25,.75),KP(),L=.74,rapat=9,dalam=.016),kain((.55,-.25,.75),(.55,.25,.75),KP(),L=.74,rapat=9,dalam=.016)];[setattr(q,'parent',e) for q in o]
    box('bt',(-.12,-.03,.775),(.34,.25,.02),mat('btm',(.90,.88,.82),.7),.003,par=e);cyl('pl',(.02,-.06,.792),.004,.14,HTM(),rot=(pi/2,0,.5),par=e,N=10);k=mat('ktk',(.62,.05,.09),.4,coat=.4);box('ktk',(.34,.02,.88),(.24,.24,.24),k,.012,par=e);box('ktl',(.34,.02,1.002),(.12,.014,.004),HTM(),0,par=e);box('ktp',(.34,.02,.88),(.26,.035,.245),EMS(),.004,par=e);return e
# ---------- tamu latar: dipanggang sekali ke tamu.blend, lalu digandakan ----------
TB_='tamu.blend'
def rokikut(h):   # rok panjang mengikuti langkah: tepi bawah didorong kaki
    for o in h.o.children:
        if o.name.startswith(h.name) and 'rok' in o.name:
            me=o.data
            if not hasattr(h,'rk0'):h.rk0=np.array([v.co[:] for v in me.vertices])
            Q=h.rk0.copy();z0,z1=Q[:,2].min(),h.H['upperleg01.L'].z-.10;K=[(h.pm['foot'+q]@h.rest['foot'+q].inverted()@V((h.H['foot'+q].x,h.H['foot'+q].y-.03,h.H['foot'+q].z))) for q in('.L','.R')];L=[(h.pm['lowerleg01'+q].translation) for q in('.L','.R')];r0=h.pm['root'].translation-h.rest['root'].translation
            for i,p in enumerate(Q):
                u=min(1,max(0,(z1-p[2])/(z1-z0)));w=ez(u*1.15);F=min(min(k.y for k in K),min(k.y for k in L)*1.0)-.10;B_=max(max(k.y for k in K),max(k.y for k in L))+.10;dy=0
                if p[1]<h.H['spine05'].y:dy=min(0,F-p[1])*w*min(1,(h.H['spine05'].y-p[1])/.10)
                else:dy=max(0,B_-p[1])*w*min(1,(p[1]-h.H['spine05'].y)/.10)
                p[1]+=dy;p[2]+=.10*abs(dy)
            me.vertices.foreach_set('co',Q.ravel());me.update()
def lariw(h,w,**k):   # lari ibu-ibu: langkah pendek cepat
    lari2(h,w,.50,**k);rokikut(h)
def panggang(nama_):   # simpan mesh pose-pose satu tamu
    h=globals()[nama_]();pr=nama_ in PRM;pr or sepatu_(h);fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;R_=[]
    for o in h.o.children:
        for d in o.modifiers:
            if d.type=='SUBSURF' and 'baju' not in o.name:d.levels=d.render_levels=0
    def smp(n):R_.append(satu([h.o],f'{nama_}_{n}',1))
    ANG=lambda x=.22,z=.50:{'hand.R':((-x,-.06,h.top+z-.22),(-1,.2,-.4),(-.05,-.1,1),(0,-1,0)),'curl.R':.08}
    for w in range(8):a=2*pi*w/8;(lariw if pr else lari2)(h,a,**dict(jaw=.55,naik=1.2,cemas=1.2,lid=-.5));smp(f'lari{w}')
    G_={'hand.L':((.15,-.40,.97),(1,.3,-.6),(-.3,-1,.1),(0,0,1)),'hand.R':((-.15,-.40,.97),(-1,.3,-.6),(.3,-1,.1),(0,0,1)),'curl.L':.3,'curl.R':.3}
    for w in range(8):a=2*pi*w/8;(lariw if pr else lari2)(h,a,**dict(jaw=.55,naik=1.2,cemas=1.2,lid=-.5,**G_));smp(f'bawa{w}')
    pr and rokikut_awal(h)
    for n,k in(('diri',dict(senyum=.7,naik=.3)),('angkat',dict(senyum=-.2,naik=1.1,cemas=1.2,jaw=.12,**ANG())),('piring',dict(head=(.12,0,.1),jaw=.15,**{'hand.L':((.10,-.30,1.10),(1,.35,-.6),(-.6,-.8,.1),(0,.1,1)),'curl.L':.3})),('nangis',dict(cemas=1.4,naik=.7,lid=.7,senyum=-1.1,jaw=.35,head=(-.08,.1,0)))):diri(h,**k);smp(n)
    d=duduk(h,-.40)
    if pr:rokduduk(h,bsdf(bpy.data.materials[h.name+'_rok2']).inputs['Base Color'].default_value[:3],.462,-.42)
    ND=h.H['neck01'].z+d['root'][0][2]
    P0={'hand.L':((.11,-.33,.86),(1,.35,-.5),(-.5,-1,0),(0,0,1)),'curl.L':.3,'hand.R':((-.13,-.33,.74),(-1,.35,-.5),(.3,-1,-.2),(0,0,-1)),'curl.R':.35}
    for n,k in(('duduk',dict(head=(.08,0,0),senyum=.5)),('dudukL',dict(neck=(0,0,.35),head=(0,0,.45),naik=1.,jaw=.12,lid=-.3)),('dudukR',dict(neck=(0,0,-.35),head=(0,0,-.45),naik=1.,jaw=.12,lid=-.3)),('dudukA',dict(naik=1.1,cemas=1.2,jaw=.1,senyum=-.2,**ANG(.22,.26))),('dudukN',dict(cemas=1.4,naik=.7,lid=.7,senyum=-1.1,jaw=.40,head=(-.05,.12,0),**{'hand.R':((-.07,-.13,ND+.06),(-1,.2,-.5),(.3,.2,1),(.2,1,0)),'curl.R':.6})),('dudukM',dict(head=(.20,0,0),jaw=.30,**{'hand.R':((-.05,-.22,ND-.03),(-1,.3,-.6),(.5,.1,.9),(.2,.9,.1)),'curl.R':.7}))):
        b=dict(d);b.update(P0);b.update(k);diri(h,**b);smp(n)
    p=f'{RD}tamu_{nama_}.blend';bpy.data.libraries.write(p,set(R_),fake_user=True,compress=False);print('LOG',nama_,len(R_),sum(len(m.vertices) for m in R_),os.path.getsize(p)//1000000,'MB')
def rokikut_awal(h):
    for o in h.o.children:
        if o.name.startswith(h.name) and 'rok' in o.name:o.data.vertices.foreach_set('co',h.rk0.ravel());o.data.update()
PRM=('tw0','tw1','tw2','tw3','tw4');PRA=('tm0','tm2','tm3','lat0','lat1','lat2')
lat0=lambda:pria('lat0',[('head/head-oval',.5),('nose/nose-volume-incr',.2)],.05,.05,(.64,.47,.36),'short04',(1.35,.45,.35),wr=(.2,.17,.15))
lat1=lambda:pria('lat1',[('head/head-round',.7),('head/head-fat-incr',.5)],.7,.55,(.58,.43,.33),'short02',(.45,.60,1.3),peci=1,kumis=1)
lat2=lambda:pria('lat2',[('head/head-square',.4),('chin/chin-prominent-incr',.2)],.2,.3,(.70,.52,.41),'short01',(.55,.95,.90),wr=(.2,.17,.15))
_TM={}
def muat(n,poses):   # ambil mesh dari berkas
    B_=[f'{n}_{p}' for p in poses if f'{n}_{p}' not in _TM]
    if B_:
        with bpy.data.libraries.load(f'{RD}tamu_{n}.blend',link=False) as(a_,b_):b_.meshes=[q for q in B_ if q in a_.meshes]
        for q,m in zip(B_,b_.meshes):_TM[q]=m
    return [_TM[f'{n}_{p}'] for p in poses]
class Latar:   # satu tamu latar; pose diganti dengan menukar mesh
    def __init__(s,n,x,y,r=0,poses=('duduk',),sk=1.):s.n=n;s.M=dict(zip(poses,muat(n,poses)));s.o=inst(s.M[poses[0]],(x,y,0),r,sk);s.b=(x,y,r);s.ph=R.random()*7;s.L=[]
    def pose(s,p):s.o.data=s.M[p]
    def goyang(s,t,k=1.):x,y,r=s.b;s.o.rotation_euler=(.012*k*sn(t*2.1+s.ph),.014*k*sn(t*1.7+s.ph*2),r+.03*k*sn(t*.9+s.ph))
    def lompat(s,t,k):s.o.location.z=k*abs(sn(t*11+s.ph))
SMW=PRM+PRA
def penonton(P_,poses,mulai_=0):return [Latar(SMW[(i*4+mulai_+(i//len(SMW)))%len(SMW)],x,y,r,poses) for i,(x,y,r) in enumerate(P_)]
