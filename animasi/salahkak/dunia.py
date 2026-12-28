"""Salah Manggil Kak: bapak gondrong, mbak, tukang parkir, ibu warung, istri, warga; benda yang terbang."""
MUKA[7]=('gondrong_kaget.png',.2207,(0,-.024))
# ---------- tokoh ----------
def gondrong():
    h=pria('gdg',[('head/head-rectangular',.3)],.40,.45,(.62,.45,.345),'short04','male_casualsuit02',(.36,.025,.045),(.05,.055,.075));tempel(h,7);h.rb=Kuncir(h,cukur=0,n=150);return h
def mbak():
    os.environ['HJ']='0';h=emak('mbk',[('head/head-oval',.4)],(.93,.90,.82),'bunga_pink.png',(.05,.055,.075),.15,(.72,.52,.38),'mbk',tua=.0);os.environ.pop('HJ');h.shirt.data.materials[0]=mat('mbkmerah',(.36,.025,.045),.85);d_=h.shirt.modifiers.new('D','DISPLACE');d_.strength=.014;d_.mid_level=0;tempel(h,6,sk=1.0);h.rb=Kuncir(h,cukur=0);return h
def parkiran(topi_=1):
    h=pria('pkr',[('head/head-round',.4)],.15,.25,(.56,.40,.30),'short01','male_casualsuit02',(.95,.27,.02),(.10,.10,.13));tempel(h,3);tulisbaju(h,'PARKIR',h.H['neck01'].z-.19,-.15,.055,mat('pkt',(1,.95,.55),.5,emit=.2),0,0);h.tp=topilepas(h,(.95,.62,.03)) if topi_ else None;[setattr(o,'hide_render',True) for o in h.o.children if any(q in o.name for q in RBT)];return h
def ibuwarung():h=emak('tante',[('head/head-round',.4)],(.10,.42,.40),'bunga_pink.png',(.05,.10,.20),.6,(.70,.51,.39),'tante',tua=.4);tempel(h,2);return h
def istrinya():return istri()
def kpM(h):return h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()
def topilepas(h,c):   # topi benda lepas; asal = tengah kepala setinggi dahi
    e_=(V(h.eyeC[0])+V(h.eyeC[1]))/2;z0=e_.z+.040;q=h.headP[np.abs(h.headP[:,2]-z0)<.02];y0,y1=q[:,1].min(),q[:,1].max();rx=np.abs(q[:,0]).max()+.016;ry=(y1-y0)/2+.016;hh=h.top-z0+.022;e=emp();m=mat('tpl%d'%int(c[1]*99),c,.7);vs=[];fs=[];N=40;J=10
    for j in range(J+1):
        b=j/J*pi/2
        for i in range(N):a=2*pi*i/N;vs.append(V((rx*cs(b)**.8*cs(a),ry*cs(b)**.8*sn(a),hh*sn(b))))
        if j:fs+=[((j-1)*N+i,(j-1)*N+(i+1)%N,j*N+(i+1)%N,j*N+i) for i in range(N)]
    o=ob('tpk',vs,fs,m,e);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.006;vs=[];fs=[]
    for i in range(21):
        a=-pi/2+(i/20-.5)*2.2;k=cs((i/20-.5)*pi)
        for r_,dz in((.98,.006),(1+.62*k,-.018*k)):vs.append(V((rx*r_*cs(a),ry*r_*sn(a),dz+.004)))
        i and fs.append((2*i-2,2*i,2*i+1,2*i-1))
    o=ob('tpl',vs,fs,m,e);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.006;sph('tpb',(0,0,hh),.010,m,par=e);h.tc=V((0,(y0+y1)/2,z0));[setattr(o,'hide_render',True) for o in h.o.children if any(q in o.name for q in RBT)];MV.append(e);return e
def pasangtopi(h):up();h.tp.matrix_world=kpM(h)@MX.Translation(h.tc)
from mathutils import Matrix as MX
def senyap(h):h.hide=1
# ---------- kibas ----------
def kibasp(h,p,t,t0,ar=1,k=1.,lama=.95):
    """kepala nunduk ke satu sisi lalu dibanting ke sisi lain; ar: arah akhir (+ = ke kiri tokoh)"""
    a=ez((t-t0+.42)/.34);b=ez((t-t0)/.17);c=ez((t-t0-.20)/max(.2,lama*.42));u=a*(1-b);w=b*(1-c)
    rz=ar*k*(-.80*u+.95*w);rx=k*(.52*u-.42*w);p['neck']=(p['neck'][0]+rx*.45,p['neck'][1],p['neck'][2]+rz*.45);p['head']=(p['head'][0]+rx*.55,p['head'][1]+ar*k*(-.22*u+.20*w),p['head'][2]+rz*.55);s=p['spine'];p['spine']=(s[0]+k*(.16*u-.12*w),s[1],s[2]+ar*k*(-.30*u+.34*w));return p
def pinggang(p,h,q):   # tangan di pinggang
    s=1 if q=='.L' else -1;z=h.H['upperleg01.L'].z;p['hand'+q]=((s*.215,-.03,z+.10),(s*1,.5,-.05),(-s*.65,-.55,-.25),(0,0,-1));p['curl'+q]=.55;return p
def corong(h,p,q='.R',k=1.):   # tangan di samping mulut, manggil
    e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;s=-1 if q=='.R' else 1;p['hand'+q]=lp(p['hand'+q],((s*.125,e.y-.045,e.z-.185),(s*1,.3,-.7),(-s*.02,-.22,1),(-s*1,.15,0)),k);p['curl'+q]=lp(p['curl'+q],.22,k);return p
def ayo(h,p,t,q='.R',v=9,k=1.):return lambaian(h,p,t,q,v,k)
def lambaian(h,p,t,q='.R',v=9,k=1.,dz=0.):
    s=-1 if q=='.R' else 1;w=.10*k*sn(t*v);p['hand'+q]=((s*.36+w,-.08,h.top+.02+dz-.3*abs(w)),(s*1,.4,-.7),(w*4,-.05,1),(0,-1,0));p['curl'+q]=.08;return p
def eksp(h,t,L):
    e=L[0][1]
    for a,b in L:
        if t>=a-1e-6:e=b
    h.eks(e)
def sila(h,**k):   # duduk bersila di lantai
    hz=h.H['upperleg01.L'].z;fz=h.H['foot.L'].z;p=dasarp(h);p['root']=((0,.05,.135-hz),(.0,0,0));p['spine']=(.10,0,0);p['foot.L']=((-.12,-.30,.075),(1,-.25,.25),(0,0,-.9));p['foot.R']=((.12,-.37,.075),(-1,-.25,.25),(0,0,.9));z=.27
    p['hand.L']=((.26,-.27,z+.05),(1,.5,-.1),(-.2,-1,-.2),(0,0,-1));p['hand.R']=((-.26,-.27,z+.05),(-1,.5,-.1),(.2,-1,-.2),(0,0,-1));p.update(k);return p
# ---------- angin ----------
def hembus(d,L,c=5.,ac=.35):   # angin satu arah lokal (u,v,z) m/detik; L=[(mulai,naik,akhir,turun)]
    dw=np.array(Wd(*d))
    def f(t,P,s):
        k=max([0]+[ez((t-a)/b)*(1-ez((t-e)/g)) for a,b,e,g in L])
        if k<=0:return 0.
        x=np.linspace(0,1,s.K)[None,:,None];g_=1+ac*np.sin(t*17+P[...,:1]*9+P[...,2:]*7)+ac*.6*np.sin(t*29+s.ph[:,None,None]);return k*c*(dw*g_-s.vel)*x**.6
    return f
def pusar(L,v=5.,c=7.,up_=1.2,keluar=1.6):   # baling-baling
    def f(t,P,s):
        k=max([0]+[ez((t-a)/b)*(1-ez((t-e)/g)) for a,b,e,g in L])
        if k<=0:return 0.
        o=s.pg.mean(0);r=P-o;r=r*np.array([1,1,0]);l=np.linalg.norm(r,axis=2,keepdims=True)+.05;q=r/l;tg=np.stack([-q[...,1],q[...,0],q[...,2]*0],2);x=np.linspace(0,1,s.K)[None,:,None]
        return k*c*(tg*v*(.35+l*2.0)+q*keluar+np.array([0,0,up_])+np.array([0,0,.5])*np.sin(t*23+s.ph[:,None,None])-s.vel)*x**.5
    return f
def melayang(k=4.):return lambda t,P,s:np.array([0,0,k])   # gerak lambat: rambut lebih ringan
def gab(*F):return lambda t,P,s:sum((f(t,P,s) for f in F),0.)
def main(ps,RB,n=None):
    """RB=[(tokoh,{angin..})]; menghasilkan upd"""
    n=n or NG.get(shot,48);st={}
    def f(t):
        if not st:
            for h,kw in RB:h.rb.siap(ps,n,**kw)
            st[1]=1
        ps(t);i=int(round(t*24))
        for h,_ in RB:h.rb.pasang(i)
    return f
_acak=random.Random(8)
def daunan(n,kotak,sd=1):   # daun & kertas kecil terbawa angin
    R=random.Random(sd);M_=[mat('dt%d'%i,c,.7) for i,c in enumerate(((.22,.50,.06),(.45,.62,.08),(.75,.55,.08),(.95,.94,.90)))];L=[]
    for i in range(n):
        s=R.uniform(.022,.045);o=ob('dtb',[V((-s,0,0)),V((0,-s*.45,s*.12)),V((s,0,0)),V((0,s*.45,s*.12))],[(0,1,2,3)],M_[i%4 if i%4<3 or R.random()<.6 else 0],None,False);L.append((o,[R.random() for _ in range(6)]))
    def f(t,t0,vu=6.,vz=.7,on=1):
        for o,r in L:
            q=t-t0-r[0]*.55;(u0,u1),(v0,v1),(z0,z1)=kotak
            if q<0 or not on:o.location=(0,0,-9);continue
            sp=.7+.6*r[1];u=u0+(u1-u0)*0+vu*sp*q;o.location=W(u,v0+(v1-v0)*r[2]+.12*sn(q*7+r[3]*6),z0+(z1-z0)*r[4]+vz*q*r[5]+.10*sn(q*9+r[2]*6));o.rotation_euler=(q*13*r[1]+r[3]*6,q*9,r[4]*6+q*11)
    return f
def lempar(o,t,t0,p0,v,sp=(0,0,0),g=4.,r0=(0,0,0)):   # benda lepas; posisi lokal (u,v,z)
    q=max(0,t-t0);o.location=W(p0[0]+v[0]*q,p0[1]+v[1]*q,p0[2]+v[2]*q-.5*g*q*q);o.rotation_euler=(r0[0]+sp[0]*q,r0[1]+sp[1]*q,r0[2]+sp[2]*q+TP['r'])
def orbit(o,t,r,z,f0,w,sp=(3,2,4),k=1.,s=1.):
    f=f0-w*t;o.location=W(r*k*cs(f),r*k*sn(f)*.75,z);o.rotation_euler=(sp[0]*t,sp[1]*t,sp[2]*t);o.scale=(s,)*3
# ---------- benda ----------
def toa():   # corong di -Y
    e=emp();pt=mat('toa1',(.93,.93,.90),.35,coat=.3);mr=mat('toa2',(.85,.06,.04),.35,coat=.4);c=cyl('tc',(0,-.20,0),.035,.24,pt,r2=.125,rot=(pi/2,0,0),par=e,N=40);cyl('tr',(0,-.325,0),.132,.02,mr,rot=(pi/2,0,0),par=e,N=40);cyl('tb',(0,-.035,0),.045,.11,mr,rot=(pi/2,0,0),par=e);cyl('tm',(0,.035,0),.036,.03,pt,rot=(pi/2,0,0),par=e);box('tg',(0,-.03,-.085),(.028,.035,.10),mr,.006,par=e);cyl('tl',(0,-.329,0),.118,.004,mat('hitam',(.02,.02,.022),.45),rot=(pi/2,0,0),par=e);MV.append(e);return e
def kipasangin():
    e=emp();bi=mat('kpa',(.05,.30,.55),.35,coat=.4);pt=mat('kpb',(.92,.92,.90),.4);kr=mat('krom',(.80,.81,.83),.14,metal=1);cyl('ks',(0,0,.02),.19,.04,bi,r2=.17,par=e);cyl('kt',(0,0,.50),.018,.95,pt,par=e);cyl('kh',(0,.05,1.05),.062,.16,bi,rot=(pi/2,0,0),par=e);b=emp((0,-.07,1.05));b.parent=e;cyl('kp',(0,-.0,0),.035,.05,bi,rot=(pi/2,0,0),par=b)
    for i in range(3):
        f=i*2*pi/3;vs=[]
        for a,r_ in((-.10,.03),(-.42,.10),(-.38,.20),(.0,.225),(.30,.18),(.25,.06)):vs.append(V((r_*cs(f+a),-.012*(1 if a>0 else -1),r_*sn(f+a))))
        o=ob('kb',vs,[tuple(range(6))],mat('kpc',(.20,.62,.80),.3),b,False);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.006
    for r_ in(.08,.135,.19,.245):
        for y in(-.125,-.015):
            vs=[];fs=[];N=40
            if y>-.1 and r_<.2:continue
            for i in range(N):
                a=2*pi*i/N;d=V((cs(a),0,sn(a)));vs+=[V((0,y,0))+d*(r_+.0032*cs(q*pi/2))+V((0,.0032*sn(q*pi/2),0)) for q in range(4)];fs+=[(4*i+q,4*i+(q+1)%4,4*((i+1)%N)+(q+1)%4,4*((i+1)%N)+q) for q in range(4)]
            ob('kc',vs,fs,kr,e)
    for i in range(20):a=2*pi*i/20;o=cyl('kr',(.14*cs(a),-.127,.14*sn(a)+1.05),.0022,.215,kr,rot=(0,pi/2-a,0),bev=0,N=6,par=e)
    for o in e.children:
        if o.name.startswith('kc'):o.location.z=1.05
    MV.append(e);return e,b
def kaosj(c,s=1.,celana=0):   # jemuran: kaos / celana, gantung di z=0
    e=emp();m=mat('jm%d%d'%(int(c[0]*99),int(c[2]*99)),c,.9);P=[(-.20,0),(-.36,-.12),(-.29,-.24),(-.20,-.17),(-.21,-.62),(.21,-.62),(.20,-.17),(.29,-.24),(.36,-.12),(.20,0),(.07,-.05),(-.07,-.05)] if not celana else [(-.19,0),(-.23,-.75),(-.05,-.75),(0,-.25),(.05,-.75),(.23,-.75),(.19,0)]
    vs=[V((x*s,.003*sn(x*17+z*9),z*s)) for x,z in P];o=ob('jm',vs,[tuple(range(len(P)))],m,e,False);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.016
    for x in(-.14,.14):box('jp',(x*s,0,.015),(.02,.03,.055),mat('jpt',(.95,.75,.05),.4),.003,par=e)
    MV.append(e);return e
def tali(a,b,z,sag=.05):kabelan(W(*a,z),W(*b,z),sag,.008)
def lampugantung(n=7,u0=-2.3,u1=2.3,v=.2,z=2.72):
    k=mat('blk',(.02,.02,.022),.5);L=[]
    kabelan(W(u0-.6,v,z+.06),W(u1+.6,v,z+.06),.10,.010)
    for i in range(n):
        u=u0+(u1-u0)*i/(n-1);zz=z-.10*sn(pi*(u-u0+.6)/(u1-u0+1.2));m=mat('blb',(1,.80,.35),.3,emit=5.);cyl('bs',W(u,v,zz),.022,.06,k);L.append(sph('bl',W(u,v,zz-.075),.052,m,(1,1,1.2)))
    return bsdf(bpy.data.materials['blb']).inputs
def tikar(u,v,w=2.4,d=1.1,c=((.62,.12,.10),(.90,.80,.55)),rz=0):
    e=lk(u,v,.012,rz);n=14
    for i in range(n):box('tk',(-w/2+w*(i+.5)/n,0,0),(w/n,d,.012),mat('tk%d%d'%(i%2,int(c[i%2][0]*99)),c[i%2],.85,bump=.4,bscale=80),0,par=e)
    return e
# ---------- warga beku ----------
WG={};KS_={}
def jenis(k):
    if k in KS_:return KS_[k]
    b=k.split('_')[0];d='sila' in k
    h={'ibu':ibunya,'tante':ibuwarung,'parkir':lambda:parkiran('dadah' in k),'jual':penjual,'ayah':ayahnya,'temen':temen,'istri':istri}[b]();h.uv=(0,0,0);h.o.location=(0,0,0);h.o.rotation_euler=(0,0,0);p=sila(h) if d else dasarp(h);n=len(KS_)
    if 'dadah' in k:lambaian(h,p,.12*n,'.R' if n%2 else '.L')
    elif 'kipas' in k:p['hand.R']=((-.13,-.30,1.28 if not d else .72),(-1,.4,-.6),(.35,-.35,.8),(1,0,-.2));p['curl.R']=.7
    elif 'tepuk' in k:
        z=1.25 if not d else .70;p['hand.L']=((.035,-.30,z),(1,.4,-.5),(-.1,-.7,.7),(-1,0,0));p['hand.R']=((-.035,-.30,z),(-1,.4,-.5),(.1,-.7,.7),(1,0,0));p['curl.L']=p['curl.R']=.1
    elif 'sorak' in k:
        for q,s in(('.L',1),('.R',-1)):p['hand'+q]=((s*.30,-.06,h.top+.10),(s*1,.3,-.4),(s*.1,0,1),(0,-1,0));p['curl'+q]=1.2
    putarkepala(h,p,.0,-.03);h.pose(p);ek=h.eks
    if getattr(h,'tp',None):
        pasangtopi(h);up()
        for c in list(h.tp.children):m=c.matrix_world.copy();c.parent=h.o;c.matrix_parent_inverse=MX.Identity(4);c.matrix_world=m
        up()
    L=beku(h);KS_[k]=(L,ek);return KS_[k]
def warga(L):   # [(jenis,u,v,rz)]
    o=[]
    for k,u,v,r in L:
        e=cetak(jenis(k)[0]);e.location=W(u,v);e.rotation_euler=(0,0,r+TP['r']);o.append((e,u,v,r,k))
    return o
def goyang(G,t,a=.02,lari=(0,0)):
    for i,(e,u,v,r,k) in enumerate(G):e.location=W(u,v,.012*abs(sn(t*4+i*1.3))*(a>.03));e.rotation_euler=(a*sn(t*2.1+i*1.7)+lari[0],a*sn(t*1.7+i*2.3)+lari[1],r+TP['r']+.05*sn(t*1.3+i))
def muka_(k,e):KS_[k][1](e)
def umbul(u0,u1,v,z,sag=.18,n=22):   # bendera segitiga warna-warni
    C_=[(.85,.06,.05),(.98,.80,.08),(.08,.50,.18),(.95,.95,.92),(.85,.25,.55)];kabelan(W(u0,v,z),W(u1,v,z),sag,.007)
    for i in range(n):
        f=(i+.5)/n;u=u0+(u1-u0)*f;zz=z-sag*sn(pi*f);h=(u1-u0)/n*.42;ob('um',[W(u-h,v,zz),W(u+h,v,zz),W(u,v-.02+.05*sn(i*2.1),zz-.24)],[(0,2,1)],mat('um%d'%(i%5),C_[i%5],.8),None,False)
def rumahan(sd=4):   # halaman kampung yang rame
    halaman((.86,.62,.30),sd=sd);dirumah();umbul(-4.2,4.2,.55,2.98);umbul(-4.4,4.4,1.9 if 0 else -.9,3.75,.30,26)
    kr=mat('ppn',(.92,.90,.84),.7);kh=mat('ppn2',(.06,.25,.14),.5);box('pp',(1.22 if 0 else -1.28,2.325,1.28),(.62,.03,.46),kh,.008);box('pp',(-1.28,2.305,1.25),(.54,.01,.34),kr,0);teks('JADWAL RONDA',(-1.28,2.30,1.455),.058,mat('ppt1',(1,.92,.4),.5))
    for i in range(5):box('pg',(-1.28,2.298,1.37-.06*i),(.44-.08*(i%2),.004,.014),mat('ppt',(.15,.15,.18),.6),0)
    box('st',(.98,2.32,1.42),(.40,.012,.54),mat('st1',(.90,.20,.12),.6),0);teks('KERJA',(.98,2.31,1.52),.10,mat('ppt1',(1,.92,.4),.5));teks('BAKTI',(.98,2.31,1.40),.10,mat('ppt1',(1,.92,.4),.5))
    for x,c in((-2.75,(.10,.55,.20)),(2.62,(.10,.55,.20))):cyl('gs',(x,1.55,.34),.15,.42,mat('gs%d'%int(c[1]*9),c,.4,coat=.3),r2=.14);cyl('gs2',(x,1.55,.58),.07,.08,mat('gs%d'%int(c[1]*9),c,.4,coat=.3))
    for x,sc in((-.98,.8),(.82,.7),(-3.3,1.2),(3.45,1.2)):cyl('pt',(x,2.05,.12+.13*sc),.13*sc,.26*sc,mat('potm',(.55,.22,.10),.8),.17*sc);[sph('dp',(x+.07*sc*cs(q*2.1),2.05+.07*sc*sn(q*2.1),.12+.42*sc+.06*q*sc),.12*sc,mat('dn%d'%(q%3),[(.10,.34,.05),(.16,.42,.06),(.07,.28,.07)][q%3],.85,noise=.4,scale=5,bump=.8,bscale=9),noise=.6,seed=q+int(9*x)) for q in range(3)]
    mt=motors((.62,.05,.05),plat='B 60 KAK');mt.location=(2.95,.35,0);mt.rotation_euler=(0,0,.75);MV.remove(mt)
_jl=jalanan
def jalanan(*a,rb=(-1.7,2.5,-1.6,1.0),**k):   # motor parkir yang kena badan pemain dibuang
    _jl(*a,**k)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0]=='mtp' and o.location.z>-1:
            p=Wi(o.location)
            if rb[0]<p.x<rb[1] and rb[2]<p.y<rb[3]:bpy.data.objects.remove(o)
