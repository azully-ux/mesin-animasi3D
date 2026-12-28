"""Pembantu adegan: panggung siap pakai, gerak tokoh, benda pegangan"""
DU=WK.get('lama',{}).get(shot,2.);q_=lambda ta:ta+sum(d for a,d in WK['JD'] if ta>=a)-WK['mul'][shot]   # waktu rekaman -> waktu dalam potongan
kj=lambda h:h.H['neck01'].z/1.35
lp=lambda a,b,u:a+(b-a)*u
def kk_(h,p):return tuple(V(p)*kj(h))
def tg(h,L=None,R=None,cl=.3,cr=.3,kl=(1,.3,-.6)):   # tangan: (posisi,arah jari,telapak)
    d={}
    if L:d['hand.L']=(kk_(h,L[0]),L[3] if len(L)>3 else kl,L[1],L[2]);d['curl.L']=cl
    if R:d['hand.R']=(kk_(h,R[0]),R[3] if len(R)>3 else (-kl[0],kl[1],kl[2]),R[1],R[2]);d['curl.R']=cr
    return d
def kaki(h,L,R,eL=(0,0,0),eR=(0,0,0)):fz=h.H['foot.L'].z;k=kj(h);return {'foot.L':((L[0]*k,L[1]*k,fz+L[2]*k),(L[0]*1.2+.02,-1,.1),eL),'foot.R':((R[0]*k,R[1]*k,fz+R[2]*k),(R[0]*1.2-.02,-1,.1),eR)}
def taruh_(h,x,y,rz=0,z=0):h.o.location=(x,y,z+getattr(h,'sol',0)*h.o.scale.x);h.o.rotation_euler=(0,0,rz)
def jalan_(h,w,am=.24,**kw):   # langkah riang
    s=sn(w);b=dict(root=((0,0,-.02+.03*abs(cs(w))),(.03,.04*s,0)),spine=(.02,0,-.12*s),neck=(0,0,.06*s),head=(0,.08*s,.05*s),senyum=.9,naik=.5,jaw=.15);b.update(jl(h,w,am*kj(h),tinggi=.12));b.update(tg(h,((.27,-.10-.22*s,.86),(0,-.5*s-.1,-1),(-1,0,0)),((-.27,-.10+.22*s,.86),(0,.5*s-.1,-1),(1,0,0)),.45,.45));b.update(kw);diri(h,**b)
def aksi(h,n,t,f=0.,**kw):
    s=sn(t*9+f);c=cs(t*9+f);k=dict(naik=.5,senyum=.7,jaw=.1,lid=kedip(f+1,t) if n[:6]!='patung' else -.35)
    if n=='jalan':return jalan_(h,t*8+f,**kw)
    if n=='dadah':k.update(root=((0,0,.03*abs(s)),(0,.03*s,0)),spine=(-.04,0,.08*s),head=(-.05,.10*s,0),jaw=.45+.3*abs(c),senyum=1.,**tg(h,((.34+.08*s,-.10,1.76),(.35*s,-.1,1),(0,-1,0)),((-.34+.08*s,-.10,1.76),(.35*s,-.1,1),(0,-1,0)),.1,.1))
    elif n=='sorak':j=abs(sn(t*7+f));k.update(root=((0,0,.20*j),(0,0,.1*s)),spine=(-.08,0,.1*s),head=(-.15,.08*s,0),jaw=.8,senyum=.6,naik=1.2,lid=.25,**tg(h,((.33,-.12,1.62+.18*j),(.2,-.1,1),(-.5,-.6,0)),((-.33,-.12,1.62+.18*j),(-.2,-.1,1),(.5,-.6,0)),.9,.9),**kaki(h,(.13,0,.20*j),(-.13,0,.20*j),(.7*j,0,0),(.7*j,0,0)))
    elif n=='joget':k.update(root=((.07*s,0,-.06+.04*abs(c)),(0,.10*s,.15*s)),spine=(0,-.12*s,.15*s),head=(0,.16*s,.1*c),jaw=.45,senyum=1.,naik=.9,**tg(h,((.32,-.26,1.25+.28*max(0,s)),(-.1,-.4,1),(-.7,-.6,0)),((-.32,-.26,1.25+.28*max(0,-s)),(.1,-.4,1),(.7,-.6,0)),.7,.7),**kaki(h,(.16,0,.10*max(0,s)),(-.16,0,.10*max(0,-s))))
    elif n[:6]=='patung':
        i=int(n[6:]);e=.004*sn(t*40+f);P_=[dict(spine=(.05,0,.5),head=(-.1,.15,-.6),jaw=.7,senyum=.2,**tg(h,((.42,-.32,1.42),(.5,-.6,.5),(0,-.4,-1)),((-.36,.10,.98),(-.6,.2,-.6),(0,0,-1)),.15,.2),**kaki(h,(.12,-.02,0),(-.16,.32,.42),(0,0,0),(1.0,0,0))),
            dict(spine=(-.12,.18,0),head=(-.1,.25,.2),jaw=.12,senyum=.9,**tg(h,((.40,-.02,1.68),(.3,-.1,1),(0,-1,0)),((-.20,-.02,.98),(.7,-.4,-.4),(0,.6,-.4)),.1,.6),**kaki(h,(.16,-.05,0),(-.13,.05,0))),
            dict(spine=(.45,0,0),neck=(-.2,0,0),head=(-.25,0,.3),jaw=.9,naik=1.4,**tg(h,((.30,-.52,1.02),(.2,-1,.2),(-.4,0,-1)),((-.30,-.52,1.10),(-.2,-1,.3),(.4,0,-1)),.2,.2),**kaki(h,(.12,-.22,0),(-.12,.26,.02),(0,0,0),(.5,0,0))),
            dict(spine=(0,-.22,.2),head=(0,-.3,.1),jaw=.05,senyum=-.3,naik=1.2,**tg(h,((.16,-.28,1.40),(-.5,-.1,.9),(-.7,.6,0)),((-.44,-.05,1.35),(-1,-.1,.2),(0,-.3,-1)),.2,.1),**kaki(h,(.10,0,0),(-.30,-.10,.28),(0,0,0),(-.3,0,-.4))),
            dict(spine=(-.15,0,-.2),head=(-.35,0,.2),jaw=.6,naik=1.,**tg(h,((.10,-.36,1.45),(-.2,-.3,1),(-.6,.6,0)),((-.12,-.34,1.18),(.6,-.5,.5),(.4,.7,0)),.6,.6),**kaki(h,(.13,-.12,0),(-.12,.14,0)))][i%5];P_['root']=((e,0,-.02),(0,0,0));k.update(P_)
    elif n=='takut':g=.012*sn(t*50+f);k.update(root=((g,0,-.10),(.05,0,0)),spine=(.18,0,g),neck=(-.1,0,0),head=(-.12+g,0,.12*sn(t*2+f)),jaw=.35+.12*s,senyum=-.5,naik=1.,cemas=1.4,lid=-.6,melotot=1.06,**tg(h,((.155,-.17,1.19),(.05,-.12,1),(-1,.25,0)),((-.155,-.17,1.19),(-.05,-.12,1),(1,.25,0)),.5,.5),**kaki(h,(.09,-.05,0),(-.09,.03,0),(0,0,-.2),(0,0,.2)))
    elif n=='atas':k.update(spine=(-.10,0,0),neck=(-.22,0,0),head=(-.45,.05*sn(t+f),.1*sn(t*1.3+f)),jaw=.45,senyum=0,naik=1.2,cemas=.7,lid=-.4,melotot=1.05,look=(0,.1),**tg(h,((.24,-.20,1.05),(0,-.6,.5),(0,0,-1)),None,.2))
    elif n=='lega':u=ez(t/.5);k.update(spine=(.22*u,0,0),head=(.12*u,.05*s,0),jaw=.5*(1-u)+.15,senyum=.9,naik=.3,lid=.7*u,**tg(h,((.13,-.21,1.18),(-.9,-.3,.1),(0,1,-.2)),None,.2))
    elif n=='idung':k.update(spine=(.05,0,.04*s),head=(-.08,.05*s,.05*s),jaw=.02,senyum=-.8,cemas=1.2,naik=.3,lid=.62,**tg(h,((.060,-.275,1.325),(-.35,.15,.95),(-.7,.6,0)),((-.30,-.24,1.22+.02*s),(-.2,-.7,.7),(0,-1,-.1)),(.45,.75,.9,.95,.95),.15))
    elif n=='dorong':g=.02*s;k.update(root=((0,-.05+g,-.12),(.25,0,0)),spine=(.22,0,.03*s),neck=(-.1,0,0),head=(-.05,.06*s,0),jaw=.35+.2*abs(c),senyum=-.6,cemas=.6,lid=.75,**tg(h,((.20,-.64+g,1.18),(0,-.2,1),(0,-1,-.1)),((-.20,-.64+g,1.18),(0,-.2,1),(0,-1,-.1)),.05,.05),**kaki(h,(.12,-.18,0),(-.12,.52,.03),(0,0,0),(.6,0,0)))
    elif n=='gotong':w=t*10+f;s2=sn(w);k.update(root=((0,0,.03*abs(cs(w))),(.02,.04*s2,0)),spine=(-.05,.05*s2,0),head=(.02,.08*s2,0),jaw=.5,naik=.9,**jl(h,w,.22*kj(h),tinggi=.14),**tg(h,((.24,-.06,1.72),(0,.3,.5),(0,0,1)),((-.24,-.06,1.72),(0,.3,.5),(0,0,1)),.1,.1))
    k.update(kw);diri(h,**k)
_u=mat('awan2',(1,.97,.95),1,emit=.5);_N,_L=node(_u);_w=_N.new('ShaderNodeLayerWeight');_w.inputs[0].default_value=.5;_q=_N.new('ShaderNodeMapRange');_q.inputs[1].default_value=.15;_q.inputs[2].default_value=.95;_q.inputs[3].default_value=.62;_q.inputs[4].default_value=0;_L.new(_w.outputs['Facing'],_q.inputs[0]);_L.new(_q.outputs[0],bsdf(_u).inputs['Alpha'])   # uap lembut di pinggir
KOTA={}
def panggung(b=.72,D_=230,maks=.62,orang=40,rumah=1,skip=lambda x,y:False,siang=1,gelap=0,kunci=0,pagar_=1):   # kota di dalam daun, siap pakai
    N1['full']=1
    if gelap:langit((.02,.0,.01),(.03,.005,.01),(.03,.0,.01),.5,sun=0);kabut(120,.7,(.10,.012,.02))
    else:langit();kabut(D_,maks)
    K=KOTA;K['P']=perangkap(b0=b,kunci=kunci);rumah and kota(K['P']['e'],skip=skip)
    K['B']=[bulu(x,y) for x,y in BLX];pagar_ and [pagar(x,y) for x,y in BLX]
    K['W']=warga_mini(orang,lambda i,r:((r.uniform(-3.2,3.2)),r.choice([r.uniform(16,75),r.uniform(-75,-18)]),.1)) if orang else (lambda t,k=1.:None)
    if not gelap:awan(16,(-300,300),(-100,500),(60,150),(16,34),4)
    return K
def bola_(r=.13):   # bola sepak hitam putih
    m=mat('bolam',(1,1,1),.35,coat=.4);N,L=node(m);tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=1.9/r*.6;L.new(tc.outputs['Object'],v.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.26;mr.inputs[2].default_value=.29;mr.inputs[3].default_value=0;mr.inputs[4].default_value=1;L.new(v.outputs['Distance'],mr.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(mr.outputs[0],x.inputs[0]);x.inputs[6].default_value=(.95,.08,.10,1);x.inputs[7].default_value=(1,.98,.92,1);L.new(x.outputs[2],bsdf(m).inputs['Base Color']);return ob('bola',*ell((0,0,0),(r,r,r),36,24),m)
def kucing(par=None,c=(.98,.55,.14)):
    e=emp();e.parent=par;m=mat('kcg',c,.8,sheen=.4);p=mat('kcg2',(1,.95,.88),.8);h=mat('kcg3',(.03,.02,.02),.3);a=Rakit();a.bola((0,.05,.26),(.12,.24,.13),m,20,12);a.bola((0,-.06,.21),(.09,.14,.09),p,16,10);[a.tabung((x*.07,y,.10),.035,.22,m if y>0 else p,N=10) for x in(-1,1) for y in(-.10,.20)];a.jadi('kcgb',e);k=emp((0,-.20,.38));k.parent=e;a=Rakit();a.bola((0,-.03,.03),(.135,.115,.115),m,22,14);a.bola((0,-.12,-.01),(.06,.045,.045),p,12,8);a.bola((0,-.165,.012),(.016,.012,.012),mat('hdk',(.95,.35,.40),.4),8,6);[a.bola((x*.058,-.115,.055),(.034,.024,.040),p,12,8) for x in(-1,1)];[a.bola((x*.056,-.134,.055),(.019,.014,.028),h,10,7) for x in(-1,1)];[a.putar((x*.085,-.01,.12),[(.05,0),(.03,.05),(.004,.10)],m,8,(0,x*.25,0)) for x in(-1,1)];a.jadi('kcgk',k);ek=emp((0,.27,.30));ek.parent=e;a=Rakit()
    for i in range(8):u=i/7;a.bola((0,.05+.10*u,.04+.42*u),.035-.012*u,m,10,7)
    a.jadi('kcge',ek)
    def g(t,kp=0):k.rotation_euler=(kp,0,.2*sn(t*3));ek.rotation_euler=(.25*sn(t*5),.45*sn(t*4),0)
    g(0);return e,g
def ember(par=None,s=1.,isi=1.):
    a=Rakit();m=mat('embr',(.98,.30,.20),.35,coat=.4);a.putar((0,0,0),[(.11,0),(.15,.27),(.165,.275),(.165,.295),(.145,.295),(.135,.24)],m,30);nk=mat('nektar',(1.,.62,.03),.05,coat=1,emit=.35);a.tabung((0,0,.235),.137,.02,nk,N=30);bt=mat('pgge',(.9,.9,.9),.3,metal=.7)
    for i in range(12):t=pi*(i+.5)/12;a.kotak((.158*cs(t),0,.28+.17*sn(t)),(.045,.010,.010),bt,ry=-(t+pi/2))
    o=a.jadi('ember',par);o.scale=(s,)*3;return o
def mangkok(par=None):
    a=Rakit();a.putar((0,0,0),[(.045,0),(.05,.015),(.095,.075),(.105,.085),(.098,.085),(.085,.062)],mat('mkk2',(1,.98,.94),.2,coat=.8),30);a.putar((0,0,0),[(.090,.058),(.097,.066)],mat('mkkg',(.95,.15,.12),.3),30);k=a.jadi('mangkok',par);return k
def panci(par=None,s=1.,sambal=1):   # panci sambal keramat
    a=Rakit();st=mat('pcst',(.80,.82,.86),.2,metal=.9);a.putar((0,0,0),[(.20,0),(.225,.03),(.225,.26),(.245,.27),(.245,.285),(.21,.285),(.20,.22)],st,36);[a.kotak((x*.275,0,.20),(.09,.12,.025),mat('pcg',(.08,.08,.09),.5)) for x in(-1,1)]
    if sambal:
        sm=mat('sambal',(.98,.06,.01),.22,coat=.8,emit=.30,noise=.25,scale=14,bump=.6,bscale=18);a.tabung((0,0,.235),.212,.03,sm,N=36);r=random.Random(2);[a.bola((r.uniform(-.14,.14),r.uniform(-.14,.14),.252),(.020,.010,.007),mat('biji',(1,.85,.45),.5),7,5) for _ in range(26)];[a.tabung((.10*cs(i*2.1),.10*sn(i*2.1),.262),.016,.12,mat('cabe',(.95,.02,.02),.2,coat=.8),.003,8,(1.4,0,i*1.3)) for i in range(5)]
    o=a.jadi('panci',par,(0,0,0),0);o.scale=(s,)*3;return o
def di_tangan(h,o,q='.R',d=(0,0,0),rz=None):up();g=h.o.matrix_world@h.pm['finger3-1'+q].translation;o.location=g+V(d)
def antara(h,o,d=(0,0,0)):up();a=h.o.matrix_world@h.pm['finger3-2.L'].translation;b=h.o.matrix_world@h.pm['finger3-2.R'].translation;o.location=(a+b)/2+V(d);v=a-b;o.rotation_euler=(0,0,math.atan2(v.y,v.x))
def muka(h,d=(0,0,0)):up();return mata_(h)+V(d)
def lm(p,t,e=30,s=1.2,c=(1,.92,.80)):return light('AREA',p,t,e,s,c)
def goncang(p,t,a):return V(p)+V((a*sn(t*61),a*sn(t*53+1),a*cs(t*67)))
def kejar(t,*K):   # titik kunci kamera [(t,loc,tgt,lens)] halus
    K=list(K);i=max(0,min(len(K)-2,sum(t>=k[0] for k in K)-1));a,b=K[i],K[i+1];u=ez((t-a[0])/(b[0]-a[0]));cam(V(a[1]).lerp(V(b[1]),u),V(a[2]).lerp(V(b[2]),u),lp(a[3],b[3],u),None)
class Percik:   # butiran beterbangan (cairan, serpihan)
    def __init__(s,n,p0,arah,seb,r,m,g=9.8,sd=1,z0=None):
        q=np.random.default_rng(sd);s.L=[(sph('pck',(0,0,-99),r*q.uniform(.4,1.3),m),V(p0)+V(q.normal(size=3))*r,V(arah)*q.uniform(.6,1.15)+V(q.normal(size=3))*seb,q.uniform(0,.12)) for _ in range(n)];s.g=g;s.z0=z0
    def __call__(s,t):
        for o,p,v,d in s.L:
            u=t-d
            if u<0:o.location=(0,0,-99);continue
            x=p+v*u+V((0,0,-.5*s.g*u*u))
            if s.z0 is not None and x.z<s.z0:x.z=s.z0;o.scale=(1.6,1.6,.25)
            else:o.scale=(1,1,1)
            o.location=x

def luar(b=.8,kunci=0,rumah=1,n=20,D_=900):   # tanaman dilihat dari luar
    N1['full']=1;langit();kabut(D_,.42);pk=perangkap(b0=b,kunci=kunci);rumah and kota(pk['e']);tangkai();dataran();awan(n,(-420,420),(-200,600),(-160,-40));return pk
def dalam(b=.0,skip=lambda x,y:False,rumah=1,k=1.):   # di dalam daun yang nutup: remang merah
    N1['full']=1;langit((.16,.02,.03),(.20,.03,.03),(.16,.03,.05),k,sun=0);kabut(150,.55,(.20,.018,.03));pk=perangkap(b0=b,kunci=0);rumah and kota(pk['e'],skip=skip)
    for x,y in((-6,-20),(6,0),(-6,24),(6,46)):q=light('POINT',(x,y,7),(0,0,0),900*k,1,(1,.52,.20));q.data.shadow_soft_size=1.
    light('AREA',(0,10,60),(0,10,0),42000*k,50,(1,.20,.10));return pk
def punggung(ruang=(4.,30.),orang=24,sk=2.4):   # kota di PUNGGUNG lalat, puncak dada = z 0
    N1['full']=1;langit((.04,.36,.80),(.45,.82,.92),(.95,.92,.76),1.,(3,-4,6));kabut(520,.6);G=Lalat(sk,bulu_=0,kota=1);G.kota(orang=orang,skip=lambda x,y:abs(x*sk)<4. and abs(y*sk)<ruang[1]);G.e.location=(0,0,-37*sk);dataran(-420);A=awan(24,(-260,260),(-160,620),(-120,30),(18,44),5)
    G.pose(0,gantung=1)
    def at(x,y):q=G.atas(x/sk,y/sk);return q[0].z*sk-37*sk+.96
    cl=[mat('bdr%d'%i,c,.7) for i,c in enumerate(((.95,.15,.12),(1,.95,.9),(1,.72,.08),(.10,.62,.55),(.90,.30,.60)))];a=Rakit();tl=mat('talib',(.25,.18,.14),.8)
    for j,Y in enumerate((-9,1.5,10,20,30)):
        z=at(0,Y)-.4
        for q in range(13):u0,u1=q/13,(q+1)/13;f=lambda u:V((-2.9+5.8*u,Y,z+4.6-2.8*u*(1-u)));p,p2=f(u0),f(u1);a.kotak((p+p2)/2,((p2-p).length,.03,.03),tl,ry=-math.atan2(p2.z-p.z,p2.x-p.x));c=(p+p2)/2;a.tambah([c+V((-.18,0,0)),c+V((.18,0,0)),c+V((0,0,-.48))],[(0,1,2)],cl[(q+j)%5])
        for sg in(-1,1):a.tabung((sg*2.9,Y,z+2.1),.05,5.0,tl,N=8)
    a.jadi('benderal')
    def gerak(t):
        G.kepak(t,.75,9);G.org(t);[setattr(o.location,'y',o.location.y+.9) for o in A]
    return G,at,gerak
def dinding():   # dinding dalam daun (merah, melengkung ke atas)
    m=bahan_dalam();vs=[];fs=[];nx,nz_=60,40
    for j in range(nz_+1):
        a=pi/2*1.15*j/nz_
        for i in range(nx+1):x=-14+28*i/nx;b=.10*sn(x*2.1+j*.3)+.12*sn(j*.9+x);vs.append((x,1.0-6.5*(1-cs(a))+b*.6-.03*x*x,8.5*sn(a)))
        if j:fs+=[((j-1)*(nx+1)+i,(j-1)*(nx+1)+i+1,j*(nx+1)+i+1,j*(nx+1)+i) for i in range(nx)]
    o=ob('dinding',vs,fs,m);o.data.attributes.new('uu','FLOAT','POINT');[setattr(q,'value',.12) for q in o.data.attributes['uu'].data];kl=mat('klj',(.98,.30,.38),.3,coat=.6);r=random.Random(8);a=Rakit();[a.bola((r.uniform(-6,6),.95,r.uniform(.6,6)),r.uniform(.10,.26),kl,14,9) for i in range(0)];g=ob('ltdn',[(-20,-30,0),(20,-30,0),(20,2,0),(-20,2,0)],[(0,1,2,3)],m);g.data.attributes.new('uu','FLOAT','POINT');return o
def bambu(L=3.4,melar=0):   # bambu lentur: lengkung(k)
    m=mat('bmb',(.80,.72,.22),.45,coat=.3);n=18;NR=12
    def vv(k):
        vs=[]
        for j in range(n+1):
            u=j/n;x=L*(u-.5);z=k*L*.36*(1-(2*u-1)**2);r=.045*(1+.18*(j%3==0));vs+=[(x*(1-.10*k),r*cs(2*pi*i/NR),z+r*sn(2*pi*i/NR)) for i in range(NR)]
        return vs
    o=ob('bambu',vv(0),[((j-1)*NR+i,(j-1)*NR+(i+1)%NR,j*NR+(i+1)%NR,j*NR+i) for j in range(1,n+1) for i in range(NR)],m)
    def lengkung(k):o.data.vertices.foreach_set('co',[c for v in vv(k) for c in v]);o.data.update()
    return o,lengkung
def ayam(par=None):
    a=Rakit();w=mat('aym',(1,.97,.92),.8);r_=mat('aymr',(.95,.12,.08),.5);k=mat('aymk',(1,.65,.10),.5);h=mat('hdk2',(.02,.02,.02),.2);a.bola((0,.04,.20),(.17,.23,.17),w,18,12);a.bola((0,-.17,.40),(.095,.095,.115),w,16,11);a.bola((0,-.09,.30),(.10,.11,.14),w,14,9);[a.bola((0,-.20+.05*i,.525-.012*i*i),(.018,.032,.042),r_,8,6) for i in range(3)];a.putar((0,-.255,.40),[(.030,0),(.004,.075)],k,10,(pi/2,0,0));a.bola((0,-.262,.345),(.018,.018,.032),r_,8,6);[a.bola((x*.072,-.215,.43),(.016,.018,.020),h,8,6) for x in(-1,1)];[a.bola((x*.165,.06,.22),(.045,.14,.10),w,12,8) for x in(-1,1)];[a.bola((0,.24+.03*i,.32+.05*i),(.03,.07,.10),w,10,7) for i in range(3)];return a.jadi('ayam',par)
def sampah(R_=30,H_=15,n=520,sd=4):   # gunungan sampah warna-warni
    r=random.Random(sd);g=bub('gsp',[(R_*1.25,-.5),(R_*.95,H_*.22),(R_*.60,H_*.58),(R_*.28,H_*.86),(R_*.08,H_*.93)],mat('gspm',(.42,.30,.20),.9,noise=.3,scale=.4,bump=.8,bscale=.8),None,60);c=[(.95,.25,.18),(.98,.75,.15),(.15,.62,.45),(.55,.35,.75),(.98,.55,.65),(.95,.92,.85),(.25,.55,.30)];M=[mat('sph%d'%i,q,.5) for i,q in enumerate(c)];kd=mat('krd',(.72,.48,.25),.85);ht=mat('ban',(.05,.05,.06),.7);pl=mat('kresek',(.06,.06,.08),.25,coat=.6);ps=mat('pisang',(1,.85,.15),.5);a=Rakit()
    for i in range(n):
        t=r.uniform(0,6.28);u=r.random()**.6;d=R_*1.15*u;z=np.interp(d,[R_*.08,R_*.28,R_*.60,R_*.95,R_*1.25],[H_*.93,H_*.86,H_*.58,H_*.22,-.5]);p=V((d*cs(t),d*sn(t),z+.1));q=(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3));k=i%7;s=r.uniform(1.1,2.1)
        if k<2:a.kotak(p,(1.7*s,1.3*s,1.1*s),kd,*q)
        elif k==2:a.bola(p+V((0,0,.3)),(1.1*s,1.*s,.9*s),pl,14,9)
        elif k==3:a.putar(p,[(.75*s,-.2*s),(1.05*s,-.2*s),(1.05*s,.2*s),(.75*s,.2*s),(.75*s,-.2*s)],ht,20,q,1,0)
        elif k==4:a.putar(p,[(.30*s,0),(.32*s,1.3*s),(.12*s,1.7*s),(.12*s,2.*s)],M[r.randrange(7)],14,q)
        elif k==5:a.tabung(p,.42*s,1.1*s,M[r.randrange(7)],N=16,rot=q)
        else:[a.putar(p+V((0,0,.3)),[(.05,0),(.22,.3),(.16,.9),(.03,1.2)],ps,8,(1.9,0,w*2.1+q[2])) for w in range(3)]
    return g,a.jadi('sampah')

def terang(k):   # redupkan matahari, langit, dan kabut bareng
    KB['sun'].data.energy=KB.setdefault('s0',KB['sun'].data.energy)*k;KB['bg'].inputs[1].default_value=max(.10,k);[setattr(e.inputs[1],'default_value',max(.12,k)) for e in KB.get('em',[])]
def gua(k=1.):   # rongga daun versi lega (buat lalat yang ngembangin sayap)
    N1['full']=1;langit((.30,.04,.05),(.42,.09,.08),(.34,.07,.08),2.2*k,(1.5,-5,3.2),4.2*k,(1,.90,.80));kabut(520,.5,(.34,.03,.045));m=bahan_dalam();v,f=ell((0,0,0),(175,190,120),64,40);o=ob('kubah',v,f,m);o.visible_shadow=False;at=o.data.attributes.new('uu','FLOAT','POINT');[setattr(q,'value',.05+.42*max(0,min(1,p[2]/120))) for q,p in zip(at.data,v)];l=ob('ltgua',[(-200,-200,0),(200,-200,0),(200,200,0),(-200,200,0)],[(0,1,2,3)],m);l.data.attributes.new('uu','FLOAT','POINT')
    r=random.Random(2);[rumah_(r.randrange(8),(x,y,0),r.uniform(0,6),1.2) for x,y in((-60,40),(-52,58),(-70,20),(60,70),(74,52),(88,64),(50,90),(100,40),(-40,80),(-85,45))]
class Cair:   # cairan kental dari metaball
    def __init__(s,n,m,r=.12,res=.045,sd=3):
        d=bpy.data.metaballs.new('cair');s.o=bpy.data.objects.new('cair',d);S.collection.objects.link(s.o);d.materials.append(m);d.render_resolution=res;d.resolution=res;d.threshold=.35;q=np.random.default_rng(sd);s.e=[]
        for i in range(n):e=d.elements.new();e.radius=r*q.uniform(.75,1.5);s.e.append((e,q.uniform(0,1),q.normal(size=3),e.radius))
    def __call__(s,f):
        for i,(e,u,g,r) in enumerate(s.e):p,k=f(i,u,g);e.co=p;e.radius=max(.001,r*k)
