"""Trotoar depan minimarket (jalan yang sama dengan Salah Naik Ojol) + meja gorengan, tenda, pelaminan, antrean.
Koordinat lokal: u = kanan layar, v = menjauh dari kamera (jalan ada di sisi kamera), z = dari permukaan trotoar."""
X0=4.05;ZT=.10
W=lambda u,v,z=0:V((X0+v,-u,ZT+z))
Wd=lambda u,v,z=0:V((v,-u,z))
def kam(a,b,l):cam(tuple(W(*a)),tuple(W(*b)),l)
def taruh(h,u,v,rz):h.o.location=W(u,v);h.o.rotation_euler=(0,0,rz-pi/2);h.uv=(u,v,rz)   # rz=0 menghadap kamera, +pi/2 menghadap kanan layar
def kelokal(h,G):   # titik dunia lokal (u,v,z) -> ruang badan
    u,v,r=h.uv;c,s=cs(-(r-pi/2)),sn(-(r-pi/2));d=W(*G)-W(u,v);return V((c*d.x-s*d.y,s*d.x+c*d.y,d.z))
def arahlokal(h,G):
    r=h.uv[2];c,s=cs(-(r-pi/2)),sn(-(r-pi/2));d=Wd(*G);return V((c*d.x-s*d.y,s*d.x+c*d.y,d.z))
def raih(h,p,q,G,f,n,k=1.,cr=.25,pj=.09,siku=None):   # telapak ke titik G; f arah jari, n arah telapak (u,v,z)
    s=1 if q=='.L' else -1;f_=arahlokal(h,f).normalized();n_=arahlokal(h,n).normalized();v=kelokal(h,G)-f_*pj-n_*.02
    p['hand'+q]=lp(p['hand'+q],(v,siku or (s*.8,.5,-.8),f_,n_),k);p['curl'+q]=lp(p['curl'+q],cr,k) if not isinstance(cr,tuple) else (cr if k>.5 else p['curl'+q]);return p
def ujungjari(h,q='.R'):up();g=lambda n:(h.o.matrix_world@h.pm[n+q]).translation;return (g('finger2-3')+g('finger3-3')+g('finger1-3'))/3
# ---------- orang ----------
_ks=open('/home/user/animasi/kurir/set.py').read();exec(compile('def topi'+_ks.split('def topi',1)[1].split('def buang',1)[0],'topi','exec'))
def bapakg(kaget=1):   # bapak gorengan
    h=pria('bpk',[('head/head-rectangular',.3)],.45,.5,(.62,.45,.345),'short04','male_casualsuit03',(.27,.085,.05),(.10,.09,.08),abu=.35);tempel(h,1,2 if kaget else None);return h
def mashp():return (lambda h:(tempel(h,3),h)[1])(pria('mas',[('head/head-round',.4)],.0,.0,(.60,.43,.32),'short01','male_casualsuit02',(.10,.30,.62),(.20,.17,.13)))
def satpam():
    h=pria('stp',[('head/head-square',.4)],.35,.3,(.56,.40,.30),'short02','male_casualsuit02',(.80,.80,.78),(.03,.035,.06));tempel(h,2);topi(h,(.03,.05,.14));tulisbaju(h,'SATPAM',h.H['neck01'].z-.17,-.15,.040,mat('stpt',(.03,.05,.14),.6),0,.075);return h
def ibuhijab(i=0):
    if i:h=emak('tante',D2('head/head-round',.4)if 0 else [('head/head-round',.4)],(.10,.42,.40),'bunga_pink.png',(.05,.10,.20),.6,(.70,.51,.39),'tante',tua=.4)
    else:h=ibu()
    tempel(h,5);return h
def beku(h):   # orang jadi patung ringan yang bisa disalin; daftar (mesh, matriks relatif)
    up();dg=bpy.context.evaluated_depsgraph_get();iv=h.o.matrix_world.inverted();L=[]
    for o in h.o.children_recursive:
        if o.type!='MESH' or o.hide_render:continue
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);L.append((me,iv@o.matrix_world))
    h in HM and HM.remove(h);buangpohon(h.o);return L
def cetak(L):
    e=emp()
    for me,m in L:o=bpy.data.objects.new('bk',me);S.collection.objects.link(o);o.parent=e;o.matrix_local=m
    return e
AT=[]
def antrean(n=22,u0=.62,j=.74):   # antre ke kanan layar, menghadap kiri
    P=[ibuhijab(1),mashp(),ojolasli(),satpam(),istri(),bapakgalon(0)];tempel(P[2],2);K=[]
    for i,h in enumerate(P):
        h.uv=(0,0,pi/2);h.o.location=(0,0,0);h.o.rotation_euler=(0,0,0);p=dasarp(h);putarkepala(h,p,(.35,-.2,.25,.1,.45,-.1)[i],(.0,.06,0,0,-.04,.10)[i])
        if i==1:p['hand.R']=((-.10,-.30,1.16),(-1,.4,-.5),(.25,-.45,.75),(.1,1,.45));p['curl.R']=.4
        if i==4:p['hand.L']=((.16,-.20,1.02),(1,.5,-.5),(-1,-.2,0),(0,1,0));p['hand.R']=((-.10,-.21,1.0),(-1,.5,-.5),(1,-.2,0),(0,1,0))
        if i==5:p['hand.L']=((.24,.02,1.0),(1,.6,-.2),(-.6,-.5,-.6),(-1,0,0));p['curl.L']=.6
        h.pose(p);K.append(beku(h))
    AT.clear();ur=[0,1,2,3,4,5,1,0,3,2,5,4]
    for i in range(n):e=cetak(K[ur[i%12]]);AT.append((e,u0+j*i,-.05+.07*sn(i*2.3)-.30*ez((i-4)/5),-1.12+.16*sn(i*1.7),i))
def majuantre(t,geser=0.):
    for e,u,v,r,i in AT:e.location=W(u-geser,v,.006*abs(sn(t*2+i)));e.rotation_euler=(.012*sn(t*1.3+i*2),.014*sn(t*1.7+i),r-pi/2+.05*sn(t*1.1+i*1.9))
# ---------- benda ----------
def lk(u,v,z=0,rz=0):e=emp(W(u,v,z),rz-pi/2);return e
def meja_goreng():
    e=lk(.0,.62);k=wood('mjg',(.30,.14,.05),(.48,.25,.10));box('mt',(0,0,.80),(1.05,.52,.04),k,.008,par=e);[box('mk',(x,y,.39),(.05,.05,.78),k,.004,par=e) for x in(-.47,.47) for y in(-.21,.21)]
    box('sp',(0,-.268,.60),(1.04,.012,.36),mat('spg',(.93,.62,.05),.7),.004,par=e);teks('GORENGAN',(0,-.277,.63),.155,mat('spt1',(.62,.04,.03),.6),par=e);teks('2 RIBU AJA',(0,-.277,.49),.085,mat('spt2',(.10,.06,.04),.6),par=e)
    cyl('tmp',(0,-.03,.835),.225,.03,mat('tmp',(.62,.42,.18),.8,bump=.6,bscale=60),r2=.245,par=e);cyl('krt',(0,-.03,.853),.215,.004,mat('krt',(.80,.72,.55),.9),par=e);R=random.Random(3);b=bakwan(1);ch=[(c.data,c.matrix_local.copy()) for c in b.children_recursive]
    for i in range(19):
        a=i*2.4;r=.036*math.sqrt(i)*1.12 if i<14 else .05*(i-14)*.5;q=cetak(ch);q.parent=e;q.location=(r*cs(a),-.03+r*sn(a),.885+(.05 if i>=14 else 0));q.rotation_euler=(R.uniform(-.4,.4),R.uniform(-.4,.4),a);q.scale=(1.25,)*3
    buangpohon(b)
    for i in range(6):cyl('cb',(.36+.02*i,-.08+.03*(i%3),.835),.007,.07,mat('cbr',(.10,.42,.05),.35,coat=.5),r2=.002,rot=(pi/2,0,i*.7),bev=0,N=10,par=e)
    bub('tpl',[(0,0),(.07,0),(.085,.10),(.082,.10),(.066,.008),(0,.008)],mat('tpls',(.85,.12,.10),.35),(lambda q:(setattr(q,'parent',e),q)[1])(emp((-.38,.0,.822))),28);sph('sbl',(-.38,0,.88),.068,mat('sblm',(.42,.06,.01),.35,coat=.6),(1,1,.35),par=e);return e
def bw(s=1.35):e=bakwan(2);e.scale=(s,)*3;MV.append(e);return e
def pelaminan():   # papan + bunga + kain, muka di v=1.25
    e=lk(-.15,1.35);kr=mat('plk',(.93,.88,.78),.75);em=mat('ple',(.88,.60,.16),.28,metal=.9);box('pp',(0,0,1.22),(3.0,.06,2.44),kr,.02,par=e);[box('pb',(0,-.03,z),(3.08,.05,.07),em,.01,par=e) for z in(.03,2.44)];[box('pb',(x,-.03,1.22),(.07,.05,2.44),em,.01,par=e) for x in(-1.5,1.5)]
    kn=mat('pkn',(.62,.05,.09),.85,sheen=.5)   # tirai bergelombang kiri-kanan
    for s in(-1,1):
        vs=[];fs=[];n=48
        for i in range(n+1):x=s*(.88+.58*i/n);y=-.09+.022*sn(i*.9);vs+=[V((x,y,.06)),V((x,y,2.40))];i and fs.append((2*i-2,2*i,2*i+1,2*i-1))
        ob('tr',vs,fs,kn,e)
    t=teks('SELAMAT YA!',(0,-.05,2.06),.255,mat('plt',(.62,.05,.09),.5),par=e);t.data.extrude=.006
    B=[sph('bg',(0,0,-60),.055,mat('bg%d'%i,c,.8),noise=.5,seed=i+2) for i,c in enumerate(((.95,.93,.90),(.90,.35,.45),(.95,.72,.12)))];D=sph('bd',(0,0,-60),.06,mat('dn1',(.16,.42,.06),.85),noise=.7,seed=5);R=random.Random(6)
    for i in range(110):
        s=R.choice((-1,1));u=R.random();x,z=((s*(1.42+R.uniform(-.10,.14)),R.uniform(.0,.75)) if u<.45 else (s*R.uniform(.35,1.5),2.42+R.uniform(-.09,.13)));q=(D if i%3==0 else B[i%7%3]).copy();S.collection.objects.link(q);q.parent=e;q.location=(x,-.10-R.uniform(0,.12),z);q.rotation_euler=(R.random()*6,R.random()*6,0);q.scale=(R.uniform(.8,1.35),)*3
    return e
def tenda(u0=-2.9,u1=3.1,H=2.75):   # tenda hajatan bergaris + rumbai; satu benda yang bisa jatuh dari atas
    e=lk((u0+u1)/2,.42);L=(u1-u0)/2;D=1.32;pt=mat('tdt',(.72,.73,.74),.3,metal=.8);c1=mat('td1',(.96,.72,.08),.8);c2=mat('td2',(.95,.94,.90),.8)
    for x in(-L,0,L):
        for y in(-D,D):(x or y>0) and cyl('tg',(x,y,H/2),.028,H,pt,par=e)
    n=20
    for i in range(n):
        x0=-L-.1+(2*L+.2)*i/n;x1=x0+(2*L+.2)/n;m=c1 if i%2 else c2;ob('at',[V((x,y,z)) for x in(x0,x1) for y,z in((-D-.12,H),(0,H+.62),(D+.12,H))],[(0,3,4,1),(1,4,5,2)],m,e,False);k=8
        for y in(-D-.12,D+.12):
            vs=[];fs=[]
            for j in range(k+1):f=j/k;x=x0+(x1-x0)*f;vs+=[V((x,y,H)),V((x,y,H-.17-.11*sn(pi*f)))];j and fs.append((2*j-2,2*j,2*j+1,2*j-1))
            ob('rb',vs,fs,m,e,False)
    MV.append(e);return e
def amplop():
    e=emp();box('am',(0,0,0),(.19,.004,.115),mat('ampl',(.96,.95,.92),.7),.0015,par=e);box('am2',(0,-.003,.045),(.19,.002,.012),mat('amp2',(.85,.12,.25),.6),0,par=e);t=teks('BUAT SIAPA AJA',(0,-.004,-.012),.021,mat('amp3',(.12,.12,.15),.6),par=e);MV.append(e);return e
def panggung(tnd=0,sd=5,orang=1,lalu=()):
    jalans([('mart',0,1)],-34,26,sd=sd,matahari=(-5.5,-2.6,6.5),orang=orang,kosong=(-19,5),lalu=lalu);box('isi',(4.42,0,.052),(.27,8.6,.09),mat('mml2',(.62,.61,.59),.8),0);MJG=meja_goreng()
    if tnd:pelaminan();lampu(tuple(W(-.2,-1.6,2.6)),tuple(W(0,0,1.2)),70,1.6,(1,.93,.84));return tenda()
