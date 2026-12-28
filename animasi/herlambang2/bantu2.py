"""Alat bersama adegan Part 2-4"""
def W1(k,d=.5):return WK.get(k,d)
def Mu(*ks):return mulut(*[(k,W1(k)) for k in ks])   # bibir dari suara asli
def dunia2(h,p):up();return h.o.matrix_world@V(p)
def lokal(h,p):up();return h.o.matrix_world.inverted()@V(p)
def muka(h):up();return h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@((h.eyeC[0]+h.eyeC[1])*.5)   # titik tengah mata (dunia)
def mulutw(h):return kpl_w(h,MLT0(h))
def MLT0(h):
    if not hasattr(h,'ml0'):q=h.P[:13380][h.L[:13380]>.6];h.ml0=V((0,q[:,1].min(),q.mean(0)[2]))
    return h.ml0
def kpl_w(h,p):up();return h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@V(p)
def kamera(p,q,lensa=35):cam(V(p),V(q),lensa,None);S.camera.data.dof.use_dof=False
def kabur(p,q,lensa,fokus,f=3.5):cam(V(p),V(q),lensa,(V(fokus)-V(p)).length,f)
def jalan2(h,f,D=.55,ay=.15,**k):   # f = hitungan langkah; badan maju D tiap langkah tanpa kaki selip
    a=f%1;L=int(f)%2;fz=h.H['foot.L'].z;sw=lambda on,s:((s*.075,-(D*(.5-(1-a)) if on else D*(.5-a)),fz+(.075*sn(pi*a) if on else 0)),(s*.10,-1,0));y=ay*cs(pi*f)
    b=dict(root=((0,0,-.03+.022*abs(cs(pi*f))),(0,0,0)),spine=(.03,0,.03*cs(pi*f)));b['foot.L']=sw(L==1,1);b['foot.R']=sw(L==0,-1);b['hand.L']=((.20,-.02+y,.80),(.4,1,-.1),(-.02,-.10-.4*max(0,-y),-1),(-1,0,0));b['hand.R']=((-.20,-.02-y,.80),(-.4,1,-.1),(.02,-.10-.4*max(0,y),-1),(1,0,0));b['curl.L']=b['curl.R']=.45;b.update(k);return b
def topitangan(o,h,q='.R',d=(0,0,0),r=(0,0,0)):   # benda (topi) dipegang tepi oleh tangan
    up();w=h.o.matrix_world@h.pm['finger2-2'+q].translation;o.location=w+V(d);o.rotation_euler=r
def topikepala(o,h,dz=0.,s=1.,miring=0.,dy=0.):   # topi benda di atas kepala; dz negatif = melorot
    up();z0=h.eyeC[0].z+.036;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];yc=(q[:,1].min()+q[:,1].max())/2;M=h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@MX.Translation(V((0,yc+dy,z0+dz)))@MX.Rotation(miring,4,'Y')@MX.Scale(s,4);o.matrix_world=M
def borgolan(h):   # dua gelang + rantai di pergelangan; f() dipanggil sesudah pose
    g1,h1=borgol();g2,h2=borgol();r=rantai(5)
    def f():
        up()
        for g,q in((g1,'.L'),(g2,'.R')):a=h.o.matrix_world@h.pm['lowerarm01'+q].translation;b=h.o.matrix_world@h.pm['wrist'+q].translation;d=(b-a).normalized();g.location=b+d*.016;g.rotation_euler=d.to_track_quat('Z','Y').to_euler();g.scale=(1.12,)*3
        up();w=(g2.location-g1.location).normalized();r(g1.location+w*.040,g2.location-w*.040)
    return f
def kabutbiru(n=46,sd=4,c=(.06,.30,1.),al=.13):   # asap biru menggantung di belakang tokoh, melayang pelan
    r=np.random.default_rng(sd);m=mat('kbb',c,1,emit=.35);N_=m.node_tree.nodes;w=N_.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N_.new('ShaderNodeMapRange');q.inputs[1].default_value=.0;q.inputs[2].default_value=.75;q.inputs[3].default_value=al;q.inputs[4].default_value=0;m.node_tree.links.new(w.outputs['Facing'],q.inputs[0]);m.node_tree.links.new(q.outputs[0],bsdf(m).inputs['Alpha']);L=[(sph('kb',(0,0,-5),1.,m,noise=.10,seed=i),r.uniform(-1.05,1.05),r.random(),r.random(),r.uniform(.24,.52),r.random()*7) for i in range(n)]
    def f(t,p,ar=1.,pj=3.4):   # p = kaki tokoh; ar = arah ekor (sumbu y)
        for o,x,y,z,s,ph in L:
            a=(y+t*.10)%1;g=s*(.55+.9*a)*min(1,a*7)*min(1,(1-a)*4);o.location=(p[0]+x*(.35+.75*a)+.10*sn(t*.9+ph),p[1]+ar*(.35+pj*a),p[2]+.15+1.15*z*(.35+.65*a)+.05*sn(t*1.3+ph));o.scale=(g,g,g*.8);o.rotation_euler=(ph,t*.2+ph,ph*2)
    return f
def tempe():return box('tmp',(0,0,-5),(.060,.045,.012),mat('tempe',(.62,.36,.12),.8,noise=.45,scale=60,bump=.8,bscale=90),.004)
def bakwan():return sph('bkw',(0,0,-5),.032,mat('bakwan',(.78,.40,.08),.75,noise=.40,scale=50,bump=1.2,bscale=70),(1,1,.55),noise=.35)
def kerupuk():
    e=emp((0,0,-5));m=mat('krp',(.93,.88,.76),.85,noise=.12,scale=70,bump=1.,bscale=120);r=random.Random(2)
    for i in range(9):
        a=i*2*pi/9;o=cincin(.0125,.0042,0,2*pi,m,e,1.1,18);o.location=(.036*cs(a),.036*sn(a),r.uniform(-.004,.004));o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),0)
    for i in range(5):a=i*2*pi/5+.3;o=cincin(.0115,.0042,0,2*pi,m,e,1.1,18);o.location=(.017*cs(a),.017*sn(a),.003)
    return e
def teras(lampu=1.):   # depan rumah, malam: pintu terbuka dan cahaya hangat dari dalam
    N1['full']=1;w=mat('trs',(.70,.60,.42),.9,noise=.08,scale=2,bump=.3,bscale=30);w2=mat('trs2',(.10,.26,.24),.8,noise=.05,scale=2);k=KY_();lt=tile('trl',(.50,.24,.16),(.45,.21,.14),(.22,.18,.16),.3,.35)
    [(box('dt',(s*2.02,2.05,1.9),(3.0,.12,3.8),w,0),box('dt2',(s*2.02,1.98,.45),(3.0,.04,.9),w2,0)) for s in(-1,1)];box('dt',(0,2.05,2.97),(1.04,.12,1.66),w,0);box('lt',(0,-.6,-.03),(7,5.4,.06),lt,0);box('tn',(0,-8,-.08),(30,10,.1),mat('hlm',(.34,.31,.27),.95,noise=.25,scale=1.2),0)
    [box('ks',(s*.55,1.97,1.06),(.09,.14,2.12),k,.006) for s in(-1,1)];box('ks',(0,1.97,2.14),(1.19,.14,.09),k,.006);box('dlm',(0,3.6,1.3),(3.4,.05,3.0),NS('dlmr',(.95,.66,.34),.55),0);box('dll',(0,2.8,-.02),(1.6,1.6,.05),lt,0)
    pv=emp((-.50,1.99,0));box('pt',(.50,0,1.05),(1.0,.045,2.08),k,.008,par=pv);[box('pt2',(.50,-.028,z),(.72,.016,.74),mat('rk2',(.12,.075,.04),.55,noise=.4,scale=12),.012,par=pv) for z in(.58,1.52)]
    kc=NS('jdl',(.95,.62,.28),1.0);box('jd',(1.55,1.98,1.45),(.95,.05,1.05),kc,0);[box('jdk',(1.55+a,1.94,1.45),(.05,.06,1.15),k,.004) for a in(-.5,0,.5)];[box('jdk',(1.55,1.94,1.45+b),(1.05,.06,.05),k,.004) for b in(-.55,.55)]
    for x,s in((-1.35,1.),(1.05,.8),(-1.75,.7)):bub('pot',[(0,0),(.12*s,0),(.16*s,.24*s),(.145*s,.24*s),(.11*s,.2*s)],mat('potb',(.42,.14,.06),.8),emp((x,1.62,0)),30);[pohon(x+.10*s*cs(a),1.62+.10*s*sn(a),.17*s,(.38+.12*(a%2))*s,int(a*3+x*5)) for a in(0,2.1,4.2)]
    cyl('lp',(0,1.30,2.62),.05,.10,HT());sph('lpb',(0,1.30,2.54),.06,NS('lpb',(1,.80,.50),6*lampu));dunia((.07,.11,.22),.75);light('AREA',(0,1.1,2.5),(0,.3,1.0),46*lampu,.35,(1,.78,.50));light('AREA',(0,3.2,1.6),(0,.5,1.2),46,.9,(1,.70,.38));light('AREA',(-2.2,-2.6,3.0),(0,.4,1.2),70,1.6,(.45,.62,1));light('AREA',(1.6,-1.9,2.0),(-.1,.5,1.3),62,1.,(1,.88,.76));return pv

def kempis(h):   # rambut dikempiskan supaya muat di bawah topi
    z0=h.eyeC[0].z+.036;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];yc=(q[:,1].min()+q[:,1].max())/2
    for o in h.o.children:
        if o.type=='MESH' and 'ramb' in o.name:
            for v in o.data.vertices:
                k=min(1,max(0,(v.co.z-z0+.045)/.045))
                v.co.x*=1-.16*k;v.co.y=yc+(v.co.y-yc)*(1-.16*k);v.co.z=min(v.co.z,z0+.055)
def lapangan2(**k):   # lapangan + langit & pagar di belakang murid, buat kamera yang nengok ke arah murid
    G=lapangan(**k);box('lgt2',(0,-58,10),(200,.02,160),NS('langit3',(.30,.56,.98),1.05),0);w=mat('dsk',(.86,.80,.62),.9);w2=mat('dsk2',(.08,.30,.26),.8)
    for s in(-1,1):box('pgr',(s*9.6,-15,1.1),(14.5,.2,2.2),w,0);box('pgr2',(s*9.6,-14.88,.35),(14.5,.06,.7),w2,0);box('tng',(s*2.2,-15,1.7),(.55,.55,3.4),w,.02)
    box('gpr',(0,-15,3.6),(6.2,.5,.55),mat('pnn',(.05,.15,.40),.5),.02)
    for i,(x,r) in enumerate(((-7.5,1.3),(-4.6,1.0),(4.9,1.1),(8.2,1.4))):cyl('btg',(x,-16.6,1.3),.13,2.6,mat('kyb',(.16,.09,.045),.9),bev=0);[pohon(x+r*a,-16.6+b*r,.8*r,3.1+c,i*3+j) for j,(a,b,c) in enumerate(((0,0,.6),(.6,0,.2),(-.6,.1,.25)))]
    return G
