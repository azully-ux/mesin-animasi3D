"""Kampung magrib: langit, lapangan, rumah genteng, masjid, kelapa, pisang, mangga, bola, sandal"""
def jala(n,vs,fs,m,par=None,smooth=False,col=None):   # mesh besar dari numpy
    vs=np.asarray(vs,np.float32);fs=np.asarray(fs,np.int32);me=bpy.data.meshes.new(n);k=fs.shape[1];me.vertices.add(len(vs));me.vertices.foreach_set('co',vs.ravel());me.loops.add(fs.size);me.loops.foreach_set('vertex_index',fs.ravel());me.polygons.add(len(fs));me.polygons.foreach_set('loop_start',np.arange(0,fs.size,k,dtype=np.int32));me.update(calc_edges=True);me.materials.append(m)
    if smooth:me.shade_smooth()
    if col is not None:a=me.attributes.new('wrn','FLOAT','POINT');a.data.foreach_set('value',np.asarray(col,np.float32))
    o=bpy.data.objects.new(n,me);S.collection.objects.link(o);o.parent=par;return o
def daunm(n,c1,c2,tr=.45):   # bahan daun: warna acak + tembus cahaya
    m=bpy.data.materials.get(n)
    if m:return m
    m=mat(n,c1,.55);q=Simpul(m);a=q('ShaderNodeAttribute',attribute_name='wrn',out=2);c=q.campur(a,c1,c2);q.warna(c);B=bsdf(m);B.inputs['Specular IOR Level'].default_value=.25;t=q('ShaderNodeBsdfTranslucent',{0:c});x=m.node_tree.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=tr;out=next(n_ for n_ in m.node_tree.nodes if n_.type=='OUTPUT_MATERIAL');q.L.new(B.outputs[0],x.inputs[1]);q.L.new(t,x.inputs[2]);q.L.new(x.outputs[0],out.inputs[0]);return m
WK_=dict(   # suasana: gradasi langit (bawah->atas), matahari, isi cahaya
 sore=dict(L=[(0,(1.,.46,.08)),(.10,(1.,.30,.065)),(.21,(.90,.17,.12)),(.34,(.50,.12,.30)),(.55,(.13,.13,.42)),(1,(.03,.09,.32))],k=1.0,isi=1.45,sun=(10.,(1,.55,.23)),el=9,aw=.9,halo=1.),
 senja=dict(L=[(0,(1.,.30,.10)),(.06,(.90,.22,.16)),(.15,(.62,.15,.29)),(.30,(.29,.12,.38)),(.55,(.085,.10,.34)),(1,(.022,.045,.19))],k=1.0,isi=1.5,sun=(3.5,(1,.40,.22)),el=4,aw=.75,halo=.6),
 malam=dict(L=[(0,(.42,.13,.20)),(.06,(.26,.10,.24)),(.15,(.12,.075,.24)),(.32,(.045,.052,.19)),(.6,(.018,.028,.11)),(1,(.008,.014,.06))],k=1.05,isi=4.2,sun=(0,(1,1,1)),el=2,aw=.35,halo=.15),
 siang=dict(L=[(0,(.95,.72,.52)),(.08,(.80,.68,.62)),(.25,(.42,.56,.76)),(.55,(.17,.36,.68)),(1,(.08,.22,.52))],k=1.0,isi=1.3,sun=(6.5,(1,.78,.50)),el=30,aw=.9,halo=.5),
 kelabu=dict(L=[(0,(.62,.50,.48)),(.10,(.50,.45,.50)),(.3,(.33,.36,.46)),(.6,(.20,.25,.36)),(1,(.12,.17,.27))],k=.95,isi=1.6,sun=(2.0,(1,.78,.62)),el=18,aw=.8,halo=.2))
AZ=[-.30]   # arah matahari terhadap +y
def langit(w='sore',az=None):
    W=WK_[w];az=AZ[0] if az is None else az;el=math.radians(W['el']);sd=V((sn(az)*cs(el),cs(az)*cs(el),sn(el)));dunia((1,1,1),1);t=S.world.node_tree;S.world.name='w'
    class T:node_tree=t
    q=Simpul(T);tc=q('ShaderNodeTexCoord',out=0);sp=t.nodes.new('ShaderNodeSeparateXYZ');q.L.new(tc,sp.inputs[0]);x,y,z=sp.outputs;mt=q.mt;zz=mt('MAXIMUM',z,0.);g=q.ramp(zz,W['L'],'EASE')
    dt=t.nodes.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';q.L.new(tc,dt.inputs[0]);dt.inputs[1].default_value=sd;d=mt('MAXIMUM',dt.outputs['Value'],0.);halo=mt('ADD',mt('MULTIPLY',mt('POWER',d,22.),.55*W['halo']),mt('MULTIPLY',mt('POWER',d,260.),1.1*W['halo']));cam_c=q.campur(halo,g,(1.,.52,.18),'ADD')
    # awan: derau yang gepeng di cakrawala, tepi bawah menyala
    pv=q('ShaderNodeCombineXYZ',{0:mt('DIVIDE',x,mt('ADD',zz,.16)),1:mt('DIVIDE',y,mt('ADD',zz,.16)),2:.3});n1=q('ShaderNodeTexNoise',{'Vector':pv,'Scale':.95,'Detail':7.,'Roughness':.56,'Distortion':.35});aw=q('ShaderNodeMapRange',{0:n1,1:.50,2:.68,3:0.,4:W['aw']},interpolation_type='SMOOTHSTEP');fd=q('ShaderNodeMapRange',{0:zz,1:.02,2:.12});aw=mt('MULTIPLY',aw,fd);l0=W['L'];ca=q.campur(q('ShaderNodeMapRange',{0:zz,1:.05,2:.62}),tuple(min(1.2,v*1.18+.05) for v in l0[1][1]),tuple(v*1.5+.09 for v in l0[3][1]));ts=q('ShaderNodeMapRange',{0:n1,1:.60,2:.80});ca=q.campur(mt('MULTIPLY',ts,.55),ca,tuple(v*.75 for v in l0[3][1]));cam_c=q.campur(aw,cam_c,ca)
    if w=='malam':
        vr=t.nodes.new('ShaderNodeTexVoronoi');vr.inputs['Scale'].default_value=95;q.L.new(tc,vr.inputs['Vector']);st=mt('MULTIPLY',mt('LESS_THAN',vr.outputs[0],.045),mt('MULTIPLY',mt('GREATER_THAN',zz,.16),mt('SUBTRACT',1.,aw)));cam_c=q.campur(st,cam_c,(1.1,1.0,.9),'ADD')
    lp=t.nodes.new('ShaderNodeLightPath');b0=next(n for n in t.nodes if n.type=='BACKGROUND');out=next(n for n in t.nodes if n.type=='OUTPUT_WORLD');b1=t.nodes.new('ShaderNodeBackground');q.L.new(cam_c,b1.inputs[0]);b1.inputs[1].default_value=W['k'];q.L.new(g,b0.inputs[0]);b0.inputs[1].default_value=W['isi'];mx=t.nodes.new('ShaderNodeMixShader');q.L.new(lp.outputs[0],mx.inputs[0]);q.L.new(b0.outputs[0],mx.inputs[1]);q.L.new(b1.outputs[0],mx.inputs[2]);q.L.new(mx.outputs[0],out.inputs[0]);S.world.cycles.sampling_method='MANUAL';S.world.cycles.sample_map_resolution=256
    if W['sun'][0]:e2=max(el,math.radians(27));sl=V((sn(az)*cs(e2),cs(az)*cs(e2),sn(e2)));l=light('SUN',sl*10,(0,0,0),W['sun'][0],1,W['sun'][1]);l.data.angle=.035
    if W['halo']>.5:
        p=sd*150;m=NS('mthr_'+w,(1,.80,.42) if w=='sore' else (1,.50,.22),5.);o=sph('mthr',p,5.6 if w!='siang' else 3,m);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
    return sd
def tanahlap(w='sore',liar=0,n=34000,R_=(-13,13,-6,20),sd=3):   # lapangan tanah merah berumput
    m=mat('tnhl',(.30,.13,.06),.95,bump=.55,bscale=16);q=Simpul(m);g=q('ShaderNodeNewGeometry',out=0);n1=q('ShaderNodeTexNoise',{'Vector':g,'Scale':.55,'Detail':6.});n2=q('ShaderNodeTexNoise',{'Vector':g,'Scale':7.,'Detail':5.});t=q.campur(n2,(.50,.225,.105),(.34,.145,.070));f=q('ShaderNodeMapRange',{0:n1,1:.46-.16*liar,2:.60-.16*liar});q.warna(q.campur(q.mt('MULTIPLY',f,q('ShaderNodeMapRange',{0:n2,1:.3,2:.6})),t,(.15,.27,.050)))
    tanahh(m,60,26,-14,40,.05,.35);rg=np.random.default_rng(sd);x=rg.uniform(R_[0],R_[1],n*3);y=rg.uniform(R_[2],R_[3],n*3);k=np.array([nz.noise(V((a*.33,b*.33,4)))+.5*nz.noise(V((a*1.1,b*1.1,8))) for a,b in zip(x,y)]);inj=np.exp(-((x/3.4)**2+((y-1.5)/4.2)**2))*(1-.55*liar);ok=k>(-.12-.65*liar)+.62*inj;x,y,k=x[ok][:n],y[ok][:n],k[ok][:n];n=len(x);h=(rg.uniform(.045,.12,n) if not liar else rg.uniform(.10,.42,n)*(1-.35*np.exp(-((x/1.6)**2+((y-.5)/1.8)**2))))*(1+.8*np.clip(k,0,1));a=rg.uniform(0,6.28,n);w=rg.uniform(.005,.011,n)*(1.5 if liar else 1);ln=rg.normal(size=(n,2))*.32*h[:,None];z0=np.array([.05*nz.fractal(V((a_*.35,b_*.35,2)),.8,2,5) for a_,b_ in zip(x,y)])-.012;dx,dy=np.cos(a)*w,np.sin(a)*w
    vs=np.stack([np.stack([x-dx,y-dy,z0],1),np.stack([x+dx,y+dy,z0],1),np.stack([x+dx*.7+ln[:,0]*.35,y+dy*.7+ln[:,1]*.35,z0+h*.55],1),np.stack([x-dx*.7+ln[:,0]*.35,y-dy*.7+ln[:,1]*.35,z0+h*.55],1),np.stack([x+ln[:,0],y+ln[:,1],z0+h],1)],1).reshape(-1,3);i=np.arange(n)[:,None]*5;fs=np.concatenate([i+np.array([[0,1,2]]),i+np.array([[0,2,3]]),i+np.array([[3,2,4]])]);return jala('rmpt',vs,fs,daunm('rmptm'+str(liar),(.16,.32,.045) if not liar else (.13,.22,.035),(.42,.50,.09) if not liar else (.42,.36,.11)),col=np.repeat(rg.random(n)**1.6,5))
def tanahz(x,y):return .05*nz.fractal(V((x*.35,y*.35,2)),.8,2,5)
def daunan(P,ukuran,n,m,sd=1,gepeng=.55,L=(.10,.19)):   # daun satu-satu di dalam gumpalan P=[(x,y,z,r)]
    rg=np.random.default_rng(sd);W=np.array([p[3]**2 for p in P]);c=rg.choice(len(P),n,p=W/W.sum());Q=np.array(P)[c];d=rg.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];r=Q[:,3]*rg.uniform(.55,1.05,n)**.6;p=Q[:,:3]+d*r[:,None]*np.array([1,1,gepeng]);u=d*.6+rg.normal(size=(n,3))*.55+np.array([0,0,-.55]);u/=np.linalg.norm(u,axis=1)[:,None];s=np.cross(u,d+rg.normal(size=(n,3))*.5);s/=np.linalg.norm(s,axis=1)[:,None]+1e-6;nn=np.cross(u,s);l=rg.uniform(*L,n)[:,None]*ukuran;w=l*.21;vs=np.stack([p,p+u*l*.45+s*w+nn*w*.35,p+u*l-np.array([0,0,1])*l*.12,p+u*l*.45-s*w+nn*w*.35],1).reshape(-1,3);i=np.arange(n)[:,None]*4;fs=np.concatenate([i+np.array([[0,1,2]]),i+np.array([[0,2,3]])]);dl=np.clip((d[:,2]+1)/2,0,1)*.6+rg.random(n)*.4;return jala('dns',vs,fs,m,col=np.repeat(dl,4))
def batang(P,r0,r1,m,n=10,par=None):
    vs=[];fs=[];N=len(P);P=[V(p) for p in P]
    for i,p in enumerate(P):
        d=(P[min(N-1,i+1)]-P[max(0,i-1)]).normalized();u=d.cross(V((.13,1,.07))).normalized();w=d.cross(u);r=r0+(r1-r0)*i/(N-1);vs+=[p+(u*cs(2*pi*k/n)+w*sn(2*pi*k/n))*r for k in range(n)]
        if i:fs+=[((i-1)*n+k,(i-1)*n+(k+1)%n,i*n+(k+1)%n,i*n+k) for k in range(n)]
    return ob('btg',vs,fs,m,par)
def lengkung(p,q,h=0,n=6,s=0):p,q=V(p),V(q);return [p.lerp(q,i/n)+V((s*sn(i/n*pi),0,h*sn(i/n*pi))) for i in range(n+1)]
KULK=lambda:mat('kulk',(.17,.095,.055),.95,noise=.35,scale=6,bump=1,bscale=16)
DHN=[(1.95,3.0,2.62)]   # tempat sandal tersangkut di mangga (dunia)
def mangga(x=3.1,y=4.6,layu=0,n=15000):
    k=KULK();batang([(x,y,-.1),(x-.05,y,.8),(x+.05,y,1.7),(x-.02,y,2.6),(x+.1,y,3.6)],.30,.15,k,14);C=[]
    for a,b,h,s in(((x,y,1.75),(1.55,2.75,2.72),.12,0),((x,y,2.3),(x-1.7,y+1.2,3.9),.1,0),((x,y,2.0),(x+1.8,y-.3,3.4),.1,0),((x,y,2.6),(x+.6,y+1.6,4.2),0,0),((x,y,2.7),(x-1.1,y-1.0,4.2),.1,0)):batang(lengkung(a,b,h,7),.105,.035,k,9)
    batang(lengkung((2.10,3.32,2.55),(1.75,2.60,3.05),.05,5),.03,.012,k,7)
    P=[(x-1.7,y+1.0,4.3,1.35),(x+1.6,y-.2,4.1,1.35),(x+.3,y+1.3,5.0,1.5),(x-1.1,y-1.0,4.75,1.25),(x+.1,y-.2,5.5,1.45),(x+1.0,y+.9,4.6,1.2),(1.35,2.75,3.45,.75)];return daunan(P,1.45,n,daunm('dmg'+str(layu),(.05,.14,.025),(.22,.40,.06)),5)
def kelapa(x,y,h=6.5,s=1.,cond=.5,sd=0,m=None):
    rg=random.Random(sd);k=mat('kulkl',(.20,.13,.085),.95,noise=.3,scale=5);T_=V((x+cond,y,h));batang([V((x,y,-.1)).lerp(T_,u)+V((-.35*cond*sn(u*pi),0,0)) for u in(0,.2,.4,.6,.8,1)],.16*s,.09*s,k,10);vs=[];fs=[];co=[]
    for i in range(17):
        a=i*2.399+rg.uniform(-.2,.2);el=rg.uniform(-.35,1.0);L=rg.uniform(1.9,2.6)*s;pv=T_.copy();d=V((cs(a)*cs(el),sn(a)*cs(el),sn(el)));N=13
        for j in range(N):
            q=pv+d*L/N;d=(d+V((0,0,-.135-.02*j*.6))).normalized();sd_=d.cross(V((0,0,1))).normalized();w=.52*s*sn(pi*min(1,.12+j/N*.95))**.7
            for g in(-1,1):
                for e in(0,.5):p=pv.lerp(q,e);b=len(vs);u=(sd_*g+d*.55+V((0,0,-.42))).normalized();vs+=[p,p+d*.085*s,p+u*w];fs.append((b,b+1,b+2));co+=[rg.random()*.6+.1*j/N]*3
            pv=q
    jala('klp',vs,fs,m or daunm('dklp',(.028,.075,.016),(.12,.22,.035)),col=co);[sph('bk',T_+V((.16*s*cs(i*1.6),.16*s*sn(i*1.6),-.16*s)),.10*s,mat('bklp',(.16,.22,.05),.6)) for i in range(4)]
def pisang(x,y,s=1.,sd=0):
    rg=random.Random(sd);batang([(x,y,-.1),(x+.03,y,1.0*s),(x,y,1.9*s)],.12*s,.07*s,mat('btps',(.26,.33,.10),.7,noise=.3,scale=8),10);vs=[];fs=[];co=[]
    for i in range(8):
        a=i*2.399+rg.uniform(-.3,.3);el=rg.uniform(.55,1.25);L=rg.uniform(1.2,1.7)*s;p=V((x,y,1.85*s));d=V((cs(a)*cs(el),sn(a)*cs(el),sn(el)));N=10;b=len(vs)
        for j in range(N+1):
            t=d.cross(V((0,0,1))).normalized();w=.24*s*sn(pi*min(1,.06+j/N*.92))**.6;up_=t.cross(d);vs+=[p-t*w+up_*w*.35,p.copy(),p+t*w+up_*w*.35];co+=[.35,.9,.35]
            if j:c=b+3*j;fs+=[(c-3,c-2,c+1,c),(c-2,c-1,c+2,c+1)]
            p=p+d*L/N;d=(d+V((0,0,-.19))).normalized()
    jala('psg',vs,fs,daunm('dpsg',(.055,.16,.022),(.24,.42,.07)),smooth=True,col=co)
def genteng():
    m=mat('gntg',(.50,.135,.055),.8,noise=.28,scale=4);q=Simpul(m);t=q('ShaderNodeTexCoord',out=3);w=q('ShaderNodeTexWave',{'Vector':t,'Scale':2.6},bands_direction='X');w2=q('ShaderNodeTexWave',{'Vector':t,'Scale':1.5},bands_direction='Y',wave_profile='SAW',out=1);bp=m.node_tree.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.05;w=q('ShaderNodeTexWave',{'Vector':t,'Scale':2.6},bands_direction='X',out=1);q.L.new(q.mt('ADD',w,q.mt('MULTIPLY',w2,.7)),bp.inputs['Height']);q.L.new(bp.outputs[0],bsdf(m).inputs['Normal']);return m
WRN=[(.13,.42,.44),(.72,.30,.26),(.70,.56,.38),(.24,.42,.26),(.52,.34,.56),(.30,.44,.66),(.74,.44,.30)]
def rumahkp(x,y,rz=0,w=4.4,d=3.4,t=2.5,c=0,nyala=1.6,teras=1,rinci=0):   # rumah kampung, muka menghadap -y
    e=emp((x,y,0),rz);tb=mat(f'tbk{c}',WRN[c%7],.9,noise=.10,scale=2.5,bump=.15,bscale=20);k=mat('kykp',(.22,.10,.045),.6,noise=.2,scale=6);pt=mat('ptkp',(.80,.76,.68),.6);jl_=NS('jnyl',(1,.45,.11),nyala) if nyala else mat('jgl',(.05,.07,.09),.2,coat=.5);g=genteng()
    box('tb',(0,d/2,t/2),(w,d,t),tb,0,par=e);box('pd',(0,d/2-.02,.18),(w+.03,d+.04,.36),mat('pdkp',(.36,.33,.31),.9,noise=.15,scale=5),0,par=e)
    al=.50;L=(d/2+.45)/cs(al)
    for s in(-1,1):o=box('at',(0,d/2+s*(d/4+.20),t+(d/4+.1)*math.tan(al)+.02),(w+.9,L,.07),g,0,rot=(-s*al*1.,0,0),par=e)
    H_=(d/2)*math.tan(al)
    for s in(-1,1):ob('gv',[(s*w/2,0,t),(s*w/2,d,t),(s*w/2,d/2,t+H_)],[(0,1,2)],tb,e,False)
    cyl('nok',(0,d/2,t+H_+.16),.07,w+.9,g,rot=(0,pi/2,0),par=e,N=12);box('ls',(0,-.44,t-.17),(w+.9,.04,.14),pt,0,par=e)
    px=-w*.12
    box('kp',(px,-.02,1.05),(1.0,.08,2.1),pt,0,par=e);box('pt',(px,-.05,1.02),(.84,.06,1.98),k,.01,par=e)
    for jx in(w*.29,-w*.37) if w>4 else (w*.3,):
        box('kj',(jx,-.02,1.45),(1.02,.09,1.12),pt,0,par=e);box('jn',(jx,-.055,1.45),(.86,.03,.96),jl_,0,par=e);box('tr',(jx,-.075,1.45),(.05,.03,.96),pt,0,par=e);box('tr',(jx,-.075,1.55),(.86,.03,.04),pt,0,par=e)
    if teras:
        for s in(-1,1):box('tg',(s*(w/2-.1),-1.15,t/2-.05),(.11,.11,t-.1),pt,0,par=e)
        box('atr',(0,-.72,t+.0),(w+.5,1.45,.05),g,0,rot=(.20,0,0),par=e);box('ltr',(0,-.65,.09),(w+.1,1.3,.18),mat('ltrs',(.52,.22,.14),.5),0,par=e)
        rg=random.Random(c*7+int(x*3))
        for i in range(4):q=(-w/2+.35+i*w/3.4+rg.uniform(-.1,.1),-1.30);cyl('pot',(*q,.27),.12,.2,mat(f'pt{i%3}',[(.55,.17,.08),(.12,.32,.50),(.75,.72,.66)][i%3],.7),r2=.15,par=e,N=14);daunan([(*q,.55,.22)],.8,90,daunm('dpot',(.05,.17,.03),(.25,.42,.08)),i).parent=e
    return e
def jemuran(x,y,rz=0,L=3.,sd=1):
    e=emp((x,y,0),rz);k=mat('kykp',(.22,.10,.045),.6);[cyl('tj',(s*L/2,0,.85),.03,1.7,k,par=e,N=8) for s in(-1,1)];batang(lengkung((-L/2,0,1.62),(L/2,0,1.62),-.07),.006,.006,mat('tlj',(.7,.7,.7),.6),5,e);rg=random.Random(sd);C_=[(.75,.10,.12),(.10,.36,.62),(.80,.77,.72),(.10,.46,.32),(.55,.18,.50),(.85,.36,.14)]
    for i in range(7):
        w=rg.uniform(.28,.42);h=rg.uniform(.38,.72);xx=-L/2+.3+i*(L-.6)/6;z=1.60-.07*sn((xx/L+.5)*pi);vs=[];fs=[]
        for a in range(7):
            for b in range(5):vs.append((xx-w/2+w*a/6,.03*sn(a*1.9+i)*b/4,z-h*b/4))
            if a:fs+=[(5*a-5+b,5*a-4+b,5*a+1+b,5*a+b) for b in range(4)]
        ob('jm',vs,fs,mat(f'jm{i%6}',C_[(i+sd)%6],.9),e)
def masjid(x,y,s=1.,nyala=2.2):
    e=emp((x,y,0));e.scale=(s,)*3;p=mat('msp',(.80,.78,.72),.8);h=mat('msh',(.05,.34,.22),.35,coat=.5);j=NS('msj',(1,.52,.16),nyala);em_=mat('msem',(.85,.58,.16),.3,metal=.8);box('b',(0,0,1.8),(7,5,3.6),p,0,par=e);box('b2',(0,0,3.75),(7.6,5.6,.3),h,0,par=e);box('b3',(0,0,4.4),(4,4,1.2),p,0,par=e);bub('kb',[(1.75,5.0),(2.0,5.5),(2.02,6.0),(1.75,6.7),(1.15,7.35),(.45,7.85),(.06,8.3),(.03,8.9)],h,e,32);sph('bt',(0,0,8.75),.12,em_,par=e)
    for i in range(5):bub('jl',[(.001,0)],j,e) if 0 else box('jl',(-2.8+1.4*i,-2.53,1.7),(.75,.05,1.7),j,0,par=e)
    cyl('mn',(5.0,.4,4.5),.55,9.,p,r2=.45,par=e,N=20);cyl('mn2',(5.0,.4,7.4),.85,.25,h,par=e,N=20);cyl('mn3',(5.0,.4,8.9),.75,.22,h,par=e,N=20);bub('kb2',[(.5,9.1),(.62,9.4),(.5,9.85),(.2,10.2),(.03,10.7)],h,e,20).location=(5.0,.4,0);cyl('mj',(5.0,.4,8.2),.5,.8,j,par=e,N=16);return e
def tiang(x,y,h=5.6):b=mat('tlk',(.18,.16,.15),.8);cyl('tl',(x,y,h/2),.075,h,b,r2=.055,bev=0,N=12);box('pl',(x,y,h-.35),(1.1,.08,.08),b,0);return (x,y,h-.32)
def kabel(A,B_,tn=.5):
    m=mat('kblh',(.02,.018,.02),.6)
    for o in(-.45,0,.45):batang(lengkung((A[0]+o,A[1],A[2]),(B_[0]+o,B_[1],B_[2]),-tn,10),.019,.019,m,6)
def burung(n=7,p=(-6,38,11),sd=2):   # kawanan burung pulang
    rg=random.Random(sd);m=mat('brg',(.03,.02,.03),1);L=[]
    for i in range(n):o=ob('br',[(-.5,0,.16),(0,-.1,0),(0,.12,0),(.5,0,.16)],[(0,1,2),(1,3,2)],m,None,False);L.append((o,V((-abs(i-n/2)*.9+rg.uniform(-.3,.3),0,(i-n/2)*.55+rg.uniform(-.3,.3))),rg.random()*6))
    def f(t):
        for o,d,ph in L:
            o.location=V(p)+d+V((1.5*t,0,.15*sn(t+ph)));w=.16+.42*sn(t*9+ph)
            for i in(0,3):o.data.vertices[i].co.z=w
    return f
def lampujl(x,y,on=1,e=260,s=1,T=3.0):
    b=mat('tlm',(.15,.16,.17),.5,metal=.5);cyl('tl',(x,y,T/2),.05,T,b,bev=0,N=14);batang(lengkung((x,y,T-.05),(x+s*.9,y-.1,T),.18),.03,.03,b,8);l_=(x+s*.95,y-.1,T-.08);bub('kp',[(.05,.10),(.24,-.02),(.25,-.05)],b,None,20).location=l_;sph('bh',(l_[0],l_[1],l_[2]-.05),.085,NS('bhl%d'%on,(1,.72,.36),24 if on else .15))
    l=light('SPOT',(l_[0],l_[1],l_[2]-.17),(l_[0],l_[1]-.01,0),e if on else 0,.12,(1,.68,.34));l.data.spot_size=2.1;l.data.spot_blend=.8;return l
def bola(r=.105):   # bola kulit hitam-putih agak kusam
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=r);o=bpy.context.object;o.data.shade_smooth();P=np.array([v.co for v in o.data.vertices])/r;f=(1+5**.5)/2;T_=np.array([(0,a,b*f) for a in(-1,1) for b in(-1,1)]+[(a,b*f,0) for a in(-1,1) for b in(-1,1)]+[(b*f,0,a) for a in(-1,1) for b in(-1,1)])/math.sqrt(1+f*f);H=[]
    for i in range(12):
        for j in range(i):
            for k in range(j):
                if T_[i]@T_[j]>.4 and T_[j]@T_[k]>.4 and T_[i]@T_[k]>.4:q=T_[i]+T_[j]+T_[k];H.append(q/np.linalg.norm(q))
    H=np.array(H);p=np.sort(P@T_.T,1);h=np.sort(P@H.T,1);d1=np.arccos(np.clip(p[:,-1],-1,1));d2=np.arccos(np.clip(h[:,-1],-1,1));_attr(o,'pn',d2-d1);_attr(o,'jh',np.minimum(np.abs(d2-d1-.0),np.arccos(np.clip(h[:,-2],-1,1))-d2+1e-3))
    m=mat('bolam',(.8,.8,.8),.45,coat=.25,noise=0,bump=0);q=Simpul(m);a=q('ShaderNodeAttribute',attribute_name='pn',out=2);b=q('ShaderNodeAttribute',attribute_name='jh',out=2);n=q('ShaderNodeTexNoise',{'Vector':q('ShaderNodeTexCoord',out=3),'Scale':14.,'Detail':4.});c=q.campur(q.mt('GREATER_THAN',a,.045),(.80,.77,.70),(.022,.020,.024));c=q.campur(q('ShaderNodeMapRange',{0:b,1:.012,2:.026,3:.7,4:0.}),c,(.12,.09,.07));c=q.campur(q('ShaderNodeMapRange',{0:n,1:.48,2:.75,3:0.,4:.5}),c,(.42,.24,.13));q.warna(c);o.data.materials.clear();o.data.materials.append(m);o.name='bola';o.rotation_mode='QUATERNION';MV.append(o);return o
def sandalj(col,s=1.,tapak=(.80,.78,.74),kn=1,kusam=0):   # sandal jepit, ujung depan ke -y
    e=emp();m1=mat('sj1%s'%(tapak,),tapak,.85,noise=.1+.2*kusam,scale=9);m2=mat('sj2%s'%(col,),col,.6);L=.26*s;N=40;out_=[]
    for i in range(N):a=2*pi*i/N;y=-cs(a)*L/2;w=.048*s*(1+.16*cs(a)-.13*cs(2*a+.2));out_.append((sn(a)*w+.006*s*kn*cs(a),y))
    for z0,z1,m in((0,.010*s,m2),(.010*s,.021*s,m1)):
        vs=[(x*k,y*k,z) for z,k in((z0,.985),(z0+.002*s,1),(z1-.002*s,1),(z1,.985)) for x,y in out_];fs=[(N*(r_-1)+i,N*(r_-1)+(i+1)%N,N*r_+(i+1)%N,N*r_+i) for r_ in(1,2,3) for i in range(N)]+[tuple(range(N))[::-1],tuple(range(3*N,4*N))];ob('sl',vs,fs,m,e,False)
    tp=(.004*s*kn,-L*.30,.021*s)
    for g in(-1,1):batang([V(tp),V((g*.012*s,-L*.24,.040*s)),V((g*.034*s,-L*.06,.046*s)),V((g*.044*s,L*.10,.020*s))],.0062*s,.0072*s,m2,8,e)
    cyl('pj',(tp[0],tp[1],.030*s),.0045*s,.02*s,m2,par=e,N=10);MV.append(e);return e
SDL=[(.70,.05,.06),(.04,.18,.62),(.05,.42,.16),(.62,.20,.55)]
def kampung(w='sore',liar=0,sd=1,padat=1):   # latar lengkap mengelilingi lapangan
    langit(w);tanahlap(w,liar);ny={'sore':1.3,'senja':2.4,'malam':3.4,'siang':0,'kelabu':.8}[w]
    rumahkp(-6.6,9.5,.16,4.6,3.4,2.5,0,ny);rumahkp(-1.2,12.2,.03,4.4,3.2,2.4,1,ny);rumahkp(4.6,11.6,-.10,4.8,3.4,2.5,5,ny);rumahkp(10.2,9.0,-.35,4.6,3.4,2.5,3,ny);rumahkp(-11.5,6.0,.55,4.6,3.4,2.6,4,ny);masjid(-8.5,27,1.05,ny+1.)
    for i,(x,y,h,c) in enumerate(((-3.9,14.5,7.4,.7),(1.9,16.5,8.4,-.8),(8.2,15,7.8,.8),(-9.6,14,7.6,-.6),(13,13,7.,-.7),(-14,11,7.2,.6),(3.4,21,9.5,.7))):kelapa(x,y,h,1.15,c,i)
    for i,(x,y,s) in enumerate(((-3.7,10.2,1.),(-4.3,10.8,1.2),(1.75,11.2,1.05),(7.7,10.0,1.1),(8.3,10.6,.9),(-9.4,8.6,1.1))):pisang(x,y,s,i)
    jemuran(2.0,9.2,-.1,2.6,2);T_=[tiang(-13,9.0),tiang(-4.4,8.6),tiang(6.9,8.4),tiang(16,8.0)];[kabel(a,b) for a,b in zip(T_,T_[1:])]
    pg=mat('pgbb',(.42,.27,.13),.85,noise=.25,scale=8)   # pagar bambu
    for x in np.arange(-9,9.1,.17):
        if -2.4<x<-.3 or 3.2<x<4.2:continue
        o=cyl('pb',(x,7.9+.02*sn(x*9)-.012*x*x,.36+.03*sn(x*31)),.022,.74,pg,bev=0,N=6)
    smk=[(x,8.3+.4*sn(x*5),.25,.42+.12*sn(x*3)) for x in np.arange(-10,11,1.3)];daunan(smk,.8,5200,daunm('dsmk',(.035,.11,.02),(.18,.30,.05)),9)
    hj=mat('jauhh',(.10,.075,.12) if w!='siang' else (.10,.22,.14),1);[sph('jh',(x,42+3*sn(x),0),6.5+1.5*sn(x*1.7),hj,(1.6,.4,.75),noise=.25,seed=int(x)) for x in range(-45,46,9)]
def kunang(n=26,sd=3):
    rg=random.Random(sd);m=NS('kng',(.75,1,.25),14);L=[(sph('kg',(0,0,-5),.011,m),V((rg.uniform(-3,3),rg.uniform(1,7),rg.uniform(.3,1.6))),rg.uniform(0,9)) for _ in range(n)]
    def f(t):
        for o,p,h in L:g=max(0,sn(t*1.7+h));o.location=p+V((.35*sn(t*.5+h),.3*cs(t*.4+h*2),.18*sn(t*.7+h)));o.scale=(g,)*3
    return f
