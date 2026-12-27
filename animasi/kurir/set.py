"""Racta si Kurir. python3 set.py SHOT awal akhir folder (env sama dengan parkir/set.py)"""
_h=open('/home/user/animasi/hotel/set.py').read();exec(compile(_h.split("\nif shot=='A0':")[0],'hotel','exec'))
KULIT=(.52,.285,.165)
def topi(h,col,tulis=None):
    z0=h.eyeC[0].z+.048;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();c=(y0+y1)/2;ry=(y1-y0)/2+.012;rx=np.abs(q[:,0]).max()+.012;top=h.top+.018-z0;vs=[];fs=[];n=40
    for j in range(9):
        u=j/8*1.5708;k=abs(cs(u))**.55 if j<8 else .01
        for i in range(n):f=2*pi*i/n;vs.append(V((rx*k*cs(f),c+ry*k*sn(f),z0+top*sn(u)-.012*sn(f)*(1-j/8))))
        if j:
            for i in range(n):p=(j-1)*n+i;w=(j-1)*n+(i+1)%n;fs.append((p,w,w+n,p+n))
    tm=mat(h.name+'_topi',col,.8,sheen=.3);h.headobj('topi',vs,fs,tm,0);vs=[];fs=[]
    for i in range(17):
        f=pi+pi*i/16;ax=rx*cs(f);ay=c+ry*sn(f)
        for d in(-.003,.003):vs+=[V((ax,ay,z0+.012+d)),V((ax*1.02,ay+.075*sn(f),z0-.006-.012*abs(cs(f))+d))]
        if i:p=4*i-4;w=4*i;fs+=[(p,p+1,w+1,w),(p+2,w+2,w+3,p+3),(p+1,p+3,w+3,w+1)]
    h.headobj('lidah_topi',vs,fs,tm,0)
def buang(h,*n):
    for o in list(h.o.children):
        if any(q in o.name for q in n):bpy.data.objects.remove(o)
def paket(par=None,s=1.,buka=0):
    e=emp();e.parent=par;m=mat('kardus',(.44,.25,.11),.9,noise=.12,scale=7,bump=.3,bscale=40);tp=mat('lakban',(.62,.46,.22),.35,coat=.4);wt=mat('resi',(.85,.85,.82),.6);bk=mat('tinta',(.02,.02,.02),.6)
    if not buka:
        box('pk',(0,0,0),(.34*s,.26*s,.24*s),m,.006,par=e);box('lk',(0,0,0),(.05*s,.263*s,.243*s),tp,0,par=e);box('rs',(.09*s,-.1312*s,.02*s),(.11*s,.003,.09*s),wt,0,par=e);[box('rt',(.09*s+q*.012*s,-.1335*s,.03*s),(.004*s,.002,.04*s),bk,0,par=e) for q in range(-3,4)]
    return e
def racta(gendongan=0):
    h=Human('racta',skin=KULIT,shirt=(.018,.12,.36),pants=(.035,.04,.055),long=True,tipis=True);jas(h,(.018,.12,.36),(.78,.78,.74),None,lp=(.75,.30,.02),vb=.13);sepatu(h,mat('sepatur',(.75,.75,.74),.6));topi(h,(.018,.12,.36));buang(h,'helai')
    # lencana & strip putih di dada
    HM.append(h);return h
def anak():
    h=Human('anak',age='child',skin=(.56,.31,.19),shirt=(.90,.52,.06),pants=(.90,.52,.06),long=True);h.o.scale=(.80,)*3;HM.append(h);return h
def rokk(h,col,bawah,lebar=1.,n='rok'):
    wz=h.H['upperleg01.L'].z;zz=[wz+.14,wz+.02,wz-.15,(wz-.15+bawah)/2,bawah,bawah+.004];rr=[.165,.195,.215,.235*lebar,.265*lebar,.255*lebar];vs=[];fs=[];m_=48
    for j,(r_,z) in enumerate(zip(rr,zz)):
        for i in range(m_):f=2*pi*i/m_;q=1+.05*sn(f*7)*(j/5)**1.2;vs.append(V((r_*q*cs(f),h.H['spine05'].y+r_*q*.86*sn(f),z)))
        if j:
            for i in range(m_):p=(j-1)*m_+i;w=(j-1)*m_+(i+1)%m_;fs.append((p,w,w+m_,p+m_))
    pasang(h,n,(vs,fs),mat(h.name+'_rokm',col,.32,coat=.5,bump=.2,bscale=9),'spine05')
def pembunuh(nm='pb'):
    c=(.010,.011,.014);h=Human(nm,skin=(.30,.18,.12),shirt=c,pants=c,hair=c,long=True,weight=.25);h.o.scale=(1.13,)*3
    for q in('_baju','_celana','_hijab'):
        b_=bsdf(bpy.data.materials[nm+q]);b_.inputs['Roughness'].default_value=.30;b_.inputs['Coat Weight'].default_value=.5
    rokk(h,c,.36);sepatu(h,mat('boot',(.012,.012,.014),.25,coat=.6),1.12);e=h.eyeC[0];fy=float(h.headP[:,1].min())-.040;cy=e.y+.045;ry=cy-fy;pm=mat('topengp',(.86,.85,.82),.28,coat=.5);cz=e.z-.030;rz=.118;rx=.074;h.headobj('topeng',*ell((0,cy,cz),(rx,ry,rz),36,24),pm,0);hi=mat('lubangt',(.003,.003,.004),.9)
    for sg in(-1,1):
        x=sg*.029;z=e.z-.002;y=cy-ry*math.sqrt(max(0,1-(x/rx)**2-((z-cz)/rz)**2));h.headobj('lbg',*ell((x,y+.002,z),(.0175,.0065,.0115),20,12),hi,0)
    HM.append(h);return h
def satpam():
    q=lambda d,n,w:[(f'{d}/{p}-{n}',w) for p in 'lr'];X=[('head/head-square',.7),('head/head-fat-incr',.45),('nose/nose-scale-horiz-incr',.7),('nose/nose-point-down',.4),('chin/chin-width-incr',.8),('mouth/mouth-scale-horiz-incr',.4)]+q('eyes','eye-bag-incr',.5)
    h=Human('satpam',age='old',weight=.6,skin=(.40,.205,.115),shirt=(.72,.73,.74),pants=(.02,.025,.05),long=True,hairc=(.05,.05,.05),tipis=True,extra=X);buang(h,'helai');topi(h,(.02,.03,.08));sepatu(h,mat('sptst',(.015,.015,.018),.25,coat=.8));e=h.eyeC[0]
    mc=h.P[:13380][h.L[:13380]>.6].mean(0);vs=[];fs=[]
    for i in range(13):
        u=-1+i/6;x=.036*u;z=mc[2]+.0165-.006*abs(u)**1.6;hh=.0068*(1-.55*abs(u))
        for d in(-1,1):p=h.bv.ray_cast(V((x,-.6,z+d*hh)),V((0,1,0)))[0] or V((x,mc[1],z));vs+=[p+V((0,-.007,0)),p+V((0,.004,0))]
        if i:p=4*i-4;w=4*i;fs+=[(p,w,w+2,p+2),(p+1,p+3,w+3,w+1),(p,p+1,w+1,w),(p+2,w+2,w+3,p+3)]
    h.headobj('kumis',vs,fs,mat('kumism',(.012,.01,.01),.7),0);nk=h.H['neck01'].z;zz=nk-.17;gd=mat('lencana',(.85,.60,.16),.3,metal=.8)
    for x,m_,r_ in((.085,gd,(.022,.006,.026)),(-.085,mat('nama',(.02,.02,.03),.4),(.036,.005,.011))):
        r=h.bv.ray_cast(V((x,-.6,zz)),V((0,1,0)))[0];pasang(h,'lcn',ell((x,(r.y if r else -.1)-.026,zz),r_,16,10),m_,'spine02')
    HM.append(h);return h
def kapak():
    e=emp();k=wood('gagangkp',(.22,.10,.04),(.36,.18,.07));st=mat('baja',(.55,.57,.60),.22,metal=1);rd=mat('merahk',(.45,.02,.015),.35,coat=.5);cyl('gk',(0,0,.42),.017,.86,k,par=e)
    pr=[(-.055,.055),(-.055,-.055),(.05,-.045),(.15,-.105),(.165,0),(.15,.105),(.05,.045)];vs=[V((x,(-1)**s*(.020 if x<.1 else .003),.80+z)) for s in(0,1) for x,z in pr];n=7;o=ob('kp',vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],st,e,False);bv=o.modifiers.new('b','BEVEL');bv.width=.004;box('kpm',(-.02,0,.80),(.075,.047,.10),rd,.006,par=e);return e
def arah(e,p,ujung,bilah):   # gagang dari p menuju ujung, bilah menghadap arah 'bilah'
    z=(V(ujung)-V(p)).normalized();x=V(bilah);x=(x-z*x.dot(z)).normalized();e.matrix_world=M.Translation(V(p))@M((x,z.cross(x),z)).transposed().to_4x4()
def jl(h,w,am,k=0,tinggi=.10,**kw):   # langkah kaki: w fase, am setengah langkah
    fz=h.H['foot.L'].z;ph=lambda q:(q/(2*pi))%1
    def kk(q):
        p=ph(q);return (-am+2*am*(p/.55),0) if p<.55 else (am-2*am*((p-.55)/.45),tinggi*sn((p-.55)/.45*pi))
    a1,h1=kk(w);a2,h2=kk(w+pi);return {'foot.L':((.09,a1,fz+h1),(.12,-1,0),(h1*3,0,0)),'foot.R':((-.09,a2,fz+h2),(-.12,-1,0),(h2*3,0,0))}
wd=lambda h,p:h.o.matrix_world@V(p)
def seret(h,kp,t,fr=1.,maju=0,look=0,lurus=0):   # pembunuh jalan pelan sambil menyeret kapak
    w=t*2*pi*fr;s=sn(w);p=dict(root=((.012*s,0,-.03),(.05,0,.03*s)),spine=(.05,.02*s,0),neck=(.04,0,look*.5),head=(.02,.05*s*(not lurus),look*.5));p.update(jl(h,w,.17,tinggi=.05))
    p.update({'hand.R':((-.30,.02,.84),(-1,.6,-.1),(-.1,.35,-1),(1,0,0)),'curl.R':(.5,.85,.9,.9,.9),'hand.L':((.27,-.04-.08*s,.82),(1,.6,-.2)),'curl.L':.45});h.pose(p);bpy.context.view_layer.update();g=tng(h);dr=h.o.matrix_world.to_3x3();arah(kp,g+dr@V((0,-.03,.05)),g+dr@V((-.10,.62,0))+V((0,0,.10-g.z)),dr@V((0,.4,-1)))
def pbdiri(h,kp,ang=0,t=0,look=0,nod=0):   # ang 0: kapak di pundak depan, 1: terangkat tinggi
    s=sn(t*2*pi);fz=h.H['foot.L'].z;L0=V((-.24,-.30,1.10)).lerp(V((-.16,-.10,1.80)),ang);h.pose(dict(root=((0,0,.004*s),(0,0,0)),spine=(.02+.006*s-.10*ang,0,0),neck=(nod*.5,0,look*.5),head=(nod*.5,.05,look*.5),**{'foot.L':((.14,-.05,fz),(.15,-1,0)),'foot.R':((-.14,.06,fz),(-.15,-1,0)),'hand.R':(tuple(L0),(-1,.3,-.4),(.25,-.5,.7),(1,.3,0)),'hand.L':(tuple(L0+V((.10,-.02,-.16))),(1,.3,-.5),(-.5,-.4,.6),(-1,.3,0)),'curl.R':(.5,.85,.9,.9,.9),'curl.L':(.5,.85,.9,.9,.9)}))
    bpy.context.view_layer.update();a1=tng(h,'.R');a2=tng(h,'.L');dr=h.o.matrix_world.to_3x3();d=(a1-a2);d=(d.normalized()+dr@V((0,.55*ang-.15*(1-ang),.35))).normalized();arah(kp,a2-d*.12,a2+d,dr@V((0,-1,.1)))
def gendong(K,A,t,w=None,dz=0,rx=0,yaw=.55,**kw):   # Racta menggendong anak di depan
    s=sn(t*pi*6);hz=A.H['upperleg01.L'].z;K.pose(kw['pose']);bpy.context.view_layer.update();mt=K.o.matrix_world@K.pm['spine03']@K.rest['spine03'].inverted();c=K.H['spine03'];A.o.rotation_mode='QUATERNION';M_=mt@M.Translation(V((.05,c.y-.235,.86)))@M.Rotation(pi,4,'Z')@M.Diagonal((.80,.80,.80,1))@M.Translation(V((0,0,-hz)));A.o.matrix_world=M_
    A.pose(dict(root=((0,0,0),(-.05,0,0)),spine=(.12,0,0),neck=(.12,.05,yaw*.5),head=(.14,.22,yaw*.7),cemas=1,naik=.6,lid=kw.get('lid',.3),jaw=.10,bahu=.1,**{'hand.L':((.13,-.34,1.12*(hz/.72)),(1,.2,-.3),(-.5,-1,.1),(-.3,1,0)),'hand.R':((-.13,-.34,1.12*(hz/.72)),(-1,.2,-.3),(.5,-1,.1),(.3,1,0)),'curl.L':.3,'curl.R':.3,'foot.L':((.24,-.36,hz-.42),(1,-.8,.4),(.6,0,.2)),'foot.R':((-.24,-.36,hz-.42),(-1,-.8,.4),(.6,0,-.2))}))
TG_=lambda K:{'hand.L':((.10,-.37,.82),(1,.35,-.5),(-1,-.35,.05),(0,.2,1)),'hand.R':((-.10,-.39,1.02),(-1,.35,-.5),(1,-.3,.15),(0,1,.1)),'curl.L':.3,'curl.R':.25}
def pkpunggung(K,o):   # paket diikat di punggung
    bpy.context.view_layer.update();c=K.H['spine02'];o.matrix_world=K.o.matrix_world@K.pm['spine02']@K.rest['spine02'].inverted()@M.Translation(V((0,c.y+.24,c.z-.02)))@M.Rotation(pi,4,'Z')
BT=lambda n='beton',c=(.36,.40,.39):mat(n,c,.9,noise=.16,scale=3,bump=.35,bscale=22)
def lam(x,y,z,rz=0,em=4.,col=(.85,1,.92)):e=emp((x,y,z),rz);box('tb',(0,0,0),(1.1,.09,.05),nosamp(mat('tl',col,1,emit=em)),0,par=e);box('tb2',(0,0,.045),(1.16,.16,.04),mat('tlr',(.5,.5,.48),.5),.004,par=e)
fy=lambda q:1.4-.28*(q-.5);fzz=lambda q:1.8-.18*min(10,max(0,q))
def tangga():
    b=BT();bt=BT('beton2',(.30,.33,.33));box('t0',(0,2.9,.9),(1.9,3.0,1.8),bt,0);box('lt',(0,-3.6,-.05),(1.9,5.2,.1),bt,0);ku=mat('kuningt',(.80,.52,.05),.7)
    for k in range(1,10):z=1.8-.18*k;box('st',(0,1.4-.28*(k-.5),z/2),(1.9,.28,z),bt,.004);box('sk',(0,1.4-.28*k+.02,z+.001),(1.86,.035,.004),ku,0)
    box('sk',(0,1.42,1.801),(1.86,.035,.004),ku,0)
    for s in(-1,1):box('dd',(s*.98,.5,2.4),(.06,12,5.2),b,0);box('cat',(s*.947,.5,1.0),(.004,12,.03),ku,0) if 0 else None
    for s in(-1,1):   # pegangan tangga
        rd=mat('pegang',(.55,.04,.02),.35,coat=.5);cyl('rl',(s*.86,0,1.78),.022,3.33,rd,rot=(pi/2+math.atan2(1.8,2.8)*1,0,0));[cyl('rk',(s*.90,1.2-.28*2.5*i,2.60-.45*i),.010,.12,rd,rot=(0,pi/2,0),bev=0) for i in range(5)]
    box('bk',(0,4.4,2.4),(1.95,.1,5.2),b,0);box('pt',(-.0,4.33,2.85),(.9,.05,2.1),mat('pintut',(.30,.06,.04),.5),.01);box('ex',(0,4.30,4.12),(.52,.05,.20),nosamp(mat('exit',(.05,.9,.35),1,emit=2.2)),.01);teks('KELUAR',(0,4.268,4.12),.11,mat('ext',(1,1,1),1,emit=3));box('plf',(0,.5,5.0),(2,12,.1),bt,0);dunia((.32,.45,.55),.10)
def nomor(n,loc,s=.8,rot=(pi/2,0,0)):teks(n,loc,s,mat('nomt',(.80,.52,.05),.8),rot)
def lobi2(luar=0):
    ub=tile('ublobi',(.50,.50,.50),(.42,.43,.44),(.16,.17,.18),.8,.10);box('lt',(0,1.0,-.05),(7,9,.1),ub,0);w=mat('dl',(.34,.42,.44),.8,noise=.05,scale=2);k=wood('kayul',(.16,.07,.03),(.28,.13,.05));box('bk',(0,3.6,1.6),(7,.1,3.3),w,0);[box('sm',(s*3.0,1,1.6),(.1,9,3.3),w,0) for s in(-1,1)];box('plf',(0,1,3.2),(7,9,.1),mat('plfl',(.55,.56,.56),.9),0)
    st=mat('lift',(.45,.47,.50),.28,metal=.9);box('lf',(-.55,3.54,1.10),(1.15,.05,2.2),st,.004);box('lfg',(-.55,3.51,1.10),(.012,.02,2.2),mat('hitam',(.02,.02,.022),.45),0);[box('lk',(-.55+x,3.52,1.12),(.10,.09,2.36),k,.01) for x in(-.63,.63)];box('lk',(-.55,3.52,2.30),(1.36,.09,.14),k,.01);box('ds',(-.55,3.47,2.52),(.42,.03,.18),mat('hitam',(.02,.02,.022),.45),.005);teks('1',(-.55,3.45,2.52),.13,nosamp(mat('led',(1,.10,.02),1,emit=5)));box('tb',(.25,3.53,1.15),(.09,.02,.18),st,.004)
    box('mj',(1.45,1.9,.52),(1.5,.6,1.04),k,.015);box('mj2',(1.45,1.86,1.06),(1.62,.72,.05),mat('marm',(.62,.60,.55),.2,noise=.3,scale=4,coat=.6),.01);box('mon',(1.75,1.85,1.27),(.42,.03,.28),mat('hitam',(.02,.02,.022),.45),.006,rot=(0,0,pi+.3));teks('APARTEMEN MELATI',(1.30,3.53,2.35),.17,mat('emas3',(.95,.66,.22),.3,metal=.5,emit=.35))
    for x in(-1.4,1.4):lam(x,.6,3.1,0,3.2,(.95,1,.95))
    ap=mat('apar',(.70,.02,.015),.25,coat=.8);cyl('ap',(-1.75,3.42,.85),.075,.42,ap);cyl('ap2',(-1.75,3.42,1.10),.03,.09,mat('hitam',(.02,.02,.022),.45))
    dunia((.35,.48,.62),.16);[lampu((x,y,3.0),(x,y,0),e,1.1,(.92,1,.95)) for x,y,e in((-1.2,.4,55),(1.4,.4,55),(0,2.6,30))]
def apar():
    e=emp();ap=mat('apar',(.70,.02,.015),.25,coat=.8);hk=mat('hitam',(.02,.02,.022),.45);cyl('ap',(0,0,0),.080,.44,ap,par=e,bev=.02);cyl('ap2',(0,0,.26),.028,.10,hk,par=e);box('ap3',(.04,0,.32),(.14,.03,.02),hk,.004,par=e);return e
def koridor(P_=2.4,n=9,geser=0):
    e=emp((0,geser,0));w=mat('dk',(.30,.38,.40),.85,noise=.06,scale=2);kr=mat('kd',(.42,.42,.38),.7);L_=P_*n+8;box('lt',(0,L_/2-6,-.05),(2.5,L_,.1),mat('ltk2',(.15,.17,.19),.30,noise=.1,scale=4,coat=.4),0);box('plf',(0,L_/2-6,2.65),(2.5,L_,.1),mat('plfk',(.42,.44,.44),.9),0)
    for s in(-1,1):box('dd',(s*1.25,L_/2-6,1.3),(.1,L_,2.7),w,0);box('wn',(s*1.19,L_/2-6,.45),(.02,L_,.9),kr,0)
    for i in range(-2,n):
        for s in(-1,1):p=emp((s*1.17,i*P_,0),-s*pi/2);p.parent=e;pintu(p,str(1001+(i%3)*2+(s>0)))
    for i in range(-1,n//2+1):q=emp((0,i*P_*2+.6,2.55));q.parent=e;box('tb',(0,0,0),(.09,1.0,.05),nosamp(mat('tl3',(.80,1,.95),1,emit=4)),0,par=q)
    return e
def malam(luar=1):
    dunia((.10,.16,.32),.55)
sampel=lambda t,f:t*f
if shot=='A0':
    lobi2();K=racta();G=satpam();pk=paket();MV.append(pk);K.o.location=(-.58,.75,0);K.o.rotation_euler=(0,0,.95);G.o.location=(.62,1.15,0);G.o.rotation_euler=(0,0,-.55);cam((.05,-3.3,1.50),(.02,1.2,1.20),35)
    def upd(t):
        s=sn(t*7.54);bpy.context.view_layer.update();diri(K,neck=(0,0,.10),head=(-.02+.02*s,0,.15),senyum=.9,naik=.4,jaw=.04,**{'hand.L':((.20,-.34,1.02),(1,.4,-.4),(-.2,-1,.1),(-1,0,.2)),'hand.R':((-.20,-.34,1.02),(-1,.4,-.4),(.2,-1,.1),(1,0,.2)),'curl.L':.25,'curl.R':.25});pk.matrix_world=K.o.matrix_world@M.Translation(V((0,-.42,1.04+.004*s)))
        diri(G,root=((0,0,0),(0,.02*s,0)),neck=(0,0,-.12),head=(-.02+.03*s,.04*s,-.18),senyum=1.5,naik=.5,lid=.25,jaw=.05+.30*abs(sn(t*11.31)),**{'hand.R':(li(G,(.22,1.75,1.36+.02*s)),(-1,.3,-.6),ld(G,(-.75,1,.12)),ld(G,(.3,.2,-1))),'curl.R':(.5,.05,.9,.95,.95),'hand.L':((.24,-.16,.98),(1,.6,0),(-.8,-.6,-.1),(-.3,1,0))})
elif shot=='A1':
    st=mat('dlift',(.40,.42,.45),.30,metal=.85,bump=.05,bscale=80);box('lt',(0,0,-.05),(2,2,.1),mat('ltlift',(.10,.10,.11),.5),0);box('bk',(0,.85,1.25),(2,.1,2.7),st,0);[box('sm',(s*.95,-.3,1.25),(.1,2.4,2.7),st,0) for s in(-1,1)];box('plf',(0,-.3,2.55),(2,2.4,.1),mat('plfl',(.55,.56,.56),.9),0);cyl('rl',(0,.74,.95),.02,1.7,mat('rel',(.7,.7,.7),.2,metal=1),rot=(0,pi/2,0));[box('sb',(x,.79,1.25),(.012,.02,2.5),mat('hitam',(.02,.02,.022),.45),0) for x in(-.45,.45)]
    box('tb',(0,.1,2.49),(.9,.9,.02),nosamp(mat('tl2',(1,.96,.86),1,emit=3)),0);lampu((0,0,2.42),(0,0,0),30,.8,(1,.95,.84));lampu((.5,-1.6,1.7),(0,0,1.2),14,.8,(.6,.8,1));dunia((.4,.5,.65),.14);K=racta();K.o.location=(0,.12,0);pk=paket();MV.append(pk);cam((.03,-1.95,1.40),(0,.1,1.30),34)
    def upd(t):
        s=sn(t*7.54);bpy.context.view_layer.update();diri(K,root=((0,0,.003*s),(0,0,0)),neck=(-.05,0,.04*s),head=(-.12+.02*s,.06*s,.05*s),look=(0,.12),senyum=.6,naik=.4,jaw=.03,**{'hand.L':((.20,-.34,1.02),(1,.4,-.4),(-.2,-1,.1),(-1,0,.2)),'hand.R':((-.20,-.34,1.02),(-1,.4,-.4),(.2,-1,.1),(1,0,.2)),'curl.L':.25,'curl.R':.25});pk.matrix_world=K.o.matrix_world@M.Translation(V((0,-.42,1.04+.004*s)))
elif shot=='A2':
    koridor();dunia((.25,.40,.55),.07);H=pembunuh();kp=kapak();MV.append(kp);cam((-.12,-2.2,.95),(.02,3,1.30),34);[lampu((0,y,2.5),(0,y,0),e,.6,(.80,1,.95)) for y,e in((9.5,90),(5.6,55))];lampu((.3,-1.0,2.2),(0,2.6,1.5),40,.5,(.70,.82,1));lampu((.2,8,1.4),(0,2,1.2),120,1.0,(.65,.90,1))
    def upd(t):H.o.location=(.05,2.7,0);seret(H,kp,t,1.,lurus=1)
elif shot=='A3':
    box('lt',(0,1,-.05),(6,7,.1),wood('parket2',(.14,.07,.035),(.22,.11,.05),.4,(1.2,9,9)),0);k=wood('mejam',(.20,.09,.035),(.32,.16,.06));box('mj',(0,.55,.86),(1.9,1.1,.05),k,.01);[box('kk',(x,y,.42),(.07,.07,.84),k,.008) for x in(-.85,.85) for y in(.08,1.02)];box('bk',(0,3,1.5),(6,.1,3),mat('dk2',(.22,.27,.33),.9),0);tk=mat('taplak',(.55,.10,.08),.9,sheen=.3);curtain(0,.02,.66,.89,1.92,tk,11)
    for x in(-.75,.80):box('krs',(x,1.7,.45),(.42,.42,.05),k,.01);box('krs2',(x,1.9,.8),(.42,.04,.7),k,.01)
    dunia((.18,.28,.50),.22);lampu((-1.2,-1.5,1.3),(0,.4,.4),44,.6,(1,.78,.50));lampu((1.9,1.2,1.2),(0,.5,.4),20,.8,(.40,.62,1));A=anak();A.o.location=(0,.42,0);cam((.05,-1.45,.46),(0,.4,.42),54,1.75,5);hz=A.H['upperleg01.L'].z;az=A.H['foot.L'].z
    def upd(t):
        s=sn(t*7.54);j=.012*sn(t*75);A.o.scale=(.62,)*3;A.pose(dict(root=((j*.4,.0,.10-hz),(-.05,0,0)),spine=(.38,0,j),neck=(-.14,0,j),head=(-.24+.03*s,.06,j),cemas=.25,naik=.8,lid=-.42,jaw=.06+.26*abs(sn(t*11.31)),bahu=.22,**{'foot.L':((.10,-.30,az),(.2,-1,.8)),'foot.R':((-.10,-.30,az),(-.2,-1,.8)),'hand.L':((.05,-.42,.40),(1,.1,-.4),(-1,-.2,.1),(0,1,0)),'hand.R':((-.05,-.44,.46),(-1,.1,-.4),(1,-.2,.1),(0,1,0)),'curl.L':.4,'curl.R':.4}))
elif shot=='A4':
    w=mat('dk2',(.22,.27,.33),.9);box('dd',(0,.12,1.3),(4,.1,3),w,0);e=emp((0,0,0));pintu(e,'1004');dunia((.18,.28,.50),.20);lampu((-1.0,-1.8,2.2),(0,0,1.3),30,.7,(1,.74,.46));lampu((1.6,-1.4,1.0),(0,0,1.2),14,.8,(.40,.62,1));kp=kapak();cam((.80,-1.05,1.52),(.0,0,1.42),36);sr=mat('serpihk',(.42,.22,.09),.8);SP=[(box('sr',(0,0,-9),(R.uniform(.02,.09),.010,R.uniform(.008,.022)),sr,0),R.uniform(-.14,.14),R.uniform(-.2,.2),R.uniform(-1.5,1.5),R.uniform(-3.4,-1.2),R.uniform(-.6,2.4)) for i in range(34)];rt=ob('rtk',[V((-.16,-.0335,1.30)),V((-.03,-.0335,1.36)),V((.13,-.0335,1.55)),V((.05,-.0335,1.40)),V((.09,-.0335,1.22)),V((-.02,-.0335,1.30))],[(0,1,5),(1,2,3),(1,3,4,5)],mat('lubangt',(.003,.003,.004),.9),None,False);N1['full']=1
    def upd(t):
        h=2/24;u=min(1,max(0,(t-h)/.05));tr=.02*math.exp(-9*max(0,t-h))*sn(t*90)*(t>h);arah(kp,(.02,.85-.0*u,1.02+tr),(.02,.0-.10,1.40+tr),(0,-1,-.4)) if t>=h else arah(kp,(0,3,0),(0,3,1),(1,0,0));kp.location.y-=.02
        if t>=h:arah(kp,(-.12,.045,.66+tr),(.02,.030,1.60+tr),(0,-1,0));kp.scale=(1.35,)*3
        rt.location=(0,0,0) if t>=h else (0,5,0);e.rotation_euler=(0,0,tr*.6)
        for o,x,z,vx,vy,vz in SP:
            q=t-h;o.location=(x+vx*q,-.06+vy*q,1.40+z+vz*q-4.9*q*q) if q>=0 else (0,0,-9);o.rotation_euler=(q*9*vx,q*11,q*7*vz)
elif shot=='A5':
    e=koridor();dunia((.25,.40,.55),.10);K=racta();A=anak();pk=paket();H=pembunuh();kp=kapak();cam((.10,-2.7,1.25),(0,1,1.12),30);[lampu((0,y,2.5),(0,y,0),p,.7,(.85,1,.95)) for y,p in((-.6,40),(4.2,60),(9,80))];lampu((-.8,-2.6,1.9),(0,0,1.2),24,.7,(1,.80,.58));K.o.location=(0,.1,0);H.o.location=(.10,6.4,0);H.o.rotation_euler=(0,0,0);N1['full']=1
    def upd(t):
        u=t/(16/24);e.location.y=2.4*((u)%1);w=2*pi*u;s=sn(w);p=dict(root=((.02*s,0,-.06+.035*abs(cs(w))),(.20,0,.06*s)),spine=(.10,0,-.08*s),neck=(-.10,0,.05*s),head=(-.08,.05*s,0),cemas=1,naik=.9,lid=-.4,jaw=.45,**TG_(K));p.update(jl(K,w,.40,tinggi=.30));gendong(K,A,t,pose=p,yaw=.6);pkpunggung(K,pk);seret(H,kp,u,1.,lurus=1)
elif shot in('A6','A7','A8','A9'):
    tangga()
    if shot=='A6':
        lam(0,3.0,4.85,0);lampu((0,2.4,4.7),(0,1.2,1.5),75,.9,(.85,1,.92));lampu((.5,-3.6,2.9),(0,0,1.3),42,.8,(1,.80,.56));K=racta();A=anak();pk=paket();cam((.22,-3.9,1.30),(0,.3,1.72),30)
        def upd(t):
            u=t/(24/24);q=-.5+10.5*u;fr=q;
            def fL(v):c=v/2;n=math.floor(c);f=c-n;return (2*n,0) if f<.45 else (2*n+2*ez((f-.45)/.55),.16*sn((f-.45)/.55*pi))
            b_=q-.5;y=fy(b_);z=1.8-.18*min(10,max(0,b_));K.o.location=(.03*sn(q*pi),y,z);l,hl=fL(q);r,hr=fL(q+1);r-=1;f0=K.H['foot.L'].z;s=sn(q*pi)
            g=lambda k,hh,sx:((sx,-(fy(b_)-fy(k))*-1,f0+(fzz(k)-z)+hh),(sx,-1,.1),(-.10+hh,0,0))
            p=dict(root=((0,0,-.10+.03*abs(s)),(.10,0,.06*s)),spine=(.06,0,-.08*s),neck=(.05,0,0),head=(.06,.05*s,0),look=(0,-.1),cemas=1,naik=.8,lid=-.2,jaw=.40,**TG_(K));p['foot.L']=g(l,hl,.10);p['foot.R']=g(r,hr,-.10);gendong(K,A,t,pose=p,yaw=.6);pkpunggung(K,pk)
    elif shot=='A7':
        lampu((0,3.4,4.4),(0,.6,1.4),110,.8,(.65,.90,1));lampu((.3,-1.6,2.6),(0,1.1,2.9),34,.5,(.85,.90,1));H=pembunuh();kp=kapak();MV.append(kp);cam((.42,-2.0,.55),(-.02,1.1,1.95),30)
        def upd(t):
            q=1.0+3.0*t/(48/24)
            def fL(v):c=v/2;n=math.floor(c);f=c-n;return (2*n,0) if f<.6 else (2*n+2*ez((f-.6)/.4),.07*sn((f-.6)/.4*pi))
            b_=q-.3;z=1.8-.18*b_;H.o.location=(0,fy(b_),z);l,hl=fL(q);r,hr=fL(q+1);r-=1;f0=H.H['foot.L'].z;s=sn(q*pi);sc=1/1.13;g=lambda k,hh,sx:((sx,(fy(k)-fy(b_))*sc,f0+(fzz(k)-z+hh)*sc),(sx,-1,.1))
            H.pose(dict(root=((.012*s,0,-.10),(.05,0,.03*s)),spine=(.05,.02*s,0),neck=(.08,0,0),head=(.05,.04*s,0),**{'foot.L':g(l,hl,.10),'foot.R':g(r,hr,-.10),'hand.R':((-.30,.02,.84),(-1,.6,-.1),(-.1,.35,-1),(1,0,0)),'curl.R':(.5,.85,.9,.9,.9),'hand.L':((.27,-.04-.06*s,.82),(1,.6,-.2)),'curl.L':.45}));bpy.context.view_layer.update();a_=tng(H);yk=a_.y+.62;k_=max(0,min(10,math.ceil((1.4-yk)/.28)));arah(kp,a_+V((0,-.03,.05)),(a_.x-.10,yk,fzz(k_)+.12+.02*abs(sn(q*pi*2))),(0,.4,-1))
    elif shot=='A8':
        lam(0,2.9,4.85,0);lampu((0,3.7,4.2),(0,1.2,2.2),120,.8,(.70,.95,.95));lampu((-.4,-1.6,2.2),(0,1.8,2.8),15,.6,(1,.62,.36));H=pembunuh();kp=kapak();MV.append(kp);cam((.25,-1.9,1.10),(0,1.8,2.72),30);H.o.location=(0,1.75,1.8)
        def upd(t):pbdiri(H,kp,ez(t/.85),t,nod=.22)
    else:
        lampu((0,-3.6,3.0),(0,-1.6,.6),75,.8,(.70,.95,.95));lampu((.3,2.6,4.4),(0,-1.4,1),30,.7,(1,.66,.40));H=pembunuh('pb2');kp=kapak();MV.append(kp);cam((-.30,2.35,3.55),(0,-1.55,.92),31);H.o.location=(0,-1.75,0);H.o.rotation_euler=(0,0,pi)
        def upd(t):pbdiri(H,kp,.12+.0*t,t,nod=-.55+.55*(1-ez(t/.45)))
elif shot in('A10','B2','B3','B0','B4','B5','B4a','B5a'):
    b=BT();bt=BT('beton2',(.30,.33,.33));box('lt',(0,0,-.05),(2.6,4.5,.1),bt,0);BK=1.05;box('bk',(0,BK+.05,2),(8,.1,6),b,0);sk=emp((.52,BK-.012,1.28));box('s1',(0,0,0),(.12,.02,.15),mat('skl',(.78,.78,.74),.35),.006,par=sk);tg=box('s2',(0,-.014,0),(.045,.016,.075),mat('skl2',(.88,.88,.84),.3),.004,par=sk);box('s3',(0,-.0125,-.052),(.012,.006,.006),nosamp(mat('ind',(1,.2,.03),1,emit=6)),0,par=sk);nomor('5',(-.55,BK-.004,1.95),.62)
    ku=mat('kuningt',(.80,.52,.05),.7);rd=mat('pegang',(.55,.04,.02),.35,coat=.5)
    for k in range(1,9):box('nk',(-1.3-.28*(k-.5),-.1,.09*k),(.28,2.2,.18*k),bt,.004);box('sk',(-1.3-.28*(k-1)-.02,-.1,.18*k+.001),(.035,2.2,.004),ku,0)
    for k in range(1,9):box('tr',(1.3+.28*(k-.5),-.1,-.18*k-.5),(.28,2.2,1.0),bt,.004);box('sk',(1.3+.28*(k-1)+.02,-.1,-.18*(k-1)-.0+.001),(.035,2.2,.004),ku,0)
    dunia((.32,.45,.55),.12)
    if shot in('A10','B3'):
        lampu((-.7,-1.7,2.5),(0,.3,1.4),36,.7,(.88,1,.93));lampu((1.3,-1.0,1.2),(0,.3,1.3),16,.6,(1,.50,.26));lampu((-1.4,.6,2.2),(0,.4,1.4),22,.5,(.45,.75,1));K=racta();A=anak();pk=paket();K.o.location=(-.02,.42,0);cam((.04,-1.18,1.46),(0,.4,1.38),40,1.6,4)
        def upd(t):
            s=sn(t*2*pi);j=.010*sn(t*75);l=s if shot=='A10' else 0;jw=.10+.34*abs(sn(t*11)) if shot=='A10' else .06+.16*abs(sn(t*11));p=dict(root=((0,0,-.03),(0,0,0)),spine=(.04 if shot=='A10' else .12,0,.10*l),neck=(-.04*l+.02,0,.42*l+(.10 if shot=='B3' else 0)),head=(-.10*l+(.14 if shot=='B3' else 0),j,.40*l+(.16 if shot=='B3' else 0)),look=(.14*l,.05*l),cemas=1.1,naik=.9 if shot=='A10' else .5,lid=-.45 if shot=='A10' else .05,jaw=jw,bahu=.18,**TG_(K));fz=K.H['foot.L'].z;p['foot.L']=((.12,-.02,fz),(.12,-1,0));p['foot.R']=((-.12,.04,fz),(-.12,-1,0));gendong(K,A,t,pose=p,yaw=.6,lid=.4 if shot=='A10' else .95);pkpunggung(K,pk)
    elif shot=='B2':
        lampu((-.5,-1.2,2.3),(.5,1,1.3),16,.5,(.88,1,.93));lampu((1.5,-.2,1.6),(.5,1,1.3),8,.4,(1,.50,.26));K=racta();K.o.location=(.22,.46,0);K.o.rotation_euler=(0,0,pi*.92);cam((.80,.02,1.42),(.48,BK,1.27),40);N1['full']=0
        def upd(t):
            u=ez((t-.12)/.42);bpy.context.view_layer.update();X=V((.40,.50,.95)).lerp(V((.518,BK-.190,1.290)),u);tg.rotation_euler=(-.22 if t<.58 else .22,0,0);X.y+=.018*(t>.56);diri(K,neck=(0,0,-.2),head=(0,0,-.2),**{'hand.L' if 0 else 'hand.R':(li(K,X),ld(K,(.5,-.3,-1)),ld(K,(.02,1,.22)),ld(K,(0,.22,-1))),'curl.R':(.5,.06,.75,.9,.9)})
    elif shot=='B0':
        lam(0,.2,3.4,0);lampu((0,.0,3.3),(0,.2,0),70,1.0,(.85,1,.92));lampu((-2.6,-1.8,2.6),(-1.2,0,1.4),30,.7,(.45,.75,1));lampu((2.6,-1.8,1.8),(1.0,0,1),30,.7,(1,.50,.26));K=racta();A=anak();pk=paket();H=pembunuh();kp=kapak();H2=pembunuh('pb2');k2=kapak();MV.extend([kp,k2]);K.o.location=(0,.62,0);cam((0,-4.3,1.55),(0,.4,1.18),32)
        def upd(t):
            u=t/(40/24);s=sn(t*2*pi*1.2);j=.01*sn(t*75);H.o.location=(-.98+.10*u,.25,.0);H.o.rotation_euler=(0,0,pi/2-.55);H2.o.location=(.98-.10*u,.25,.0);H2.o.rotation_euler=(0,0,-pi/2+.55);pbdiri(H,kp,.35+.65*u,t,look=.1);pbdiri(H2,k2,.35+.65*u,t+.3,look=-.1)
            p=dict(root=((0,.03,-.05),(-.04,0,0)),neck=(0,0,.42*s),head=(-.02,j,.42*s),look=(.12*s,0),cemas=1.1,naik=1,lid=-.45,jaw=.25,bahu=.25,**TG_(K));fz=K.H['foot.L'].z;p['foot.L']=((.12,-.04,fz),(.12,-1,0));p['foot.R']=((-.12,.02,fz),(-.12,-1,0));gendong(K,A,t,pose=p,yaw=.6,lid=.9);pkpunggung(K,pk)
    else:
        S.world.node_tree.nodes['Background'].inputs[1].default_value=.05;box('jdl',(0,BK-.004,1.75),(2.3,.012,2.5),nosamp(mat('jendelag',(.10,.24,.55),1,emit=1.15)),0);[box('kj',(x,BK-.02,1.75),(.05,.03,2.5),mat('hitam',(.02,.02,.022),.45),0) for x in(-1.15,-.38,.38,1.15)];[box('kj',(0,BK-.02,z),(2.3,.03,.05),mat('hitam',(.02,.02,.022),.45),0) for z in(.5,1.75,3.0)];tg.hide_render=True
        lampu((0,.95,2.0),(0,-2,.6),26,2.0,(.35,.58,1),2.2);lampu((-2.4,-2,1.0),(0,0,1),5,.6,(.35,.55,1));sl=light('POINT',(0,-.1,1.95),(0,0,0),0,.05,(1,.62,.25));H2=pembunuh('pb2');k2=kapak();K=racta();A=anak();MV.append(k2);HT_=14/24;N1['full']=1;cam((0,-3.7,1.20),(0,.2,1.18),34)
        if shot in('B4','B4a'):H=pembunuh();kp=kapak();pk=paket();MV.append(kp);K.o.location=(0,.30,0)
        else:kr_=kapak();MV.append(kr_);sl.location=(.12,-.25,1.55);lampu((-2.0,-2.2,1.6),(-.4,0,1.3),9,.5,(1,.55,.28))
        def upd(t):
            tb=t;br=sn(t*2*pi) if shot in('B4a','B5a') else 0;t=0 if shot in('B4a','B5a') else t
            a_=ez(t/.30);sw=ez((t-.42)/.17);fl=max(0,t-HT_-.06);fa=min(1.35,2.2*fl*fl*2.2);sl.data.energy=95*math.exp(-((t-HT_)/.06)**2) if t>=HT_-.02 else 0
            if shot in('B5','B5a'):
                w1=ez((t-.95)/.22);kn=20/24;q=max(0,t-1.05);sl.data.energy=130*math.exp(-((t-1.05)/.07)**2) if t>1.03 else 0;up=ez((t-.10)/.75)
                K.o.location=(-.42+.16*w1,.10,0);K.o.rotation_euler=(0,0,pi/2-.45-.25*(1-w1));fz=K.H['foot.L'].z;L0=V((-.16,-.18,1.18)).lerp(V((-.24,.02,1.62)),up*(1-w1)).lerp(V((.02,-.50,1.22)),w1);K.pose(dict(root=((0,0,-.10),(.06+.10*w1,0,-.25*up*(1-w1)+.25*w1)),spine=(.04+.10*w1+.03*br,0,-.2*up*(1-w1)+.2*w1),neck=(-.06,0,.2*up*(1-w1)),head=(-.05,0,.1),cemas=0,naik=-.3,lid=-.1,jaw=.10+.6*w1,**{'foot.L':((.16,-.32,fz),(.2,-1,0)),'foot.R':((-.17,.30,fz),(-.2,-1,0)),'hand.R':(tuple(L0),(-1,.3,-.4),(.2,-.6,.6),(1,.3,0)),'hand.L':(tuple(L0+V((.13,-.03,-.16))),(1,.3,-.5),(-.3,-.6,.6),(-1,.3,0)),'curl.R':.85,'curl.L':.85}));bpy.context.view_layer.update();a1=tng(K,'.R');dr=K.o.matrix_world.to_3x3();d=(V((-.10,-.05,1)).lerp(V((-.25,.75,.75)),up).lerp(V((.35,-1,.12)),w1)).normalized();arah(kr_,a1-dr@d*.30,a1+dr@d,dr@V((.6,-1,-.2)))
                fa=min(1.25,4.2*q*q);H2.o.rotation_euler=(0,0,-pi/2+.40);H2.o.location=(.98-.26*ez(t/.8)+1.1*q,.05,-.9*q*q);pbdiri(H2,k2,min(1,.35+.8*ez(t/.8)),t if t else tb)
                if q>0:m0=H2.o.matrix_world.copy();H2.o.rotation_euler=Euler((-fa,0,-pi/2+.40));bpy.context.view_layer.update();k2.matrix_world=H2.o.matrix_world@m0.inverted()@k2.matrix_world
                hz=A.H['upperleg01.L'].z;az=A.H['foot.L'].z;A.o.location=(-.92,.45,0);A.o.rotation_euler=(0,0,.5);A.pose(dict(root=((0,0,.12-hz),(0,0,0)),spine=(.40,0,0),neck=(.1,0,0),head=(.2,0,.1),lid=.8,cemas=1,bahu=.3,**{'foot.L':((.10,-.32,az),(.2,-1,.8)),'foot.R':((-.10,-.32,az),(-.2,-1,.8)),'hand.L':((.05,-.42,.40),(1,.1,-.4),(-1,-.2,.1),(0,1,0)),'hand.R':((-.05,-.44,.46),(-1,.1,-.4),(1,-.2,.1),(0,1,0)),'curl.L':.4,'curl.R':.4}));return
            for h,k,sg in((H,kp,-1),(H2,k2,1)):
                h.o.rotation_euler=(0,0,-sg*(pi/2-.30));h.o.location=(sg*(.80+(.55 if sg<0 else .16)*min(1,fl*2.2)),.05,-.0);an=(.45+.55*a_)*(1-sw);pbdiri(h,k,an,t if t else tb)
                if sw>0:
                    fz=h.H['foot.L'].z;L0=V((-.14,-.12,1.75)).lerp(V((-.05,-.52,1.30)),sw);h.pose(dict(root=((0,-.05*sw,-.02),(.10*sw-.0,0,0)),spine=(.16*sw,0,0),neck=(-.1,0,0),head=(0,0,0),**{'foot.L':((.14,-.16,fz),(.15,-1,0)),'foot.R':((-.14,.16,fz),(-.15,-1,0)),'hand.R':(tuple(L0),(-1,.3,-.4),(.1,-1,.2),(1,.3,0)),'hand.L':(tuple(L0+V((.08,.10,-.10))),(1,.3,-.5),(-.1,-1,.2),(-1,.3,0)),'curl.R':.85,'curl.L':.85}));bpy.context.view_layer.update();g=tng(h);dr=h.o.matrix_world.to_3x3();d=(V((0,.3,1)).lerp(V((0,-1,.38)),sw)).normalized();arah(k,g-dr@d*.18,g+dr@d,dr@V((0,-.5,-1)))
                if fl>0 and sg<0:
                    m0=h.o.matrix_world.copy();h.o.rotation_euler=(-fa*1.05,0,-sg*(pi/2-.30));bpy.context.view_layer.update();k.matrix_world=h.o.matrix_world@m0.inverted()@k.matrix_world
            hz=K.H['upperleg01.L'].z;fz=K.H['foot.L'].z;p=dict(root=((0,.0,.34-hz),(.30,0,0)),spine=(.45,0,0),neck=(.2,0,0),head=(.25,.1,0),bahu=.3,lid=.9,cemas=1,**TG_(K));p['foot.L']=((.17,-.10,fz),(.6,-1,.2));p['foot.R']=((-.17,.02,fz),(-.6,-1,.2));p['hand.L']=((.06,-.42,.62),(1,.3,0));p['hand.R']=((-.06,-.42,.80),(-1,.3,0));gendong(K,A,t,pose=p,yaw=.6,lid=.95);pkpunggung(K,pk)
elif shot in('B6','B7'):
    lobi2();al=mat('alu',(.55,.56,.58),.3,metal=.9);Y=-1.6;[box('kus',(x,Y,1.25),(.08,.10,2.5),al,.006) for x in(-1.9,-.95,.95,1.9)];[box('kus',(0,Y,z),(3.9,.10,.09),al,.006) for z in(.05,2.45)];kj=mat('kacaj',(.10,.18,.22),.05);bsdf(kj).inputs['Alpha'].default_value=.07;bsdf(kj).inputs['Specular IOR Level'].default_value=.15;kc=box('kc',(0,Y,1.25),(1.82,.012,2.35),kj,0);box('kcs',(-1.42,Y,1.25),(.9,.012,2.35),kj,0);box('kcs',(1.42,Y,1.25),(.9,.012,2.35),kj,0);box('gg',(.0,Y-.05,1.08),(.03,.05,.62),al,.01) if shot=='B6' else None
    K=racta();pk=paket();dunia((.12,.20,.36),.30);lampu((-1.0,-3.3,2.4),(0,-1,1.3),26,.8,(.45,.65,1));cam((.10,-4.1,1.36),(0,-.6,1.24),36) if shot=='B6' else cam((.10,-4.3,1.30),(0,-.6,1.22),36)
    if shot=='B6':
        rt=mat('rantai',(.60,.62,.65),.25,metal=1);CH=emp((0,Y-.09,1.08));CH.name='rantai'
        for i in range(14):
            f=i/14*2*pi;o=bub('cc',[(.018,0),(.026,.005),(.026,.010),(.018,.014)],rt,CH,12);o.location=(.14*cs(f),.02*sn(i*pi),.085*sn(f));o.rotation_euler=(pi/2*(i%2),f,0)
        box('gb',(0,-.02,-.12),(.07,.03,.075),mat('gembok',(.80,.55,.14),.3,metal=.9),.008,par=CH);MV.append(CH);A=anak();A.o.location=(.62,-.62,0);A.o.rotation_euler=(0,0,-.35)
        def upd(t):
            u=t/(16/24);s=sn(2*pi*u*2);K.o.location=(-.02,-1.02+.035*s,0);bpy.context.view_layer.update();CH.rotation_euler=(.10*s,.12*sn(2*pi*u*2+1),0);CH.location=(.012*s,Y-.09,1.08);diri(K,root=((0,.03*s,-.03),(.06*s,0,0)),spine=(.06+.05*s,0,0),neck=(.05,0,.10),head=(.06,.03*s,.10),cemas=1.1,naik=.8,lid=-.35,jaw=.50,bahu=.2,**{'hand.L':((.07,-.50,1.12),(1,.4,-.3),(-.3,-1,.2),(-1,-.1,0)),'hand.R':((-.07,-.50,1.24),(-1,.4,-.3),(.3,-1,.2),(1,-.1,0)),'curl.L':.8,'curl.R':.8});pkpunggung(K,pk)
            diri(A,neck=(0,0,.35),head=(-.04,.02*s,.45),cemas=.3,naik=.9,lid=-.35,jaw=.25,bahu=.15,**{'hand.L':((.06,-.20,1.02*(A.H['neck01'].z/1.15)),(1,.3,-.5),(-.8,-.2,.5),(0,1,0)),'hand.R':((-.06,-.22,.98*(A.H['neck01'].z/1.15)),(-1,.3,-.5),(.8,-.2,.5),(0,1,0)),'curl.L':.5,'curl.R':.5})
    else:
        kc.name='kaca_utuh';ap=apar();MV.append(ap);HT_=7/24;gm=kaca('pecahan',(.75,.95,1),.42);PC_=[]
        for i in range(90):
            x=R.uniform(-.9,.9);z=R.uniform(.12,2.4);r_=R.uniform(.03,.13);n=R.choice((3,4));a0=R.uniform(0,6);o=ob('pc',[V((r_*R.uniform(.6,1.1)*cs(a0+j*2*pi/n),0,r_*R.uniform(.6,1.1)*sn(a0+j*2*pi/n))) for j in range(n)],[tuple(range(n))],gm,None,False);d=math.hypot(x,z-1.25);PC_.append((o,x,z,x*1.5+R.uniform(-.4,.4),-R.uniform(1.0,3.4)*math.exp(-d*.6),R.uniform(-.3,1.6)*math.exp(-d),d*.045,R.uniform(-9,9)))
        N1['full']=1
        def upd(t):
            a_=ez(t/.17);sw=ez((t-.18)/.13);u=max(0,t-HT_);K.o.location=(0,-.72-.28*sw-.55*ez(u/.6),0);bpy.context.view_layer.update();h0=V((-.12,.02,1.16)).lerp(V((-.02,-.46,1.04)),sw);diri(K,root=((0,0,-.04),(-.12*a_*(1-sw)+.22*sw,0,-.35*(1-sw))),spine=(-.10*(1-sw)+.16*sw,0,-.3*(1-sw)),neck=(-.05,0,.3*(1-sw)),head=(-.04,0,.2*(1-sw)),cemas=.7,naik=-.0,lid=-.25,jaw=.60,bahu=.2,**{'hand.L':(tuple(h0+V((.10,-.08,.04))),(1,.3,-.4),(0,-1,.1),(-1,0,0)),'hand.R':(tuple(h0+V((-.10,.06,-.02))),(-1,.3,-.4),(0,-1,.1),(1,0,0)),'curl.L':.55,'curl.R':.55,'foot.L':((.13,-.26,K.H['foot.L'].z),(.12,-1,0)),'foot.R':((-.13,.20,K.H['foot.L'].z),(-.12,-1,0))});pkpunggung(K,pk);bpy.context.view_layer.update();c=(tng(K)+tng(K,'.L'))/2;ap.location=c+V((0,-.06,0));ap.rotation_euler=(pi/2-.2,0,0)
            kc.location=(0,Y,1.25) if t<HT_ else (0,60,0)
            for o,x,z,vx,vy,vz,dl,sp in PC_:
                q=t-HT_-dl;o.location=((x+vx*max(0,q),Y+vy*max(0,q),max(.01,z+vz*max(0,q)-4.9*max(0,q)**2)) if t>=HT_ else (0,60,0));o.rotation_euler=(sp*max(0,q),sp*.7*max(0,q),0)
elif shot in('B8','B9','B10','B8b'):
    ap=mat('aspal2',(.045,.05,.06),.12,noise=.35,scale=5,bump=.25,bscale=60,coat=.7);box('lt',(0,4,-.05),(24,24,.1),ap,0);w=mat('gdl',(.10,.13,.17),.9,noise=.1,scale=2);box('gd',(0,6.5,4),(16,.3,8),w,0);al=mat('alu',(.55,.56,.58),.3,metal=.9);box('lb',(0,6.3,1.25),(3.6,.05,2.4),nosamp(mat('lobiny',(.75,.95,.85),1,emit=1.1)),0);[box('kus',(x,6.24,1.25),(.08,.08,2.5),al,0) for x in(-1.8,-.9,.9,1.8)];box('kn',(0,5.6,2.75),(4.6,1.6,.12),w,.01);teks('APARTEMEN MELATI',(0,4.78,3.05),.30,nosamp(mat('neonm',(1,.45,.15),1,emit=4)))
    for i in range(22):
        x=R.uniform(-6,6);z=R.uniform(3.8,7.5);(abs(x)>.4 or z>4) and box('jn',(round(x*1.2)/1.2,6.33,round(z*1.1)/1.1),(.5,.02,.6),nosamp(mat(f'jn{i%3}',((1,.70,.34),(.25,.40,.65),(.06,.09,.14))[i%3],1,emit=(1.1,.5,.2)[i%3])),0)
    N1['full']=1;dunia((.10,.17,.34),.50);RB=[light('AREA',(s*3.2,-1.2,1.6),(0,.4,1.0),0,.8,c) for s,c in((-1,(1,.05,.04)),(1,(.05,.18,1)))]
    if shot in('B8','B8b'):
        K=racta();A=anak();pk=paket();MV.append(pk);K.o.location=(-.30,.40,0);K.o.rotation_euler=(0,0,.75);A.o.location=(.42,.30,0);A.o.rotation_euler=(0,0,-.80);pk.location=(-.98,.75,.121);pk.rotation_euler=(0,0,.4);lampu((-.4,-2.6,2.4),(0,.3,.9),40,.8,(1,.82,.62));cam((.05,-2.5,1.02),(.02,.4,.88),38,2.9,3)
        sl_=mat('selimuta',(.62,.10,.07),.95,bump=.6,bscale=12,sheen=.4)
        def upd(t):
            s=sn(t*7.54);bpy.context.view_layer.update();hz=K.H['upperleg01.L'].z;fz=K.H['foot.L'].z;tk=.05+.30*abs(sn(t*11.31));kd=shot=='B8'
            for l,ph_ in zip(RB,(0,pi)):l.data.energy=60*max(0,sn(t*7.54+ph_))
            K.pose(dict(root=((0,.10,.42-hz),(.08,0,0)),spine=(.10+.01*s,0,0),neck=(-.02,0,.05),head=(-.04+.02*s*(not kd),.05,.05),senyum=1.1,cemas=.6,naik=.4,lid=.12,jaw=.04 if kd else tk,**{'foot.L':((.13,-.26,fz),(.15,-1,.3)),'foot.R':((-.12,.34,.09),(-.12,-1,-.5),(1.1,0,0)),'hand.L':(li(K,(.24,.12,.88)),(1,.2,-.6),ld(K,(1,-.1,.1)),ld(K,(0,.6,-1))),'hand.R':((-.16,-.24,.56),(-1,.4,.1),(.2,-1,-.3),(0,-.3,-1)),'curl.L':.3,'curl.R':.35}))
            diri(A,neck=(.0,0,-.05),head=(-.06+.03*s*kd,.08,-.05),senyum=.4,cemas=.7,naik=.8,lid=-.12,jaw=tk if kd else .04,**{'hand.L':((.14,-.16,.72),(1,.5,0),(-.8,-.5,.1),(0,1,0)),'hand.R':((-.14,-.18,.70),(-1,.5,0),(.8,-.5,.1),(0,1,0)),'curl.L':.45,'curl.R':.45})
    else:
        m=mat('kardus',(.44,.25,.11),.9,noise=.12,scale=7,bump=.3,bscale=40);e=emp();sz=(.40,.32,.26);[box('d',p,q,m,.003,par=e) for p,q in(((0,0,-.125),(.40,.32,.008)),((-.198,0,0),(.008,.32,.26)),((.198,0,0),(.008,.32,.26)),((0,-.158,0),(.40,.008,.26)),((0,.158,0),(.40,.008,.26)))];FL=[]
        for s in(-1,1):f_=emp((s*.198,0,.128));f_.parent=e;box('fl',(-s*.095,0,0),(.19,.32,.006),m,.002,par=f_);FL.append((f_,s))
        ts=mat('tisu',(.70,.72,.74),.9,bump=.8,bscale=18);[sph('ts',(R.uniform(-.13,.13),R.uniform(-.085,.085),-.05),.048,ts,(1,1,.7),noise=.35,seed=i).__setattr__('parent',e) for i in range(9)];tp=emp((0,.0,.055));tp.parent=e;ob('tpg',*ell((0,0,0),(.074*1.35,.118*1.12,.055),36,24),mat('topengp',(.86,.85,.82),.28,coat=.5),tp);hi=mat('lubangt',(.003,.003,.004),.9)
        for sg in(-1,1):ob('lb',*ell((sg*.041,.030,.047),(.023,.0145,.008),20,12),hi,tp)
        MV.append(e);K=racta()
        if shot=='B9':
            K.o.location=(0,.52,0);e.location=(0,.05,.95);cam((.02,-.42,1.78),(0,.10,1.0),36);lampu((-.7,-.6,2.4),(0,.1,1),16,.5,(1,.86,.66));e.rotation_euler=(-.0,0,0)
            def upd(t):
                u=ez((t-.10)/.40);j=.004*sn(t*60)*(t>.5)
                for f_,s in FL:f_.rotation_euler=(0,s*(2.25*u+.02),0)
                for l,ph_ in zip(RB,(0,pi)):l.data.energy=34*max(0,sn(t*7.54+ph_))
                e.location=(j,.05,.95);bpy.context.view_layer.update();diri(K,neck=(.25,0,0),head=(.30,0,0),cemas=1,naik=.8,lid=.0,jaw=.2,**{'hand.L':(li(K,(.225+j,.12,.95)),(1,.4,-.4),ld(K,(-.1,-1,.1)),ld(K,(-1,0,0))),'hand.R':(li(K,(-.225+j,.12,.95)),(-1,.4,-.4),ld(K,(.1,-1,.1)),ld(K,(1,0,0))),'curl.L':.2,'curl.R':.2})
        else:
            for f_,s in FL:f_.rotation_euler=(0,s*2.27,0)
            G=satpam();K.o.location=(-.26,.0,0);K.o.rotation_euler=(0,0,.12);cam((.14,-1.75,1.36),(.10,.3,1.33),38,1.9,4);lampu((-.9,-1.6,2.3),(-.2,0,1.4),22,.6,(1,.82,.62));lampu((.9,2.6,2.6),(.35,.8,1.5),40,.6,(.70,.95,.88))
            def upd(t):
                s=sn(t*7.54);bpy.context.view_layer.update();u=ez(t/.62);k=ez((t-.70)/.25);j=.006*sn(t*60)*k
                for l,ph_ in zip(RB,(0,pi)):l.data.energy=26*max(0,sn(t*7.54+ph_))
                e.location=(-.22,-.40,1.02);e.rotation_euler=(-.25,0,.12);diri(K,neck=(.12*(1-k),0,-.20*k),head=(.20*(1-k)-.02,j,-.18*k),look=(-.28*k,-.12*(1-k)),cemas=1.1,naik=.4+.6*k,lid=.15-.6*k,jaw=.05+.12*k,bahu=.15*k,**{'hand.L':(li(K,(.0,-.36,1.02)),(1,.4,-.4),ld(K,(-.1,-1,.1)),ld(K,(-1,0,0))),'hand.R':(li(K,(-.44,-.36,1.02)),(-1,.4,-.4),ld(K,(.1,-1,.1)),ld(K,(1,0,0))),'curl.L':.2,'curl.R':.2})
                G.o.location=(.42,1.75-1.05*u,0);G.o.rotation_euler=(0,0,-.22);bpy.context.view_layer.update();p=dict(root=((0,0,-.01),(0,0,0)),neck=(.02,0,-.02),head=(.03+.02*s,.10,-.05),senyum=1.5*k+.5,naik=.0,lid=-.22,jaw=.04+.24*abs(sn(t*11.31))*k,**{'hand.R':(li(G,V((.30,.75-.0,.90)).lerp(V((.16,.02,1.17)),k)) if k>0 else (-.25,-.08,.84),(-1,.3,-.6),ld(G,(-.3,-1,.1)),ld(G,(0,0,1))),'curl.R':.18});G.pose({**{'hand.L':((.25,-.06,.84),(1,.6,-.2)),'curl.L':.35},**jl(G,t*2*pi*1.6,.16*(1-u),tinggi=.05*(1-u)),**p})
a,b=int(sys.argv[2]),int(sys.argv[3])   # nama ini dipakai mesin render
exec(compile("if not S.camera"+_p.split("if not S.camera",1)[1],'akhir','exec'))
