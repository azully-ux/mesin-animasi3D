"""Rumah kamu & rumah Rio, kamar, meja makan, benda-benda"""
loc_=lambda h,p:h.o.matrix_basis.inverted()@V(p)
arah_=lambda h,d:h.o.matrix_basis.to_3x3().inverted()@V(d)
_rg=open('/home/user/animasi/kebelet/ruang.py').read().replace('foto_keluarga.png','foto_rio.png')
def ruangmakan():
    ns=dict(globals());exec(compile(_rg,'ruangK','exec'),ns);G=ns['ruang'](wc=0,makan=1);G['MJ']=ns['MJ'];G['MZ']=ns['MZ'];G['kursi']=ns['kursi'];return G
def dudukk(h,yk=-.42,zk=.455,lb=.11,dz=0):
    hz=h.H['upperleg01.L'].z;fz=h.H['foot.L'].z;return {'root':((0,.02,zk+.10+dz-hz),(0,0,0)),'foot.L':((lb,yk,fz),(.05,-1,.4)),'foot.R':((-lb,yk-.02,fz),(-.05,-1,.4))}
def warnai(n,c):
    m=bpy.data.materials.get(n)
    if not m:return
    B=bsdf(m);i=B.inputs['Base Color']
    if i.links:   # derau: kalikan ulang
        L=m.node_tree.links;s=i.links[0].from_node
        for q in s.inputs:
            if q.type=='RGBA' and not q.links:q.default_value=(*[x*(1.12 if q.name=='A' else .92) for x in c],1)
    i.default_value=(*c,1)
def redup(k):   # lampu persis di depan pintu & jendela
    for o in S.objects:
        if o.type=='LIGHT' and o.data.type=='AREA' and abs(o.location.y-2.8)<.03:o.data.energy*=k
def rumahrio(jam=(16,0),pintu=0.,isi=0):   # bentuk sama, warna beda; dipakai dari luar
    G=rumah('sore',isi=isi,jam=jam,pintu=pintu)
    for o in S.objects:
        if o.type=='LIGHT' and o.data.type=='SUN':o.data.energy*=.62
    redup(.10)
    for n,c in(('dtg',(.80,.50,.36)),('dtg2',(.45,.15,.10)),('gdr',(.82,.80,.72))):recolor(n,c)
    return G
def recolor(n,c):   # warna dinding diganti pada simpul terakhir
    m=bpy.data.materials.get(n);B=bsdf(m);i=B.inputs['Base Color'];N=m.node_tree.nodes;L=m.node_tree.links
    if not i.links:i.default_value=(*c,1);return
    s=i.links[0].from_socket;bw=N.new('ShaderNodeRGBToBW');L.new(s,bw.inputs[0]);l=.2126*c[0]+.7152*c[1]+.0722*c[2];o=i.default_value;x=N.new('ShaderNodeVectorMath');x.operation='SCALE';x.inputs[0].default_value=[q*2.0 for q in c];L.new(bw.outputs[0],x.inputs['Scale']);L.new(x.outputs[0],i)
def sampingan():   # rumah sebelah & pagar samping supaya arah kiri-kanan tidak kosong
    w=mat('tbs1',(.42,.56,.47),.9,noise=.06,scale=2,bump=.3,bscale=30);w2=mat('tbs2',(.16,.30,.25),.7);gt=mat('gtg',(.42,.12,.05),.8,noise=.2,scale=6,bump=.6,bscale=8);wt=WHITE()
    for s in(-1,1):
        box('smp',(s*4.55,4.3,.62),(.12,3.6,1.25),w2,0);box('smp2',(s*4.55,4.3,1.27),(.20,3.7,.07),wt,.01)
        box('rsb',(s*6.9,3.2,1.6),(3.2,5.0,3.2),w,0);o=box('rsa',(s*6.5,3.2,3.55),(4.4,5.6,.10),gt,0,rot=(0,s*.30,0));box('rsj',(s*5.28,3.6,1.7),(.06,1.1,1.0),mat('kcs',(.08,.13,.16),.12,coat=1),0);[box('rsk',(s*5.27,3.6+a,1.7),(.09,.06,1.1),WOOD(),.004) for a in(-.55,0,.55)]
        for i in range(4):pohon(s*(5.0+.2*(i%2)),6.6+.9*i,.65,1.0+.3*(i%2),70+i)
def rantang(par=None):   # rantang enamel tiga susun; titik asal = gagang
    e=emp();e.parent=par;st=mat('rtk',(.78,.79,.80),.2,metal=1);W=[(.05,.42,.62),(.92,.90,.84),(.85,.16,.14)];r=.078;hh=.066
    for i in range(3):
        z=-.300+i*hh;m=mat(f'rt{i}',W[i],.22,coat=.8);bub('rt',[(0,z),(r*.94,z),(r,z+.006),(r,z+hh-.010),(r+.004,z+hh-.006),(r+.004,z+hh-.001),(r-.002,z+hh),(0,z+hh)],m,e,56)
    z=-.300+3*hh;bub('rtt',[(r+.005,z-.004),(r+.005,z+.006),(r*.8,z+.018),(.018,z+.024),(.014,z+.034),(.016,z+.040),(0,z+.041)],mat('rt3',W[0],.22,coat=.8),e,56)
    for s in(-1,1):box('rf',(s*(r+.008),0,-.175),(.006,.020,.26),st,.002,par=e);box('rf2',(s*(r*.75+.008),0,-.030),(.006,.020,.085),st,.002,rot=(0,-s*.62,0),par=e)
    cyl('rg',(0,0,0),.0105,.105,mat('rtg',(.30,.14,.05),.5,coat=.3),rot=(0,pi/2,0),par=e);MV.append(e);return e
def jinjing(I,k,q='.R'):   # gagang masuk kepalan
    up();g=lambda n:(I.o.matrix_world@I.pm[n+q]).translation;a,b=g('finger2-1'),g('finger5-1');t=(g('finger3-1')+g('finger4-1')+g('finger3-3')+g('finger4-3'))/4;ax=a-b;k.location=t;k.rotation_euler=(0,0,math.atan2(ax.y,ax.x))
JJG=lambda s=-1:((s*.265,-.03,.835),(s*.35,1,-.3),(0,-.06,-1),(-s,0,0));JJC=(1.0,.92,.96,1.,1.)
def kertasnilai(n='80',col=(.80,.03,.03)):   # menghadap -Y, tengah di asal
    e=emp();p=mat('krtn',(.93,.92,.88),.8);vs=[];fs=[];W_,H_=.21,.29
    for i in range(9):
        for j in(0,1):x=(i/8-.5)*W_;vs.append(V((x,.010*cs(x*14),(j-.5)*H_)))
        if i:a=2*i-2;fs.append((a,a+2,a+3,a+1))
    ob('krt',vs,fs,p,e);g=mat('grs',(.45,.55,.75),.8)
    for i in range(9):box('gr',(-.0,.0065,.045-.02*i),(.17,.0008,.0012),g,0,par=e)
    m=mat('nil'+n,col,.6);teks(n,(.035,.004,.085),.085,m,par=e).data.extrude=.0004;teks('ULANGAN',(-.05,.004,.118),.017,mat('hitam',(.02,.02,.022),.45),par=e).data.extrude=.0003;MV.append(e);return e
def tempeltangan(h,o,q='.R',lepas=(0,0,0),rot=None):   # benda di antara jempol & telunjuk
    up();g=(h.o.matrix_world@h.pm['finger2-3'+q]).translation;j=(h.o.matrix_world@h.pm['finger1-3'+q]).translation;o.location=(g+j)/2+V(lepas)
    if rot:o.rotation_euler=rot
def senyapin(t):return 0
def tb(h,sx=1.,sz=1.):h.o.scale=(sx,sx,sz)   # gepeng-molor kartun
def P2(a,b,k):return tuple(tuple(V(x).lerp(V(y),k)) for x,y in zip(a,b))
DG=((-.27,-.06,.86),(-.5,1,0),(0,-.1,-1),(1,0,0))   # tangan kanan menggantung
def cermin(p):return tuple((-q[0],q[1],q[2]) for q in p)
