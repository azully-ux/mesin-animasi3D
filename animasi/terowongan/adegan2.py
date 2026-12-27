"""Adegan 7-16. python3 adegan2.py SHOT awal akhir folder"""
import os,sys
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'adegan.py')).read();exec(compile(_s.split("shot=sys.argv[1]")[0],'adegan.py','exec'))
_tail=_s[_s.index("if not S.world:w="):]
from mathutils import noise as nz
shot=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3]);out=sys.argv[4];sn=math.sin;R=random.Random(7)
BDS=dict(H=(0,0,1,1),I=(.26,.14,.76,.93),V=(.26,.24,.76,.93),T=(.0,.2,.97,.92),J=(.08,.2,.90,1),N2=(.06,.28,.54,.87),K=(0,0,1,1),L=(.0,.22,1,.97),M=(.03,.26,1,.96),O=(.03,.26,1,.96),U=(0,0,1,1),P=(.0,.17,1,.93),Q=(.0,.22,1,1),R=(.0,.09,1,.96),S=(.0,.22,1,1))
def tanah():return mat('tanah2',(.23,.105,.045),.95,noise=.45,scale=6,bump=1,bscale=14)
def teks(s,loc,size,m,rot=(math.pi/2,0,0),par=None):
    d=bpy.data.curves.new('t','FONT');d.body=s;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.004;d.font=bpy.data.fonts.load('/home/user/animasi/terowongan/font/Jakarta800.ttf',check_existing=True);d.materials.append(m);o=bpy.data.objects.new('t',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=par;return o
def terowongan(y0=-4.5,y1=7,r=1.3,h=1.0,wall=None,kayu=True,lampu=True,e=26,tilt=0,floorz=True,lx=0):
    m=tanah();global DARK;DARK=1;ct=box('ujung',(0,y1-.25,2+tilt*y1),(6,.1,9),m,0);vs=[];fs=[];NA=56;NY=int((y1-y0)/.09)
    for j in range(NY+1):
        y=y0+(y1-y0)*j/NY
        for i in range(NA+1):
            t=-.12+(math.pi+.24)*i/NA;p=V((r*math.cos(t),y,h+r*math.sin(t) if sn(t)>0 else h*(1+sn(t)/.12)));d=.13*nz.fractal(p*1.6,.8,2,5)+.05*nz.noise(p*6);q=V((math.cos(t),0,max(0,sn(t))));p-=q*d
            if tilt:p=V((p.x,p.y,p.z+tilt*max(0,p.y+.3)))
            vs.append(p)
            if j and i:c=j*(NA+1)+i;fs.append((c-1,c,c-NA-1,c-NA-2))
    me=bpy.data.meshes.new('trw');me.from_pydata(vs,[],fs);me.materials.append(m);me.shade_smooth();o=bpy.data.objects.new('trw',me);S.collection.objects.link(o)
    if floorz:
        vs=[];fs=[];n=26
        for j in range(NY+1):
            for i in range(n+1):x=(r+.1)*(2*i/n-1);y=y0+(y1-y0)*j/NY;vs.append((x,y,.03*nz.fractal(V((x*2,y*2,3)),.8,2,4)+.10*max(0,abs(x)-.95)+(tilt*max(0,y+.3)-(.62 if abs(x)<.8 else .12)*(tilt>0)*min(1,max(0,y+.6)))))
        for j in range(NY):
            for i in range(n):c=j*(n+1)+i;fs.append((c,c+1,c+n+2,c+n+1))
        me=bpy.data.meshes.new('lt');me.from_pydata(vs,[],fs);me.materials.append(m);me.shade_smooth();S.collection.objects.link(bpy.data.objects.new('lt',me))
    k=wood('kayu2',(.20,.095,.035),(.40,.21,.09),.8);L=[]
    if kayu:
        for y in kayu if isinstance(kayu,tuple) else (-1.2,1.0,3.2,5.4):
            z=tilt*max(0,y+.3)
            for sx in(-1,1):box('tiang',(sx*1.12,y,z+.95),(.13,.13,1.95),k,.012,rot=(0,sx*.03,0))
            box('balok',(0,y,z+1.95),(2.5,.15,.15),k,.012)
    if lampu:
        em=mat('bohlam',(1,.72,.36),.3,emit=14)
        for y in lampu if isinstance(lampu,tuple) else (-.2,2.1,4.4):
            z=tilt*max(0,y+.3);b=sph('bohlam',(lx,y,z+1.86),.05,em,(1,1,1.2));b.visible_shadow=False;cyl('kabel',(lx,y,z+2.02),.007,.24,mat('hitam',(.02,.02,.022),.4),bev=0);cyl('fit',(lx,y,z+1.935),.026,.06,mat('hitam',(.02,.02,.022),.4));p=light('POINT',(lx,y,z+1.80),(0,0,0),e,1,(1,.70,.40));p.data.shadow_soft_size=.09;p.visible_glossy=True;L+=[(b,p)]
    return L
def batu(x,y,z,r,n,seed=0):
    return [sph('bt',(x+R.uniform(-r,r),y+R.uniform(-r,r)*.7,z),R.uniform(.02,.07),tanah(),noise=.4,seed=seed+i) for i in range(n)]
def kamu():
    h=Human('kamu',skin=(.52,.285,.165),shirt=(.80,.40,.03),pants=(.05,.075,.13));return h
def dodi():
    h=Human('dodi',skin=(.46,.24,.13),shirt=(.05,.34,.36),pants=(.06,.05,.045),weight=.45);m=mat('kacamata',(.015,.015,.018),.3)
    for c in h.eyeC:
        vs=[];fs=[];n=28
        for i in range(n):
            t=6.283*i/n
            for q,rr in((-.003,.0235),(.003,.0235),(.003,.0275),(-.003,.0275)):vs.append(V((c.x*1.06+rr*math.cos(t),c.y-.027+q,c.z-.001+rr*.86*sn(t))))
            for k in range(4):fs.append((4*i+k,4*i+(k+1)%4,4*((i+1)%n)+(k+1)%4,4*((i+1)%n)+k))
        h.headobj('km',vs,fs,m,0)
    c=h.eyeC[0];v=[V((x,c.y-.030-.004*(1-abs(x)/.012),c.z+.004+z)) for x in(-.012,0,.012) for z in(-.002,.002)];h.headobj('kb',v,[(0,2,3,1),(2,4,5,3)],m,0)
    for sg in(-1,1):v=[V((sg*x,c.y+y,c.z+.004+z)) for x,y in((.056,-.026),(.074,.02),(.075,.085)) for z in(-.0025,.0025)];h.headobj('kt',v,[(0,2,3,1),(2,4,5,3)],m,0)
    return h
def garpu():
    e=bpy.data.objects.new('garpu',None);S.collection.objects.link(e);m=mat('stainless',(.78,.78,.80),.14,metal=1);box('g',(0,0,.02),(.016,.007,.26),m,.002,par=e);box('g',(0,0,.165),(.04,.006,.045),m,.003,par=e)
    for i in range(4):box('g',(-.0165+.011*i,0,.225),(.006,.005,.085),m,.0015,par=e)
    return e
def pg(h,e,ph,q='.R',fl=1):h.palm=(h.o.rotation_euler.to_matrix()@V(ph)).normalized();pegang(h,e,q,fl)
def diri(h,**k):
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;p={'foot.L':((.10,-.01,fz),(.12,-1,0)),'foot.R':((-.10,.01,fz),(-.12,-1,0)),'hand.L':((.27,-.06,hz-.04),(.5,1,0)),'hand.R':((-.27,-.06,hz-.04),(-.5,1,0)),'curl.L':.4,'curl.R':.4,'lid':-.2};p.update(k);h.pose(p)
def silang(h,t,am=1):
    fz=h.H['foot.L'].z;s=sn(t*13)*am;return {'foot.L':((-.03,-.09,fz+.03*max(0,s)),(-.25,-1,0),(.35*max(0,s),0,.1)),'foot.R':((-.0,.09,fz+.03*max(0,-s)),(.35,-1,0),(.35*max(0,-s),0,-.1))}
def debu(n,c,sp,up,m=None,seed=0,rr=(.008,.035)):
    q=random.Random(seed);return [(sph('db',(0,0,-9),q.uniform(*rr),m or tanah(),noise=.4,seed=i),V(c),V((q.uniform(-sp,sp),q.uniform(-sp,sp),q.uniform(*up))),q.uniform(0,.12)) for i in range(n)]
def terbang(L,t,floor=.01):
    for o,c,v,d in L:
        w=t-d
        if w<=0:o.location=(0,0,-9);continue
        p=c+v*w+V((0,0,-4.9*w*w))
        if p.z<floor and v.z*w-4.9*w*w<0:
            T=(v.z+math.sqrt(max(0,v.z*v.z+19.6*max(0,c.z-floor))))/9.8;p=c+v*min(w,T);p.z=floor
        o.location=p;o.rotation_euler=(w*6,w*5,0) if p.z>floor else o.rotation_euler
fill=lambda e=30,c=(.75,.82,1):light('AREA',(-.9,-3.6,1.9),(0,.3,.9),e,1.1,c)
def upd(t):pass
if shot=='H':      # tumpukan tanah membesar (3 gambar diam)
    kamar(True);tn=mat('tanah',(.17,.075,.032),.95,noise=.5,scale=14,bump=1,bscale=22);x0,x1,y0,y1=HX;cam((.55,-3.35,1.75),(.0,-.38,.46),38);n=a//1
    for x,y,sx,sy in((x0-.02,-.6,.04,.8),(x1+.02,-.6,.04,.8),(0,y0-.02,.9,.04),(0,y1+.02,.9,.04)):box('galian',(x,y,-1.06),(sx,sy,2.0),tn,0)
    G=[[(-.86,-.45,.36,.8),(-.62,-.02,.28,.8),(-1.12,-.78,.24,.8),(.78,-.1,.26,.8)],[(-.95,-.3,.62,.9),(-.55,.35,.45,.9),(.95,-.05,.55,.95),(.6,.45,.4,.9),(1.0,-.85,.3,.8)],[(-1.15,.1,1.05,1.0),(-.45,.75,.8,1.05),(1.15,.35,.95,1.1),(.45,.85,.7,1),(1.1,-.75,.5,.9),(-1.15,-.95,.5,.8)]][n]
    for i,(x,y,r,h) in enumerate(G):sph('g',(x,y,0),r,tn,(1.12,1,h),noise=.28,seed=i*3+n)
    for i in range(150):q=R.uniform(0,6.28);r=R.uniform(.5,1.1);sph('k',(r*math.cos(q),-.6+r*.75*sn(q),.01),R.uniform(.006,.03),tn,noise=.6,seed=i)
elif shot in 'ITV':   # I: gelap pasang lampu, T: lampu nyala + AC
    LP=terowongan(lampu=(1.0,2.9,4.8) if shot=='I' else (.35,2.1,4.2),e=30);K=kamu();K.o.location=(.02,.55,0);cam((.1,-2.75,1.18),(.02,.6,1.02),36)
    if shot=='I':
        for b_,p in LP:p.data.energy=0;b_.data.materials[0]=mat('mati',(.25,.2,.12),.2,coat=1)
        LP[0][0].location=(0,.42,1.86);fill(75,(.45,.6,1));light('AREA',(1.0,-.6,.5),(0,.5,1.2),18,.4,(.5,.65,1))
        def upd(t):
            w=sn(t*15);u=ez(t/.3);diri(K,root=((0,0,.035*u),(-.03,0,0)),spine=(-.06*u,0,0),neck=(-.25*u,0,0),head=(-.35*u,.05*w,0),look=(0,.15),jaw=.15,bahu=.25*u,**{'hand.R':(V((-.27,-.1,.8)).lerp(V((-.02+.008*w,-.16,1.73)),u),(-1,.4,0),(.05,-.05,1),(0+.3*w,-1,0)),'curl.R':.55,'foot.L':((.10,-.01,K.H['foot.L'].z+.04*u),(.12,-1,0),(.45*u,0,0)),'foot.R':((-.10,.01,K.H['foot.L'].z+.04*u),(-.12,-1,0),(.45*u,0,0))})
    else:
        fill(26);w=mat('acputih',(.82,.83,.82),.3,coat=.4);ac=bpy.data.objects.new('ac',None);S.collection.objects.link(ac);box('ac',(0,0,0),(.72,.2,.25),w,.035,par=ac);box('ac2',(0,-.09,-.095),(.62,.05,.03),mat('hitam',(.02,.02,.022),.4),.005,par=ac);box('led',(.27,-.103,-.02),(.03,.005,.012),mat('led',(.05,1,.2),.3,emit=6),0,par=ac);teks('DINGIN',(-.18,-.104,.05),.045,mat('biru',(.03,.15,.5),.5),par=ac);ac.location=(-.52,.72,1.60) if shot=='T' else (0,0,-9);ac.rotation_euler=(0,0,.22)
        ang=[box('angin',(0,0,-9),(.007,.35,.007),mat('angin',(.6,.85,1),.5,emit=1.2),.003) for _ in range(9)]
        def upd(t):
            s=sn(t*3.2)
            if shot=='V':diri(K,neck=(.02,0,.1*s),head=(-.08,.06*s,.12*s),naik=.8,senyum=1,jaw=.4,spine=(-.05,.03*s,0),**{'hand.L':((.17,.0,.89),(1,.5,0),(-.7,-.5,-.4),(-.3,1,0)),'hand.R':((-.17,.0,.89),(-1,.5,0),(.7,-.5,-.4),(.3,1,0)),'curl.L':.5,'curl.R':.5});return
            diri(K,root=((0,0,0),(-.04,0,0)),spine=(-.16,.04*s,0),neck=(-.16,0,.1),head=(-.22,.06*s,.25),lid=.95,naik=.9,senyum=1.2,jaw=.3,bahu=.1,**{'hand.L':((.56,-.05,1.13+.02*s),(.2,.6,-1),(1,-.15,.25),(0,-.8,.5)),'hand.R':((-.56,-.05,1.13-.02*s),(-.2,.6,-1),(-1,-.15,.25),(0,-.8,.5)),'curl.L':.08,'curl.R':.08})
            for i,o in enumerate(ang):u=(t*1.3+i*.37)%1;o.location=(-.42+.06*(i%3)+.42*u,.62-.75*u,1.46-.10*(i%4)-.35*u) if .05<u<.8 else (0,0,-9);o.rotation_euler=(-.35,0,.5)
elif shot=='J':      # eskalator turun
    terowongan(y0=-3.5,y1=8,r=1.55,h=1.5,tilt=.55,kayu=(1.6,4.4),lampu=(.4,2.5,4.8),e=60,lx=.85);fill(45);K=kamu();mt=mat('besi2',(.42,.43,.45),.35,metal=.9);yl=mat('kuning2',(.9,.55,.03),.5);bk=mat('karet',(.02,.02,.022),.5);st=[];SL=.55;DY=.34
    for i in range(20):e=bpy.data.objects.new('st',None);S.collection.objects.link(e);box('s',(0,0,-.10),(.86,DY,.2),mt,.004,par=e);box('g',(0,-DY/2+.02,.002),(.86,.03,.006),yl,0,par=e);[box('r',(-.38+.095*j,.02,.001),(.03,DY-.08,.006),bk,0,par=e) for j in range(9)];st.append(e)
    for sx in(-1,1):
        an=math.atan(SL);L_=7;box('sisi',(sx*.52,2.6,2.6*SL+.27+.02),(.10,L_,.72),mat('panel',(.10,.16,.20),.25,coat=.6),.02,rot=(an,0,0));box('pegangan',(sx*.52,2.6,2.6*SL+.70),(.11,L_,.07),bk,.03,rot=(an,0,0));box('ls',(sx*.462,2.6,2.6*SL+.42),(.012,L_,.03),mat('neon',(.1,.8,1),.3,emit=5),0,rot=(an,0,0))
    cam((.0,-3.0,1.75),(.0,1.2,1.72),35)
    def upd(t):
        v=.42;ph=(v*t)%DY
        for i,e in enumerate(st):y=-.9+DY*i-ph;e.location=(0,y,max(0,y*SL+.02))
        y=2.25-v*t;k=round((y+.9+ph)/DY);y=-.9+DY*k-ph;K.o.location=(0,y,y*SL+.02);h=.19-.0;s=sn(t*2.6)
        diri(K,neck=(0,0,.25*s),head=(-.08,.05*s,.25*s),naik=.7,senyum=1,jaw=.12,spine=(-.05,0,.05*s),**{'hand.R':((-.44,-.12,.86),(-1,.6,.2),(0,-1,.1),(0,0,-1)),'curl.R':.3,'hand.L':((.17,.0,.89),(1,.5,0),(-.7,-.5,-.4),(-.3,1,0)),'curl.L':.5})
elif shot=='N2':     # stasiun
    terowongan(r=1.7,h=1.3,kayu=(3.2,5.4),lampu=(.2,2.4,4.6),e=60,lx=.95);fill(60);K=kamu();K.o.location=(-.42,.4,.26);pl=mat('peron',(.42,.40,.36),.7,noise=.1,scale=8);box('peron',(-1.0,1.5,.13),(1.75,9,.26),pl,.012);box('garis',(-.22,1.5,.262),(.10,9,.004),mat('kuning2',(.9,.55,.03),.5),0)
    br=mat('rel',(.45,.42,.4),.3,metal=1);[box('rel',(x,1.5,.09),(.05,11,.09),br,.006) for x in(.38,1.0)];[box('bnt',(.69,-3+.42*i,.03),(1.0,.18,.07),wood('kayu2',(.20,.095,.035),(.40,.21,.09),.8),.008) for i in range(22)]
    bl=mat('papan',(.02,.12,.42),.35,coat=.4);w=mat('tulis',(.95,.95,.92),.5,emit=.6);box('papan',(0.02,.95,2.18),(1.72,.06,.52),bl,.02);teks('STASIUN KAMAR',(0.02,.915,2.29),.17,w);teks('KAMAR  –  WC  –  DAPUR',(0.02,.915,2.07),.108,mat('kuning3',(1,.72,.08),.5,emit=.7));[cyl('gt',(x,.95,2.62),.015,.4,br) for x in(-.6,.64)]
    cam((.35,-3.0,1.35),(.05,.6,1.36),35)
    def upd(t):
        s=sn(t*3);diri(K,root=((0,0,0),(0,0,-.1)),neck=(-.04,0,-.12+.08*s),head=(-.16,.04*s,-.1),naik=.6,senyum=1.1,jaw=.3,lid=-.1,spine=(-.12,0,0),**{'hand.L':((.17,.0,.89),(1,.5,0),(-.7,-.5,-.4),(-.3,1,0)),'hand.R':((-.17,.0,.89),(-1,.5,0),(.7,-.5,-.4),(.3,1,0)),'curl.L':.5,'curl.R':.5})
elif shot=='K':      # kereta mini
    terowongan(r=1.45,h=1.05,kayu=False,lampu=False);fill(38);K=kamu();rd=mat('merah',(.62,.03,.025),.3,coat=.8);cr=mat('krem',(.85,.74,.50),.4,coat=.5);bk=mat('hitam',(.02,.02,.022),.4);T_=bpy.data.objects.new('kr',None);S.collection.objects.link(T_)
    box('bd',(0,.0,.50),(1.05,.5,.62),rd,.07,par=T_);box('strip',(0,-.255,.66),(1.0,.012,.09),cr,.004,par=T_);box('atap',(0,.25,1.90),(1.14,1.0,.09),rd,.04,par=T_);[box('tg',(x,-.17,1.32),(.07,.07,1.1),rd,.015,par=T_) for x in(-.48,.48)];box('blk',(0,.72,1.15),(1.0,.05,1.4),cr,.01,par=T_);box('bmp',(0,-.29,.24),(1.1,.09,.12),bk,.03,par=T_)
    for x in(-.33,.33):cyl('lh',(x,-.27,.46),.085,.05,mat('kuningan',(.72,.48,.16),.25,metal=1),rot=(math.pi/2,0,0),par=T_);cyl('lamp',(x,-.30,.46),.066,.02,mat('sorot',(1,.9,.65),.3,emit=9),rot=(math.pi/2,0,0),par=T_)
    box('pp',(0,-.262,.86),(.0,.0,.0),cr,0,par=T_);box('ppn',(0,-.2,1.77),(.80,.05,.17),bk,.01,par=T_);teks('WC EXPRESS',(0,-.23,1.77),.105,mat('ledk',(1,.55,.05),.4,emit=3),par=T_);[cyl('rd',(x,.05,.13),.13,.09,bk,rot=(0,math.pi/2,0),par=T_) for x in(-.38,.38)]
    [box('rel',(x,1.5,.0),(.05,11,.07),mat('rel',(.45,.42,.4),.3,metal=1),.006) for x in(-.38,.38)];gl=cyl('stir',(0,-.10,.98),.13,.02,bk,rot=(1.2,0,0),par=T_);K.o.location=(0,.30,.02);k2=wood('kayu2',(.20,.095,.035),(.40,.21,.09),.8);em=mat('bohlam',(1,.72,.36),.3,emit=14);mv=[]
    for i in range(5):
        e=bpy.data.objects.new('mv',None);S.collection.objects.link(e);[box('t',(sx*1.25,0,1.0),(.13,.13,2.1),k2,.012,par=e) for sx in(-1,1)];box('b',(0,0,2.12),(2.7,.15,.15),k2,.012,par=e);sph('l',(0,0,1.99),.05,em,par=e).visible_shadow=False;p=light('POINT',(0,0,1.93),(0,0,0),30,1,(1,.7,.4));p.parent=e;p.data.shadow_soft_size=.08;mv.append(e)
    bn=[box('bnt',(0,0,-.03),(1.1,.18,.06),k2,.006) for i in range(16)];cam((.28,-2.75,1.25),(.0,.1,1.15),36)
    def upd(t):
        for i,e in enumerate(mv):e.location.y=-2.2+(i*1.8+t*3.6)%9.0
        for i,o in enumerate(bn):o.location.y=-2.6+(i*.6+t*3.6)%9.6
        bo=.012*sn(t*37.7);T_.location=(.008*sn(t*18.85),0,bo);T_.rotation_euler=(0,.012*sn(t*12.566),0);s=sn(t*12.566)
        diri(K,root=((.022*s,0,-.02+.022*abs(s)),(.10,.05*s,0)),spine=(.10,.08*s,0),neck=(-.06,0,0),head=(-.06,.12*s,.06*s),cemas=1,jaw=.18+.1*s,lid=-.25 if int(t*24)%38>2 else .9,bahu=.2,**{'hand.L':((.11,-.36,1.0),(1,.4,-.5),(-.3,-.9,.3),(-.7,0,-.7)),'hand.R':((-.11,-.36,1.0),(-1,.4,-.5),(.3,-.9,.3),(.7,0,-.7)),'curl.L':.8,'curl.R':.8})
elif shot in 'LMO':     # dinding jebol
    terowongan(kayu=(-1.4,2.6),lampu=(-.15,3.0),e=42);fill(95);cam((-.08,-2.8,1.32),(-.02,.2,1.10),32);m=tanah();WX=.62
    # tembok tanah di kanan, bidang tegak lurus x
    vs=[];fs=[];n=90
    for i in range(n+1):
        for j in range(n+1):
            y=-1.5+3.4*i/n;z=-.05+2.5*j/n;d=math.hypot(y+.05,(z-1.17)*.92);x=WX+.10*nz.fractal(V((y*2,z*2,9)),.8,2,5);vs.append((x,y,z))
    HR=.36 if shot!='L' else 0
    for i in range(n):
        for j in range(n):
            y=-1.5+3.4*(i+.5)/n;z=-.05+2.5*(j+.5)/n
            if math.hypot(y+.05,(z-1.17)*.92)+.05*nz.noise(V((y*7,z*7,1)))<HR:continue
            c=i*(n+1)+j;fs.append((c,c+n+1,c+n+2,c+1))
    me=bpy.data.meshes.new('tb');me.from_pydata(vs,[],fs);me.materials.append(m);me.shade_smooth();o=bpy.data.objects.new('tb',me);S.collection.objects.link(o);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.12;so.offset=0
    for o in(o,):o.rotation_euler=(0,0,.42);o.location=(.05,.12,0)
    Rz=M.Rotation(.42,4,'Z');Q=lambda v:(Rz@V(v))+V((.05,.12,0));g=garpu();K=kamu()
    if shot=='L':
        K.o.location=(-.46,-.02,0);K.o.rotation_euler=(0,0,1.15);HT=[.45,.85,1.2];C=V((WX-.06,-.05,1.2));rk=[];cm=mat('retak',(.03,.015,.008),.95)
        for i in range(10):
            an=i*.63;y,z=C.y,C.z
            for j in range(3):l=R.uniform(.05,.10);an+=R.uniform(-.5,.5);y2,z2=y+l*math.cos(an),z+l*sn(an);x=WX-.062+.10*nz.fractal(V(((y+y2),(z+z2),9)),.8,2,5);q=box('rt',(0,0,-9),(.012,l,.013-.003*j),cm,0);rk.append((q,j,Q((x,(y+y2)/2,(z+z2)/2)),M.Rotation(.42,4,'Z')@M.Rotation(an,4,'X')));y,z=y2,z2
        D_=[(h,debu(16,Q((WX-.12,-.05,1.2)),.5,(-.2,1.2),seed=i)) for i,h in enumerate(HT)]
        def upd(t):
            n_=sum(t>=h for h in HT);p=0
            for i,h in enumerate(HT):
                if t>=h:u=t-h;p=(.10+.06*i)*(ez(u/.05)-(.0 if i==2 else ez((u-.12)/.18)));
            g.matrix_world=Rz.copy();g.matrix_world=M.Translation(Q((WX+.12-p*1.35,-.05,1.2)))@Rz@M.Rotation(-math.pi/2,4,'Y')
            for q,j,l,rt in rk:q.matrix_world=M.Translation(l)@rt if n_>j else M.Translation((0,0,-9))
            for h,d in D_:terbang(d,t-h,.03)
            j=ez((t-.45)/.12);sh=.01*sn(t*50)*j;diri(K,root=((0,.10*j,-.02*j),(-.08*j,0,0)),spine=(-.10*j,0,sh),neck=(0,0,.12-.2*j),head=(-.03,sh,.1-.1*j),jaw=.1+.6*j,naik=j,cemas=.6*j,lid=-.5*j,bahu=.35*j,**{'hand.L':(V((.27,-.06,.8)).lerp(V((.17,-.30,1.25)),j),(1,.4,-.4),(.1,-.3,1),(0,-1,0)),'hand.R':(V((-.27,-.06,.8)).lerp(V((-.17,-.30,1.25)),j),(-1,.4,-.4),(-.1,-.3,1),(0,-1,0)),'curl.L':.15,'curl.R':.15})
    else:
        K.o.location=(-.40,-.12,0);K.o.rotation_euler=(0,0,1.10);Do=dodi();bk=box('gelap',Q((WX+1.1,0,1.2)),(.05,2.4,2.4),mat('gelap',(.02,.01,.006),1),0,rot=(0,0,.42));Do.o.rotation_euler=(0,0,-math.pi/2+.42);lp=light('POINT',Q((WX+.35,-.35,1.7)),(0,0,0),9,1,(1,.75,.5));q0=Q((WX+.36,-.05,0));hz=Do.H['upperleg01.L'].z
        batu(.25,-.15,.03,.35,26);[sph('tp',Q((WX-.02,-.05+.40*math.cos(q),1.17+.42*sn(q))),R.uniform(.04,.085),m,noise=.4,seed=i) for i,q in enumerate([x*.42 for x in range(15)])]
        db=debu(34,Q((WX-.05,-.05,1.15)),.9,(-.2,1.8),seed=3) if shot=='M' else [];sd=sendok();sd.location=(0,0,-9)
        def upd(t):
            terbang(db,t,.03);tr=.008*sn(t*47)
            if shot=='M':
                u=ez(t/.22);kg=1-ez((t-1.5)/.4);j=max(0,sn(t*16))*.25*(t>1.45)
                Do.o.location=(q0.x+.35*(1-u),q0.y+.15*(1-u),.02);Do.pose(dict(root=((0,-.0,-.03),(.42,0,0)),spine=(.30,0,tr),neck=(-.35,0,.22),head=(-.30,tr*2,.30),naik=1,cemas=.5+.5*(1-kg),jaw=.62*kg+.08+j,lid=-.5*kg-.1,**{'hand.L':((.24,-.52,1.02),(1,.6,.2),(.1,-1,-.35),(0,0,-1)),'hand.R':((-.25,-.50,1.02),(-1,.6,.2),(-.1,-1,-.35),(0,0,-1)),'curl.L':.45,'curl.R':.45}));g.location=(0,0,-9)
                diri(K,root=((0,.10,-.02),(-.08*kg,0,0)),spine=(-.12*kg,0,tr),neck=(0,0,-.22),head=(-.03,-tr*2,-.22),jaw=.70*kg+.1,naik=1,cemas=.6*kg,lid=-.5*kg-.1,bahu=.35*kg,**{'hand.L':(V((.27,-.06,.8)).lerp(V((.19,-.28,1.27)),kg),(1,.4,-.4),(.1,-.3,1),(0,-1,0)),'hand.R':(V((-.27,-.06,.8)).lerp(V((-.19,-.28,1.27)),kg),(-1,.4,-.4),(-.1,-.3,1),(0,-1,0)),'curl.L':.12,'curl.R':.12})
            else:
                s=sn(t*15.08)*.035*(1 if t>.35 else 0);u=ez(t/.35);X=V((.20,-.20,1.08+s));Do.o.location=(q0.x,q0.y,.02);li=lambda h,p:h.o.matrix_world.inverted()@p;bpy.context.view_layer.update();w=V((.05,.02,0))
                Do.pose(dict(root=((0,0,-.03),(.42,0,0)),spine=(.30,0,-.1),neck=(-.35,0,.12),head=(-.28,.05*sn(t*7),.18),naik=.6,cemas=.5,senyum=1,jaw=.35,lid=-.05,**{'hand.R':(V((-.25,-.5,1.02)).lerp(li(Do,X+w),u),(-1,.6,-.3),li(Do,X-w*2)-li(Do,X+w*2),(.6,0,-.2)),'hand.L':((.24,-.52,1.02),(1,.6,.2),(.1,-1,-.35),(0,0,-1)),'curl.L':.45,'curl.R':.5}));g.location=(0,0,-9)
                diri(K,root=((0,-.10,-.02),(.10,0,0)),spine=(.10,0,.15),neck=(0,0,-.2),head=(-.05,-.05*sn(t*7),-.12),jaw=.35,senyum=1,naik=.7,cemas=.5,lid=-.05,**{'hand.R':(V((-.27,-.06,.8)).lerp(li(K,X-w),u),(-1,.6,-.3),li(K,X+w*2)-li(K,X-w*2),(.6,0,-.2)),'curl.R':.5})
elif shot=='U':     # gali ke atas berdua
    terowongan(kayu=(1.6,3.8),lampu=(1.0,3.2),e=60);fill(34);light('AREA',(.2,-1.3,.25),(0,.1,1.5),26,.9,(1,.8,.6));K=kamu();Do=dodi();K.o.location=(-.36,.12,0);K.o.rotation_euler=(0,0,.35);Do.o.location=(.40,.16,0);Do.o.rotation_euler=(0,0,-.35);sd=sendok();g=garpu();cam((.0,-2.15,.62),(.0,.2,1.32),30)
    box('atas',(0,.0,2.18),(1.6,1.2,.1),tanah(),.03);dd=[debu(30,(q,-.12,2.05),.35,(-.6,.1),seed=i) for i,q in enumerate((-.35,.35))];PR=.416667
    def upd(t):
        for i,(h,e) in enumerate(((K,sd),(Do,g))):
            c=((t+i*PR/2)/PR)%1;u=ez(c/.35) if c<.35 else 1-ez((c-.4)/.6);sg=-1 if i==0 else 1;hp=V((-.12,-.20,1.42)).lerp(V((-.09,-.20,1.70)),u);dr=V((.3,-.9,.35));ph=V((.9,.3,0))
            diri(h,root=((0,0,-.03+.05*u),(-.05,0,0)),spine=(-.10,0,.08*u),neck=(-.26,0,0),head=(-.36,.05,0),look=(0,.12),jaw=.45,naik=.5,lid=.05,bahu=.3,**{'hand.R':(hp,(-1,.3,-.2),dr,ph),'curl.R':(.55,.95,.95,.95,.95),'hand.L':((.33,-.16,1.32),(1,.5,-.2),(.1,-.2,1),(0,-1,0)),'curl.L':.8});pg(h,e,ph)
        for i,d in enumerate(dd):
            for k,(o,c,v,dl) in enumerate(d):w=(t+k*.0278+i*.21)%.83333;z=c.z+v.z*w-4.9*w*w;o.location=(c.x+v.x*w,c.y+v.y*w*.7,z) if z>.02 else (0,0,-9)
else:              # ruang tamu: P jebol, Q ibu, R salim, S penutup
    _box=box
    def box(n,*k,**q):
        o=_box(n,*k,**q);
        if n in('meja','kk') :o.location.z=-9
        return o
    _cyl=cyl
    def cyl(n,*k,**q):
        o=_cyl(n,*k,**q)
        if n in('toples','tutup','gelas'):o.location.z=-9
        if n=='toples' and shot=='P':o.location=(R.choice((-1,1))*R.uniform(.62,.85),R.uniform(-.1,.9),.07);o.rotation_euler=(math.pi/2,0,R.uniform(0,3))
        return o
    TM=ruangtamu()
    for o in list(bpy.data.objects):
        if o.name.startswith(('pintu','kusen')):o.location.z=-20
    def tamu(t,turn,tny=0,sel=None):
        for i,h in enumerate(TM):
            if sel is None or i in sel:duduk(h,t,turn if not callable(turn) else turn(i),tny)
    if shot=='P':
        cx,cy=0,.42;cut=_cyl('potong',(cx,cy,0),.50,.6,tanah(),bev=0,N=18)
        for v in cut.data.vertices:v.co.x*=1+.16*nz.noise(v.co*4);v.co.y*=.9
        cut.hide_render=True;cut.hide_viewport=False;cut.display_type='WIRE'
        for o in bpy.data.objects:
            if o.name.startswith(('lantai','karpet')):bm=o.modifiers.new('bo','BOOLEAN');bm.object=cut;bm.operation='DIFFERENCE';bm.solver='EXACT'
        _cyl('sumur',(cx,cy,-.75),.56,1.35,tanah(),bev=0,N=24);so=bpy.context.object;so.data.flip_normals();[f for f in ()]
        import bmesh
        bm=bmesh.new();bm.from_mesh(so.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if abs(f.normal.z)>.9 and f.calc_center_median().z>0],context='FACES');bm.to_mesh(so.data)
        tb=tile('keramik',(.74,.70,.62),(.68,.64,.56),(.28,.25,.21),.4)
        for i in range(22):q=i*.2856;r=R.uniform(.50,.62);_box('pc',(cx+r*math.cos(q),cy+r*.92*sn(q),.03),(R.uniform(.08,.17),R.uniform(.06,.13),.014),tb if i%3 else tanah(),.003,rot=(R.uniform(-.4,.4),R.uniform(-.4,.4),q))
        K=kamu();Do=dodi();K.o.rotation_euler=(0,0,.05);cam((0,-2.0,1.62),(0,.9,.62),29,2.6,4);d1=debu(60,(cx,cy,.05),1.15,(1.2,4.2),seed=1,rr=(.01,.05));d2=debu(14,(cx,cy,.05),1.0,(1.5,3.6),m=tb,seed=2,rr=(.02,.05));ct=bpy.data.objects.new('ct',None);S.collection.objects.link(ct)
        def upd(t):
            terbang(d1,t,.03);terbang(d2,t,.03);u=ez((t-.08)/.3);c=S.camera;keep=c.location.copy();c.location=(cx,cy,1);tamu(t,lambda i:(t-.12-.03*(i%4))/.2);c.location=keep;lk=ez((t-1.25)/.35);gl=sn((t-.6)*4)*(1-lk)*(t>.5)
            for h,x,sg in((K,-.19,1),(Do,.20,-1)):
                hop=.05*max(0,sn(min(1,(t-.08)/.45)*3.14));h.o.location=(cx+x,cy+.02*sg,-1.62+.72*u+hop);fz=h.H['foot.L'].z
                diri(h,neck=(0,0,.35*gl+.15*sg*lk),head=(-.10,.04,.30*gl),jaw=.55*(1-lk)+.08,naik=1-.3*lk,cemas=lk,lid=-.35,bahu=.5*lk,**{'hand.L':(V((.16,-.12,1.70)).lerp(V((.24,-.30,1.02)),ez((t-.45)/.3)),(1,.3,-.4),(0,-.4,.9),(0,-1,0)),'hand.R':(V((-.16,-.12,1.70)).lerp(V((-.24,-.30,1.02)),ez((t-.45)/.3)),(-1,.3,-.4),(0,-.4,.9),(0,-1,0)),'curl.L':.3,'curl.R':.3})
    elif shot=='Q':
        I_=Human('ibu',female=True,age='old',weight=.15,skin=(.50,.27,.155),shirt=(.36,.09,.40),pants=(.14,.04,.16),hair=(.62,.42,.66),long=True);I_.o.location=(.02,.55,0);I_.o.rotation_euler=(0,0,0);cam((-.02,-.62,1.12),(.02,.55,1.29),34,1.2,3.2);tamu(0,1)
        def upd(t):
            tk=max(0,sn(t*14+.5))*(.42 if (.18<t<.36 or .56<t<1.14 or 1.52<t<2.38) else 0);u=ez((t-.85)/.3);s=sn(t*3);tamu(t,1,sel=(0,1,2,3))
            diri(I_,root=((0,-.05*u,0),(.14*u,0,0)),spine=(.12+.10*u,.02*s,0),neck=(.05,0,.06*s),head=(.08+.05*sn(t*7),.10*s,0),jaw=.10+tk,naik=.6,lid=-.12,senyum=1.25,look=(0,-.10),**{'hand.R':(V((-.25,-.12,.92)).lerp(V((-.10,-.50,1.06+.015*sn(t*9))),u),(-1,.3,-.4),(.12,-1,.12),(.5,0,-1)),'curl.R':.12,'hand.L':((.16,-.19,.98),(.5,.5,-1),(-.8,-.5,.1),(-.1,1,0)),'curl.L':.4})
    elif shot=='R':
        K=kamu();sd=1 if int(os.environ.get('SISI','0'))==0 else -1;gi=8 if sd>0 else 5;G=TM[gi];TM[10].o.location.z=TM[11].o.location.z=-20;cam((.12*sd,-1.95,1.02),(.62*sd,.3,.74),33,2.4,4);K.o.location=(.62*sd,.30,0);K.o.rotation_euler=(0,0,math.pi/2*sd);tamu(0,1);C2=S.camera
        def upd(t):
            c=(t/.8333)%1;u=ez(c/.35) if c<.5 else 1-ez((c-.6)/.4);l=C2.location.copy();C2.location=K.o.location+V((0,0,1.2));duduk(G,.4,1,.5*max(0,sn(t*15.08)));C2.location=l
            X=V((1.02*sd,.30,.86)).lerp(V((.99*sd,.30,.92)),u);li=lambda h,p:h.o.matrix_world.inverted()@p;bpy.context.view_layer.update();fz=K.H['foot.L'].z
            # tangan tamu terulur
            G.pose({**G.last,'hand.R':(li(G,X+V((.09*sd,0,0))),(-1,.3,-.4),li(G,X-V((.2*sd,0,.02)))-li(G,X),(0,.1,-1)),'curl.R':.12})
            p=dict(root=((0,.10*u,-.03-.02*u),(.55*u+.1,0,0)),spine=(.62*u+.1,0,0),neck=(.05*u-.1,0,0),head=(.12*u-.12,0,.0),cemas=1,jaw=.15,lid=-.1+.6*u);p.update(silang(K,t*1.16));hd=li(K,X)
            p['hand.R']=(hd+V((-.02,.09,-.035)),(-1,.3,-.4),(.1,-1,.1),(.2,0,1));p['hand.L']=(hd+V((.05,.10,.02)),(1,.3,-.4),(-.15,-1,0),(-.2,0,-1));p['curl.R']=.3;p['curl.L']=.25;diri(K,**p)
    elif shot=='S':
        K=kamu();K.o.location=(0,.35,0);cam((.0,-.95,1.50),(.0,.35,1.43),42,1.25,2.6);tamu(0,1);dr=[sph('kr',(0,0,0),.0036,mat('air',(.75,.9,1),.03,coat=1),(1,.7,1.5)) for _ in range(5)]
        def upd(t):
            tr=.012*sn(t*44);j=ez((t-.75)/.25);tamu(t,1,sel=(0,1,2,3));diri(K,root=((0,0,-.02+.012*abs(sn(t*13))),(.05,.02*sn(t*13),0)),spine=(.08,tr,0),neck=(0,0,tr),head=(-.06,.10*sn(t*6)+tr,0),look=(.22*math.copysign(1,sn(t*4.2))*(1-j),0),cemas=1,naik=.4,senyum=1.3*j,jaw=.32-.16*j+.06*sn(t*30),lid=-.45 if not .5<t<.58 else .9,bahu=.5,**silang(K,t),**{'hand.L':((.05,-.16,.95),(1,.5,.1),(-.5,-.15,-.85),(0,1,-.1)),'hand.R':((-.04,-.17,.97),(-1,.5,.1),(.5,-.15,-.85),(0,1,-.1))})
            for i,o in enumerate(dr):
                u=(t*.55+i*.23)%1;x=[-.044,.046,-.028,.052,.02][i];z=K.eyeC[0].z+.058-.10*u*u;r=K.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];p=(r if r else V((x,-.1,z)))+V((0,-.004,0));o.location=K.o.matrix_world@(K.pm['head']@(K.rest['head'].inverted()@p))
_tail=_tail.replace("BD=dict(","BD=BDS.get(shot,(0,0,1,1)) if shot in BDS else dict(")
_tail=_tail.replace("bg.inputs[1].default_value=.35","bg.inputs[1].default_value=.03 if 'DARK' in globals() else .35")
exec(compile(_tail,'ekor','exec'))
