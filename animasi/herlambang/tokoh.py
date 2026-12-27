"""Pemain serial HERLAMBANG"""
import random
SPT=[1]
def bahu_(h):   # kulit bahu di bawah kerah ditekan ke dalam supaya tidak menembus baju
    me=h.body.data;nk=h.H['neck01'];N=[v.normal.copy() for v in me.vertices];sm=lambda a,b,q:(lambda u:u*u*(3-2*u))(min(1,max(0,(q-a)/(b-a))))
    K=[k.data for k in me.shape_keys.key_blocks] if me.shape_keys else []
    for i,v in enumerate(me.vertices):
        c=v.co;w=sm(.050,.078,abs(c.x))*(1-sm(.24,.30,abs(c.x)))*sm(nk.z-.22,nk.z-.12,c.z)*(1-sm(nk.z+.035,nk.z+.06,c.z))
        if w<=0:continue
        d=N[i]*(-.020*w)+V((0,0,-.008*w))
        for k in K:k[i].co=k[i].co+d
        v.co=c+d
def sepatu_(h):
    h.sol=0
    if not SPT[0]:return
    o,dl=pakai(h,'sepatu','clothes/shoes01/shoes01',kain_(h.name+'_spt','clothes/shoes01/shoes01',(.35,.33,.33),rough=.4,sheen=0),sub=1);buangtubuh(h,dl);h.sol=max(0,-min(v.co.z for v in o.data.vertices))
def orang(nm,X,w,tua,kulit,ramb,baju,cel=(.022,.022,.026),kumis=0,abu=0,wr=(.24,.21,.19)):
    X=X+[('macrodetails/asian-male-young',-tua),('macrodetails/asian-male-old',tua),('neck/neck-double-decr',.6)]+D2('eyes/eye-scale-incr',.7);Tokoh.cv=.90;Tokoh.lgn=1.05
    h=Tokoh(nm,skin=KL_,shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=True,extra=X,weight=w);buang(h,'baju','celana','bulu');h.cm0,h.nk0=0,.2;h.u=0
    dasar(h,'middleage_lightskinned_male_diffuse' if tua>.4 else 'young_lightskinned_male_diffuse3',kulit);kumis and kumis2(h,(.03,.027,.025))
    ramb and pakai(h,'ramb',f'hair/{ramb}/{ramb}',helai_(nm+'_ramb',f'hair/{ramb}/{ramb}_diffuse.png',wr,.5,abu=abu),sub=1)
    b='clothes/male_casualsuit03/male_casualsuit03';m=bajuuv(nm+'_baju',b,(baju,.12,.7),(cel,.03,.35),.5);o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o;istirahat(o,h.H['lowerleg01.L'].z);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y);bahu_(h);sepatu_(h);HM.append(h);return h
def topig(rx,ry,cy,z0,naik=0):   # topi hitam bertepi pendek: puncak rata, tepi melengkung
    vs=[];fs=[];N=72;PR=((.93,.000),(1.0,-.002),(1.24,-.004),(1.46,.003),(1.54,.012),(1.53,.018),(1.44,.010),(1.22,.006),(1.035,.008),(1.03,.03),(1.015,.056),(1.0,.074),(.965,.086),(.89,.085),(.81,.074),(.55,.070),(.01,.071));PR=[(k,z+naik*min(1,max(0,(z-.012)/.045))) for k,z in PR]
    for r,(k,z) in enumerate(PR):
        for n in range(N):a=2*pi*n/N;f=max(0,k-1.05);vs.append(V((rx*k*cs(a),cy+ry*k*sn(a),z0+z+f*.055*abs(cs(a))**2-f*.045*max(0,-sn(a)))))
        if r:
            for n in range(N):a0=(r-1)*N+n;a1=(r-1)*N+(n+1)%N;fs.append((a0,a1,a1+N,a0+N))
    pv=[];pf=[]
    for r,(k,z) in enumerate(((1.04,.008),(1.045,.012),(1.04,.030),(1.025,.032))):
        for n in range(N):a=2*pi*n/N;pv.append(V((rx*k*cs(a),cy+ry*k*sn(a),z0+z)))
        if r:
            for n in range(N):a0=(r-1)*N+n;a1=(r-1)*N+(n+1)%N;pf.append((a0,a1,a1+N,a0+N))
    return (vs,fs),(pv,pf)
TM=lambda:mat('topim',(.012,.012,.014),.85,sheen=.5,bump=.25,bscale=260);PT=lambda:mat('pitam',(.030,.030,.035),.35,sheen=.2)
def topi(h):
    z0=h.eyeC[0].z+.036;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();ry=(y1-y0)/2+.016;rx=np.abs(q[:,0]).max()+.016;A,B=topig(rx,ry,(y0+y1)/2,z0,max(0,h.headP[:,2].max()+.007-(z0+.069)))
    for o in h.o.children:
        if o.type=='MESH' and 'ramb' in o.name:
            for v in o.data.vertices:v.co.z=min(v.co.z,z0+.055)
    h.headobj('topi',*A,TM(),1);h.headobj('pita',*B,PT(),1)
def kacamata(h):
    m=mat('kcm',(.02,.02,.022),.3,metal=.7);vs=[];fs=[]
    def tabung(P,r=.0016):
        b=len(vs);n=len(P)
        for i,p in enumerate(P):
            d=(P[min(n-1,i+1)]-P[max(0,i-1)]).normalized();u=d.cross(V((0,1,.01))).normalized();w=d.cross(u)
            for k in range(8):a=k*pi/4;vs.append(p+u*r*cs(a)+w*r*sn(a))
            if i:
                for k in range(8):fs.append((b+(i-1)*8+k,b+(i-1)*8+(k+1)%8,b+i*8+(k+1)%8,b+i*8+k))
    for c in h.eyeC:tabung([V((c.x+.0245*cs(a*pi/20),c.y-.034,c.z-.002+.019*sn(a*pi/20))) for a in range(41)]);s=1 if c.x>0 else -1;tabung([V((c.x+s*.0245,c.y-.034,c.z)),V((c.x+s*.036,c.y-.024,c.z+.001)),V((c.x+s*.040,c.y+.05,c.z+.002))])
    a,b=sorted(h.eyeC,key=lambda c:c.x);tabung([V((a.x+.0245,a.y-.034,a.z+.002)),V((0,a.y-.038,a.z+.005)),V((b.x-.0245,b.y-.034,b.z+.002))]);h.headobj('kcm',vs,fs,m,0)
def jenggot(h,col=((.050,.034,.024),(.115,.092,.076)),pj=1.):   # kumis nyambung ke jenggot melingkar; bawahnya ikut rahang
    mc=h.P[:13380][h.L[:13380]>.6].mean(0);rg=np.random.default_rng(9);from mathutils.kdtree import KDTree;kd=KDTree(13380);[kd.insert(V(p),i) for i,p in enumerate(h.P[:13380])];kd.balance();WJ=h.W['jaw'];hw=np.abs(h.P[:13380][h.L[:13380]>.6][:,0]).max()
    zd=min(p[2] for p in h.P[:13380] if abs(p[0])<.012 and p[1]<mc[1]+.018 and mc[2]-.075<p[2]<mc[2]);D=mc[2]-zd;G=[([],[],[]),([],[],[])]
    def helai(p,n,d,L,w,tb,k):
        vs,fs,wt=G[k];d=d-n*d.dot(n);d.normalize();sd=d.cross(n);b=len(vs);j=float(WJ[kd.find(p)[1]])
        for t,q in((0,1),(.35,1),(.7,.75),(1,.1)):c=p+n*(-.0004+tb*sn(min(1,t*1.1)*2.4))+d*L*t+V((0,0,-.002*t*t*(L>.010)));vs+=[c-sd*w*q,c+n*w*q,c+sd*w*q];wt+=[j]*3
        for i in range(3):e=b+3*i;fs+=[(e,e+1,e+4,e+3),(e+1,e+2,e+5,e+4)]
    def kena(x,z,dz=0.):
        dr=V((0,1,dz)).normalized();r=h.bv.ray_cast(V((x,mc[1],z))-dr*.25,dr)
        return (r[0],r[1] if r[1].dot(dr)<0 else -r[1]) if r[0] else (None,None)
    sm=lambda q:q*q*(3-2*q)
    for i in range(9000):
        u=rg.uniform(-1,1);s=1 if u>0 else -1;k=int(rg.random()<.22);m=i%10
        if m<3:   # kumis
            a_=abs(u);x=(hw+.0085)*u;z=mc[2]+.0165-.0095*a_**2.2+rg.uniform(-.75,.95)*.0048;d=V((s*(.20+.75*a_)+rg.normal()*.15,0,-(.95-.35*a_)));L=rg.uniform(.006,.0095);dz=0
        elif m<6:   # sisi mulut: pita turun dari ujung kumis ke dagu
            q=rg.random();z=mc[2]+.010-(D*.80+.010)*q;x=s*(hw+.0065-.0085*sm(q)+rg.uniform(-1,1)*(.0050+.0030*q));d=V((-s*.25*q+rg.normal()*.13,0,-1));L=rg.uniform(.007,.011);dz=0
        elif m<7:   # bawah bibir
            x=.0075*u;z=mc[2]-.0125-rg.random()*D*.35;d=V((rg.normal()*.12,0,-1));L=rg.uniform(.006,.009);dz=0
        else:   # dagu
            q=rg.random();x=u*(.0245-.004*q);z=mc[2]-D*.50-D*.62*q;d=V((-.25*u+rg.normal()*.12,-.10,-1));L=rg.uniform(.010,.017)*pj;dz=.9*max(0,q-.55)
        p,n=kena(x,z,dz)
        if p is None or p.y>mc[1]+.045:continue
        helai(p,n,d,L,rg.uniform(.00022,.00038),.0032 if m<7 else .0042,k)
    for k,(vs,fs,wt) in enumerate(G):
        o=h.headobj(f'jgt{k}',vs,fs,mat(h.name+f'_jgt{k}',col[k],.55),0);g=o.vertex_groups['head'];r=o.vertex_groups.new(name='jaw')
        for i,w in enumerate(wt):g.add([i],max(0,1-w),'REPLACE');r.add([i],w,'REPLACE')
def _lama(gelap=0,jg=1,baju=None):
    h=orang('hrl',[('head/head-rectangular',.45),('nose/nose-scale-vert-incr',.25),('cheek/cheek-volume-decr',.0) if 0 else ('chin/chin-prominent-incr',.25)],-.25,.62,(.64,.48,.37),'short02',baju or ((.018,.020,.026) if gelap else (.40,.34,.24)),(.02,.02,.024) if gelap else (.07,.055,.04),not jg,.25,(.40,.37,.35));jg and jenggot(h);kacamata(h);gelap and topi(h);return h

TUA=[('head/head-rectangular',.40),('nose/nose-scale-vert-incr',.25),('chin/chin-prominent-incr',.20),('cheek/cheek-bones-incr',.35) if 0 else ('nose/nose-volume-incr',.25)]
def keriput(h,k=1.):   # garis dahi, kerutan ujung mata, garis senyum: lekukan tipis pada kulit
    P=h.body.data.vertices;e=h.eyeC;ez_=e[0].z;ex=abs(e[0].x);ey=e[0].y;mc=h.P[:13380][h.L[:13380]>.6].mean(0)
    def garis(pts,d,w):
        A=np.array([tuple(p) for p in pts])
        def f(q):
            m_=9
            for a_,b_ in zip(A,A[1:]):v=b_-a_;t_=max(0,min(1,((q-a_)@v)/(v@v)));m_=min(m_,np.linalg.norm(q-a_-v*t_))
            return d*math.exp(-(m_/w)**2)
        return f
    return []
def kulit_tua(h,k=1.):   # kerutan sebagai bump: digambar di ruang wajah
    m=h.body.data.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);me=h.body.data;at=me.attributes.new('krpt','FLOAT','POINT');e=h.eyeC;ex=abs(e[0].x);ey=e[0].z;mc=h.P[:13380][h.L[:13380]>.6].mean(0);G=[]
    for i,(dz,am) in enumerate(((.040,.8),(.0485,1.),(.057,.8))):G.append(([(x/1000,ey+dz+.0022*sn(x*.09+i)-.00004*x*x/40) for x in range(-36,37,4)],.00135,am))
    for s in(-1,1):
        for a_ in(-.45,-.08,.32):G.append(([(s*(ex+.0205+.0135*q/4*cs(a_)),ey-.001+.0165*q/4*sn(a_)+.004*a_) for q in range(5)],.0010,.75))
        G.append(([(s*(.0165+.0165*q/6+.004*sn(pi*q/6)),mc[2]+.026-.032*q/6) for q in range(7)],.0021,1.))
        G.append(([(s*(ex-.013+.026*q/6),ey-.0165-.004*sn(pi*q/6)) for q in range(7)],.0016,.8))
        G.append(([(s*.0055,ey+.014+.012*q/3) for q in range(4)],.0013,.8))
    for i,v in enumerate(me.vertices):
        c=v.co
        if c.z<mc[2]-.03 or c.z>ey+.08 or c.y>e[0].y+.05:continue
        w=0
        for pts,sg,am in G:
            d=min(math.hypot(c.x-p[0],c.z-p[1]) if j==0 else 9 for j,p in enumerate(pts)) if 0 else 9
            for (x0,z0),(x1,z1) in zip(pts,pts[1:]):
                vx,vz=x1-x0,z1-z0;t_=max(0,min(1,((c.x-x0)*vx+(c.z-z0)*vz)/(vx*vx+vz*vz+1e-12)));d=min(d,math.hypot(c.x-x0-vx*t_,c.z-z0-vz*t_))
            w=max(w,am*math.exp(-(d/(sg*1.25))**2))
        if w>.02:at.data[i].value=w
    a=N.new('ShaderNodeAttribute');a.attribute_name='krpt';b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55*k;b.inputs['Distance'].default_value=.004;b.invert=True;L.new(a.outputs['Fac'],b.inputs['Height'])
    if B.inputs['Normal'].links:L.new(B.inputs['Normal'].links[0].from_socket,b.inputs['Normal'])
    L.new(b.outputs[0],B.inputs['Normal']);s=B.inputs['Base Color'].links[0].from_socket;x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=.42*k;L.new(a.outputs['Fac'],ml.inputs[0]);L.new(ml.outputs[0],x.inputs[0]);L.new(s,x.inputs[6]);x.inputs[7].default_value=(.45,.27,.20,1);L.new(x.outputs[2],B.inputs['Base Color'])
def herlambang(botak=0,pakai_topi=0,baju=None,cel=None):
    h=orang('hrl',TUA,.10,.95,(.63,.47,.365),None if botak else 'short04',baju or ((.018,.020,.026) if botak else (.40,.34,.24)),cel or ((.02,.02,.024) if botak else (.07,.055,.04)),0,.45,(.62,.58,.55));kulit_tua(h);kacamata(h)
    if botak:jenggot(h,((.060,.045,.036),(.21,.19,.175)))
    else:kumis2(h,(.075,.062,.054))
    pakai_topi and topi(h);return h
def seragam(h,w=(.10,.11,.14)):   # dasi abu & bet di dada, ikut tulang dada
    P=h.P;z1=h.H['neck01'].z-.035;m=mat('dasi',w,.7,sheen=.2);vs=[];fs=[];Z=[z1-.02*i for i in range(15)]
    for i,z in enumerate(Z):
        q=P[(np.abs(P[:,0])<.02)&(np.abs(P[:,2]-z)<.02)];y=q[:,1].min()-.030-.004*sn(i*.3);w_=.012+.0135*min(1,i/9) if i else .017;w_*=1 if i<13 else .55 if i==13 else .05;vs+=[V((-w_,y+.003,z)),V((0,y,z)),V((w_,y+.003,z))]
        if i:b=i*3;fs+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
    o=h.headobj('dasi',vs,fs,m,1);o.vertex_groups['head'].name='spine02'
    z=h.H['spine01'].z+.01;y=dadaY(h,.085,z)-.024;o=h.headobj('bet',[V((.062,y,z-.03)),V((.108,y+.004,z-.03)),V((.108,y+.006,z+.022)),V((.062,y+.002,z+.022))],[(0,1,2,3)],mat('bet',(.42,.20,.05),.6),0);o.vertex_groups['head'].name='spine01'
def rendi():h=orang('rnd',[('head/head-oval',.4),('nose/nose-scale-horiz-incr',.2),('chin/chin-prominent-decr',.2),('mouth/mouth-angles-down',.2)],-.15,.0,(.66,.50,.39),'short02',(.80,.80,.80),(.20,.21,.24),wr=(.30,.22,.17));seragam(h);return h
def codet():   # bos gemoy gondrong: badan besar, wajah bulat tanpa kumis, rambut panjang, kemeja marun, rantai emas
    RB=os.environ.get('RB','ponytail01');h=orang('cdt',[('head/head-round',.8),('head/head-fat-incr',1.),('nose/nose-scale-horiz-incr',.4),('chin/chin-prominent-decr',.3),('neck/neck-double-incr',.8)],1.35,.12,(.66,.48,.37),RB,(.115,.018,.060),(.035,.033,.035),wr=(2.6,1.95,.95));h.o.scale=(1.07,)*3;e=h.eyeC[1] if h.eyeC[1].x<0 else h.eyeC[0];vs=[];fs=[]   # bekas luka di pipi
    for i in range(15):
        q=i/14;r=h.bv.ray_cast(V((e.x-.012+.016*q,-.6,e.z+.024-.062*q)),V((0,1,0)));n=r[1] if r[1].y<0 else -r[1];w=.0017*sn(pi*min(1,q*1.05+.03))+.0002;vs+=[r[0]+n*.0003+V((-w,0,-w*.3)),r[0]+n*.0012,r[0]+n*.0003+V((w,0,w*.3))]
        if i:b=i*3;fs+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
    h.headobj('luka',vs,fs,mat('lukam',(.62,.28,.22),.45),0);ks=mat('emasb',(.80,.40,.035),.28,metal=.30);zn=h.H['neck01'].z;vs=[];fs=[];N=64   # rantai emas tebal di dada
    A=[]
    for i in range(N+1):
        u=-1+2*i/N;x=.088*u;z=zn-.030-.135*(1-abs(u)**2.2);r=h.bv.ray_cast(V((x,-.8,z)),V((0,1,0)));A.append(V((x,(r[0].y if r[0] else dadaY(h,x,z))-.034,z)))
    A=[A[0]+V((.004,.06,.035)),A[0]+V((.002,.02,.016))]+A+[A[-1]+V((-.002,.02,.016)),A[-1]+V((-.004,.06,.035))];N+=4
    for i,p in enumerate(A):
        d=(A[min(N,i+1)]-A[max(0,i-1)]).normalized();n=V((0,-1,0));w=d.cross(n).normalized();r=.0052*(1.35 if i%3 else .55);vs+=[p+w*r*cs(k*pi/3)+n*r*sn(k*pi/3) for k in range(6)]
        if i:b=i*6;fs+=[(b-6+k,b-6+(k+1)%6,b+(k+1)%6,b+k) for k in range(6)]
    o=h.headobj('rantai',vs,fs,ks,0);o.vertex_groups['head'].name='spine01';return h
def kepsek():
    h=orang('kps',[('head/head-round',.7),('head/head-fat-incr',.55),('nose/nose-volume-incr',.3)],.95,.85,(.68,.52,.42),'short02',(.16,.19,.24),(.05,.055,.065),0,.5,(.5,.47,.45));kulit_tua(h,.6);peci_(h);return h
def bimo():
    h=orang('bim',[('head/head-square',.45),('nose/nose-scale-horiz-incr',.25)],.15,.15,(.60,.44,.34),'short02',(.215,.150,.085),(.075,.05,.03));e=mat('emas',(.80,.55,.14),.2,metal=1);hm=mat('hitam',(.02,.02,.022),.45);P=h.P
    def plat(n,x,z,a,b,m,bn='spine01',dy=0):
        y=dadaY(h,x,z)-.026-dy;o=h.headobj(n,[V((x-a,y+(.004 if x<0 else 0),z-b)),V((x+a,y+(.004 if x>0 else 0),z-b)),V((x+a,y+(.004 if x>0 else 0),z+b)),V((x-a,y+(.004 if x<0 else 0),z+b))],[(0,1,2,3)],m,0);o.vertex_groups['head'].name=bn;return y
    z=h.H['spine01'].z+.02;y=plat('nm',-.085,z,.038,.010,hm);t=teks('HERI',(0,0,0),.017,e);h.nmt=(t,V((-.085,y-.003,z)))
    y=plat('pl',.085,z,.038,.010,hm);t2=teks('POLISI',(0,0,0),.015,e);h.nmt2=(t2,V((.085,y-.003,z)))
    vs=[];fs=[(0,)*0];cx,cz=.085,z+.048;y=dadaY(h,cx,cz)-.029;vs=[V((cx,y-.004,cz))]+[V((cx+(.022 if i%2==0 else .011)*sn(i*pi/5),y,cz+(.022 if i%2==0 else .011)*cs(i*pi/5))) for i in range(10)];h.headobj('bt',vs,[(0,1+i,1+(i+1)%10) for i in range(10)],e,0).vertex_groups['head'].name='spine01';return h
def namabimo(h):
    for t,p in(h.nmt,h.nmt2):tempel(h,'spine01',p,t);t.matrix_world=t.matrix_world@MX.Rotation(pi/2,4,'X')
def tempel(h,bone,loc,o):   # tempelkan benda ke tulang pada pose sekarang
    up();o.matrix_world=h.o.matrix_world@h.pm[bone]@h.rest[bone].inverted()@MX.Translation(V(loc))
def dadaY(h,x,z):P=h.P;return P[(np.abs(P[:,0]-x)<.03)&(np.abs(P[:,2]-z)<.03)][:,1].min()
