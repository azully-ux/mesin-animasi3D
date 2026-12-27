"""Kabur dari Tukang Parkir. python3 set.py SHOT awal akhir folder (env: BG, FR, PC, SPP, TH, FULL)"""
import os,sys,json
TR='/home/user/animasi/terowongan';sys.path.insert(0,TR);__file__=TR+'/adegan.py'
_s=open(TR+'/adegan.py').read();exec(compile(_s.split("shot=sys.argv[1]")[0],'adegan.py','exec'))
from mathutils import noise as nz
from bpy_extras.object_utils import world_to_camera_view as w2c
shot=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3]);out=sys.argv[4];sn=math.sin;cs=math.cos;R=random.Random(5);pi=math.pi
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));out3=lambda u:1-(1-min(1,max(0,u)))**3
pegas=lambda u:0 if u<=0 else 1-math.exp(-9*u)*cs(13*u)
MV=[];HM=[];N1={'n':24}
def emp(loc=(0,0,0),rz=0):e=bpy.data.objects.new('e',None);S.collection.objects.link(e);e.location=loc;e.rotation_euler=(0,0,rz);return e
def ob(n,vs,fs,m,par=None,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in vs],[],fs);me.materials.append(m);smooth and me.shade_smooth();o=bpy.data.objects.new(n,me);S.collection.objects.link(o);o.parent=par;return o
def ell(c,r,nu=24,nv=14):
    vs=[];fs=[]
    for j in range(nv+1):
        t=pi*j/nv
        for i in range(nu):f=2*pi*i/nu;vs.append(V((c[0]+r[0]*sn(t)*cs(f),c[1]+r[1]*sn(t)*sn(f),c[2]+r[2]*cs(t))))
        if j:
            for i in range(nu):p=(j-1)*nu+i;q=(j-1)*nu+(i+1)%nu;fs.append((p,p+nu,q+nu,q))
    return vs,fs
def bub(n,prof,m,par=None,N=40):   # benda putar: prof=[(r,z)]
    vs=[];fs=[]
    for j,(r,z) in enumerate(prof):
        for i in range(N):f=2*pi*i/N;vs.append(V((r*cs(f),r*sn(f),z)))
        if j:
            for i in range(N):p=(j-1)*N+i;q=(j-1)*N+(i+1)%N;fs.append((p,q,q+N,p+N))
    return ob(n,vs,fs,m,par)
def teks(s,loc,size,m,rot=(pi/2,0,0),par=None):
    d=bpy.data.curves.new('t','FONT');d.body=s;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.003;d.font=bpy.data.fonts.load('/home/user/animasi/parkir/font/Jakarta800.ttf',check_existing=True);d.materials.append(m);o=bpy.data.objects.new('t',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=par;return o
def pasang(h,n,g,m,bone):o=h.headobj(n,*g,m,0);o.vertex_groups['head'].name=bone;return o
def kaca(n='kaca',c=(.7,.88,1),al=.13):
    m=mat(n,c,.03,coat=1);bsdf(m).inputs['Alpha'].default_value=al;return m
def sepatu(h,m,k=1.):
    P=h.P
    for q in('.L','.R'):f=P[(h.W['foot'+q]>.5)&(P[:,2]<h.H['foot'+q].z+.02)];lo,hi=f.min(0),f.max(0);c=(lo+hi)/2;r=(hi-lo)/2;pasang(h,'sp',ell((c[0],c[1],c[2]+.004),(r[0]*1.28*k,r[1]*1.12*k,r[2]*1.32*k)),m,'foot'+q)
def helm(h):
    e=h.eyeC[0];c=(0,h.headP[:,1].mean()+.012,e.z+.012);pasang(h,'helm',ell(c,(.158,.165,.175),40,24),kaca(),'head')
    vs=[];fs=[];N=36;z=e.z-.165
    for j,(r,dz) in enumerate(((.105,.03),(.135,.03),(.145,.0),(.135,-.03),(.10,-.035))):
        for i in range(N):f=2*pi*i/N;vs.append(V((r*cs(f),c[1]+.02+r*sn(f),z+dz)))
        if j:
            for i in range(N):p=(j-1)*N+i;q=(j-1)*N+(i+1)%N;fs.append((p,q,q+N,p+N))
    pasang(h,'kerah',(vs,fs),mat('kerahm',(.75,.76,.78),.3,metal=.6),'spine01')
    pasang(h,'ransel',ell((0,h.H['spine02'].y+.16,h.H['spine01'].z-.06),(.17,.09,.24)),mat('ranselm',(.72,.73,.75),.5),'spine02')
def kamu(bulan=0):
    h=Human('kamu',skin=(.52,.285,.165),shirt=(.80,.40,.03) if not bulan else (.72,.73,.76),pants=(.05,.075,.13) if not bulan else (.70,.71,.74),long=bool(bulan));sepatu(h,mat('sepatuk',(.75,.75,.74) if not bulan else (.8,.36,.03),.6),1.0 if not bulan else 1.18)
    if bulan:helm(h)
    HM.append(h);return h
def abang(bulan=0,laut=0,peluit=1):
    h=Human('abang',age='old',weight=.35,skin=(.36,.175,.09),shirt=(.20,.21,.225),pants=(.05,.055,.07),long=False,tipis=True)
    for o in list(h.o.children):
        if o.name.startswith('abanghelai'):bpy.data.objects.remove(o)
    sepatu(h,mat('sepatua',(.03,.03,.035),.6),1.0 if not bulan else 1.15)
    # rompi: lapisan luar terpisah, belahan depan & lubang lengan dipotong lewat alpha
    P=h.P;W=h.W;armw=sum(W[b_+q] for q in('.L','.R') for b_ in('upperarm01','lowerarm01','wrist'));hip=h.H['upperleg01.L'].z;nk=h.H['neck01'].z;zz=P[:,2];mk=(armw<.75)&(zz>hip+.03)&(W['head']<.3)&(zz<nk+.0)
    m=mat('rompi',(1,.17,.008),.75,sheen=.2);v=h.cloth('baju',base()['F']['helper-tights'],mk,m,.030,lambda p:.012*np.clip((nk-.2-p[:,2])/.35,0,1));v.name='rompi';at=v.data.attributes.new('rp','FLOAT_VECTOR','POINT')
    for k,q in enumerate(v.data.vertices):at.data[k].vector=q.co
    N=m.node_tree.nodes;L=m.node_tree.links;B_=bsdf(m);A_=N.new('ShaderNodeAttribute');A_.attribute_name='rp';X_=N.new('ShaderNodeSeparateXYZ');L.new(A_.outputs['Vector'],X_.inputs[0])
    def mt(op,p,q=None,r=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i_,u in enumerate((p,q,r)):
            if u is None:continue
            if isinstance(u,(int,float)):n.inputs[i_].default_value=u
            else:L.new(u,n.inputs[i_])
        return n.outputs[0]
    x,y,z=X_.outputs;ax=mt('ABSOLUTE',x);zb=nk-.42;dp=mt('LESS_THAN',y,float(h.H['spine02'].y)-.02)
    pita=lambda c,w:mt('LESS_THAN',mt('ABSOLUTE',mt('SUBTRACT',z,c)),w)
    st=mt('MAXIMUM',pita(nk-.235,.026),pita(nk-.375,.026));tg=mt('MULTIPLY',mt('LESS_THAN',mt('ABSOLUTE',mt('SUBTRACT',ax,.105)),.020),mt('GREATER_THAN',z,nk-.235));st=mt('MAXIMUM',st,tg)
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(st,mx.inputs[0]);mx.inputs[6].default_value=(1,.17,.008,1);mx.inputs[7].default_value=(.86,.87,.84,1);L.new(mx.outputs[2],B_.inputs['Base Color'])
    vn=mt('MULTIPLY',dp,mt('LESS_THAN',ax,mt('ADD',.012,mt('MULTIPLY',mt('MAXIMUM',mt('SUBTRACT',z,nk-.21),0.),.42))));lg=mt('GREATER_THAN',ax,.178);al=mt('SUBTRACT',1.,mt('MAXIMUM',vn,lg));L.new(al,B_.inputs['Alpha'])
    # tas pinggang: sabuk melingkar + kantong di depan samping
    zc=hip+.075;q=P[:13380][(np.abs(P[:13380,2]-zc)<.02)&(armw[:13380]<.2)&(np.abs(P[:13380,0])<.21)];rx=np.abs(q[:,0]).max()+.047;y0,y1=q[:,1].min()-.050,q[:,1].max()+.047;yc,ry=(y0+y1)/2,(y1-y0)/2;vs=[];fs=[];n=48;tl=lambda f:zc-.022*cs(f-.9)
    sq=lambda f:(rx*math.copysign(abs(cs(f))**.88,cs(f)),yc+ry*math.copysign(abs(sn(f))**.88,sn(f)))
    for k_,(o_,dz) in enumerate(((0,-.017),(.006,-.017),(.006,.017),(0,.017))):
        for i_ in range(n):f=2*pi*i_/n;u_,w_=sq(f);g_=1+o_/rx;vs.append(V((u_*g_,yc+(w_-yc)*g_,tl(f)+dz)))
        if k_:
            for i_ in range(n):p=(k_-1)*n+i_;w=(k_-1)*n+(i_+1)%n;fs.append((p,w,w+n,p+n))
    tk=mat('tasm',(.018,.018,.022),.7,bump=.3,bscale=60);pasang(h,'sabuk',(vs,fs),tk,'spine05')
    f=-pi/2+.42;u_,w_=sq(f);cz=tl(f)-.022;th=math.atan2((w_-yc)/ry**2,u_/rx**2)+pi/2;Rz=M.Rotation(th,3,'Z')
    def kt(c,r,e=.45):
        a_,b_=ell((0,0,0),(1,1,1),36,20);g=lambda t:math.copysign(abs(t)**e,t);return [Rz@V((g(v_.x)*r[0]+c[0],g(v_.y)*r[1]+c[1],g(v_.z)*r[2]+c[2]))+V((u_,w_,cz)) for v_ in a_],b_
    pasang(h,'tas',kt((0,-.030,0),(.105,.042,.070)),tk,'spine05');pasang(h,'tas2',kt((0,-.066,-.016),(.080,.018,.040)),mat('tasm2',(.045,.045,.052),.7),'spine05');pasang(h,'slet',kt((0,-.071,.040),(.078,.0045,.0035)),mat('slet',(.75,.75,.72),.3,metal=.8),'spine05');pasang(h,'lbl',kt((.03,-.085,-.016),(.022,.003,.012)),mat('lbl',(1,.55,.02),.5),'spine05')
    # topi
    z0=h.eyeC[0].z+.048;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();c=(y0+y1)/2;ry=(y1-y0)/2+.009;rx=np.abs(q[:,0]).max()+.009;top=h.top+.016-z0;vs=[];fs=[];n=40
    for j in range(9):
        u=j/8*1.5708;k=cs(u)**.55 if j<8 else .01
        for i in range(n):f=2*pi*i/n;vs.append(V((rx*k*cs(f),c+ry*k*sn(f),z0+top*sn(u)-.012*sn(f)*(1-j/8))))
        if j:
            for i in range(n):p=(j-1)*n+i;w=(j-1)*n+(i+1)%n;fs.append((p,w,w+n,p+n))
    tm=mat('topi',(.015,.05,.22),.8,sheen=.3);h.headobj('topi',vs,fs,tm,0);vs=[];fs=[]
    for i in range(17):
        f=pi+pi*i/16;ax=rx*cs(f);ay=c+ry*sn(f)
        for d in(-.003,.003):vs+=[V((ax,ay,z0+.012+d)),V((ax*1.02,ay+.075*sn(f),z0-.006-.012*abs(cs(f))+d))]
        if i:p=4*i-4;w=4*i;fs+=[(p,p+1,w+1,w),(p+2,w+2,w+3,p+3),(p+1,p+3,w+3,w+1)]
    h.headobj('lidah_topi',vs,fs,tm,0)
    mc=h.P[:13380][h.L[:13380]>.6].mean(0);vs=[];fs=[]    # kumis + peluit
    for i in range(13):
        u=-1+i/6;x=.034*u;z=mc[2]+.0165-.007*abs(u)**1.6;hh=.0062*(1-.65*abs(u))
        for d in(-1,1):p=h.bv.ray_cast(V((x,-.6,z+d*hh)),V((0,1,0)))[0] or V((x,mc[1],z));vs+=[p+V((0,-.006,0)),p+V((0,.004,0))]
        if i:p=4*i-4;w=4*i;fs+=[(p,w,w+2,p+2),(p+1,p+3,w+3,w+1),(p,p+1,w+1,w),(p+2,w+2,w+3,p+3)]
    h.headobj('kumis',vs,fs,mat('kumism',(.012,.01,.01),.7),0)
    if peluit:
        y=mc[1]-.028;pm=mat('peluit',(.95,.62,.02),.25,coat=.6);h.headobj('pl',*ell((0,y-.014,mc[2]-.006),(.0125,.017,.0165)),pm,0);h.headobj('pl2',*ell((0,y+.008,mc[2]+.004),(.009,.022,.006)),pm,0)
    if bulan:helm(h)
    if laut:
        pasang(h,'tabung',ell((0,h.H['spine02'].y+.19,h.H['spine02'].z+.05),(.085,.085,.30)),mat('tabungm',(.75,.6,.03),.3,coat=.5),'spine02');e=h.eyeC[0];h.headobj('masker',*ell((0,e.y-.022,e.z-.004),(.066,.030,.033),32,16),kaca('kmask',(.3,.8,1),.32),0)
        for q in('.L','.R'):f=h.H['foot'+q];pasang(h,'sirip',ell((f.x,f.y-.26,.03),(.075,.22,.014)),mat('siripm',(.02,.25,.3),.5),'foot'+q)
    HM.append(h);return h
def diri(h,**k):
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;p={'foot.L':((.10,-.01,fz),(.12,-1,0)),'foot.R':((-.10,.01,fz),(-.12,-1,0)),'hand.L':((.27,-.06,hz-.04),(.5,1,0)),'hand.R':((-.27,-.06,hz-.04),(-.5,1,0)),'curl.L':.4,'curl.R':.4,'lid':-.1};p.update(k);h.pose(p)
def kardus(par=None,loc=(0,0,0),rot=(0,0,0),s=1.,tx=True):
    e=emp(loc);e.rotation_euler=rot;e.parent=par;m=mat('kardus',(.44,.25,.11),.9,noise=.12,scale=7,bump=.3,bscale=40);vs=[];fs=[];n=10
    for d in(.006,-.006):
        for i in range(n+1):
            for y in(-.5,.5):x=i/n-.5;vs.append(V((x*.52*s,y*.36*s,d-.10*s*x*x)))
    k=2*(n+1)
    for i in range(n):p=2*i;fs+=[(p,p+2,p+3,p+1),(k+p,k+p+1,k+p+3,k+p+2),(p,k+p,k+p+2,p+2),(p+1,p+3,k+p+3,k+p+1)]
    fs+=[(0,1,k+1,k),(2*n,k+2*n,k+2*n+1,2*n+1)];ob('kd',vs,fs,m,e,False);return e
def motor(loc=(0,0,0),rz=0,kd=True):
    e=emp(loc,rz);c=mat('motorc',(.02,.28,.30),.25,coat=.9);bk=mat('hitam',(.02,.02,.022),.45);ab=mat('abu',(.35,.36,.38),.35,metal=.8);w=mat('putihm',(.8,.8,.78),.3,coat=.6)
    for y in(-.62,.62):cyl('ban',(0,y,.235),.235,.10,bk,rot=(0,pi/2,0),bev=.03,par=e);cyl('velg',(0,y,.235),.13,.112,ab,rot=(0,pi/2,0),par=e)
    ob('spk',*ell((0,-.62,.33),(.085,.25,.19)),c,e);box('garpu',(0,-.56,.52),(.10,.07,.5),bk,.02,rot=(-.25,0,0),par=e)
    ob('tameng',*ell((0,-.47,.70),(.235,.10,.37)),c,e);ob('tameng2',*ell((0,-.525,.64),(.15,.075,.22)),w,e);ob('batok',*ell((0,-.47,1.02),(.17,.10,.10)),c,e);ob('lampu',*ell((0,-.545,1.02),(.085,.05,.055)),mat('lampum',(1,.95,.8),.1,emit=1.6),e)
    cyl('stang',(0,-.42,1.06),.014,.66,bk,rot=(0,pi/2,0),par=e)
    for x in(-1,1):cyl('grip',(x*.29,-.42,1.06),.021,.13,bk,rot=(0,pi/2,0),par=e);cyl('tsp',(x*.20,-.42,1.15),.006,.2,bk,rot=(0,x*.25,0),par=e);ob('sp',*ell((x*.225,-.42,1.26),(.062,.014,.042)),ab,e);ob('sen',*ell((x*.13,-.545,.86),(.035,.025,.022)),mat('sen',(1,.35,.02),.2,coat=1),e)
    box('dek',(0,-.17,.29),(.30,.52,.06),bk,.02,par=e);ob('bodi',*ell((0,.40,.55),(.185,.50,.24)),c,e);box('jok',(0,.36,.80),(.27,.80,.11),mat('jok',(.03,.022,.02),.6),.05,par=e);box('plat',(0,-.72,.55),(.24,.012,.10),bk,.008,rot=(-.1,0,0),par=e);teks('B 2000 PRT',(0,-.731,.55),.042,mat('platt',(.9,.9,.9),.5),(pi/2-.1,0,0),e);ob('knal',*ell((.17,.55,.30),(.05,.27,.06)),ab,e);cyl('std',(-.12,.1,.15),.012,.3,bk,rot=(0,.4,0),par=e)
    if kd:kardus(e,(0,.34,.875),(0,0,.12))
    return e
def dudukmotor(h,**k):
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;p=dict(root=((0,.20,.90-hz),(.06,0,0)),spine=(.08,0,0));p.update({'foot.L':((.10,-.20,.32+fz),(.45,-1,.2)),'foot.R':((-.10,-.20,.32+fz),(-.45,-1,.2)),'hand.L':((.29,-.36,1.09),(1,.5,-.5),(0,-1,-.1),(0,0,-1)),'hand.R':((-.29,-.36,1.09),(-1,.5,-.5),(0,-1,-.1),(0,0,-1)),'curl.L':.75,'curl.R':.75});p.update(k);h.pose(p)
def tanahh(m,n=70,X=7,Y0=-4,Y1=12,amp=.05,f=1.,fn=None):
    vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1):x=-X+2*X*i/n;y=Y0+(Y1-Y0)*j/n;vs.append(V((x,y,amp*nz.fractal(V((x*f,y*f,2)),.8,2,5)+(fn(x,y) if fn else 0))))
        if j:
            for i in range(n):c=(j-1)*(n+1)+i;fs.append((c,c+1,c+n+2,c+n+1))
    return ob('tanah',vs,fs,m)
def dunia(c,s):w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1);w.node_tree.nodes['Background'].inputs[1].default_value=s
BGS=None
def toko():
    tanahh(mat('aspal',(.16,.16,.165),.9,noise=.18,scale=30,bump=.5,bscale=120),20,8,-5,9,0);dunia((.45,.68,1),.38);light('SUN',(3,-4,6),(0,0,0),2.7,col=(1,.93,.82));light('AREA',(-2.5,-3,2.5),(0,0,1),26,2)
    g=mat('garis',(.85,.85,.82),.7)
    for x in(-1.35,1.35):box('garis',(x,.3,.004),(.07,2.6,.006),g,0)
    yb=2.3;tb=mat('temboktk',(.62,.50,.34),.8,noise=.05,scale=3);box('tb',(0,yb+.3,1.9),(9,.2,3.8),tb,0);box('teras',(0,yb-.45,.07),(9,1.3,.14),tile('keramikt',(.6,.58,.54),(.55,.53,.5),(.25,.24,.22),.3),.01)
    r=mat('papanm',(.75,.03,.02),.4,coat=.5);box('papan',(0,yb+.05,2.92),(4.4,.25,.72),r,.03);box('lis',(0,yb-.09,2.50),(4.4,.05,.09),mat('kuning',(1,.62,.02),.4),.01);teks('TOKO MAJU TERUS',(0,yb-.085,2.96),.30,mat('tulis',(1,1,.95),.5,emit=.3))
    box('dalam',(0,yb+.18,1.25),(3.7,.03,2.2),mat('dalam',(.62,.55,.40),.6,emit=.35),0)
    for z in(.45,.85,1.25,1.65):
        box('rak',(0,yb+.10,z-.13),(3.6,.16,.02),mat('putihr',(.8,.8,.8),.5),0)
        for i in range(26):box('brg',(-1.7+.136*i,yb+.10,z-.12+.12),(.09,.08,R.uniform(.14,.24)),mat(f'brg{R.randrange(7)}',[(.8,.05,.03),(.05,.3,.7),(.9,.6,.03),(.05,.5,.15),(.8,.8,.8),(.6,.1,.5),(.95,.35,.05)][R.randrange(7)],.4),.008)
    k=mat('alu',(.55,.56,.58),.3,metal=.9)
    for x in(-1.85,-.62,.62,1.85):box('kus',(x,yb,1.27),(.07,.08,2.3),k,.006)
    box('kus',(0,yb,2.38),(3.8,.08,.07),k,.006);p=box('kacat',(0,yb-.01,1.25),(3.7,.01,2.2),kaca('kacat',(.8,.95,1),.10),0)
    for x in(-2.35,2.4):cyl('pot',(x,yb-.5,.33),.2,.38,mat('potm',(.45,.16,.07),.8),r2=.25);sph('dn',(x,yb-.5,.85),.36,mat('daunh',(.05,.22,.04),.8,noise=.5,scale=9),noise=.6,seed=3)
def hutan():
    tanahh(mat('rumput',(.10,.17,.035),.95,noise=.45,scale=6,bump=.9,bscale=60),60,8,-4,12,.10,.8,lambda x,y:-.04);dunia((.50,.75,.60),.36);light('SUN',(2.5,-3,5),(0,0,0),3.8,col=(1,.92,.72));light('AREA',(-2,-3,2.5),(0,0,1),50,2,(.85,1,.85))
    k=mat('kulitk',(.17,.095,.05),.95,noise=.4,scale=9,bump=1,bscale=22);D_=[mat(f'dn{i}',c,.85,noise=.5,scale=8,bump=.6,bscale=20) for i,c in enumerate(((.045,.19,.03),(.07,.26,.04),(.03,.13,.035)))]
    for i,(x,y,r) in enumerate(((-1.7,1.9,.26),(1.75,2.3,.30),(-.55,4.2,.28),(.75,5.0,.3),(-2.6,4.2,.33),(2.7,4.8,.33),(-1.5,6.5,.35),(1.7,7.2,.35),(0,8.2,.4),(-3.4,7,.4),(3.6,7.5,.4))):
        c=cyl('btg',(x,y,2.6),r,5.4,k,r2=r*.72,bev=0,N=20,rot=(R.uniform(-.05,.05),R.uniform(-.05,.05),0))
        for j in range(4):sph('dn',(x+R.uniform(-.9,.9),y+R.uniform(-.5,.8),4.2+R.uniform(-.5,1.2)),R.uniform(.8,1.2),D_[(i+j)%3],noise=.6,seed=i*4+j)
    for i in range(16):x=R.uniform(-3.4,3.4);y=R.uniform(2.4,5.5);sph('smk',(x,y,.2),R.uniform(.3,.6),D_[i%3],noise=.65,seed=50+i)
    box('jauh',(0,11.5,3),(22,.1,9),mat('jauh',(.20,.42,.16),1,emit=.35,noise=.4,scale=2),0)
    return D_
def laut():
    tanahh(mat('pasir',(.42,.36,.22),.95,noise=.15,scale=8,bump=.7,bscale=40),60,9,-4,14,.12,.9);dunia((.012,.20,.42),.75);light('SUN',(.6,-1.2,6),(0,0,0),1.9,col=(.6,.95,1));light('AREA',(-1.4,-3.2,2.6),(0,0,1.2),42,2,(.75,.97,1));box('biru',(0,13,4),(30,.1,14),mat('birul',(.006,.12,.30),1,emit=.7),0)
    C=[(.9,.18,.12),(.95,.45,.05),(.7,.12,.45),(.15,.55,.45)]
    for i in range(16):
        x=R.choice((-1,1))*R.uniform(1.0,3.2);y=R.uniform(1.2,6);m=mat(f'krg{i%4}',C[i%4],.7,bump=.6,bscale=25)
        for j in range(5):cyl('krg',(x+R.uniform(-.2,.2),y+R.uniform(-.2,.2),.25),.05,R.uniform(.4,.9),m,r2=.025,bev=0,N=10,rot=(R.uniform(-.5,.5),R.uniform(-.5,.5),0))
    for i in range(7):sph('batu',(R.uniform(-3,3),R.uniform(1.5,7),.05),R.uniform(.25,.55),mat('batul',(.14,.17,.18),.9,noise=.3,scale=6),noise=.4,seed=i)
def bulan(bumi=(1.35,9,5.6),rb=1.25):
    KW=[(-1.7,2.2,.7),(1.9,3.4,.9),(-.3,5.5,1.3),(-3.4,5.5,1.1),(3.6,7,1.2),(.9,1.6,.32),(-.95,-.6,.25),(1.5,-.4,.3)]
    def fn(x,y):
        z=0
        for cx,cy,r in KW:
            d=math.hypot(x-cx,y-cy)/r
            if d<1.5:z+=r*(.20*(d*d-1) if d<1 else .09*math.exp(-((d-1)/.18)**2)) if d<1 else 0;z+=.07*r*math.exp(-((d-1)/.2)**2)
        return z+(.9*nz.noise(V((x*.35,y*.3,5)))*max(0,(y-6)/5))
    tanahh(mat('bulanm',(.33,.33,.34),.95,noise=.16,scale=5,bump=.8,bscale=35),110,10,-4,13,.045,1.1,fn);dunia((.02,.025,.05),.6);light('SUN',(-4,-3.4,4.5),(0,0,0),4.6,col=(1,.97,.92));light('AREA',(2.4,-3,1.8),(0,0,1.1),42,2,(.6,.75,1))
    st=mat('bintang',(1,1,1),1,emit=9);vs=[];fs=[]
    for i in range(330):
        x=R.uniform(-13,13);z=R.uniform(.5,17);r=R.choice((.012,.018,.018,.03));c=len(vs);vs+=[V((x-r,14.5,z)),V((x,14.5,z-r)),V((x+r,14.5,z)),V((x,14.5,z+r))];fs.append((c,c+1,c+2,c+3))
    ob('bt',vs,fs,st)
    if bumi:
        m=mat('bumi',(.03,.15,.55),.6);N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=7;r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.50;e[0].color=(.015,.11,.50,1);e[1].position=.53;e[1].color=(.06,.28,.05,1);q=e.new(.62);q.color=(.25,.22,.08,1);L.new(t.outputs['Object'],n.inputs['Vector']);L.new(n.outputs[0],r.inputs[0]);n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=2.6;n2.inputs['Detail'].default_value=8;n2.inputs['Distortion'].default_value=1.5;r2=N.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.52;r2.color_ramp.elements[1].position=.66;L.new(t.outputs['Object'],n2.inputs['Vector']);L.new(n2.outputs[0],r2.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(r2.outputs[0],x.inputs[0]);L.new(r.outputs[0],x.inputs[6]);x.inputs[7].default_value=(.9,.93,.97,1);L.new(x.outputs[2],bsdf(m).inputs['Base Color']);L.new(x.outputs[2],bsdf(m).inputs['Emission Color']);bsdf(m).inputs['Emission Strength'].default_value=.45
        ob('bumi',*ell((0,0,0),(rb,)*3,48,32),m).location=bumi
def roket(loc=(0,0,0),rot=(0,0,0),kd=False,s=1.,api=False):
    e=emp(loc);e.rotation_euler=rot;e.scale=(s,)*3;w=mat('roketp',(.80,.80,.78),.3,coat=.7);r=mat('roketm',(.72,.03,.02),.3,coat=.8);ab=mat('abu',(.35,.36,.38),.35,metal=.8)
    pf=[(.30,.42),(.42,.55),(.52,.85),(.56,1.25),(.54,1.70),(.47,2.05)];bub('bd',pf,w,e);bub('hd',[(.475,2.05),(.40,2.32),(.27,2.60),(.10,2.86),(.001,2.95)],r,e);bub('sab',[(.545,.95),(.575,.98),(.578,1.08),(.572,1.11),(.55,1.12)],r,e);bub('noz',[(.16,.44),(.20,.30),(.28,.16),(.26,.16),(.14,.42)],ab,e);sph('uj',(0,0,2.97),.045,mat('ujung',(1,.6,.05),.3,emit=1),par=e)
    for i in range(4):
        f=pi/4+i*pi/2;c,q=cs(f),sn(f);n=V((-q,c,0))*.035;pr=[(.40,.95),(.88,.42),(.92,.0),(.74,.05),(.36,.50)];vs=[V((c*x,q*x,z))+n*k for k in(-1,1) for x,z in pr];o=ob('sirip',vs,[(0,1,2,3,4),(9,8,7,6,5)]+[(i_,(i_+1)%5,(i_+1)%5+5,i_+5) for i_ in range(5)],r,e,False);bv=o.modifiers.new('b','BEVEL');bv.width=.015;bv.segments=2
    o=bub('ring',[(.20,0),(.27,0),(.285,.03),(.27,.07),(.20,.07)],ab,e);o.location=(0,-.50,1.55);o.rotation_euler=(pi/2,0,0);o=bub('kcr',[(.001,.045),(.1,.043),(.205,.03)],mat('kcr',(.03,.14,.24),.08,coat=1),e);o.location=(0,-.51,1.55);o.rotation_euler=(pi/2,0,0)
    if kd:kardus(e,(0,-.62,1.55),(pi/2+.06,.10,0),1.22)
    if api:
        A=[bub('api',[(.22*k,0),(.27*k,-.25*k),(.20*k,-.7*k),(.07*k,-1.15*k),(.001,-1.4*k)],mat(f'api{i}',c,1,emit=g),e) for i,(k,c,g) in enumerate(((1,(1,.12,.005),1.5),(.66,(1,.42,.02),3.2)))]
        for o in A:o.location.z=.2
        return e,A
    return e
def batub(x,y,z,r,sd):return sph('batub',(x,y,z),r,mat('batubm',(.28,.28,.29),.95,noise=.2,scale=5,bump=.8,bscale=20),(1,1,1.1),noise=.45,seed=sd)
def lambai(t,f=7.54):   # aba-aba parkir: tangan memanggil
    s=sn(t*f);return {'hand.R':((-.30,-.34,1.36+.10*s),(-1,.3,-.5),(.15*s-.1,-.35-.3*s,1),(.1,1,.2)),'curl.R':.12+.12*(1-s),'hand.L':((.52,-.16,1.30-.05*s),(.6,.6,-1),(1,-.25,.25+.25*s),(0,-1,.1)),'curl.L':.08}
if shot=='A0':
    toko();A=abang();A.o.location=(0,-.35,0);cam((.12,-2.35,1.42),(.0,-.35,1.42),40,2.0,3.2)
    def upd(t):s=sn(t*7.54);diri(A,root=((0,0,.012*s),(0,0,.05*sn(t*7.54+1))),spine=(-.03,.03*s,0),neck=(0,0,.05*s),head=(-.05+.04*s,.04*s,0),naik=.6,cemas=0,jaw=.08,bahu=.1,**lambai(t))
elif shot=='A1':
    toko();m=motor((0,.1,0),.28,False);K=kamu();MV.append(m);cam((.25,-3.7,1.45),(.0,.2,1.02),36)
    def upd(t):
        u=out3(t/.62);y=2.0*(1-u)+.05;x=-1.0*(1-u);m.location=(x,y,0);m.rotation_euler=(.03*(t<.62)*sn(t*30)-.03*max(0,sn((t-.5)*9))*(t<.85)*(t>.5),0,.28+.35*(1-u));K.o.location=m.location;K.o.rotation_euler=m.rotation_euler;g=sn((t-.7)*5.2)*ez((t-.7)/.15);dudukmotor(K,neck=(0,0,.45*g),head=(-.03,0,.40*g),look=(.12*g,0),naik=.3,senyum=.8,jaw=.05)
elif shot in('A2','B'):
    if shot=='A2':toko()
    else:DD=hutan();smk=[sph('smk',(.62+x,1.0+y,.38),r,DD[i],noise=.65,seed=70+i) for i,(x,y,r) in enumerate(((-.42,.05,.42),(.10,-.05,.50),(.60,.1,.44)))]
    m=motor((.18,.25,0),.42,True);K=kamu();A=abang();K.o.location=(-.50,.0,0);K.o.rotation_euler=(0,0,.35);cam((.12,-3.75,1.42),(.02,.3,1.06),36);T0=.50 if shot=='A2' else .92
    AP=V((.70,.95,0)) if shot=='A2' else V((.66,1.35,0));A.o.rotation_euler=(0,0,-.28)
    if shot=='B':MV.extend(smk)
    def upd(t):
        w=t-T0;u=pegas(w*1.5);A.o.location=AP+V((0,0,-1.75*(1-min(1.04,u))));k=ez((w-.05)/.10);s=sn(t*7.54)
        diri(A,root=((0,0,0),(0,0,0)),neck=(0,0,.05*s),head=(-.05,.05*s,-.05),naik=.6,jaw=.08,**{**lambai(t),'hand.L':((.33,-.30,1.12),(1,.4,-.5),(-.2,-1,.25),(-.2,.3,1)),'curl.L':.15})
        if shot=='B':
            for i,o in enumerate(smk):o.rotation_euler=(0,.10*sn(w*26+i)*math.exp(-5*max(0,w))*(w>0),0)
        j=.05*sn(t*46)*k
        if shot=='A2':a={'hand.L':((.36,-.24,1.0),(1,.5,-.3),(.6,-.7,-.2),(0,0,-1)),'hand.R':((-.27,-.06,.8),(-.5,1,0))};bs=dict(neck=(.10,0,.25),head=(.12,0,.2),senyum=.6)
        else:a={'hand.R':((-.10,-.17,1.62),(-1,.2,-.3),(.9,-.1,.35),(0,1,-.2)),'hand.L':((.24,.0,.92),(1,.5,0),(-.7,-.5,-.4),(-.3,1,0))};bs=dict(neck=(-.05,0,.05*sn(t*4)),head=(-.10,.05*sn(t*4),0),senyum=1,naik=.5,lid=.7)
        c={'hand.L':((.24,-.32,1.36),(1,.3,-.5),(.1,-.3,1),(0,-1,0)),'hand.R':((-.24,-.32,1.36),(-1,.3,-.5),(-.1,-.3,1),(0,-1,0))};hd={q:(V(a[q][0]).lerp(V(c[q][0]),k),)+(c[q][1:] if k>.4 else a[q][1:]) for q in a};e=dict(neck=(0,0,.35*k),head=(-.04,j,.45*k+.0),jaw=.7*k,lid=-.5*k,naik=k,cemas=.5*k,bahu=.4*k)
        diri(K,root=((0,.06*k,.05*max(0,sn(min(1,max(0,w)/.25)*pi))),(-.06*k,0,0)),spine=(-.10*k,0,j*.3),**({**e} if k>.4 else {**bs,'bahu':.2*k}),**hd,**{'curl.L':.15,'curl.R':.2})
elif shot=='C':
    laut();K=kamu();A=abang(laut=1);sb=emp((-.34,.35,0),.12);ky=mat('selam',(.95,.52,.02),.3,coat=.8);ab=mat('abu',(.35,.36,.38),.35,metal=.8)
    ob('ks',*ell((0,.15,.80),(.58,1.15,.54),40,24),ky,sb);bub('lb',[(.36,1.22),(.43,1.24),(.44,1.30),(.40,1.33),(.35,1.32)],ab,sb);ob('kub',*ell((0,0,1.60),(.43,.43,.50),44,28),kaca('kub',(.75,.93,1),.10),sb);ob('lp',*ell((0,-.93,.78),(.12,.10,.12)),mat('lampum2',(1,.95,.75),.1,emit=5),sb)
    for x in(-.33,.33):o=bub('jd',[(.001,.03),(.11,.03),(.14,.02),(.15,-.03)],mat('jendelas',(.05,.25,.35),.1,coat=1),sb);o.location=(x,-.70,.86);o.rotation_euler=(pi/2,0,x*1.7)
    cyl('psk',(.0,.75,1.42),.035,.5,ab,par=sb);box('sr',(0,1.25,.95),(.9,.35,.05),ky,.02,par=sb);teks('KABUR 01',(0,-.955,1.0),.0001,ab,par=sb)
    gl=[sph('gl',(0,0,-9),R.uniform(.015,.045),kaca('gelem',(.85,.97,1),.30)) for _ in range(16)];MV.append(sb);cam((.06,-3.9,1.42),(.02,.2,1.12),35)
    def upd(t):
        b_=.03*sn(t*4.2);sb.location=(-.34,.35,.10+b_);sb.rotation_euler=(.02*sn(t*4.2+1),0,.12);K.o.location=sb.location;K.o.rotation_euler=sb.rotation_euler;w=t-.55;k=ez((w-.12)/.1);j=.05*sn(t*46)*k;fz=K.H['foot.L'].z;hz=K.H['upperleg01.L'].z
        K.pose(dict(root=((0,.0,.86-hz),(0,0,0)),spine=(.02-.08*k,0,0),neck=(0,0,.4*k),head=(-.03,j+.05*sn(t*4)*(1-k),.45*k),jaw=.65*k,lid=-.5*k if k>.1 else .3,naik=.3+.7*k,senyum=1-k,cemas=.5*k,bahu=.35*k,**{'foot.L':((.12,-.45,.42),(.1,-1,.5)),'foot.R':((-.12,-.45,.42),(-.1,-1,.5)),'hand.L':((.20,-.27,1.32),(1,.3,-.5),(.1,-.3,1),(0,-1,0)),'hand.R':((-.20,-.27,1.32),(-1,.3,-.5),(-.1,-.3,1),(0,-1,0)),'curl.L':.2,'curl.R':.2}))
        u=pegas(w*1.25);A.o.location=(.66+.75*(1-u),.35,-2.3+2.52*u+.04*sn(t*5));A.o.rotation_euler=(0,-.12+.05*sn(t*5),-.35);fk=.22*sn(t*7.54);h0=A.H['foot.L'].z
        p=dict(neck=(0,0,.05*sn(t*7.54)),head=(-.05,.05*sn(t*7.54),-.1),naik=.6,jaw=.06,spine=(0,.04*sn(t*7.54),0));p.update(lambai(t));p.update({'foot.L':((.11,fk,h0+.06),(.1,-1,0),(.9,0,0)),'foot.R':((-.11,-fk,h0+.06),(-.1,-1,0),(.9,0,0)),'hand.L':((.30,-.32,1.20),(1,.4,-.5),(-.2,-1,.25),(-.2,.3,1)),'curl.L':.15});A.pose(p)
        for i,o in enumerate(gl):q=(t*.55+i*.37)%1;x=-.30 if i%2 else .80;o.location=(x+.10*sn(i*2.1+t*3),.15+.2*cs(i),1.75+1.6*q) if (i%2 or w>.2) else (0,0,-9)
elif shot=='D':
    dunia((.06,.24,.65),.5);light('SUN',(-3,-4,4),(0,0,0),2.8,col=(1,.93,.82));light('AREA',(2,-3,.5),(0,0,1.5),60,2,(1,.7,.4));rk,A=roket((0,0,0),(0,0,.25),api=True);MV.append(rk);MV.extend(A);aw=mat('awan',(.95,.96,1),1,emit=.10);AW=[]
    box('lg',(0,16,3),(40,.1,30),mat('lgt',(.03,.17,.60),1,emit=.6),0)
    for i in range(12):
        e=emp();x=(-1)**i*R.uniform(1.0,2.2);y=R.uniform(-.3,4)
        for j in range(5):ob('aw',*ell((x+(j-2)*.36+R.uniform(-.1,.1),y+R.uniform(-.2,.2),R.uniform(-.1,.12)),(R.uniform(.28,.5),.35,R.uniform(.2,.36)),18,12),aw,e)
        AW.append((e,R.uniform(0,8)))
    cam((.35,-5.4,.75),(0,0,1.25),34)
    def upd(t):
        rk.location=(.02*sn(t*37.7),0,.03*sn(t*18.85));rk.rotation_euler=(.06,.10+.012*sn(t*37.7),.25)
        for i,o in enumerate(A):o.scale=(1+.08*sn(t*56.5+i),1+.08*sn(t*56.5+i),1+.22*sn(t*37.7+i*2))
        for e,z in AW:e.location.z=5.0-(z+t*12)%8
    N1['full']=1
elif shot=='E':
    bulan();roket((.72,1.7,0),(0,0,-.15));K=kamu(1);cam((.05,-3.6,1.15),(.05,.3,1.16),35)
    def upd(t):
        w=t*7.54;s=sn(w);c=cs(w);h=max(0,sn(w*2));fz=K.H['foot.L'].z;K.o.location=(-.22+.05*s,.1,.07*abs(s));K.o.rotation_euler=(0,0,.10*s)
        diri(K,root=((.05*s,0,-.05+.03*abs(s)),(0,.08*s,0)),spine=(0,-.16*s,.15*c),neck=(0,0,.1*s),head=(-.10,.14*s,0),senyum=1.3,jaw=.35,lid=.75,naik=.8,**{'hand.L':((.38+.06*s,-.14,1.62+.12*s),(1,.4,-.4),(.2+.4*s,-.1,1),(0,-1,0)),'hand.R':((-.38+.06*s,-.14,1.62-.12*s),(-1,.4,-.4),(-.2+.4*s,-.1,1),(0,-1,0)),'curl.L':.25,'curl.R':.25,'foot.L':((.13,-.10*max(0,s),fz+.18*max(0,s)),(.3,-1,0),(.4*max(0,s),0,.1)),'foot.R':((-.13,-.10*max(0,-s),fz+.18*max(0,-s)),(-.3,-1,0),(.4*max(0,-s),0,-.1))})
elif shot=='F':
    bulan((-1.6,9,5.6));rk=roket((.36,.75,0),(0,.05,-.1));MV.append(rk);batub(1.20,.55,.35,.62,3);batub(.85,1.75,.5,.75,8);batub(-.18,1.45,.3,.5,5);K=kamu(1);cam((-.10,-3.6,1.15),(.05,.3,1.10),35);K.o.location=(-.60,.45,0);K.o.rotation_euler=(0,0,pi/2-.25)
    db=[sph('db',(0,0,-9),R.uniform(.012,.035),mat('bulanm',(.33,.33,.34)),noise=.4,seed=i) for i in range(12)]
    def upd(t):
        w=t*10.77;s=sn(w);q=abs(s);fz=K.H['foot.L'].z;rk.rotation_euler=(0,.05+.016*sn(w*2),-.1);li=lambda p:K.o.matrix_world.inverted()@V(p);bpy.context.view_layer.update()
        hx=lambda y,z:li((-.13,y,z));K.pose(dict(root=((0,.22-.03*q,-.14),(.42,0,0)),spine=(.18,0,.03*s),neck=(-.2,0,.25),head=(-.10,.06*s,.45),jaw=.35,cemas=1,lid=.35,bahu=.3,**{'hand.L':(hx(.58,1.28),(.6,.4,-.6),(-.2,-.5,1),(0,-1,-.2)),'hand.R':(hx(.32,1.22),(-.8,.4,-.6),(.2,-.5,1),(0,-1,-.2)),'curl.L':.1,'curl.R':.1,'foot.L':((.10,-.02,fz),(.2,-1,0)),'foot.R':((-.10,.52-.10*((t*1.714)%1),fz+.03),(-.2,-1,0),(.45,0,0))}))
        for i,o in enumerate(db):p=(t*1.714+i*.29)%1;o.location=(-1.05-.55*p,.25+.05*(i%5),.02+.5*p-.5*p*p+.02*i*p)
elif shot=='G':
    bulan((.62,9,4.9),1.7);batub(0,.45,.12,.50,4);roket((-1.05,3.4,0),(0,.06,.3));K=kamu(1);cam((.05,-3.1,1.05),(.05,.3,1.10),36);K.o.location=(0,.28,0);tr=[sph('air',(0,0,-9),.0055,mat('air',(.75,.9,1),.03,coat=1),(1,.7,1.6)) for _ in range(4)]
    def upd(t):
        k=ez((t-.92)/.14);j=sn(t*40)*.02*k;s=sn(t*3.77);hz=K.H['upperleg01.L'].z;fz=K.H['foot.L'].z;K.pose(dict(root=((0,.05,.60-hz),(.05-.12*k,0,0)),spine=(.36-.46*k,.02*s,0),neck=(.16-.30*k,0,0),head=(.16-.42*k+.02*s,.10*(1-k)+j,j),jaw=.10+.85*k,cemas=1,lid=.30+.35*k,naik=.2*k,bahu=.05+.25*k,**{'foot.L':((.13,-.42,fz),(.2,-1,.3)),'foot.R':((-.13,-.42,fz),(-.2,-1,.3)),'hand.L':(V((.09,-.40,.62)).lerp(V((.21,-.32,1.18)),k),(1,.3,-.4),(-.6,-.6,.1+k),(-.3,.6-.2*k,-.6)),'hand.R':(V((-.09,-.40,.62)).lerp(V((-.21,-.32,1.18)),k),(-1,.3,-.4),(.6,-.6,.1+k),(.3,.6-.2*k,-.6)),'curl.L':.45,'curl.R':.45}))
        for i,o in enumerate(tr):
            u=(t*.8+i*.25)%1;c=K.eyeC[i%2];z=c.z-.018-.065*u;x=c.x*(1.05+.1*u);r=K.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0]
            if r:o.location=K.o.matrix_world@(K.pm['head']@(K.rest['head'].inverted()@(r+V((0,-.003,0)))))
elif shot=='H':
    bulan((1.6,9,3.6),1.1);roket((0,.9,0),(0,.05,.08),kd=True);cam((-.35,-1.55,1.25),(0,.4,1.62),36)
    def upd(t):pass
    N1['full']=1
elif shot=='I':
    bulan((-1.5,9,5.7),1.2);roket((.62,1.75,0),(0,.05,-.1),kd=True);batub(1.45,1.5,.3,.55,3);A=abang(1);A.o.location=(-.22,.0,0);A.o.rotation_euler=(0,0,.12);cam((.06,-3.1,1.30),(.04,.3,1.24),36)
    def upd(t):s=sn(t*7.54);diri(A,root=((.02*s,0,.012*s),(0,0,.06*s)),spine=(-.03,.04*s,0),neck=(0,0,.05*s),head=(-.05+.04*s,.04*s,0),naik=.6,jaw=.10+.28*abs(sn(t*11.31)),bahu=.1,**lambai(t))
elif shot in('J1','J2'):
    bulan((1.45,9,5.4),1.15);roket((-.95,2.6,0),(0,.05,.2),kd=True);K=kamu(1);A=abang(1,peluit=0);cam((.03,-2.75,1.42),(.03,.2,1.32),38,2.9,5);li=lambda h,p:h.o.matrix_world.inverted()@V(p)
    if shot=='J1':
        A.o.location=(.20,.25,0);A.o.rotation_euler=(0,0,-.10);K.o.location=(-.17,.12,0);K.o.rotation_euler=(0,0,.95)
        def upd(t):
            s=sn(t*9.42);bpy.context.view_layer.update();diri(A,root=((0,0,0),(0,.02*s,0)),neck=(0,0,.0),head=(-.02,-.05,.10),look=(-.10,0),naik=.9,jaw=.03,lid=-.05,**{'hand.L':((.27,-.06,.80),(.5,1,0)),'hand.R':((-.27,-.08,.82),(-.5,1,0))})
            diri(K,root=((0,-.03,-.03),(.10,0,0)),spine=(.10,-.03+.02*s,0),neck=(.05,.06,-.30),head=(.02,-.14+.02*s,-.40),senyum=1.4,cemas=1,jaw=.28+.05*s,lid=.85,**{'hand.L':(li(K,(.24,.47,1.16)),li(K,(-.1,.9,.6))-li(K,(0,.3,1.2)),li(K,(.5,.44,1.16))-li(K,(.1,.47,1.16)),li(K,(0,-1,0))-li(K,(0,0,0))),'hand.R':(li(K,(.20,.02,1.08)),(-.7,-.3,-.8),li(K,(.5,.03,1.12))-li(K,(.1,.02,1.05)),(-.3,1,0)),'curl.L':.25,'curl.R':.25})
    else:
        A.o.location=(.40,.25,0);A.o.rotation_euler=(0,0,-.50);K.o.location=(-.40,.25,0);K.o.rotation_euler=(0,0,.62);mr=mat('uang',(1,1,1),.7);tx=mr.node_tree.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load('/home/user/animasi/parkir/uang.png');mr.node_tree.links.new(tx.outputs[0],bsdf(mr).inputs['Base Color']);n_=12;vv=[V((.25*(i_/n_-.5),-.010*sn(i_/n_*pi),z_)) for i_ in range(n_+1) for z_ in(-.054,.054)];ug=ob('uang',vv,[(2*i_,2*i_+2,2*i_+3,2*i_+1) for i_ in range(n_)],mr);uv=ug.data.uv_layers.new().data
        for l_ in ug.data.loops:uv[l_.index].uv=(l_.vertex_index//2/n_,l_.vertex_index%2)
        MV.append(ug)
        def upd(t):
            s=sn(t*7.54);bpy.context.view_layer.update();X=V((-.06,-.12,1.18+.008*s));ug.location=X+V((.075,-.035,.045));ug.rotation_euler=(-.10,.08+.03*s,.0)
            diri(K,root=((0,0,0),(.03,0,0)),spine=(.05,.02*s,0),neck=(0,0,.10),head=(-.02,.06*s,.12),senyum=1.4,cemas=.8,jaw=.22,lid=.05,**{'hand.R':(li(K,X-V((.09,-.02,0))),(-1,.4,-.6),li(K,X+V((.1,0,.0)))-li(K,X-V((.1,0,.0))),(0,1,.1)),'curl.R':(.35,.6,.8,.8,.8)})
            diri(A,neck=(.03,0,-.10),head=(.06,.05*s,-.14+.05*s),naik=.7,cemas=.5,jaw=.08+.36*abs(sn(t*11.31)),look=(-.05,-.08),**{'hand.L':((.24,-.10+.0*s,1.46),(1,.5,-.6),(-.3,.2,1),(-1,0,0)),'curl.L':.3+.1*s,'hand.R':((-.26,-.30,1.08+.02*s),(-1,.4,-.5),(.1,-1,.2),(.2,.3,1)),'curl.R':.12})
elif shot=='Z':
    bulan((-1.9,11,6.6),1.3);A=abang(1);A.o.location=(-.55,.2,0);A.o.rotation_euler=(0,0,.15);cam((.1,-4.6,2.25),(.1,2.4,1.15),32)
    def ufo(x,y,c,sd):
        e=emp((x,y,.0),R.uniform(-.3,.3));e.scale=(1.02,)*3;bub('u',[(.001,.36),(.35,.38),(.62,.50),(.80,.60),(.80,.64),(.55,.76),(.30,.82)],mat(f'ufo{sd%4}',c,.25,metal=.7),e);bub('ku',[(.31,.81),(.29,.98),(.19,1.12),(.001,1.18)],kaca('kufo',(.4,1,.6),.35),e)
        for i in range(10):f=i*.628;sph('l',(.71*cs(f),.71*sn(f),.57),.035,mat(f'lu{i%2}',((1,.6,.05),(.1,.9,1))[i%2],.3,emit=5),par=e)
        for i in range(3):f=i*2.09+.5;cyl('kk',(.42*cs(f),.42*sn(f),.20),.025,.42,mat('abu',(.35,.36,.38),.35,metal=.8),rot=(sn(f)*-.35,cs(f)*.35,0),par=e)
        kardus(e,(0,-.33,1.0),(.95,.04,0),1.0)
    C=[(.45,.48,.52),(.50,.25,.55),(.15,.45,.40),(.55,.42,.18)];k=0
    for y in(1.5,3.6,5.7,7.8):
        for x in(-1.9,.10+.0,2.0) if y>1.6 else(.95,):ufo(x+.1*(k%2),y,C[k%4],k);k+=1
    roket((-1.75,1.9,0),(0,.0,.3),kd=True)
    def upd(t):s=sn(t*7.54);diri(A,root=((.02*s,0,.012*s),(0,0,.06*s)),spine=(-.03,.04*s,0),neck=(0,0,.05*s),head=(-.05+.04*s,.04*s,0),naik=.6,jaw=.08,bahu=.1,**lambai(t))
if not S.camera.data.dof.use_dof:pass
r=S.render;r.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=int(os.environ.get('SPP','6'));C.use_adaptive_sampling=True;C.adaptive_threshold=.04;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False
C.max_bounces=5;C.diffuse_bounces=1;C.glossy_bounces=2;C.transmission_bounces=1;C.transparent_max_bounces=6;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=4
r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','1'));r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=int(os.environ.get('PC','56'));S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EV','0.15'));r.image_settings.file_format='PNG'
BG='BG' in os.environ;J=f'{out}/{shot}.json'
if BG:
    B=[9,9,-9,-9];cam_=S.camera
    if N1.get('full'):B=[0,0,1,1]
    else:
        for f in range(0,int(os.environ['NF']),2):
            upd(f/FPS);bpy.context.view_layer.update();P=[h.o.matrix_world@m_.translation for h in HM for m_ in h.pm.values()]
            for o in MV:
                for c in [o]+list(o.children_recursive):
                    if c.type in('MESH','FONT'):P+=[c.matrix_world@V(q) for q in c.bound_box]
            for p in P:
                q=w2c(S,cam_,p)
                if q.z>0 and p.z>-.05:B=[min(B[0],q.x),min(B[1],1-q.y),max(B[2],q.x),max(B[3],1-q.y)]
        B=[max(0,B[0]-.09),max(0,B[1]-.085),min(1,B[2]+.09),min(1,B[3]+.05)]
    json.dump(B,open(J,'w'));print(shot,'BD',[round(x,2) for x in B],flush=True)
elif 'FULL' not in os.environ:
    B=json.load(open(J));r.use_border=r.use_crop_to_border=True;r.border_min_x,r.border_max_x=B[0],B[2];r.border_min_y,r.border_max_y=1-B[3],1-B[1]
for f in [int(x) for x in os.environ['FR'].split(',')] if 'FR' in os.environ else range(a,b):
    p=f'{out}/{shot}'+('_bg' if BG else f'_{f:04d}')+'.png'
    if os.path.exists(p) and 'FR' not in os.environ:continue
    t0=time.time();upd(f/FPS);r.filepath=p;bpy.ops.render.render(write_still=True);print(shot,f,round(time.time()-t0,1),'dtk',flush=True)
