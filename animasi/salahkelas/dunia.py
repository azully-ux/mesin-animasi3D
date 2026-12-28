"""Salah Masuk Kelas: ruang kelas / ruang guru di pinggir jalan kota, gerbang SMP, murid, muka berganti ekspresi.
Koordinat lokal: u kanan layar, v menjauh dari kamera, z dari lantai. rz=0 menghadap kamera, +pi/2 menghadap kanan layar."""
MK=RD+'muka/'
MUKA.update({1:('asing_kaget.png',.2207,(0,-.024)),3:('temen_datar.png',.2127,(0,-.024)),4:('kamu_datar.png',.2092,(-.002,-.022)),6:('ibu_lirik.png',.1825,(0,-.018)),5:('tutup_senyum.png',.2209,(0,-.0385)),7:('kasir_datar.png',.312,(0,-.012)),2:('jual_kaget.png',.150,(0,-.026))})
_tempel=tempel
def tempel(h,k,k2=None,sk=1.):
    o=_tempel(h,k,k2,sk);dp=MUKA[k][0].split('_')[0];nd=[n for m in h.body.data.materials if m and m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and os.path.basename(n.image.filepath).startswith(dp+'_')]
    def eks(e):
        im=bpy.data.images.load(MK+f'{dp}_{e}.png',check_existing=True)
        for n in nd:
            if n.image!=im:n.image=im
    h.eks=eks;return o
TP=dict(o=V((0,0,0)),r=0.)
def Wd(u,v,z=0):c,s=cs(TP['r']),sn(TP['r']);return V((u*c-v*s,u*s+v*c,z))
def W(u,v,z=0):return TP['o']+Wd(u,v,z)
def Wi(p):d=V(p)-TP['o'];c,s=cs(TP['r']),sn(TP['r']);return V((d.x*c+d.y*s,-d.x*s+d.y*c,d.z))
def kam(a,b,l):cam(tuple(W(*a)),tuple(W(*b)),l)
def taruh(h,u,v,rz,z=0):h.o.location=W(u,v,z);h.o.rotation_euler=(0,0,rz+TP['r']);h.uv=(u,v,rz)
def _kl(h,d):r=h.uv[2]+TP['r'];c,s=cs(-r),sn(-r);return V((c*d.x-s*d.y,s*d.x+c*d.y,d.z))
def kelokal(h,G):return _kl(h,W(*G)-W(h.uv[0],h.uv[1]))
def arahlokal(h,G):return _kl(h,Wd(*G))
def lk(u,v,z=0,rz=0):return emp(W(u,v,z),rz+TP['r'])
def titik(h,b,d=(0,0,0)):up();return Wi((h.o.matrix_world@h.pm[b]).translation)+V(d)
def raih(h,p,q,G,f,n,k=1.,cr=.25,pj=.09,siku=None):   # telapak ke titik G; f arah jari, n arah telapak
    s=1 if q=='.L' else -1;f_=arahlokal(h,f).normalized();n_=arahlokal(h,n).normalized();v=kelokal(h,G)-f_*pj-n_*.02
    p['hand'+q]=lp(p['hand'+q],(v,siku or (s*.8,.5,-.8),f_,n_),k);p['curl'+q]=(cr if k>.5 else p['curl'+q]) if isinstance(cr,tuple) else lp(p['curl'+q],cr,k);return p
def kepal(h,q):up();g=lambda n:(h.o.matrix_world@h.pm[n+q]).translation;return (g('finger2-1')+g('finger5-1')+g('finger3-3')+g('finger4-3'))/4
def eksp(h,t,L_):
    e=L_[0][1]
    for a_,b_ in L_:
        if t>=a_-1e-6:e=b_
    h.eks(e)
def ringkas(e,nm):   # semua anak e jadi satu mesh ringan
    o=satukan(e.children_recursive,nm);buangpohon(e);o.location=(0,0,0);return o
WR[:]=[(1,.62,.16),(.16,.74,.68),(1,.38,.34),(.52,.80,.22),(1,.84,.30),(.62,.42,.92)]
# ---------- siswi berambut panjang ----------
def siswi():
    X=[('head/head-oval',.5),('head/head-scale-horiz-decr',.15),('chin/chin-triangle',.25),('neck/neck-double-decr',1.),('head/head-age-decr',.15)];Tokoh.cv=.90;Tokoh.lgn=1.05
    h=Tokoh('wln',female=True,age='young',skin=KL_,shirt=(.03,.2,.6),pants=(.05,.05,.06),hair=None,sleeve=.4,extra=X,weight=-.30);buang(h,'baju','celana','bulu');h.cm0=h.nk0=0;h.u=0
    dasar(h,'young_lightskinned_female_diffuse3',(1.08,.93,.80),'eyebrow011',(.42,.33,.28),'eyelashes02')
    b='clothes/female_casualsuit01/female_casualsuit01';m=kain_('wln_baju',b,rough=.75,sheen=.15)
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE' and 'diffuse' in n.image.filepath:n.image=bpy.data.images.load(RD+'seragam.png',check_existing=True)
    o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o;nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.14 and abs(p.x)<.075 and p.y<nk.y);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.003;d.offset=1
    o,dl=pakai(h,'sepatu','clothes/shoes04/shoes04',kain_('wln_spt','clothes/shoes04/shoes04',(.95,.95,.95),rough=.5,sheen=0),sub=1);buangtubuh(h,dl,lambda p:p.z>.14)
    pakai(h,'ramb','hair/long01/long01',helai_('wln_ramb','hair/long01/long01_diffuse.png',(.42,.34,.32),.36),sub=1);HM.append(h);tempel(h,7);return h
BW=[(.95,.10,.12),(1,.72,.04),(.06,.66,.36),(.98,.34,.60),(.10,.36,.92),(1,.42,.05),(.52,.18,.80)]
def bendera(e,x0,x1,y,z,n,s=.13,lk_=.12):   # umbul-umbul segitiga
    def z_(q):return z-lk_*4*q*(1-q)
    for i in range(n):
        q=(i+.5)/n;x=x0+(x1-x0)*q;a=math.atan(-lk_*4*(1-2*q)/(x1-x0));w=min(s,.42*(x1-x0)/n);me=bpy.data.meshes.new('bdr');me.from_pydata([(-w,0,0),(w,0,0),(0,0,-w*2.1)],[],[(0,1,2)]);o=bpy.data.objects.new('bdr',me);S.collection.objects.link(o);me.materials.append(mat('bdr%d'%(i%7),BW[i%7],.6,emit=.12));o.location=(x,y,z_(q));o.rotation_euler=(0,a,0);o.parent=e
    for i in range(n):
        a,b=i/n,(i+1)/n;xa,xb=x0+(x1-x0)*a,x0+(x1-x0)*b;box('tl',((xa+xb)/2,y,(z_(a)+z_(b))/2),(math.hypot(xb-xa,z_(b)-z_(a)),.006,.010),mat('tlb',(.95,.95,.92),.7),0,rot=(0,-math.atan2(z_(b)-z_(a),xb-xa),0),par=e)
def warnai(k=1.45):   # benda (bukan orang) lebih jreng
    import colorsys as cs_
    orang=set()
    for h in HM:
        for o in [h.o]+list(h.o.children_recursive):
            if o.type=='MESH':orang|={m.name for m in o.data.materials if m}
    def f(c):
        H_,s_,v=cs_.rgb_to_hsv(*[max(0,min(1,x)) for x in c[:3]]);s_=s_ if s_<.06 else min(1,s_*k);return(*cs_.hsv_to_rgb(H_,s_,min(1,v*1.06)),1)
    for m in bpy.data.materials:
        if m.name in orang or not m.use_nodes or m.name.startswith(('kayu','mu','ksr','kul','kpl')):continue
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED':q=n.inputs['Base Color'];q.default_value=f(q.default_value) if not q.is_linked else q.default_value
            if n.type=='VALTORGB':
                for e in n.color_ramp.elements:e.color=f(e.color)
            if n.type=='MIX' and n.data_type=='RGBA':
                for q in n.inputs:
                    if q.type=='RGBA' and not q.is_linked:q.default_value=f(q.default_value)
# ---------- murid & guru ----------
PTH=(.90,.90,.90);DKR=(.028,.050,.150)
def murid_(nm,k,X,w,kl,rb,wr=(.2,.17,.15)):
    h=pria(nm,X,w,.0,kl,rb,'male_casualsuit03',PTH,DKR,wr=wr,spt=(.10,.10,.11));tempel(h,k);seragam(h,DKR);return h
def ketua():return murid_('ktu',1,[('head/head-rectangular',.3)],.25,(.62,.45,.345),'short04')
def temen_():return murid_('tmn',3,[('head/head-round',.4)],.35,(.56,.40,.30),'short01')
def julak():return murid_('jlk',2,[('head/head-oval',.5)],-.4,(.66,.49,.38),'short02')
def bunga_():
    h=emak('bng',[('head/head-round',.3)],(.90,.90,.90),RDP+'putih.png',DKR,-.1,(.72,.53,.41),'ibu',tua=.0);tempel(h,6);return h
RDP='../salahkelas/'   # AY + ini
def pdh(nm,k,X,w,kl,rb,abu=0):
    h=pria(nm,X,w,.45,kl,rb,'male_casualsuit03',(.55,.40,.20),(.40,.28,.13),abu=abu,spt=(.05,.04,.04));tempel(h,k);return h
def gurupak():return pdh('gp1',1,[('head/head-rectangular',.3)],.5,(.62,.45,.345),'short04',.45)
def gurugalon():return pdh('gp2',3,[('head/head-round',.4)],.4,(.56,.40,.30),'short01',.2)
def gurujual():return pdh('gp3',2,[('head/head-oval',.5)],-.2,(.66,.49,.38),'short02',.3)
def guruibu():
    h=emak('gib',[('head/head-round',.4)],(.36,.22,.09),RDP+'khaki.png',(.36,.25,.11),.5,(.72,.53,.41),'ibu',tua=.4);tempel(h,6);return h
def dudukk(h,b=0,**k):p=dasarp(h);p.update(duduk(h,-.40,.44,.10));p['hand.L']=((.15,-.36,.81),(1,.5,-.3),(-.3,-1,-.05),(0,0,-1));p['hand.R']=((-.15,-.36,.81),(-1,.5,-.3),(.3,-1,-.05),(0,0,-1));p.update(k);return p
def lirik(h,p,G,k=1.,rx=0.,mx=1.15):   # kepala nengok ke titik (u,v)
    a=math.atan2(G[0]-h.uv[0],-(G[1]-h.uv[1]))-h.uv[2];a=math.atan2(sn(a),cs(a));a=max(-mx,min(mx,a))*k;p['neck']=(rx*.4,0,a*.45);p['head']=(rx*.6,0,a*.55);q=p.get('spine',(0,0,0));p['spine']=(q[0],q[1],q[2]+a*.25);return p
def dikpl(h,o,p=(0,0,0),r=(0,0,0)):   # benda ikut kepala; p dari puncak kepala
    from mathutils import Euler
    up();o.matrix_world=h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@MX.Translation(V((0,float(h.headP[:,1].mean())+.015,h.top))+V(p))@Euler(r).to_matrix().to_4x4()
def toga():
    e=emp((0,0,-5));m=mat('tga',(.03,.06,.20),.7,sheen=.2);cyl('tg',(0,0,-.03),.098,.085,m,.092,par=e);box('tp',(0,0,.022),(.27,.27,.012),m,.003,par=e,rot=(0,0,.0));kn=mat('tgk',(1,.72,.04),.5);cyl('kc',(0,0,.032),.012,.012,kn,par=e);box('tl',(.065,-.03,.031),(.14,.006,.005),kn,0,rot=(0,0,-.4),par=e);cyl('jb',(.130,-.062,-.02),.010,.095,kn,.016,bev=0,par=e);return e
def bukup(jd='MATEMATIKA',c=(.92,.18,.12)):   # buku tulis kebuka, berdiri; sampul menghadap -y, tulisan tegak kalau z ke atas
    e=emp((0,0,-5));m=mat('bkc%d'%int(c[0]*99),c,.5,coat=.2);kr=mat('krts',(.95,.94,.90),.8)
    for s in(-1,1):f=emp((0,0,0),s*.22);f.parent=e;box('sp',(s*.095,0,0),(.19,.006,.265),m,.001,par=f);box('kt',(s*.090,.008,0),(.176,.010,.25),kr,0,par=f)
    f=[o for o in e.children][1];t=teks(jd,(.092,-.006,.055),.026,mat('bkw',(1,.95,.6),.6),par=f);box('lb',(.092,-.0045,-.04),(.12,.003,.07),kr,0,par=f);f=[o for o in e.children][0];teks('x + y',(-.095,-.006,.0),.045,mat('bkw',(1,.95,.6),.6),par=f);return e
def tasr(c=(.95,.38,.04)):   # tas ransel oranye; alas z=0, muka -y
    e=emp((0,0,-5));m=mat('tasm',c,.75,sheen=.2);h_=mat('tash',(.05,.05,.07),.8);box('ts',(0,0,.20),(.30,.15,.40),m,.06,par=e);box('kt',(0,-.09,.13),(.23,.06,.19),m,.03,par=e);box('rs',(0,-.121,.20),(.17,.006,.010),h_,0,par=e);box('rs2',(0,-.078,.315),(.24,.006,.010),h_,0,par=e);cyl('gt',(0,.02,.415),.035,.018,h_,rot=(pi/2,0,0),par=e);[box('tl',(s*.08,.085,.20),(.045,.02,.33),h_,.008,par=e) for s in(-1,1)];return e
def mapabsen(c=(.05,.30,.62),jd='ABSEN'):   # map di tangan; bidang tulis menghadap +z, bawah = -y
    e=emp((0,0,-5));box('mp',(0,0,0),(.23,.31,.012),mat('mpa%d'%int(c[2]*99),c,.5,coat=.2),.003,par=e);box('kt',(0,-.005,.0075),(.20,.27,.003),mat('krts',(.95,.94,.90),.8),0,par=e);[box('gr',(0,.10-.024*i,.0095),(.17,.003,.001),mat('grs',(.35,.40,.55),.8),0,par=e) for i in range(9)];t=teks(jd,(0,0,-.0075),.05,mat('mpt',(1,1,1),.6),(pi,0,0),par=e);t.data.extrude=.0003;return e
# ---------- ruang kelas di pinggir jalan ----------
KUR=(-.35,-.30)   # bangku kamu
MJD=[(-.35,-.30),(.35,-.30),(1.75,-.30),(-2.35,-.30),(-.35,1.05),(.35,1.05),(1.75,1.05)]
def ruangk(nama='KELAS 9A',w1=(1,.80,.30),w2=(.02,.62,.58),papan='aljabar',lalu=(),bangku=MJD,guru=0):
    """dinding belakang v=2.3 (pintu kiri, jendela kanan) menghadap jalan; papan tulis v=-4.23. Murid duduk menghadap kamera (-v)."""
    global minimarket
    minimarket=lambda e:None;ada=set(bpy.data.objects);k=WOOD();dg=mat('dk1',w1,.9,noise=.05,scale=2,bump=.2,bscale=30);dg2=mat('dk2',w2,.6,noise=.05,scale=2,bump=.2,bscale=30);pt=mat('rph',(.90,.88,.82),.6);Y=2.3
    box('lt',(0,-.9,-.03),(6.4,6.6,.06),tile('krk',(.98,.72,.52),(.98,.84,.66),(.95,.90,.80),.35,.30),0);box('pf',(0,-.9,3.05),(6.4,6.6,.06),mat('pfn3',(.70,.90,.92),.9,emit=.38),0)
    for x in(-3.1,3.1):box('ds',(x,-.9,2.0),(.1,6.6,2.1),dg,0);box('ds2',(x,-.9,.5),(.11,6.6,1.0),dg2,0)
    def dd(a,b,z0,z1):
        if z0<1.0:box('db2',((a+b)/2,Y+.06,(z0+min(1,z1))/2),(b-a,.12,min(1,z1)-z0),dg2,0)
        if z1>1.0:box('db',((a+b)/2,Y+.06,(max(1,z0)+z1)/2),(b-a,.118,z1-max(1,z0)),dg,0)
    PX=(-1.62,-.66);JD=((-.28,.92),(1.18,2.38));dd(-3.1,PX[0],0,3.05);dd(PX[0],PX[1],2.12,3.05);dd(PX[1],JD[0][0],0,3.05);dd(JD[0][0],JD[1][1],0,.98);dd(JD[0][0],JD[1][1],2.15,3.05);dd(JD[0][1],JD[1][0],.98,2.15);dd(JD[1][1],3.1,0,3.05)
    for a,b in JD:
        for x in(a,(a+b)/2,b):box('kj',(x,Y+.04,1.565),(.05,.09,1.19),k,0)
        for z in(.98,2.15):box('kj',((a+b)/2,Y+.03,z),(b-a+.1,.12,.05),k,0)
    for x in PX:box('ks',(x,Y+.05,1.06),(.07,.16,2.14),k,0)
    cx=sum(PX)/2;box('ks',(cx,Y+.05,2.14),(1.05,.16,.07),k,0);d=emp((PX[0]+.03,Y+.04,0),1.75);box('dn',(.45,0,1.05),(.90,.045,2.08),mat('pntk',(.92,.22,.24),.5,coat=.2),.01,par=d);[box('dn2',(.45,s*.026,z),(.60,.01,h_),mat('pntk2',(1,.42,.36),.5),.01,par=d) for s in(-1,1) for z,h_ in((1.55,.70),(.55,.80))];sph('gg',(.82,-.05,1.02),.03,mat('krom',(.80,.81,.83),.14,metal=1),par=d)
    bp=mat('plk',(.05,.16,.48),.5);wt=mat('plt',(1,1,1),.6)
    if not guru:box('pl',(cx,Y-.02,2.42),(.98,.03,.30),bp,.005);teks(nama,(cx,Y-.04,2.42),.175,wt)
    box('pl2',(cx,Y+.14,2.44),(1.35,.03,.38),bp,.005);teks(nama,(cx,Y+.16,2.44),.20 if len(nama)<10 else .185,wt,(pi/2,0,pi))
    # lorong luar, tiang, pagar rendah
    box('lr',(0,Y+1.0,-.04),(8.2,1.8,.08),tile('krk2',(.78,.45,.34),(.70,.40,.30),(.35,.25,.2),.5,.3),0);[box('tg',(x,Y+1.85,1.5),(.14,.14,3.0),pt,0) for x in(-3.9,-1.95,1.05,3.9)];box('at',(0,Y+1.0,3.1),(8.2,2.1,.08),pt,0);pg=mat('pgsk',(.04,.42,.36),.5)
    [box('pj',(-3.9+.2*i,Y+2.25,.45),(.03,.03,.9),pg,0) for i in range(40)];[box('ph',(0,Y+2.25,z),(8.,.04,.04),pg,0) for z in(.15,.85)]
    # papan tulis
    box('dbd',(0,-4.30,2.0),(6.4,.1,2.1),dg,0);box('dbd2',(0,-4.30,.5),(6.4,.11,1.0),dg2,0);box('ppn',(0,-4.23,1.75),(3.4,.03,1.25),mat('ppn',(.018,.10,.06),.75,noise=.25,scale=2.2),0);[box('pk',(0,-4.22,1.75+q),(3.52,.05,.06),k,0) for q in(-.65,.65)];kp=mat('kpr',(.90,.92,.88),.9)
    for s_,x,z,q in (('ALJABAR KELAS 9',.75,2.17,.17),('x² - 5x + 6 = 0',.80,1.86,.17),('(x - 2)(x - 3) = 0',.75,1.58,.15),('x = ???',1.0,1.32,.15),('ULANGAN SENIN!',-1.0,2.17,.12)) if papan=='aljabar' else (('KELAS 7B',0,2.0,.22),) if papan=='tujuh' else (('RAPAT GURU',0,2.05,.24),('JAM 08.00',0,1.62,.18)):teks(s_,(x,-4.205,z),q,kp,(pi/2,0,pi))
    # isi kelas
    bendera(emp(),-3.0,3.0,Y-.10,3.0,19,.115,.05);jamdinding((-2.25,Y-.03,2.45),7,20,r=.19)
    for i,(x,z,c,w,h_,s_,q) in enumerate(((-2.35,1.62,(.95,.25,.45),.72,.62,'RAJIN',.17),(1.05,2.55,(.45,.20,.80),1.9,.36,'KELAS PALING KOMPAK',.135),(2.75,1.7,(1,.45,.05),.62,.62,'JUJUR',.15))) if not guru else ():box('ps',(x,Y-.012,z),(w,.012,h_),mat('ps%d'%i,c,.6),0);teks(s_,(x,Y-.024,z),q,mat('pst2',(1,.95,.75),.6))
    if guru:   # lemari map, piala
        box('lm',(-2.45,2.05,1.0),(1.1,.42,2.0),k,.01);R=random.Random(3)
        for z in(.25,.75,1.25):[box('mp',(-2.92+.075*i,1.83,z+.17),(.06,.06,R.uniform(.26,.34)),mat('mpg%d'%(i%4),BW[i%7],.5),0) for i in range(13)]
        em=mat('emas',(.80,.55,.14),.2,metal=1);[bub('pl',[(0,0),(.05,0),(.05,.025),(.012,.04),(.012,.09),(.055,.14),(.062,.20),(.055,.20),(0,.10)],em,emp((-2.8+.33*i,2.0,2.0)),24) for i in range(3)];box('ps',(1.05,Y-.012,2.55),(1.9,.012,.36),mat('ps1',(.80,.10,.10),.6),0);teks('JADWAL PIKET GURU',(1.05,Y-.024,2.55),.14,mat('pst2',(1,.95,.75),.6))
    for i,(x,y) in enumerate(bangku):
        mejas(x,y-.62,0,1 if (x,y)!=KUR else 0,i);kursi(x,y,0)
        if guru and (x,y)!=KUR:[box('kr',(x+.17,y-.60,.745+.02*j),(.21,.28,.018),mat('mpg%d'%((i+j)%4),BW[(i+j)%7],.5),.002,rot=(0,0,.15*sn(j*3+i))) for j in range(4)];cyl('gls',(x-.22,y-.72,.785),.034,.09,mat('gls2',(.95,.95,.92),.3,coat=.5))
    # meja guru
    if not guru:box('mg',(-1.75,-3.35,.76),(1.2,.6,.05),k,.01);box('mg2',(-1.75,-3.08,.38),(1.1,.04,.72),k,0);[box('bk',(-1.95,-3.35,.80+.03*i),(.20,.27,.026),mat('bkg%d'%i,BW[i],.6),.003,rot=(0,0,.12*sn(i*3))) for i in range(4)]
    light('AREA',(-.6,-2.8,2.7),(0,.3,1.0),160,2.4,(1,.97,.92));light('AREA',(.8,.9,2.9),(.2,.4,.8),45,1.8,(1,.98,.94));light('AREA',(-.6,.9,2.85),(-1.0,2.0,1.3),25,1.,(1,.97,.92));light('AREA',(0,-1.2,2.8),(0,-3.6,1.2),70,1.8,(1,.97,.92))
    r=emp((9.2,0,.10),pi/2)
    for o in set(bpy.data.objects)-ada:
        if o.parent is None and o!=r:o.parent=r
    TP['o']=V((9.2,0,.10));TP['r']=pi/2;jalans([('mart',0,1)],-24,24,sd=5,matahari=(6,-4,7),orang=1,lalu=lalu);return d
# ---------- gerbang SMP dari jalan ----------
def gerbang(spd='SELAMAT DATANG',lalu=(),orang_=2):
    global minimarket
    minimarket=lambda e:None;ada=set(bpy.data.objects);pt=mat('rph',(.90,.88,.82),.6);kr=mat('gbk',(1,.70,.12),.7);tl=mat('gbt',(.02,.55,.52),.6);wt=mat('plt',(1,1,1),.6);bp=mat('plk',(.05,.16,.48),.5);kc=mat('kcs',(.10,.22,.30),.12,coat=1);k=WOOD()
    box('hl',(0,3.6,.0),(8.6,6.6,.1),tile('hlk',(.90,.62,.45),(.82,.55,.40),(.5,.38,.30),.7,.45),0)
    for x in(-1.9,1.9):box('pl',(x,1.2,1.55),(.42,.42,3.1),kr,.02);box('pl',(x,1.2,.30),(.48,.48,.6),tl,.02)
    box('pn',(0,1.2,3.30),(4.9,.30,.74),bp,.03);teks('SMP HARAPAN JAYA',(0,1.03,3.32),.31,mat('pnt2',(1,.88,.25),.5,emit=.15));box('gn',(0,1.2,3.78),(5.2,.46,.14),mat('gtgs',(.62,.17,.07),.8),.01)
    for s in(-1,1):box('tb',(s*3.2,1.2,.45),(2.2,.20,.9),kr,.01);[box('pj',(s*(2.25+.17*i),1.2,1.3),(.03,.03,.85),tl,0) for i in range(12)];box('ph',(s*3.2,1.2,1.70),(2.1,.04,.04),tl,0);g=emp((s*1.68,1.25,0),s*-1.9 if s>0 else 1.9);[box('pg',((-s)*(.12+.17*i),0,.95),(.035,.035,1.7),tl,0,par=g) for i in range(9)];[box('ph',((-s)*.78,0,z),(1.5,.04,.05),tl,0,par=g) for z in(.15,1.78)]
    # gedung sekolah dua lantai
    w=mat('gds2',(1,.84,.55),.85);box('gd',(0,8.6,3.3),(8.7,3.6,6.6),w,0);box('gd2',(0,6.78,.5),(8.7,.06,1.0),tl,0);box('gd3',(0,6.6,3.35),(8.8,.6,.25),pt,.01);box('gt',(0,8.4,6.9),(9.2,4.6,.5),mat('gtgs',(.62,.17,.07),.8),.02)
    for x in(-3.2,-1.6,1.6,3.2):
        for z in(1.75,5.0):box('jk',(x,6.77,z),(1.25,.08,1.35),pt,0);box('jc',(x,6.74,z),(1.08,.06,1.18),kc,0);box('jp',(x,6.72,z),(.05,.05,1.2),pt,0)
    box('pt',(0,6.76,1.15),(1.4,.08,2.3),mat('pntk',(.92,.22,.24),.5,coat=.2),.01);[box('jc',(x,6.74,5.0),(1.08,.06,1.18),kc,0) for x in(0,)]
    [pohons(x,y,s,i) for i,(x,y,s) in enumerate(((-3.3,4.2,1.),(3.4,4.4,1.05)))] if 0 else None
    cyl('tb',(2.7,4.6,3.0),.045,6.,pt,bev=0);box('bn',(3.2,4.6,5.7),(.95,.02,.31),mat('bdm',(.80,.03,.03),.7),0);box('bn',(3.2,4.6,5.39),(.95,.02,.31),wt,0)
    bendera(emp(),-1.7,1.7,1.0,2.92,11,.12,.05)
    if spd=='LULUS':box('sp',(0,1.45,2.42),(3.3,.02,.62),mat('spdl',(.86,.05,.08),.7),0);teks('LULUSAN KELAS 9',(0,1.43,2.42),.31,mat('spt',(1,.95,.55),.6,emit=.1))
    r=emp((4.05,0,.10),-pi/2)
    for o in set(bpy.data.objects)-ada:
        if o.parent is None and o!=r:o.parent=r
    TP['o']=V((4.05,0,.10));TP['r']=-pi/2;jalans([('mart',0,1)],-26,26,sd=7,matahari=(-5,-3.5,7.5),orang=orang_,lalu=lalu,kosong=(-5,5));[pohons(*tuple(W(x,y))[:2],s,i) for i,(x,y,s) in enumerate(((-3.3,4.2,1.),(3.4,4.6,1.05)))]
