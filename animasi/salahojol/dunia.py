"""Jalan kampung siang hari: aspal, trotoar, rumah, minimarket, motor boncengan, galon"""
_d=open('/home/user/animasi/remote2/dunia.py').read();exec(compile('def kresek'+_d.split('def kresek',1)[1].split('def pasangsandal',1)[0],'kresek','exec'))
exec(compile('def jinjing'+_d.split('def jinjing',1)[1].split('def kabutgas',1)[0],'jinjing','exec'))
def langit():   # biru di atas, putih di kaki langit; hanya untuk kamera
    dunia((.66,.80,1),.80);t=S.world.node_tree;N=t.nodes;L=t.links;bg=N['Background'];b2=N.new('ShaderNodeBackground');tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');L.new(tc.outputs['Generated'],sp.inputs[0]);L.new(sp.outputs[2],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.72,.88,1,1);e[1].position=.55;e[1].color=(.10,.36,.90,1);L.new(r.outputs[0],b2.inputs[0]);b2.inputs[1].default_value=1.15
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=6;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.2);L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector']);r2=N.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.54;r2.color_ramp.elements[1].position=.70;L.new(n.outputs[0],r2.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(r2.outputs[0],x.inputs[0]);L.new(r.outputs[0],x.inputs[6]);x.inputs[7].default_value=(1,1,1,1);L.new(x.outputs[2],b2.inputs[0])
    lp=N.new('ShaderNodeLightPath');m=N.new('ShaderNodeMixShader');L.new(lp.outputs[0],m.inputs[0]);L.new(bg.outputs[0],m.inputs[1]);L.new(b2.outputs[0],m.inputs[2]);L.new(m.outputs[0],N['World Output'].inputs[0])
WR=[(.86,.62,.30),(.42,.66,.62),(.88,.50,.38),(.62,.72,.44),(.82,.80,.70),(.50,.62,.80)]
def salin(o,loc,rz=0,s=1.):q=o.copy();S.collection.objects.link(q);q.location=loc;q.rotation_euler=(0,0,rz);q.scale=[s*k for k in o.scale];return q
_ph={}
def pohons(x,y,s=1.,k=0):   # batang + tajuk, disalin supaya ringan
    if not _ph:
        for i in range(3):_ph[i]=sph('tjk',(0,0,-50),1.,mat('dn%d'%i,[(.10,.34,.05),(.16,.42,.06),(.07,.28,.07)][i],.85,noise=.4,scale=5,bump=.8,bscale=9),noise=.30,seed=i*7+1)
        _ph['b']=cyl('btg',(0,0,-50),.09,2.4,mat('btgm',(.24,.13,.07),.95,bump=.8,bscale=20),r2=.06,bev=0,N=12)
    salin(_ph['b'],(x,y,1.1*s),0,s);salin(_ph[k%3],(x,y,2.75*s),k*1.3,1.05*s);salin(_ph[(k+1)%3],(x+.45*s,y+.4*s,2.35*s),k*2.1,.7*s)
def rumahs(e,c,sd=0,W=7.,pagar=1,teras=1):   # menghadap -Y lokal; muka tembok y=2.4
    R=random.Random(sd);w=mat('rm%s'%(c,),c,.9,noise=.05,scale=2,bump=.2,bscale=25);pt=mat('rph',(.90,.88,.82),.6);k=wood('pintu',(.25,.10,.035),(.42,.20,.08));gt=mat('gtgs',(.62,.17,.07),.8,noise=.15,scale=6,bump=.6,bscale=8);kc=mat('kcs',(.10,.22,.30),.12,coat=1);D=5.;H=3.0
    box('rb',(0,2.4+D/2,H/2),(W,D,H),w,0,par=e);box('rb2',(0,2.4+D/2,.25),(W+.06,D+.06,.5),mat('rdb',(.40,.30,.24),.9),0,par=e);box('pt',(-.2,2.37,1.05),(.95,.08,2.1),k,.01,par=e);box('ks',(-.2,2.385,1.08),(1.12,.06,2.2),pt,.01,par=e)
    for x in(-2.2,1.9):box('jk',(x,2.385,1.55),(1.5,.06,1.25),pt,.01,par=e);box('jc',(x,2.36,1.55),(1.32,.05,1.08),kc,0,par=e);box('jp',(x,2.34,1.55),(.05,.05,1.1),pt,0,par=e);box('jp',(x,2.34,1.62),(1.35,.05,.05),pt,0,par=e)
    a=1.75;l=(D/2+1.55);vs=[V((sx*(W/2+.45),2.4+D/2+sy*l,H-.12)) for sy in(-1,1) for sx in(-1,1)]+[V((sx*(W/2+.45),2.4+D/2,H+a)) for sx in(-1,1)];o=ob('at',vs,[(0,1,5,4),(3,2,4,5)],gt,e,False);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.09
    ob('gb',[V((s*(W/2),2.4+q*D,H-.05)) for s in(-1,1) for q in(0,1)]+[V((s*W/2,2.4+D/2,H+a-.30)) for s in(-1,1)],[(0,1,4),(2,5,3)],w,e,False)
    if teras:box('tr',(0,1.6,.06),(W,1.7,.12),mat('trs',(.62,.30,.20),.5,coat=.2),.01,par=e);[box('tg',(x,.95,1.5),(.16,.16,2.9),pt,.01,par=e) for x in(-W/2+.2,W/2-.2)]
    if pagar:
        pg=mat('pgs',(.10,.24,.20),.5);[box('pb',(x,-.05,.35),(l_,.14,.7),w,.01,par=e) for x,l_ in((-2.35,W-2.3 if 0 else 2.3+.0),(2.35,2.3))]
        for x in(-3.45,-1.2,1.2,3.45):box('tb',(x,-.05,.62),(.22,.22,1.24),pt,.015,par=e)
        for x0 in(-3.3,1.35):[box('pj',(x0+.18*i,-.05,.92),(.03,.03,.45),pg,0,par=e) for i in range(11)];box('ph',(x0+.95,-.05,1.12),(2.0,.035,.035),pg,0,par=e)
def minimarket(e):   # menghadap -Y lokal; kaca y=2.0
    pt=mat('mmp',(.92,.92,.90),.5);mr=mat('mmm',(.80,.05,.04),.4,coat=.4);kn=mat('mmk',(1,.68,.03),.4,coat=.3);bi=mat('mmb',(.04,.18,.60),.4,coat=.3);W=8.;box('mb',(0,4.6,1.9),(W,4.8,3.8),pt,0,par=e);box('ml',(0,1.2,.05),(W,2.0,.1),tile('mml',(.70,.70,.68),(.64,.64,.62),(.45,.45,.45),.5,.4),.01,par=e)
    box('pp',(0,1.85,3.25),(W+.1,.5,.95),kn,.03,par=e);box('pp2',(0,1.84,2.84),(W+.14,.52,.14),mr,.01,par=e);box('pp3',(0,1.84,3.68),(W+.14,.52,.10),bi,.01,par=e);teks('WARUNGMART',(0,1.585,3.27),.62,mr,par=e)
    for x in(-2.6,2.6):
        box('dl',(x,2.16,1.35),(2.6,.02,2.3),mat('mmd',(.85,.80,.66),.6,emit=.55),0,par=e);R=random.Random(int(x*9))
        for z in(.55,1.05,1.55,2.05):
            box('rk',(x,2.12,z-.14),(2.5,.06,.03),pt,0,par=e);[box('br',(x-1.15+.21*i,2.10,z),(.16,.05,R.uniform(.18,.28)),mat('mb%d'%(q:=R.randrange(6)),[(.80,.06,.04),(.95,.65,.05),(.05,.35,.70),(.10,.50,.16),(.85,.85,.85),(.65,.15,.50)][q],.5),0,par=e) for i in range(12)]
        box('kc',(x,2.02,1.35),(2.6,.015,2.4),kaca('mmkc',(.8,.95,1),.10),0,par=e);[box('fr',(x+q,2.02,1.35),(.06,.07,2.4),bi,0,par=e) for q in(-1.3,0,1.3)];box('fr',(x,2.02,2.55),(2.7,.07,.08),bi,0,par=e)
    for x in(-.6,.6):box('pk',(x,2.0,1.25),(1.1,.03,2.4),kaca('mmkp',(.55,.80,.90),.42),0,par=e);box('pg',(x*.25,1.96,1.2),(.03,.04,.5),mat('krom',(.80,.81,.83),.14,metal=1),.005,par=e);[box('fr',(x+q,2.0,1.25),(.05,.06,2.4),bi,0,par=e) for q in(-.55,.55)]
    for x in(-3.6,3.6):cyl('ts',(x,1.0,.45),.22,.7,mr,.25,par=e)
def jalans(isi=(),y0=-60,y1=60,sd=5,matahari=(-5,-4,7),rapat=1):
    """isi: [(jenis,y,sisi)] jenis: 'mart' / (r,g,b) rumah. Lalu lintas kiri; motor melaju ke -Y di x=+1.7"""
    N1['full']=1;R=random.Random(sd);langit();light('SUN',matahari,(0,0,0),4.2,col=(1,.93,.80)).data.angle=.03
    L=y1-y0;yc=(y0+y1)/2;box('rpt',(0,yc,-.12),(70,L,.1),mat('rpt',(.20,.38,.07),.95,noise=.25,scale=1.5,bump=.6,bscale=30),0);box('jln',(0,yc,-.05),(6.2,L,.1),mat('aspl',(.105,.108,.115),.85,noise=.18,scale=3,bump=.6,bscale=70),0);tr=mat('trts',(.58,.55,.50),.9,noise=.08,scale=5,bump=.4,bscale=30)
    kb=mat('kb1',(.88,.87,.82),.7);kb2=mat('kb2',(.05,.05,.055),.7);n=int(L/1.2)
    for s in(-1,1):
        box('trt',(s*3.75,yc,.03),(1.1,L,.14),tr,.01);A=box('kbn',(s*3.15,yc,.045),(.14,1.17,.17),kb,.01);B=box('kbn',(s*3.15,yc,.045),(.14,1.17,.17),kb2,.01)
        for i in range(n):salin(B if i%2 else A,(s*3.15,y0+.6+i*1.2,.045))
    a=box('mrk',(0,yc,.002),(.14,1.7,.004),mat('mrks',(.86,.85,.80),.8,noise=.12,scale=20),0);[salin(a,(0,y0+1.5+i*3.4,.002)) for i in range(int(L/3.4))]
    pk={-1:[],1:[]};G=[]
    for q in isi:
        jn,y,s=q[:3];e=emp((s*4.35,y,0),-s*pi/2);G.append(e);pk[s].append((y-4.6,y+4.6));minimarket(e) if jn=='mart' else rumahs(e,jn,int(y))
    k=0
    for s in(-1,1):
        y=y0+4
        while y<y1-3:
            if all(y+4.3<p or y-4.3>q for p,q in pk[s]):
                k+=1
                if rapat and R.random()<.72:e=emp((s*4.35,y,0),-s*pi/2);rumahs(e,WR[(k*5+(s>0))%6],k,pagar=k%2);pohons(s*5.2,y+4.3,R.uniform(.8,1.1),k)
                else:[pohons(s*R.uniform(5.,8.),y+d,R.uniform(.9,1.3),k+j) for j,d in enumerate((-2.8,0,2.6))]
                y+=8.8
            else:y+=1.
    for i in range(int(L/4)):[pohons(s*R.uniform(15,19),y0+4*i+R.uniform(-1,1),R.uniform(1.3,1.9),i) for s in(-1,1)]
    tl=mat('tls',(.45,.44,.42),.8);kw=mat('kbl',(.02,.02,.022),.6)
    for i in range(int(L/16)):cyl('tl',(-4.25,y0+6+16*i,3.2),.09,6.4,tl,r2=.07,bev=0,N=14);box('tlx',(-4.25,y0+6+16*i,6.0),(.9,.08,.08),tl,0)
    for x in(-4.6,-3.9):
        for i in range(int(L/16)-1):
            Q=[V((x,y0+6+16*i+2*j,6.05-.5*sn(pi*j/8))) for j in range(9)]
            for p,q in zip(Q,Q[1:]):d=q-p;c=cyl('kw',(p+q)/2,.014,d.length,kw,bev=0,N=6);c.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return G
def motors(c,loc=(0,0,0),rz=0,plat='B 1234 NGK'):
    a=set(bpy.data.objects);e=motor(loc,rz,False);m=mat('mtr%s'%(c,),c,.22,coat=1)
    for o in list(e.children_recursive):
        if o.name.startswith('std'):bpy.data.objects.remove(o);continue
        if o.type in('MESH','FONT'):
            for s in o.material_slots:
                if s.material and s.material.name=='motorc':s.material=m
            if o.type=='FONT':o.data.body=plat
    hk=mat('hitam',(.02,.02,.022),.45);[cyl('pjk',(s*.17,.24,.32),.014,.12,hk,rot=(0,pi/2,0),par=e) for s in(-1,1)];MV.append(e);return e
def galon(par=None):   # galon air 19 liter; alas di z=0
    e=emp();e.parent=par;m=mat('gln',(.10,.42,.85),.08,coat=1);bsdf(m).inputs['Alpha'].default_value=.62;bub('gb',[(0,0),(.12,0),(.135,.02),(.135,.09),(.128,.10),(.135,.11),(.135,.19),(.128,.20),(.135,.21),(.135,.30),(.11,.365),(.04,.40),(.034,.44),(0,.44)],m,e,48);cyl('ga',(0,0,.17),.124,.32,mat('gla',(.35,.65,.92),.1,coat=.5),par=e);cyl('gt',(0,0,.455),.040,.05,mat('glt',(.90,.10,.08),.4),par=e);box('gl',(0,-.133,.20),(.15,.012,.12),mat('gll',(.95,.95,.95),.5),.004,par=e);teks('AIR',(0,-.141,.20),.075,mat('glx',(.05,.2,.6),.5),par=e);return e
# ---------- gerak ----------
def lp(p,q,u):   # campur dua pose
    if isinstance(p,(tuple,list)) or hasattr(p,'x'):
        if not isinstance(q,(tuple,list)) and not hasattr(q,'x'):q=(q,)*len(p)
        n=max(len(p),len(q));return tuple(lp(p[i],q[i],u) for i in range(min(len(p),len(q)))) if n==min(len(p),len(q)) else (q if u>.5 else p)
    if isinstance(q,(tuple,list)):return lp((p,)*len(q),q,u)
    return p+(q-p)*u
def campur(p,q,u):o=dict(p);[o.__setitem__(k,lp(p[k],v,u) if k in p else v) for k,v in q.items()];return o
def dasarp(h):fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;return {'root':((0,0,0),(0,0,0)),'spine':(.02,0,0),'neck':(0,0,0),'head':(0,0,0),'foot.L':((.10,-.01,fz),(.12,-1,0),(0,0,0)),'foot.R':((-.10,.01,fz),(-.12,-1,0),(0,0,0)),'hand.L':((.27,-.06,hz-.04),(.5,1,0),(.05,-.15,-1),(-1,0,0)),'hand.R':((-.27,-.06,hz-.04),(-.5,1,0),(-.05,-.15,-1),(1,0,0)),'curl.L':.4,'curl.R':.4}
def supir(h,y=.10,**k):   # pose pengendara
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;p=dasarp(h);p.update({'root':((0,y,.905-hz),(.04,0,0)),'spine':(.06,0,0),'foot.L':((.11,-.22,.32+fz),(.5,-1,.2),(0,0,0)),'foot.R':((-.11,-.22,.32+fz),(-.5,-1,.2),(0,0,0)),'hand.L':((.29,-.345,1.10),(1,.5,-.5),(0,-1,-.1),(0,0,-1)),'hand.R':((-.29,-.345,1.10),(-1,.5,-.5),(0,-1,-.1),(0,0,-1)),'curl.L':.75,'curl.R':.75});p.update(k);return p
def boncengan(h,y=.55,**k):   # pose penumpang: tangan di paha sendiri
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;p=dasarp(h);p.update({'root':((0,y,.93-hz),(0,0,0)),'spine':(.03,0,0),'foot.L':((.19,.20,.345+fz),(.75,-1,.35),(0,0,.15)),'foot.R':((-.19,.20,.345+fz),(-.75,-1,.35),(0,0,-.15)),'hand.L':((.20,y-.29,1.045),(1,.5,-.3),(-.05,-1,-.12),(0,0,-1)),'hand.R':((-.20,y-.29,1.045),(-1,.5,-.3),(.05,-1,-.12),(0,0,-1)),'curl.L':.25,'curl.R':.25});p.update(k);return p
def jalankaki(h,w,am=.24,**k):
    fz=h.H['foot.L'].z;p=dasarp(h);s=sn(w)
    for q,sg,f in(('.L',1,w),('.R',-1,w+pi)):
        u=(f/(2*pi))%1;y,z=(-am+2*am*u/.55,0) if u<.55 else (am-2*am*(u-.55)/.45,.10*sn((u-.55)/.45*pi));p['foot'+q]=((sg*.08,y,fz+z),(sg*.1,-1,0),(z*3,0,0));b=p['hand'+q];p['hand'+q]=((b[0][0],b[0][1]+sg*.20*sn(w)*-1,b[0][2]+.03),*b[1:])
    p['root']=((0,0,-.02+.015*abs(s)),(.04,0,.05*s));p.update(k);return p
def getar(t,v=1.):return V((0,0,.006*v*sn(t*23)+.004*v*sn(t*37+1)))   # getaran jalan
def rombongan(mt,D_,P_,y,t,x=1.7,v=1.):   # motor + dua orang di posisi y
    g=getar(t,v);mt.location=(x+.03*sn(t*1.7),y,g.z);mt.rotation_euler=(0,.012*sn(t*2.1),0)
    for h in(D_,P_):
        if h:h.o.location=mt.location;h.o.rotation_euler=mt.rotation_euler
def airmt():m=mat('airmt',(.75,.88,1.),.03,coat=1,emit=.12);bsdf(m).inputs['Alpha'].default_value=.72;return m
def muka_r(h,x,z):   # titik permukaan muka (ruang istirahat)
    from mathutils.bvhtree import BVHTree
    if not hasattr(h,'bvm'):me=h.body.data;h.bvm=BVHTree.FromPolygons([v.co.copy() for v in me.vertices],[tuple(p.vertices) for p in me.polygons])
    r=h.bvm.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];return (r if r else V((x,-.1,z)))+V((0,-.002,0))
def kakigalon(h):p=supir(h);fz=h.H['foot.L'].z;p['foot.L']=((.185,-.16,.32+fz),(.8,-1,.2),(0,0,.12));p['foot.R']=((-.185,-.16,.32+fz),(-.8,-1,.2),(0,0,-.12));return p
