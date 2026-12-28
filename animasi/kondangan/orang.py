"""Tokoh kondangan"""
exec(compile("\n".join(open("/home/user/animasi/kebelet/ruang.py").read().split("\n")[97:125])+"\n"+open("/home/user/animasi/kebelet/ruang.py").read().split("def airm():")[1].join(["def airm():",""]).split("def keran")[0],"kbl","exec"))
def dadaY(h,x,z):P=h.P;return P[(np.abs(P[:,0]-x)<.03)&(np.abs(P[:,2]-z)<.03)][:,1].min()
def batik_(tn,sk=4.6):   # motif batik diberi warna
    def f(m):
        s=ubin(m,'batik.png',sk);x=m.node_tree.nodes.new('ShaderNodeVectorMath');x.operation='MULTIPLY';m.node_tree.links.new(s,x.inputs[0]);x.inputs[1].default_value=tn;return x.outputs[0]
    return f
def kemejabatik(h,nm,tn,besar=0,cel=(.022,.022,.026),polos=None):
    b='clothes/male_casualsuit03/male_casualsuit03';m=bajuuv(nm+'_baju',b,(polos,.12,.7) if polos else (batik_(tn),-2,.0),(cel,.03,.35),.5);o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o;istirahat(o,h.H['lowerleg01.L'].z);nk=h.H['neck01']
    buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y);bahu_(h)
    if besar:   # kegedean: kain menjauh dari badan, makin ke bawah makin lebar
        at=o.data.attributes['atas'].data;N=[v.normal.copy() for v in o.data.vertices];hz=h.H['upperleg01.L'].z;K=[k.data for k in o.data.shape_keys.key_blocks] if o.data.shape_keys else []
        for i,v in enumerate(o.data.vertices):
            if at[i].value>.5:
                q=min(1,max(0,(nk.z-.06-v.co.z)/.25));d=V((N[i].x,N[i].y,N[i].z*.3))*besar*q+V((0,0,-besar*1.6*q*(abs(v.co.x)<.2)));v.co=v.co+d
                for k in K:k[i].co=k[i].co+d
    sepatu_(h);return h
def kamub():   # tokoh utama: muka sama persis dengan kamu(), bajunya batik bapak
    s=open(TD+'tokoh_KUNCI_v7.py').read().split('def kamu():')[1].split("    lt=h.H['lowerleg01.L']")[0];g={**globals()};exec(compile('def _km():'+s+'    return h','km','exec'),g);h=g['_km']()
    kemejabatik(h,'km',(1.25,.62,.22),.030);HM.append(h);return h
def pria(nm,X,w,tua,kulit,ramb='short02',tn=(1,1,1),peci=0,kumis=0,abu=0,polos=None,cel=(.022,.022,.026),wr=(.24,.21,.19),besar=0):
    X=X+[('macrodetails/asian-male-young',-tua),('macrodetails/asian-male-old',tua),('neck/neck-double-decr',.6)]+D2('eyes/eye-scale-incr',.85);Tokoh.cv=.90;Tokoh.lgn=1.05
    h=Tokoh(nm,skin=KL_,shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=True,extra=X,weight=w);buang(h,'baju','celana','bulu');h.cm0,h.nk0=0,.2;h.u=0
    dasar(h,'middleage_lightskinned_male_diffuse' if tua>.4 else 'young_lightskinned_male_diffuse3',kulit);kumis and kumis2(h,(.03,.027,.025))
    ramb and pakai(h,'ramb',f'hair/{ramb}/{ramb}',helai_(nm+'_ramb',f'hair/{ramb}/{ramb}_diffuse.png',wr,.5,abu=abu),sub=1);peci and peci_(h);kemejabatik(h,nm,tn,besar,cel,polos);HM.append(h);return h
def jas_(h,nm,atas,bawah):   # setelan jas resmi
    b='clothes/male_elegantsuit01/male_elegantsuit01';m=kain_(nm+'_jas',b,atas,rough=.6,sheen=.2);o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o;istirahat(o);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y);return m
def mc():
    h=pria('mc',[('head/head-square',.35),('head/head-fat-incr',.55),('nose/nose-volume-incr',.35),('mouth/mouth-scale-horiz-incr',.45)],.6,.35,(.63,.47,.37),'short04',polos=(.23,.018,.035),wr=(.18,.15,.14));dasikupu(h,(.75,.52,.12));return h
def dasikupu(h,c):
    z=h.H['neck01'].z-.030;y=dadaY(h,0,z)-.032;m=mat('dkp',c,.3,coat=.5)
    for s in(-1,1):o=h.headobj('dk',[V((0,y,z-.008)),V((0,y,z+.008)),V((s*.045,y-.004,z+.024)),V((s*.045,y-.004,z-.024)),V((s*.02,y-.016,z))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],m,1);o.vertex_groups['head'].name='spine01'
    o=h.headobj('dk2',*ell((0,y-.008,z),(.011,.010,.013),12,8),m,0);o.vertex_groups['head'].name='spine01'
def melati(h,P,m,r=.0085,bone='spine01'):   # untaian melati
    vs=[];fs=[]
    for p in P:a,f=ell(tuple(p),(r,r,r*1.25),8,6);b=len(vs);vs+=a;fs+=[tuple(b+k for k in q) for q in f]
    o=h.headobj('mlt',vs,fs,m,0);o.vertex_groups['head'].name=bone;return o
MLT=lambda:mat('melatim',(.90,.88,.78),.6,sheen=.3);EMS=lambda:mat('emasp',(.86,.56,.16),.22,metal=1)
def untaidada(h,w,zb,n=40,maju=.036):   # kalung melati: lengkung di dada
    zn=h.H['neck01'].z;L=[]
    for i in range(n+1):u=-1+2*i/n;x=w*u;z=zn-.025-zb*(1-abs(u)**2.1);r=h.bv.ray_cast(V((x,-.8,z)),V((0,1,0)));L.append(V((x,(r[0].y if r[0] else dadaY(h,x,z))-maju,z)))
    return melati(h,L,MLT())
def pengantinp():   # pengantin cowok, 20-an, putih-emas
    h=pria('pgp',[('head/head-oval',.45),('chin/chin-prominent-incr',.25),('nose/nose-scale-horiz-decr',.15),('mouth/mouth-angles-up',.15)],-.05,-.15,(.72,.54,.42),'short02',peci=1,polos=(.80,.77,.70),cel=(.74,.71,.64),wr=(.20,.16,.14))
    m=bpy.data.materials['peci2'].copy();m.name='peciputih';B=bsdf(m);B.inputs['Base Color'].default_value=(.85,.82,.74,1)
    for l in list(B.inputs['Base Color'].links):m.node_tree.links.remove(l)
    for o in h.o.children:
        if 'peci2' in o.name:
            o.data.materials[0]=m;z=[v.co.z for v in o.data.vertices];z0,z1=min(z),max(z);A=np.array([v.co[:] for v in o.data.vertices][:64]);c=A.mean(0);vs=[];fs=[]
            for k,(q,dz) in enumerate(((1.02,.006),(1.035,.008),(1.035,.030),(1.02,.032))):
                for p in A:vs.append(V((c[0]+(p[0]-c[0])*q,c[1]+(p[1]-c[1])*q,p[2]+dz)))
                if k:
                    for i in range(64):a=(k-1)*64+i;b=(k-1)*64+(i+1)%64;fs.append((a,b,b+64,a+64))
            h.headobj('pitae',vs,fs,EMS(),0);break
    untaidada(h,.085,.24);z=h.H['spine01'].z-.02
    for i in range(4):   # kancing emas
        zz=z+.07-.075*i;y=dadaY(h,0,zz)-.028;o=h.headobj('kcg',*ell((0,y,zz),(.0085,.005,.0085),12,8),EMS(),0);o.vertex_groups['head'].name='spine02' if i>1 else 'spine01'
    return h
def pengantinw():   # pengantin cewek, 20-an, hijab putih + mahkota
    X=[('head/head-oval',.55),('nose/nose-scale-horiz-decr',.25),('nose/nose-point-up',.3),('mouth/mouth-lowerlip-volume-incr',.25),('chin/chin-prominent-decr',.1)]+D2('eyes/eye-scale-incr',1.35)+D2('eyes/eye-height2-incr',.3)
    h=emak('pgw',X,(.86,.83,.77),'bunga_pink.png',(.82,.78,.70),-.15,(.80,.60,.48),'pgw',tua=-.12,panjang=.30);h.nk0=.2;m=h.shirt.data.materials[0];B=bsdf(m)
    for l in list(B.inputs['Base Color'].links):m.node_tree.links.remove(l)
    B.inputs['Base Color'].default_value=(.84,.80,.72,1);e=(h.eyeC[0]+h.eyeC[1])*.5;R=.098;zt=e.z+.060;cy=float(h.headP[:,1].mean())+.004;g=EMS();vs=[];fs=[];N=60   # siger: tajuk di depan
    for i in range(N+1):
        a=-pi/2+(i/N-.5)*2.5;u=abs(i/N-.5)*2;t=.105*(1-u**1.6)+.022+.020*abs(sn(i/N*pi*7));d=V((cs(a),sn(a)*1.12,0));p=V((0,cy,zt+.020*(1-u)))+d*R*1.10
        vs+=[p,p+d*.006+V((0,0,t*.5)),p+d*-.004+V((0,0,t))]
        if i:b=i*3;fs+=[(b-3,b,b+1,b-2),(b-2,b+1,b+2,b-1)]
    o=h.headobj('siger',vs,fs,g,0);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.004;pm=mat('prmt',(.55,.03,.10),.08,coat=1);L=[]
    for i in range(7):a=-pi/2+(i-3)*.30;u=abs(i-3)/3.;L.append(V((0,cy,zt+.045+.030*(1-u)))+V((cs(a),sn(a)*1.12,0))*(R*1.10+.010))
    [h.headobj('prm',*ell(tuple(p),(.0075,.0075,.010),10,8),pm,0) for p in L]
    for s in(-1,1):   # melati menjuntai di samping
        x=s*(R+.004);melati(h,[V((x+s*.004*sn(k),cy-.055,e.z+.045-.0165*k)) for k in range(18)],MLT(),.0075,'head')
    return h
def penerima():
    X=[('head/head-round',.4),('nose/nose-point-up',.35),('mouth/mouth-angles-up',.25),('chin/chin-prominent-decr',.2)]+D2('eyes/eye-scale-incr',1.2)+D2('cheek/cheek-volume-incr',.35);h=emak('pnr',X,(.76,.36,.40),'bunga_pink.png',(.30,.07,.10),.05,(.74,.55,.43),'pnr',tua=-.05,panjang=.30);h.nk0=.2;return h
def heboh_():return tante()
def ibuompreng():return ibu2(1)
def bapaknangis():return bapak2(1)
def supirm():return pria('spm',[('head/head-triangular',.4),('head/head-fat-decr',.4),('nose/nose-scale-vert-incr',.3)],-.35,.05,(.55,.40,.30),'short03',(.50,.90,1.35),wr=(.20,.15,.13))
def bonceng():return pria('bcg',[('head/head-round',.9),('head/head-fat-incr',.9),('nose/nose-scale-horiz-incr',.3)],1.1,.15,(.68,.50,.39),'short01',(.60,1.15,.55))
lerp_=lambda a,b,u:a+(b-a)*min(1,max(0,u))
def gambar2_(n,f):
    m=mat(n,(1,1,1),.6);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f,check_existing=True);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color']);return m
def jalan_(h,w,**k):   # jalan sok gagah: lengan mengayun lebar
    fz=h.H['foot.L'].z;s=sn(w);p=dict(root=((.02*s,0,-.030+.022*abs(cs(w))),(0,0,.06*s)))
    for q,sg,f in(('.L',1,w),('.R',-1,w+pi)):
        u=(f/(2*pi))%1;y=-.26+.52*(u/.6) if u<.6 else .26-.52*ez((u-.6)/.4);z=0 if u<.6 else .11*sn(pi*(u-.6)/.4);r=(.55*max(0,(u-.42)/.18) if u<.6 else .55*(1-(u-.6)/.4)-.25*sn(pi*(u-.6)/.4));p['foot'+q]=((sg*.085,y,fz+z),(sg*.12,-1,.1),(r,0,0));a=cs(f)*.42;p['hand'+q]=((sg*.30,-.05-a*.55,h.H['upperleg01.L'].z+.06+abs(a)*.14),(sg*1,.6,.1),(sg*-.05,-.35-a*.5,-.9),(-sg,0,0));p['curl'+q]=.45
    p.update(k);diri(h,**p)
