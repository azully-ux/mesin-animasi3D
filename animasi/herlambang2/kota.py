"""Kota hidup di belakang sekolah & gang. Semua yang bergerak didaftarkan ke HIDUP; dipanggil tiap gambar."""
HIDUP=[]
def fasad(nm,dd,jd,malam=0,seed=0):   # gambar tembok gedung 8x8 jendela: gorden, AC, jemuran, ada yang nyala
    r=np.random.default_rng(seed);N_=512;a=np.ones((N_,N_,4),np.float32);a[...,:3]=dd;a[...,:3]*=(1+r.normal(0,.02,(N_,N_,1)));e=np.zeros_like(a);e[...,3]=1;s=N_//8
    for i in range(8):
        a[i*s:i*s+3,:,:3]*=.72
        for j in range(8):
            y,x=i*s+16,j*s+12;c=np.array(jd)*r.uniform(.6,1.5);nyala=r.random()<(.55 if malam else .06);a[y-3:y+37,x-3:x+43,:3]=np.array(dd)*.55;a[y:y+34,x:x+40,:3]=c
            if r.random()<.45:g=r.integers(8,20);a[y:y+34,x:x+g,:3]=np.array([(.75,.70,.58),(.55,.25,.20),(.30,.45,.42)][r.integers(3)])
            a[y:y+34,x+19:x+21,:3]=np.array(dd)*.5
            if nyala:e[y:y+34,x:x+40,:3]=np.array([(1,.66,.28),(1,.80,.50),(.55,.80,1)][r.choice(3,p=[.5,.35,.15])])*r.uniform(.5,1)
            if r.random()<.3:a[y-12:y-3,x+22:x+40,:3]=(.80,.80,.78)
            if r.random()<.22:
                for q in range(4):a[y-6:y+8,x+q*10:x+q*10+8,:3]=np.array([(.8,.2,.15),(.9,.7,.15),(.25,.5,.75),(.85,.85,.85)])[r.integers(4)]
    def gmb(k,z):im=bpy.data.images.new(nm+k,N_,N_,float_buffer=True);im.pixels.foreach_set(np.ascontiguousarray(np.clip(z,0,1),dtype=np.float32).ravel());im.pack();return im
    m=mat(nm,dd,.85);T=m.node_tree;b=bsdf(m);q=T.nodes.new('ShaderNodeTexImage');q.image=gmb('a',a*np.array([1.1 if malam else 1]*3+[1]));T.links.new(q.outputs[0],b.inputs['Base Color'])
    if malam:q=T.nodes.new('ShaderNodeTexImage');q.image=gmb('e',e);T.links.new(q.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.0
    else:b.inputs['Emission Color'].default_value=(.45,.62,.92,1);b.inputs['Emission Strength'].default_value=.10   # kabut siang
    return m
def gedung(x,y,w,d,h,m,sd=0,atap=1):
    vs=[(x-w/2,y-d/2,0),(x+w/2,y-d/2,0),(x+w/2,y+d/2,0),(x-w/2,y+d/2,0)];vs+=[(a,b,h) for a,b,_ in vs];fs=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)];o=ob('gdg',[V(v) for v in vs],fs,m);u=o.data.uv_layers.new(name='u');r=random.Random(sd);o1=r.randrange(8)/8;o2=r.randrange(8)/8
    for p in o.data.polygons:
        p.use_smooth=False
        for li,(a,b) in zip(p.loop_indices,((0,0),(1,0),(1,1),(0,1))):l=(w if p.index in(0,2) else d);u.data[li].uv=(o1+a*max(1,round(l/2.6))/8,o2+b*max(1,round(h/2.9))/8) if p.index<4 else (.005,.005)
    L=[o]
    if atap:
        L.append(cyl('trn',(x+w*.22,y-d*.25,h+1.0),.75,1.5,mat('toren',(.90,.34,.05),.5),bev=0));L.append(box('kpl',(x-w*.2,y,h+.9),(w*.35,d*.4,1.8),mat('atpk',(.55,.52,.48),.9),0))
        if r.random()<.6:L.append(cyl('ant',(x-w*.3,y-d*.3,h+2.8),.06,5.6,mat('antm',(.65,.10,.08),.5),bev=0))
    for o in L:o.visible_shadow=False
    return o
def mobil(jenis,c,malam=0):   # menghadap +x
    e=emp((0,0,-50));L,W_,H_,z0=dict(sedan=(4.2,1.7,.75,.35),angkot=(4.0,1.7,1.65,.32),bus=(9.5,2.4,2.75,.45),truk=(6.5,2.3,2.6,.5))[jenis];b=mat('mb%s%d'%(jenis,int(c[0]*99+c[2]*9)),c,.3,coat=.6);kc=mat('mbk',(.06,.10,.14),.1,coat=1);box('b',(0,0,z0+H_/2),(L,W_,H_),b,.12,par=e)
    if jenis=='sedan':box('b2',(-.15,0,z0+H_+.28),(2.2,1.5,.60),kc,.14,par=e);box('b3',(-.15,0,z0+H_+.60),(1.9,1.4,.06),b,.02,par=e)
    elif jenis!='truk':box('k',(.1,0,z0+H_*.70),(L*.92,W_+.02,H_*.32),kc,.03,par=e);box('st',(0,0,z0+H_*.33),(L*1.002,W_+.03,.14),mat('mbs',(.95,.92,.85),.5),0,par=e)
    else:box('k',(L*.42,0,z0+H_*.72),(L*.17,W_+.02,.7),kc,.03,par=e)
    for x in(-L*.32,L*.32):cyl('r',(x,0,.34),.34,W_+.06,mat('bn',(.02,.02,.022),.8),rot=(pi/2,0,0),bev=.02,par=e)
    [sph('lm',(L/2+.02,s*W_*.33,z0+.35),.13,NS('lmpd',(1,.92,.70),14 if malam else 1.5),par=e) for s in(-1,1)];[sph('lb',(-L/2-.02,s*W_*.36,z0+.40),.10,NS('lmpb',(1,.05,.03),7 if malam else 1.),par=e) for s in(-1,1)];return e
def motor2(c,malam=0):
    e=emp((0,0,-50));m=mat('mt%d'%int(c[0]*99),c,.3,coat=.6);h=mat('bn',(.02,.02,.022),.8);[cyl('r',(x,0,.28),.28,.10,h,rot=(pi/2,0,0),bev=.02,par=e) for x in(-.6,.6)];box('b',(0,0,.60),(1.1,.28,.32),m,.10,par=e);box('b2',(.52,0,.78),(.16,.36,.55),m,.06,par=e);box('o',(-.12,0,1.12),(.30,.44,.62),mat('jk%d'%int(c[2]*99),(.75-c[0]*.5,.45,.15),.9),.12,par=e);sph('hl',(-.06,0,1.60),.17,mat('hlmm',(.9,.9,.88),.2,coat=1),par=e);box('t',(.2,0,1.18),(.55,.50,.10),mat('jk%d'%int(c[2]*99),c,.9),.04,par=e);sph('lm',(.64,0,.86),.09,NS('lmpd',(1,.92,.70),14 if malam else 1.5),par=e);return e
def lalulintas(y,arah,v,isi,jarak=11.,z=0.):   # antrean kendaraan, muter terus
    P=len(isi)*jarak
    for o in isi:o.rotation_euler.z=0 if arah>0 else pi
    def f(t):
        for i,o in enumerate(isi):
            x=(i*jarak+(i*37%5)*.9+t*v)%P-P/2;o.location=(arah*x,y,z+.02*sn(t*13+i))
    HIDUP.append(f)
def awan(n,y0,z0,sd=1,lb=60):
    r=random.Random(sd);m=NS('awn',(.97,.98,1.),1.12);A=[]
    for i in range(n):
        e=emp((0,0,0));s=r.uniform(.8,1.7);[sph('aw',(s*r.uniform(-4.5,4.5),0,s*r.uniform(-.4,1.0)),s*r.uniform(1.4,2.7),m,(1.25,.3,.62),noise=.25,seed=k+i*9,par=e) for k in range(8)];A.append((e,r.uniform(-lb,lb),z0+r.uniform(0,16),r.uniform(.5,1.1)))
    HIDUP.append(lambda t:[setattr(e,'location',(((x+t*v+lb)%(2*lb))-lb,y0,z)) for e,x,z,v in A])
def burung(n,c,sd=3):   # kawanan burung ngepak
    r=random.Random(sd);m=NS('brg',(.05,.06,.09),1.);B_=[]
    for i in range(n):o=ob('br',[V((0,.16,0)),V((0,-.18,0)),V((.55,.02,.1)),V((-.55,.02,.1))],[(0,1,2),(1,0,3)],m);B_.append((o,r.uniform(-2.6,2.6),r.uniform(-1.3,1.3),r.random()*6,r.uniform(7,9)))
    def f(t):
        for o,a,b,p,w in B_:
            z=.42*sn(t*w*2+p);o.data.vertices[2].co.z=z;o.data.vertices[3].co.z=z;o.data.update();o.location=(c[0]+((t*3.2+4)%26)-13+a+.2*sn(t+p),c[1],c[2]+b+.8*sn(t*.5)+.15*sn(t*2+p));o.rotation_euler=(.5,0,-pi/2)
    HIDUP.append(f)
def layangan(x,y,z,c,ph=0):
    m=NS('ly%d'%int(c[0]*99+c[2]*9),c,1.);e=emp((x,y,z));ob('ly',[V((0,0,.8)),V((.62,0,.1)),V((0,0,-.9)),V((-.62,0,.1))],[(0,1,2,3)],m).parent=e;ek=[box('ek',(0,0,-1.1-.42*i),(.20,.02,.30),m,0,par=e) for i in range(5)]
    def f(t):
        e.location=(x+.9*sn(t*.9+ph),y,z+.5*sn(t*1.3+ph));e.rotation_euler=(0,.35*sn(t*1.6+ph),0)
        for i,o in enumerate(ek):o.location.x=.10*(i+1)*sn(t*4+ph-i*.7)
    HIDUP.append(f)
def kereta(y,z,arah=1,v=9.):   # kereta layang
    bt=mat('btn',(.58,.57,.54),.9);L=[box('rel',(0,y,z-.5),(150,2.6,1.0),bt,0),box('rel2',(0,y-1.35,z+.25),(150,.12,.6),bt,0)]+[cyl('tng',(x,y,z/2-.5),.6,z-1,bt,bev=0) for x in range(-60,61,12)];e=emp((0,y,z));w=mat('krt',(.92,.93,.94),.25,coat=.6);kc=mat('mbk',(.06,.10,.14),.1,coat=1)
    for i in range(5):X=(i-2)*8.2;L+=[box('g',(X,0,1.55),(8.0,2.2,2.6),w,.25,par=e),box('gk',(X,0,1.95),(7.2,2.24,.85),kc,.05,par=e),box('gs',(X,0,.72),(8.0,2.25,.28),mat('krs',(.90,.18,.06),.4),.02,par=e)]
    for o in L:o.visible_shadow=False
    HIDUP.append(lambda t:setattr(e,'location',(arah*(((t*v+10)%90)-45),y,z)))
def kota():
    W_=[fasad('fs%d'%i,c,j,0,i) for i,(c,j) in enumerate((((.78,.62,.44),(.12,.20,.27)),((.70,.72,.72),(.10,.24,.36)),((.74,.40,.30),(.12,.16,.20)),((.50,.62,.60),(.08,.18,.22)),((.84,.78,.62),(.16,.24,.28))))];r=random.Random(11)
    x=-46
    while x<46:w=r.uniform(5.5,9);gedung(x+w/2,r.uniform(36,44),w,7,r.uniform(17,34),W_[r.randrange(5)],int(x*7));x+=w+r.uniform(-.2,1.6)
    x=-50
    while x<50:w=r.uniform(5,8);gedung(x+w/2,r.uniform(-34,-29),w,7,r.uniform(6,19),W_[r.randrange(5)],int(x*5)+3);x+=w+r.uniform(0,1.4)
    for s in(-1,1):
        y=-14
        while y<30:w=r.uniform(6,9);gedung(s*r.uniform(20,23),y+w/2,6.5,w,r.uniform(8,20),W_[r.randrange(5)],int(y*3)+s);y+=w+r.uniform(.2,1.5)
    kereta(27,12.6);awan(7,56,26,1);awan(6,-54,20,2);burung(9,(0,24,15.5));burung(8,(0,-22,9.5),5);layangan(-5.5,24,17,(.95,.15,.10));layangan(7.5,25,19,(.98,.75,.08),2);layangan(-6,-20,9.5,(.10,.65,.45),1);layangan(5,-22,11.5,(.95,.35,.08),3)
    box('jln',(0,-20.5,.02),(120,8,.04),mat('asp2',(.12,.12,.13),.8),0);[box('mrk',(i*4,-20.5,.045),(2,.14,.01),mat('garis',(.82,.82,.78),.8),0) for i in range(-9,10)]
    lalulintas(-18.6,1,6.,[mobil('angkot',(.05,.45,.25)),motor2((.75,.05,.05)),mobil('bus',(.88,.40,.05)),mobil('sedan',(.80,.80,.82)),motor2((.10,.10,.12)),mobil('truk',(.85,.65,.08))],9.5);lalulintas(-22.4,-1,7.,[mobil('bus',(.72,.08,.06)),mobil('sedan',(.60,.06,.05)),motor2((.05,.30,.10)),mobil('angkot',(.85,.60,.05)),mobil('sedan',(.10,.11,.12))],10.)
    tg=mat('tlk',(.28,.27,.26),.8)
    for x in(-16,-5.2,5.2,16):
        for o in(cyl('tl',(x,-16.0,3.6),.11,7.2,tg,bev=0),box('tl2',(x,-16,6.7),(1.8,.12,.12),tg,0)):o.visible_shadow=False
    for k in range(4):
        vs=[V((-24+i*1.0,-16+(k-1.5)*.02,6.75+.22*(k%2)-.45*(1-(((i*1.0-24+26.4)%10.6)/5.3-1)**2)+.12*(k//2))) for i in range(49)];vv=vs+[v+V((0,0,.05)) for v in vs];ob('kbl',vv,[(i,i+1,i+50,i+49) for i in range(48)],HT()).visible_shadow=False
def murid_ngobrol():   # murid nongkrong di teras sekolah
    L=[Baris(n,x,y,r,('diri','tengok','tengokR')) for n,x,y,r in(('mr1',-4.6,7.6,1.2),('sw0',-3.9,7.8,-1.0),('mr3',3.9,7.5,1.1),('sw1',4.6,7.7,-1.2),('mr0',-2.6,8.3,.2),('mr2',2.9,8.4,-.3))]
    def f(t):
        for i,b in enumerate(L):b.pose(('diri','tengok','tengokR','tengok')[int(t*.9+i*1.7)%4])
    HIDUP.append(f)
def gang_hidup(isi=1):   # ujung gang: jalan besar malam yang rame
    for o in list(bpy.data.objects):
        if o.name.split('.')[0]=='ug':o.location.z=-90
    W_=[fasad('fm%d'%i,c,(.03,.04,.07),1,i+20) for i,c in enumerate(((.36,.30,.24),(.24,.27,.32),(.34,.20,.16)))];x=-14
    for i,(w,h) in enumerate(((5,11),(4.5,15),(5,9.5),(5.5,17),(5,12),(5,14))):gedung(x+w/2,21+i%2*2,w,5,h,W_[i%3],i);x+=w+.15
    box('lgn',(0,60,15),(160,.1,90),NS('lgn',(.06,.13,.34),1.),0);box('jl2',(0,13,-.04),(50,9,.1),mat('asp',(.05,.05,.055),.22),0)
    for x,z,c,s in((-1.0,3.2,(1,.12,.30),'KOPI'),(1.1,2.5,(.15,1,.55),'PULSA'),(.1,4.6,(1,.70,.12),'BAKSO')):box('pp',(x,18.0,z+.2),(1.9,.12,.9),mat('ppn',(.02,.02,.03),.6),.03);teks(s,(x,17.9,z),.52,NS('nn'+s,c,5.))
    [(cyl('tll',(x,9.6,2.6),.06,5.2,HT(),bev=0),sph('tlb',(x,9.6,5.2),.18,NS('lpj2',(1,.75,.40),16))) for x in(-2.2,2.3)];light('AREA',(0,13,7),(0,13,0),1500,5,(1,.72,.42));light('AREA',(0,17,16),(0,21,8),1400,8,(.35,.52,1))
    if isi:light('AREA',(-.9,-1.6,2.6),(0,1.2,1.4),26,.8,(.55,.70,1));dunia((.10,.17,.36),.9)
    lalulintas(11.4,1,5.5,[motor2((.75,.05,.05),1),mobil('angkot',(.05,.45,.25),1),motor2((.1,.3,.6),1),mobil('sedan',(.8,.8,.82),1)],5.5);lalulintas(14.2,-1,6.5,[mobil('sedan',(.6,.06,.05),1),motor2((.05,.3,.1),1),mobil('angkot',(.85,.60,.05),1),motor2((.7,.5,.1),1)],5.5)
def teras_hidup():   # sangkar burung goyang, laron muter di lampu, sorot motor lewat
    e=emp((1.18,1.55,2.75));k=mat('sgk',(.45,.26,.08),.6);cyl('tli',(0,0,-.15),.006,.3,HT(),par=e,bev=0);cyl('sa',(0,0,-.75),.17,.03,k,par=e);cyl('sb',(0,0,-.33),.17,.03,k,par=e);[cyl('j',(.16*cs(a*pi/8),.16*sn(a*pi/8),-.54),.005,.42,k,par=e,bev=0) for a in range(16)];b=sph('bu',(0,0,-.62),.055,mat('bur',(.90,.62,.06),.8),(1,1.5,1),par=e);L=[sph('lr',(0,0,-9),.010,NS('lrn',(1,.85,.55),3)) for _ in range(7)];m=light('AREA',(-6,-3.4,1.2),(0,2,1.2),1,.5,(1,.90,.70))
    def f(t):
        e.rotation_euler=(.05*sn(t*1.7),.10*sn(t*1.4),0);b.location=(.05*sn(t*2.2),0,-.62+.05*max(0,sn(t*5)));u=((t+1.)%3.4)/2.4;m.location.x=-6+12*u;m.data.energy=170*max(0,sn(pi*min(1,u)))
        for i,o in enumerate(L):a=t*(5+i*.7)+i*2;o.location=(.20*cs(a)*(1+.4*sn(t*3+i)),1.28+.15*sn(a),2.52+.12*sn(a*1.3+i))
    HIDUP.append(f)
_sek=sekolah;_gg=gang
def sekolah():F=_sek();kota();shot in('S2','S3','S3b','S4','S5','S6') and murid_ngobrol();return F
def gang():r=_gg();gang_hidup();return r
