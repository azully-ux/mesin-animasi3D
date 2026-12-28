"""Tambahan untuk Jalan Mundur: orang joget, tripod, gerobak sayur, uang. Koordinat (u,v,z) & alat pose dari salaman/dunia.py"""
_v=open('/home/user/animasi/viral/set.py').read()
exec(compile('def cincinl'+_v.split('def cincinl',1)[1].split('def bakso',1)[0],'cincinl','exec'))
_g='def goyang'+_v.split('def goyang',1)[1].split('def nonton',1)[0]
exec(compile(_g.replace('h.pose(dict(root','return (dict(root').replace(",**(dict(senyum=1.3,naik=.7,jaw=.12,cemas=.5,lid=-.1))",""),'goyang','exec'))
UO=3.5   # tengah lokasi yang bebas pohon
def lengkap(p):   # kaki versi goyang tidak punya sumbu ketiga
    for q in('foot.L','foot.R'):
        if len(p[q])==2:p[q]=(*p[q],(0,0,0))
    return p
def joget(h,t,ph=0.,k=1.):   # tiga gerakan sederhana, serempak, ganti tiap 1,33 dtk
    T=.667;tt=t+ph;return campur(dasarp(h),lengkap(goyang(h,tt,int(tt/1.333)%2,T)),k)
def tempat(isi=(),sd=5,lalu=(),orang=1,kosong=(-19,12)):
    jalans(list(isi),-34,26,sd=sd,matahari=(-5.5,-2.6,6.5),orang=orang,kosong=kosong,lalu=lalu)
    for q in isi:
        if q[0]=='mart':box('isi',(4.42,q[1],.052),(.27,8.6,.09),mat('mml2',(.62,.61,.59),.8),0)
def tukangjoget():   # tiga orang
    a=pria('jg1',[('head/head-round',.4)],-.1,.0,(.64,.46,.35),'short02','male_casualsuit02',(.85,.20,.42),(.10,.12,.20));tempel(a,3);b=istri();c=pria('jg3',[('head/head-oval',.4)],.25,.0,(.58,.41,.31),'short01','male_casualsuit03',(.12,.55,.62),(.12,.10,.09));tempel(c,2);return [a,b,c]
def batang(p,q,r,m,par,r2=None):   # batang lurus dari p ke q
    p,q=V(p),V(q);d=q-p;o=cyl('bt',(p+q)/2,r,d.length,m,r2=r2,bev=0,N=14,par=par);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');return o
def tripod(u,v,rz=pi,H=1.16):   # tripod hape: tiga kaki melebar ke bawah, tiang, penjepit, hape tegak; layar menghadap -y lokal
    e=emp(W(u,v),rz-pi/2);hk=mat('trph',(.025,.025,.03),.4);ab=mat('trpa',(.55,.56,.60),.3,metal=.9);kr=mat('trpk',(.02,.02,.02),.9);zh=.62
    for k in range(3):
        f=2*pi*k/3+pi/2;c,s=cs(f),sn(f);a=V((.030*c,.030*s,zh));b=V((.30*c,.30*s,.025));m=a.lerp(b,.52);batang(a,m,.0135,hk,e);batang(m,b,.0095,ab,e);sph('kj',m,.017,hk,par=e);sph('kr',b,.020,kr,(1,1,.9),par=e);batang(V((0,0,zh-.24)),a.lerp(b,.42),.005,ab,e)
    cyl('hb',(0,0,zh),.040,.075,hk,par=e);cyl('tg',(0,0,(zh+H-.12)/2-.12),.0115,H-.12-zh+.24,ab,par=e);cyl('kn',(0,0,zh+.055),.022,.035,hk,par=e);cyl('kp',(0,0,H-.13),.022,.05,hk,par=e)
    box('jp',(0,.012,H),(.030,.016,.225),hk,.004,par=e);[box('jj',(0,-.004,H+q*.108),(.050,.040,.014),hk,.004,par=e) for q in(-1,1)]
    box('hp',(0,-.008,H),(.098,.012,.200),mat('hpv2',(.05,.06,.09),.2,coat=1),.008,par=e);box('ly',(0,-.0148,H),(.088,.002,.186),mat('lyt',(.35,.55,.85),.15,emit=.8),0,par=e)
    box('bm',(.024,.0,H+.066),(.036,.008,.046),mat('bmp',(.02,.02,.025),.25,coat=1),.004,par=e);[cyl('ln',(.024,.0055,H+.066+q*.011),.0085,.004,mat('lns',(.10,.14,.22),.05,coat=1),rot=(pi/2,0,0),par=e) for q in(-1,1)];return e
def sayur():
    h=pria('syr',[('head/head-square',.4)],.3,.35,(.54,.38,.28),'short04','male_casualsuit03',(.16,.36,.16),(.13,.12,.14),abu=.2);tempel(h,3);return h
def gerobak(u,v=.62):
    e=lk(u,v);b=mat('gsy',(.06,.36,.62),.4,coat=.4);k=wood('kayug',(.35,.17,.06),(.48,.26,.10));bx=lambda n,l,q,mm,b_=.01,**kw:box(n,l,q,mm,b_,par=e,**kw)
    bx('b',(0,0,.62),(1.45,.62,.42),b);bx('mj',(0,0,.85),(1.55,.72,.04),k);[bx('t',(x,y,1.45),(.04,.04,1.2),k) for x in(-.70,.70) for y in(-.28,.28)]
    c1=mat('td1',(.96,.72,.08),.8);c2=mat('td2',(.95,.94,.90),.8)
    for i in range(10):x0=-.92+.184*i;ob('at',[V((x,y,z)) for x in(x0,x0+.184) for y,z in((-.62,1.98),(0,2.26),(.55,1.98))],[(0,3,4,1),(1,4,5,2)],c1 if i%2 else c2,e,False);ob('rb',[V((x0,-.62,1.98)),V((x0+.184,-.62,1.98)),V((x0+.184,-.62,1.84)),V((x0+.092,-.62,1.79)),V((x0,-.62,1.84))],[(0,4,3,2,1)],c1 if i%2 else c2,e,False)
    teks('SAYUR SEGAR',(0,-.318,.62),.19,mat('tbk2',(1,.95,.6),.5,emit=.3),par=e);[cyl('rd',(x,-.30,.27),.27,.05,mat('hitam',(.02,.02,.022),.45),rot=(pi/2,0,0),par=e) for x in(-.45,.45)]
    R=random.Random(4);dn=[mat('sy%d'%i,c,.6) for i,c in enumerate(((.07,.30,.04),(.14,.42,.07),(.05,.22,.05)))];bt=mat('syb',(.55,.68,.30),.6)
    for i in range(7):   # ikat kangkung
        x=-.62+.10*i;y=-.12+.12*(i%2)
        for j in range(9):
            a=R.uniform(0,6.28);r=R.uniform(0,.028);o=cyl('bt',(x+r*cs(a),y,.905+r*sn(a)*.6),.004,.22,bt,rot=(pi/2,0,R.uniform(-.1,.1)),bev=0,N=6,par=e);q=sph('dk',(x+r*cs(a)*1.8,y+.14+R.uniform(-.05,.05),.915+.03*R.random()),.030,dn[j%3],(.55,1.4,.35),noise=.3,seed=j,par=e)
    for i in range(12):sph('tm',(.18+.075*(i%4),-.20+.075*(i//4),.905),.036,mat('tmt',(.78,.07,.03),.25,coat=.8),(1,1,.9),par=e)
    for i in range(7):cyl('wt',(.55+.03*(i%4),-.08+.02*i,.89+.03*(i//4)),.016,.20,mat('wtl',(.90,.36,.05),.5),r2=.006,rot=(pi/2,0,.2*i),bev=.002,N=12,par=e)
    for i in range(6):sph('kl',(-.35+.17*i,.20,.93),.075,dn[1],(1,1,.85),noise=.25,seed=i+9,par=e)
    return e
def uang():
    e=emp();box('ug',(0,0,0),(.155,.0025,.072),mat('ugm',(.52,.36,.70),.7),0,par=e);box('ug2',(0,-.0015,0),(.135,.0015,.054),mat('ugm2',(.80,.70,.90),.7),0,par=e);teks('10 RIBU',(0,-.003,0),.028,mat('ugm3',(.20,.08,.32),.6),par=e);MV.append(e);return e
def mundurkaki(h,t,v=.95,am=.21,**k):f=v*.55/(2*am);return jalankaki(h,-2*pi*t*f+1.,am,**k)   # kaki melangkah mundur, kecepatan v m/dtk
def bawakresek(h,k,q='.R'):up();jinjing(h,k,q)
