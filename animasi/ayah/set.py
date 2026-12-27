"""Tangan Ayah. python3 set.py SHOT awal akhir folder (env sama dengan parkir/set.py)"""
_k=open('/home/user/animasi/kurir/set.py').read();exec(compile(_k.split("\nif shot=='A0':")[0],'kurir','exec'))
Human.cv=.58;Human.elips=1.2;nama=shot;shot=shot[:2];AY='/home/user/animasi/ayah/';NS=lambda n,c,e:nosamp(mat(n,c,1,emit=e));lp3=lambda p,q,u:tuple(V(p).lerp(V(q),u));KL_=(.50,.275,.165)
def gambar(m,f,em=0):
    t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(AY+f);m.node_tree.links.new(t.outputs[0],bsdf(m).inputs['Base Color']);return m
# --- api: bidang tegak dengan derau yang naik
FT=[]
def bahanapi(k=1.):
    m=bpy.data.materials.new('apir');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.clear();nd=lambda ty,**kw:(lambda n:([setattr(n,q,v) for q,v in kw.items()],n)[1])(N.new(ty))
    def mt(op,p,q=None,r=None):
        n=nd('ShaderNodeMath',operation=op)
        for i_,u in enumerate((p,q,r)):
            if u is None:continue
            if isinstance(u,(int,float)):n.inputs[i_].default_value=u
            else:L.new(u,n.inputs[i_])
        return n.outputs[0]
    tm=nd('ShaderNodeValue');FT.append(tm);T_=tm.outputs[0];uv=nd('ShaderNodeUVMap');s1=nd('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],s1.inputs[0]);u,v=s1.outputs[0],s1.outputs[1];tc=nd('ShaderNodeTexCoord');s2=nd('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s2.inputs[0]);oi=nd('ShaderNodeObjectInfo');rd=mt('MULTIPLY',oi.outputs['Random'],37.)
    def der(sx,sz,sp,det,w):
        c=nd('ShaderNodeCombineXYZ');L.new(mt('MULTIPLY',s2.outputs[0],sx),c.inputs[0]);L.new(mt('SUBTRACT',mt('MULTIPLY',s2.outputs[2],sz),mt('MULTIPLY',T_,sp)),c.inputs[2]);L.new(rd,c.inputs[1]);n=nd('ShaderNodeTexNoise',noise_dimensions='4D');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=det;n.inputs['Distortion'].default_value=.7;L.new(c.outputs[0],n.inputs['Vector']);L.new(mt('ADD',mt('MULTIPLY',T_,w),rd),n.inputs['W']);return n.outputs[0]
    n1=der(3.4,1.5,2.6,3.,.7);n2=der(8.,3.2,4.6,4.,1.2);x_=mt('ADD',mt('SUBTRACT',u,.5),mt('MULTIPLY',mt('SUBTRACT',n1,.5),mt('MULTIPLY',v,1.0)));ax=mt('MULTIPLY',mt('ABSOLUTE',x_),2.);sisi=mt('SUBTRACT',1.,mt('POWER',ax,2.));s_=mt('ADD',mt('ADD',mt('MULTIPLY',mt('SUBTRACT',n1,.5),1.9),mt('MULTIPLY',mt('SUBTRACT',n2,.5),1.1)),mt('SUBTRACT',mt('MULTIPLY',sisi,.95),mt('MULTIPLY',v,1.05)));s_=mt('ADD',s_,.02)
    mr=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');L.new(s_,mr.inputs[0]);mr.inputs[1].default_value=.0;mr.inputs[2].default_value=.42;mb=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');L.new(v,mb.inputs[0]);mb.inputs[1].default_value=0;mb.inputs[2].default_value=.10;al=mt('MULTIPLY',mr.outputs[0],mb.outputs[0])
    rp=nd('ShaderNodeValToRGB');L.new(s_,rp.inputs[0]);e=rp.color_ramp.elements;e[0].position=0;e[0].color=(.35,.012,0,1);e[1].position=1;e[1].color=(1,.66,.16,1)
    for p_,c_ in((.22,(.95,.075,.002,1)),(.50,(1,.22,.008,1)),(.78,(1,.42,.04,1))):q=e.new(p_);q.color=c_
    em=nd('ShaderNodeEmission');L.new(rp.outputs[0],em.inputs[0]);L.new(mt('MULTIPLY',al,mt('ADD',.55*k,mt('MULTIPLY',mt('MAXIMUM',s_,0.),2.3*k))),em.inputs[1]);tr=nd('ShaderNodeBsdfTransparent');iv=mt('SUBTRACT',1.,mt('MULTIPLY',al,.85));cc=nd('ShaderNodeCombineColor');[L.new(iv,cc.inputs[i]) for i in range(3)];L.new(cc.outputs[0],tr.inputs[0]);ad=nd('ShaderNodeAddShader');L.new(em.outputs[0],ad.inputs[0]);L.new(tr.outputs[0],ad.inputs[1]);o_=nd('ShaderNodeOutputMaterial');L.new(ad.outputs[0],o_.inputs[0]);m.cycles.emission_sampling='NONE';return m
AP=[]
def apr(x,y,z,w,h,rz=0,par=None,k=1.):
    m=bpy.data.materials.get('apir') or bahanapi(k);o=ob('ap',[V((-w/2,0,0)),V((w/2,0,0)),V((w/2,0,h)),V((-w/2,0,h))],[(0,1,2,3)],m,par,False);d=o.data.uv_layers.new().data
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):d[i].uv=q
    o.location=(x,y,z);o.rotation_euler=(0,0,rz);o.visible_shadow=False;o.visible_diffuse=False;AP.append(o);return o
LF=[]
def lapi(loc,tgt,e,size=.8,col=(1,.36,.09)):l=light('AREA',loc,tgt,e,size,col);LF.append((l,e,len(LF)*1.7));return l
def bakar(t):
    for n in FT:n.outputs[0].default_value=t+3
    for l,e,p in LF:l.data.energy=e*(1+.16*sn(t*17+p)+.12*sn(t*29+p*2)+.08*sn(t*47+p*3))
def kamera(l0,l1,t0,t1,u,lens,dof=None,f=2.8,t=0,g=.004):   # gerak halus + getaran tangan; adegan tenang: kamera diam, dorongan dibuat di penyusunan
    if not N1.get('full'):u=.5;g=0
    n=V((nz.noise(V((t*.9,1,0))),nz.noise(V((t*.9,5,0))),nz.noise(V((t*.9,9,0)))))*g;p=V(l0).lerp(V(l1),u)+n;q=V(t0).lerp(V(t1),u)-n;cam(p,q,lens,dof if dof is None else (V(dof)-p).length if not isinstance(dof,(int,float)) else dof,f)
def mata_(h):bpy.context.view_layer.update();return h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()@((h.eyeC[0]+h.eyeC[1])*.5)
_kam0=kamera
def geser(p0,p1,q0,q1,u,lens,dof,f,t=0,g=.004):
    n=V((nz.noise(V((t*.8,1,0))),nz.noise(V((t*.8,5,0))),nz.noise(V((t*.8,9,0)))))*g;p=V(p0).lerp(V(p1),u)+n;q=V(q0).lerp(V(q1),u)-n*.6;cam(p,q,lens,(V(dof)-p).length if not isinstance(dof,(int,float)) else dof,f)
KAM={   # sudut & gerak kamera ala film
'A0':lambda t:geser((.60,.16,.33),(.60,.16,.33),(.115,.0,.125),(.115,.0,.125),0,46,(.10,.02,.09),2.0),
'A1':lambda t:geser((.55,-1.25,.90),(.55,-1.25,.90),(.47,.3,.93),(.47,.3,.93),0,40,3.95+(1.32-3.95)*ez((t-.75)/.65),1.3),
'A1b':lambda t:geser((.13,-1.35,.88),(.12,-1.22,.90),(.09,.2,.90),(.09,.2,.90),t/1.5,52,(-.02,.18,.92),1.8,t,.003),
'A2':lambda t:geser((.30,-1.02,.84),(.30,-1.02,.84),(-.045,.1,.905),(-.045,.1,.905),0,48,mata_(K),1.8),
'A3':lambda t:geser((-.10,-1.0,1.00),(-.10,-1.0,1.00),(-.06,8.7,1.02),(-.06,8.7,1.02),0,72,(.05,8.7,1.4),1.6),
'A4':lambda t:geser((-.10,-1.0,1.16),(-.10,-1.0,1.16),(-.06,8.7,1.06),(-.06,8.7,1.06),0,72,(.05,8.7,1.4),1.6),
'A5':lambda t:geser((-.10,-1.0,1.36),(-.10,-1.0,1.36),(-.06,8.7,1.10),(-.06,8.7,1.10),0,72,(.05,8.7,1.4),1.6),
'A5b':lambda t:geser((-.38,7.05,1.06),(-.26,7.15,1.40),(.10,8.66,1.03),mata_(H)+V((0,0,-.03)),ez((t-.35)/1.65),66,mata_(H) if t>1.1 else (.10,8.60,1.05),2.0,t,.004),
'A6':lambda t:geser((-.25,-.70,.80),(-.25,-.70,.80),mata_(K)+V((-.01,0,-.045)) if 0 else (-.005,.03,.865),(-.005,.03,.865),0,56,mata_(K)+V((-.015,-.02,-.01)),3.2),
'A7':lambda t:geser((-.17,-.22,.66),(-.02,-.24,1.02),(-.10,.15,.37),(-.03,.04,.37),ez((t-.25)/1.5),35.5,(-.06,.12,.37) if t<.8 else (-.03,.04,.37),4.,t,.002),
'B0':lambda t:geser((.34,-2.0,.52),(.10,.55,.62),(0,1.2,1.35),(0,4.2,1.72),t/1.7,29,None or (H.o.location+V((0,0,1.1))),4.,t,.035),
'B1':lambda t:geser((.16,-1.05,1.12),(-.06,-1.55,1.20),(0,1.6,1.32),(0,1.2,1.30),t/1.5,40,mata_(H),2.2,t,.055),
'B2':lambda t:geser((.22,-1.5,.50),(.18,-1.15,.60),(0,2,1.12),(0,2,1.22),ez(t/1.2),30,(0,2,1.2),3.,t,.05 if t>.21 else .006),
'C2':lambda t:geser((.62,-1.75,.86),(.44,-1.50,.80),(-.10,0,1.22),(-.08,0,1.18),t/2.14,29,(-.2,0,1.3),2.8,t,.010+.05*math.exp(-5*max(0,t-1.07))*(t>1.07)),
'C3':lambda t:geser((.26,-2.0,.42),(.05,-1.72,.66),(0,1.6,1.12),(0,.9,1.18),t/2.14,40,(0,H.o.location.y-.15,1.3),2.2,t,.008),
'D0':lambda t:geser((.26,-2.25,1.36),(.14,-1.95,1.42),mata_(H)+V((0,0,-.10)),mata_(H)+V((0,0,-.07)),t/2.2,72,mata_(H),1.8,t,.005),
'D1':lambda t:geser((.10,K.o.location.y-1.62,1.20),(.04,K.o.location.y-1.42,1.26),(0,K.o.location.y,1.27),(0,K.o.location.y,1.33),t/2.14,52,mata_(K),1.8,t,.010),
'D2':lambda t:geser((-.16,-1.70,1.02),(.06,-1.95,1.30),(-.02,-.10,1.02),(0,-.02,1.36),ez((t-1.25)/1.15),46,(0,-.15,1.1),2.4,t,.005),
'D2b':lambda t:geser((.74,-.86,1.36),(.66,-.80,1.38),mata_(H)+V((.05,0,-.05)),mata_(H)+V((.05,0,-.04)),t/2.2,58,mata_(H),1.8,t,.004),
'D3':lambda t:geser((.05,-1.02,1.17),(.05,-1.02,1.17),(-.01,-.20,1.055),(-.01,-.20,1.055),0,58,(0,-.24,1.07),2.4)}
def kamera(*a,**k):
    if nama in KAM:KAM[nama](k.get('t',_T[0]))
    else:_kam0(*a,**k)
_T=[0]
if nama in('A5b','A6','A7','A1b','D0','D1','D2','D2b'):N1['full']=1
# --- orang
def luka(h):   # bekas luka bakar lama yang sudah sembuh, hanya di punggung tangan & jari
    me=h.body.data;at=me.attributes.new('luka','FLOAT','POINT');g={q.index:q.name for q in h.body.vertex_groups}
    for k_,v in enumerate(me.vertices):
        w=0
        for q in v.groups:
            n=g[q.group]
            if n.startswith('wrist') or n.startswith('finger'):w+=q.weight
            elif n.startswith('lowerarm01'):s_=n[-2:];L0=h.H['lowerarm01'+s_];L1=h.H['wrist'+s_];w+=q.weight*max(0,min(1,((v.co-L0).dot(L1-L0)/(L1-L0).length_squared-.62)/.3))
        at.data[k_].value=min(1,w)
    m=h.body.data.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;B_=bsdf(m);src=B_.inputs['Base Color'].links[0].from_socket;A_=N.new('ShaderNodeAttribute');A_.attribute_name='luka';tc=N.new('ShaderNodeTexCoord')
    def nn(s,d,lo,hi,dist=1.5):n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=d;n.inputs['Distortion'].default_value=dist;L.new(tc.outputs['Generated'],n.inputs['Vector']);r_=N.new('ShaderNodeMapRange');r_.inputs[1].default_value=lo;r_.inputs[2].default_value=hi;L.new(n.outputs[0],r_.inputs[0]);return r_.outputs[0],n.outputs[0]
    f1,_=nn(38,5,.44,.54);f2,h2=nn(70,6,.47,.60,2.5);ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';L.new(A_.outputs['Fac'],ml.inputs[0]);L.new(f1,ml.inputs[1]);x1=N.new('ShaderNodeMix');x1.data_type='RGBA';L.new(f2,x1.inputs[0]);x1.inputs[6].default_value=(.62,.30,.23,1);x1.inputs[7].default_value=(.36,.17,.12,1);x2=N.new('ShaderNodeMix');x2.data_type='RGBA';L.new(ml.outputs[0],x2.inputs[0]);L.new(src,x2.inputs[6]);L.new(x1.outputs[2],x2.inputs[7]);L.new(x2.outputs[2],B_.inputs['Base Color'])
    bp=N.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.004;s3=N.new('ShaderNodeMath');s3.operation='MULTIPLY';L.new(ml.outputs[0],s3.inputs[0]);s3.inputs[1].default_value=.55;L.new(s3.outputs[0],bp.inputs['Strength']);L.new(h2,bp.inputs['Height'])
    if B_.inputs['Normal'].links:L.new(B_.inputs['Normal'].links[0].from_socket,bp.inputs['Normal'])
    L.new(bp.outputs[0],B_.inputs['Normal'])
def kumisk(h,col,tb=1.):
    mc=h.P[:13380][h.L[:13380]>.6].mean(0);vs=[];fs=[]
    for i in range(13):
        u=-1+i/6;x=.031*u;z=mc[2]+.0165-.006*abs(u)**1.6;hh=.0048*tb*(1-.6*abs(u))
        for d in(-1,1):p=h.bv.ray_cast(V((x,-.6,z+d*hh)),V((0,1,0)))[0] or V((x,mc[1],z));vs+=[p+V((0,-.0045,0)),p+V((0,.004,0))]
        if i:p=4*i-4;w=4*i;fs+=[(p,w,w+2,p+2),(p+1,p+3,w+3,w+1),(p,p+1,w+1,w),(p+2,w+2,w+3,p+3)]
    h.headobj('kumis',vs,fs,mat(h.name+'_kms',col,.75),0)
def ayah(u):   # 0 muda (malam kebakaran), 1 paruh baya, 2 tua
    hc=[(.012,.010,.009),(.075,.068,.062),(.50,.48,.45)][u];X=[('head/head-rectangular',.5),('nose/nose-scale-horiz-incr',.35),('chin/chin-width-incr',.3)];jk=(.17,.095,.045) if u else (.34,.35,.36);h=Human('ayah',age='old' if u else 'young',weight=[-.05,-.15,-.40][u],skin=(.43,.225,.13),shirt=jk,pants=(.045,.05,.065),hairc=hc,long=True if u else False,tipis=u>0,extra=X,sleeve=.62)
    if u:jas(h,jk,(.62,.60,.54),None,lp=(.10,.055,.025),vb=.20);luka(h)
    kumisk(h,hc,1.1 if u else .8);sepatu(h,mat('sptay',(.035,.022,.016),.45,coat=.3));HM.append(h);return h
def alis(h,kx=.66,kz=.62,geser=.0025):   # alis perempuan/anak: lebih pendek, tipis, tidak menyambung
    for o,c,sg in zip(h.br,h.eyeC,(1,-1)):
        B0=[v.co.copy() for v in o.data.shape_keys.key_blocks['B'].data];N_=len(B0)//4;mz=[sum(B0[4*i+j].z for j in range(4))/4 for i in range(N_)]
        for kb in o.data.shape_keys.key_blocks:
            for k_,v in enumerate(kb.data):
                q=v.co.copy();b_=B0[k_];x=c.x+(b_.x-c.x)*kx+sg*geser;z=mz[k_//4]+(b_.z-mz[k_//4])*kz;r0=h.bv.ray_cast(V((b_.x,-.5,b_.z)),V((0,1,0)))[0];r1=h.bv.ray_cast(V((x,-.5,z)),V((0,1,0)))[0];dy=(r1.y-r0.y) if r0 and r1 else 0;v.co=V((x+(q.x-b_.x),q.y+dy,z+(q.z-b_.z)*.8))
        for v,kb in zip(o.data.vertices,o.data.shape_keys.key_blocks['B'].data):v.co=kb.co
def rok2(h,col,bawah):
    k=h.H['upperleg01.L'].z/.93;wz=h.H['upperleg01.L'].z;zz=[wz+.13*k,wz+.02*k,wz-.15*k,(wz-.15*k+bawah)/2,bawah,bawah+.004];rr=[q*k**.8 for q in(.150,.188,.208,.225,.245,.235)];vs=[];fs=[];m_=56;cy=h.H['spine05'].y
    for j,(r_,z) in enumerate(zip(rr,zz)):
        for i in range(m_):f=2*pi*i/m_;q=1+.045*sn(f*14)*(j/5)**1.1;vs.append(V((r_*q*cs(f),cy+r_*q*.84*sn(f),z)))
        if j:
            for i in range(m_):p=(j-1)*m_+i;w=(j-1)*m_+(i+1)%m_;fs.append((p,w,w+m_,p+m_))
    m=mat(h.name+'_rok2',col,.9,bump=.2,bscale=30,sheen=.2);pasang(h,'rok',(vs,fs),m,'spine05');bsdf(bpy.data.materials[h.name+'_celana']).inputs['Base Color'].default_value=(*col,1)
XA=[('head/head-oval',.6),('nose/nose-scale-horiz-decr',.3)]
def putri(tk,nm='putri'):   # 0 SD, 1 SMP, 2 SMA, 3 dewasa, 4 wisuda
    pt=(.80,.80,.78);rk=[(.50,.015,.02),(.02,.035,.13),(.16,.165,.18),(.10,.075,.07),(.010,.010,.013)][tk];bj=[pt,pt,pt,(.42,.25,.22),(.010,.010,.013)][tk];hj=[pt,pt,pt,(.66,.52,.42),(.74,.66,.54)][tk]
    h=Human(nm,female=True,age='child' if tk<2 else 'young',skin=KL_,shirt=bj,pants=rk,hair=hj,long=True,extra=XA if tk>1 else (),weight=0 if tk<2 else -.15);rok2(h,rk,h.H['foot.L'].z+(.13 if tk<4 else .06));sepatu(h,mat('sptpt',(.015,.015,.017),.35,coat=.4))
    h.o.scale=([.80,1.,1,1,1][tk],)*3
    if tk<3:
        q=h.H['spine02'];k=h.H['neck01'].z/1.35;pasang(h,'tasr',ell((0,q.y+.15*k,q.z-.03*k),(.145*k,.075*k,.19*k),32,20),mat('tasr',[(.60,.18,.30),(.10,.22,.40),(.09,.09,.10)][tk],.8,bump=.2,bscale=40),'spine02')
    if tk==4:
        e=h.eyeC[0];cy=float(h.headP[:,1].mean());z=h.top+.022;bk=mat('togah',(.012,.012,.015),.7,sheen=.4);h.headobj('tpt',*ell((0,cy,z-.035),(.112,.125,.052),32,16),bk,0);d=.128;vs=[V((x*d*.71-y*d*.71,cy+x*d*.71+y*d*.71,z+q_)) for q_ in(0,.010) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];h.headobj('tpk',vs,[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],bk,0);gd=mat('emast',(.85,.55,.14),.4,metal=.4);h.headobj('kncr',*ell((.135,cy-.045,z-.055),(.007,.007,.065),12,10),gd,0);h.headobj('tali',*ell((.068,cy-.022,z+.013),(.070,.004,.003),12,8),gd,0)
        nk=h.H['neck01'].z;o=h.shirt;strip(h,o,(.010,.010,.013),lambda mt,x,y,z:mt('MULTIPLY',mt('MULTIPLY',mt('LESS_THAN',mt('ABSOLUTE',mt('SUBTRACT',mt('ABSOLUTE',x),.085)),.030),mt('LESS_THAN',y,float(h.H['spine02'].y))),mt('GREATER_THAN',z,nk-.52)))
    alis(h);HM.append(h);return h
_vi=open('/home/user/animasi/viral/set.py').read();exec(compile("def strip"+_vi.split("def strip",1)[1].split("def petugas",1)[0],'strip','exec'))
def siswa(i,female=1):
    c=(.80,.80,.78);h=Human(f'sw{i}',female=bool(female),age='child',skin=[(.45,.24,.14),(.55,.32,.20),(.40,.20,.115)][i%3],shirt=c,pants=(.50,.015,.02),hair=c if female else 'pendek',long=bool(female),extra=[('head/'+['head-round','head-square','head-triangular'][i%3],.7)]);h.o.scale=(.80,)*3
    alis(h)
    if female:rok2(h,(.50,.015,.02),.16)
    sepatu(h,mat('sptpt',(.015,.015,.017),.35,coat=.4));HM.append(h);return h
def orang(i):
    c=[((.30,.08,.07),(.06,.06,.07)),((.10,.20,.26),(.12,.10,.08)),((.45,.38,.26),(.07,.07,.10)),((.16,.26,.14),(.09,.08,.07))][i%4];h=Human(f'or{i}',age=['young','old'][i%2],skin=[(.42,.22,.13),(.50,.28,.17)][i%2],shirt=c[0],pants=c[1],weight=[.3,-.2,.1,.5][i%4],long=i%2==0,tipis=True,extra=[('head/'+['head-round','head-square','head-triangular','head-oval'][i%4],.7)]);sepatu(h,mat('sdl',(.10,.06,.04),.7));HM.append(h);return h
def bayi(selimut=1,lengan=0):
    h=Human('bayi',female=True,age='baby',skin=(.60,.355,.235),shirt=(.82,.78,.68),pants=(.82,.78,.68),long=True,hairc=(.03,.02,.015),tipis=True);buang(h,'helai','bulu','alis0','alis1');h.br=[];am=mat('alisb',(.16,.085,.05),.9)
    for c,sg in zip(h.eyeC,(1,-1)):
        vs=[];fs=[]
        for i in range(9):
            u=i/8;x=c.x+sg*(-.009+.022*u);z=c.z+.0150+.0030*sn(u*2.8)-.0015*u;w=.0011*(1-.75*u)+.0002
            for q in(-1,1):r=h.bv.ray_cast(V((x,-.5,z+q*w)),V((0,1,0)))[0] or V((x,c.y,z));vs+=[r+V((0,-.0007,0)),r+V((0,.002,0))]
            if i:a_=4*i-4;b_=4*i;fs+=[(a_,b_,b_+2,a_+2),(a_+1,a_+3,b_+3,b_+1),(a_,a_+1,b_+1,b_),(a_+2,b_+2,b_+3,a_+3)]
        h.headobj('albay',vs,fs,am,0)
    at=h.body.data.color_attributes['bibir'];mz=h.eyeC[0].z-.040
    for k_,v in enumerate(h.body.data.vertices):
        if v.co.z>mz+.007 or abs(v.co.x)>.017:at.data[k_].color=(0,0,0,1)
    for v in h.shirt.data.vertices:
        r=h.bv.find_nearest(v.co)[0]
        if r:v.co=r+(v.co-r)*.42
    if selimut:h.pants.hide_render=True
    if selimut:
        hz=h.H['upperleg01.L'].z;nk=h.H['neck01'].z;ft=h.H['foot.L'].z;m=gambar(mat('slmt',(.25,.55,.62),.95,bump=.5,bscale=25,sheen=.5),'selimut.png');vs=[];fs=[];n=40;zz=[nk-.045,nk-.055,nk-.10,(nk+hz)/2,hz,hz*.5,ft-.035,ft-.075];w0=.088;cy=h.H['spine02'].y
        for j,(z,r_) in enumerate(zip(zz,(1.05,1.25,1.40,1.48,1.46,1.34,1.30,.05))):
            for i in range(n):f=2*pi*i/n;q=1+.05*sn(f*5+z*22)+.03*sn(f*9-z*31);vs.append(V((w0*r_*q*cs(f),cy+w0*r_*q*.98*sn(f),z)))
            if j:
                for i in range(n):p=(j-1)*n+i;w=(j-1)*n+(i+1)%n;fs.append((p,p+n,w+n,w))
        o=ob('slm',vs,fs,m,h.o);u=o.data.uv_layers.new().data
        for l in o.data.loops:c=o.data.vertices[l.vertex_index].co;u[l.index].uv=(c.x*4,c.z*4)
        d=o.modifiers.new('S','SOLIDIFY');d.thickness=.012;d=o.modifiers.new('D','SUBSURF');d.levels=d.render_levels=1;h.slm=o
    HM.append(h);return h
def saku(h,**k):   # tangan di dalam saku
    hz=h.H['upperleg01.L'].z;p={'hand.L':((.158,-.055,hz+.115),(.45,1,0),(-.75,.25,-.6),(-.3,.9,.3)),'hand.R':((-.158,-.055,hz+.115),(-.45,1,0),(.75,.25,-.6),(.3,.9,.3)),'curl.L':.9,'curl.R':.9};p.update(k);return p
def matahari(c,e,loc=(-4,-3,5),dn=((.55,.68,.85),.55),ag=.06):l=light('SUN',loc,(0,0,0),e,1,c);l.data.angle=ag;dunia(*dn);return l
def boks(e=None):   # tempat tidur bayi
    k=wood('kayub',(.42,.27,.15),(.56,.38,.22));pt=mat('kasur',(.80,.78,.72),.95,bump=.3,bscale=16);box('ks',(0,0,.42),(.62,1.06,.12),pt,.04,par=e);[box('tg',(x,y,.42),(.045,.045,.84),k,.008,par=e) for x in(-.35,.35) for y in(-.57,.57)]
    for s in(-1,1):
        [box('rl',(s*.35,0,z),(.035,1.12,.045),k,.008,par=e) for z in(.33,.80)];[cyl('jr',(s*.35,-.48+.12*i,.565),.009,.46,k,par=e,bev=0,N=12) for i in range(9)];[box('rl',(0,s*.57,z),(.70,.035,.045),k,.008,par=e) for z in(.33,.80)];[cyl('jr',(-.26+.13*i,s*.57,.565),.009,.46,k,par=e,bev=0,N=12) for i in range(5)]
def kamarapi(gelap=0):
    w=mat('dkb',(.36,.24,.17),.95,noise=.35,scale=2.5,bump=.3,bscale=14);box('lt',(0,0,-.05),(5,5,.1),wood('ltb',(.10,.05,.03),(.17,.09,.05),.7,(1,9,9)),0);box('bk',(0,2.0,1.5),(5,.1,3),w,0);[box('sm',(s*2.0,0,1.5),(.1,5,3),w,0) for s in(-1,1)];box('pf',(0,0,2.95),(5,5,.1),mat('pfb',(.12,.08,.06),1,noise=.4,scale=3),0);dunia((.9,.35,.12),.05)
def terlentang(h,x,y,z,s=1.):h.o.rotation_euler=(-pi/2,0,0);h.o.location=(x,y,z);h.o.scale=(s,)*3
def tbayi(h,t,**k):
    fz=h.H['foot.L'].z;hz=h.H['upperleg01.L'].z;s=sn(t*2.2);nk=h.H['neck01'].z;p={'foot.L':((.04,.0,fz),(0,-1,0)),'foot.R':((-.04,.0,fz),(0,-1,0)),'hand.L':((.075,-.135,nk-.085+.004*s),(1,.2,-.4),(-.5,-.3,.8),(0,1,.2)),'hand.R':((-.075,-.135,nk-.085-.004*s),(-1,.2,-.4),(.5,-.3,.8),(0,1,.2)),'curl.L':.75,'curl.R':.75};p.update(k);h.pose(p)
exec(compile(open(AY+'tokoh.py').read(),'tokoh','exec'))
TB=lambda n:n*.53444
if nama=='A0b':exec(compile(open(AY+'a0b.py').read(),'a0b','exec'))
elif shot=='A0':   # mengikat tali sepatu
    matahari((1,.80,.55),4.2,(-3,1.2,2.6),((.70,.78,.90),.50),.03);box('lt',(0,1,-.05),(9,9,.1),mat('btn',(.34,.32,.29),.9,noise=.2,scale=5,bump=.5,bscale=40),0);H=ayah(1);K=putri(0);K.o.location=(.02,.16,0);H.o.location=(-.17,-.36,0);H.o.rotation_euler=(0,0,pi-.62);lampu((1.3,-1.4,1.1),(0,0,.1),16,.9,(1,.86,.70));f_=K.o.matrix_world
    dunia((.75,.70,.62),.45);w=mat('dtr',(.55,.42,.30),.95,noise=.1,scale=3);box('tb',(0,3,1),(9,.1,2.5),w,0);bpy.context.view_layer.update();fx=K.H['foot.L']*.80;F0=V((.02+fx.x,.16+fx.y-.060,.105));diri(K,head=(.25,0,0));bpy.context.view_layer.update();from mathutils.bvhtree import BVHTree as BV_
    bt=[]
    for o in bpy.data.objects:
        if o.type=='MESH' and any(m_ and m_.name=='sptpt' for m_ in o.data.materials):q=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=q.to_mesh();bt.append(BV_.FromPolygons([q.matrix_world@v.co for v in me.vertices],[list(p.vertices) for p in me.polygons]))
    def atas(x,y):z=[h_[0].z for h_ in (b_.ray_cast(V((x,y,.6)),V((0,0,-1))) for b_ in bt) if h_[0]];return max(z) if z else .06
    F0.y-=.030;F0.z=atas(F0.x,F0.y)+.003;pt=mat('talis',(.86,.86,.84),.8)
    for i in range(4):
        y_=F0.y+.016-.017*i;vs=[];fs=[]
        for j in range(9):
            x_=F0.x-.020+.005*j;yy=y_+(.006 if i%2 else -.006)*(j-4)/4;z_=atas(x_,yy);vs+=[V((x_,yy+d_,z_+.0028)) for d_ in(-.0034,.0034)]
            if j:k_=2*j-2;fs.append((k_,k_+1,k_+3,k_+2))
        o=ob('ts',vs,fs,pt);d_=o.modifiers.new('S','SOLIDIFY');d_.thickness=.0035
    MV.extend([]);LP=[bub('pita',[(.016+.0032*cs(q*pi/5),.0032*sn(q*pi/5)) for q in range(11)],pt) for _ in(0,1)];MV.extend(LP)
    def upd(t):
        H.o.location=(-.17,-.36,0);s=sn(2*pi*t/1.25);q=.010+.006*s;bpy.context.view_layer.update()
        for o,sg in zip(LP,(-1,1)):o.location=F0+V((sg*(.010+q*.3),-.004,.006));o.rotation_euler=(.9,sg*.35,0);o.scale=(.62+q*5,.42,.6)
        hz=H.H['upperleg01.L'].z;fz=H.H['foot.L'].z;T1=F0+V((.050+q,-.012,.030));T2=F0+V((-.050-q,-.012,.030));T2,T1=T1,T2;c1=ld(H,V((1,.10,-.28)));c2=ld(H,V((-1,.10,-.28)))
        H.pose(dict(root=((0,.10,.36-hz),(.35,0,0)),spine=(.55,0,0),neck=(.2,0,0),head=(.25,0,0),**{'foot.L':((.14,-.24,fz),(.2,-1,.3)),'foot.R':((-.14,.30,.09),(-.2,-1,-.5),(1.1,0,0)),'hand.L':(li(H,T1+V((-.085,-.02,.040))),ld(H,V((-1,-.2,-.5))),c1,ld(H,V((.2,.75,-.6)))),'hand.R':(li(H,T2+V((.085,-.02,.040))),ld(H,V((.6,-.6,-.7))),c2,ld(H,V((-.2,.75,-.6)))),'curl.L':(.30,.42+.05*s,.62,.75,.8),'curl.R':(.30,.42-.05*s,.62,.75,.8)}));diri(K,head=(.25,0,0));u=t/1.25;bpy.context.view_layer.update();w=lambda n:H.o.matrix_world@H.pm[n].translation;pm_=(w('finger2-3.L')+w('finger2-3.R'))/2;H.o.location=H.o.location+F0+V((0,0,.028))-pm_;H.o.location=(H.o.location.x,H.o.location.y,H.o.location.z);kamera(*[tuple(map(float,q.split(','))) for q in os.environ.get('KA','.66,.12,.44;.66,.12,.44;.10,-.01,.15;.10,-.01,.15').split(';')],u,float(os.environ.get('KL','37')),tuple(F0),2.2)
elif shot in('A1','A2'):   # gerbang sekolah
    matahari((1,.86,.66),3.6,(-4,-2.4,3.6),((.52,.68,.92),.65),.03);box('lt',(0,4,-.05),(30,20,.1),mat('pvg',(.36,.33,.30),.9,noise=.15,scale=6,bump=.4,bscale=30),0);w=mat('tbs',(.78,.66,.40),.9,noise=.06,scale=2);box('gd',(0,8.5,2.2),(16,.3,4.4),w,0);box('atp',(0,8.2,4.5),(17,1.4,.25),mat('atps',(.42,.13,.07),.8),0);[box('jd',(x,8.32,2.2),(1.3,.05,1.4),mat('jds',(.10,.16,.20),.15,coat=.6),0) for x in(-6,-4,-2,2,4,6)];[box('pg',(s*1.75,4.0,1.35),(.42,.42,2.7),mat('pgs',(.70,.22,.14),.8),.02) for s in(-1,1)];box('pgt',(0,4.0,2.95),(4.2,.30,.62),mat('pgb',(.05,.20,.42),.6),.02);teks('SD NEGERI 04',(0,3.83,2.95),.32,mat('tsd',(.95,.93,.85),.5));[box('pr',(s*4.0,4.0,.8),(4.0,.08,1.6),mat('prs',(.62,.58,.48),.9),0) for s in(-1,1)]
    [sph('dn',(x,y,z),r_,mat(f'dnn{i%2}',[(.05,.17,.035),(.08,.22,.05)][i%2],.85,noise=.5,scale=8,bump=.6,bscale=18),noise=.6,seed=i) for i,(x,y,z,r_) in enumerate(((-3.6,6,3.2,1.3),(3.8,6.4,3.4,1.4),(-4.8,6.6,2.6,1.1),(4.9,5.8,2.6,1)))];lampu((1.8,-2.2,2.0),(0,0,1.2),32,1.2,(1,.90,.78))
    H=ayah(1);K=putri(0)
    if shot=='A1':
        S0_=siswa(0);S1_=siswa(1,0);S2_=siswa(2);H.o.location=(-.20,.30,0);H.o.rotation_euler=(0,0,.10);K.o.location=(.30,.05,0);K.o.rotation_euler=(0,0,-.10)
        for q,x,y,r_ in((S0_,.42,2.55,-.25),(S1_,.88,2.70,-.45),(S2_,1.25,2.45,-.65)):q.o.location=(x,y,0);q.o.rotation_euler=(0,0,r_)
        def upd(t):
            u=ez((t-.45)/.85);s=sn(t*5);bpy.context.view_layer.update();hz=H.H['upperleg01.L'].z;sk=saku(H);h0={'hand.L':(.27,-.20,hz+.04),'hand.R':(-.26,-.12,hz-.02)};p={'curl.L':.35+.4*u,'curl.R':.35+.4*u}
            for q in('.L','.R'):sg=1 if q=='.L' else -1;m_=V(h0['hand'+q]).lerp(V(sk['hand'+q][0]),u)+V((sg*.05,-.05,.05))*sn(pi*u);p['hand'+q]=(tuple(m_),(sg,.55,.1),(-.1*sg,-.25-.3*(1-u),-1),(-sg,-.1,0))
            diri(H,neck=(.05+.10*u,0,.25-.10*u),head=(.06+.16*u,.03,.30-.18*u),look=(.10*(1-u),0),senyum=.9*(1-u),cemas=.9*u,naik=.25,lid=.10+.18*u,**p);diri(K,neck=(.12,0,-.10*u),head=(.10+.18*u,0,-.22*u),cemas=.28,naik=.3,lid=.25,**{'hand.L':((.085,-.135,.84),(1,.2,-.8),(-.2,-.1,1),(0,1,0)),'hand.R':((-.085,-.135,.84),(-1,.2,-.5),(.3,-.2,1),(0,1,0)),'curl.L':.8,'curl.R':.8})
            diri(S0_,head=(0,.10,-.10+.05*s),senyum=1.6,jaw=.15+.12*abs(s),**{'hand.R':((-.075,-.165,1.00),(-1,.2,-.8),(.75,-.1,.6),(.2,1,0)),'curl.R':.2});diri(S1_,head=(-.05*s,0,0),senyum=1.7,jaw=.25+.15*abs(sn(t*6)),**{'hand.R':((-.17,-.33,.95+.01*s),(-1,.2,-.5),(-.25,-1,.05),(0,0,-1)),'curl.R':(.6,.03,.9,.95,.95)});diri(S2_,head=(0,-.10,.10+.05*s),senyum=1.6,jaw=.15+.12*abs(sn(t*5+1)));kamera((.06,-2.55,1.18),(.02,-2.20,1.20),(.05,.4,1.14),(0,.4,1.20),t/1.67,38,(-.1,.25,1.2),4.,t)
    else:
        K.o.location=(.10,.22,0);H.o.location=(-.62,.02,0);H.o.rotation_euler=(0,0,1.45)
        def upd(t):
            u=ez((t-.55)/.95);s=sn(t*5);bpy.context.view_layer.update();T1=V((-.225,-.10,.80)).lerp(V((-.50,-.14,.66)),u);diri(H,root=((0,0,-.02),(.10,0,0)),spine=(.18,0,0),**{'hand.L':(li(H,T1),ld(H,V((-.2,1,-.4))),ld(H,V((1,.05,.10-.9*u))),ld(H,V((0,-.25,1)))),'curl.L':(.15,.12+.3*u,.16+.3*u,.2+.3*u,.25+.3*u),'hand.R':((-.2,.1,.9),(-1,.5,0))})
            diri(K,neck=(.12,0,.10),head=(.22+.015*s,.03,.20-.06*u),look=(.05,-.12),cemas=.3,naik=.35,lid=.22,jaw=.03+.15*abs(sn(t*8.2))*(t>.25),bahu=.06,**{'hand.L':((.085,-.135,.84),(1,.2,-.8),(-.2,-.1,1),(0,1,0)),'hand.R':(lp3((-.16,-.17,.74),(-.085,-.135,.84),u),(-1,.2,-.5),(.3,-.2,1),(0,1,0)),'curl.L':.8,'curl.R':.8});kamera((.03,-1.30,1.03),(.05,-1.12,1.05),(-.08,.2,.95),(-.02,.2,1.0),t/1.67,40,(.10,.10,1.08),2.6,t)
elif shot in('A3','A4','A5'):   # di seberang jalan: tiga masa, sudut yang sama
    v_=int(shot[1])-3;matahari([(1,.88,.68),(.55,.66,.80),(1,.52,.24)][v_],[3.4,.45,4.2][v_],[(-4,-2,4),(-1,-2,6),(-5,3.4,1.7)][v_],[((.50,.68,.95),.65),((.30,.38,.48),.55),((.72,.50,.46),.62)][v_],.03 if v_!=1 else 1.);bs=v_==1;box('jl',(0,4.6,-.05),(40,6.4,.1),mat('aspj',(.09,.092,.10),.16 if bs else .85,noise=.25,scale=6,bump=.3,bscale=60,coat=.6 if bs else 0),0);kb=mat('krb',(.46,.45,.43),.35 if bs else .85,noise=.12,scale=5);box('tr',(0,.0,.0),(40,2.8,.16),kb,.01);box('tr2',(0,9.2,.0),(40,2.8,.16),kb,.01);[box('mr',(-6+2.0*i,4.6,.004),(1.1,.10,.004),mat('mrk',(.75,.75,.70),.7),0) for i in range(8)];box('tb',(0,10.8,1.3),(40,.2,2.6),mat('tbj',(.52,.46,.38),.9,noise=.15,scale=2,bump=.2,bscale=10),0);[box('rm',(x,13,2.6),(5,.4,5.2),mat(f'rmh{i%3}',[(.40,.30,.24),(.32,.38,.40),(.46,.42,.32)][i%3],.9),0) for i,x in enumerate((-9,-3.6,2.2,8))]
    kl=mat('kulitp',(.13,.085,.055),.95,noise=.4,scale=9,bump=1,bscale=22);cyl('btg',(1.05,9.5,1.8),.20,3.7,kl,r2=.14,bev=0);[sph('dn',(1.05+x,9.5+y,z),r_,mat(f'dnp{i%2}',[(.045,.15,.03),(.07,.20,.045)][i%2],.85,noise=.5,scale=8,bump=.7,bscale=18),noise=.6,seed=9+i) for i,(x,y,z,r_) in enumerate(((0,0,4.2,1.25),(-1.0,.3,3.8,.95),(1.0,.2,3.9,1.0),(.2,-.6,4.8,.9)))]
    H=ayah(1 if v_<2 else 2);H.o.location=(.05,8.75,.08);K=putri(v_);K.o.location=(-.34,.75,.08);K.o.rotation_euler=(0,0,pi-.14);lampu((-1.4,6.2,2.8),(0,8.7,1.2),[26,34,16][v_],1.2,[(1,.9,.75),(.75,.85,1),(1,.62,.36)][v_])
    if v_==1:bsdf(bpy.data.materials['ayah_baju']).inputs['Roughness'].default_value=.35
    def upd(t):
        s=sn(t*2*pi/1.6667);diri(H,root=((.006*s,0,.002*s),(0,0,0)),neck=(.03+.05*(v_==1),0,.02*s),head=(.02+.06*(v_==1),.03,.02*s),senyum=.45,cemas=.5,naik=.2,lid=.05,bahu=.10*(v_==1),**saku(H));diri(K,root=((0,0,.003*s),(0,0,0)),neck=(.12,0,-.10),head=(.14+.01*s,0,-.16),**{'hand.L':((.09,-.14,.83*K.H['neck01'].z),(1,.2,-.5),(-.3,-.2,1),(0,1,0)),'hand.R':((-.09,-.14,.83*K.H['neck01'].z),(-1,.2,-.5),(.3,-.2,1),(0,1,0)),'curl.L':.8,'curl.R':.8});kamera((.10,-1.95,1.42),(.10,-1.95,1.42),(.02,8,1.36),(.02,8,1.36),0,58,(.05,8.7,1.4),2.0,0,0)
elif shot in('A6','A7'):   # menemukan koran
    w=mat('dkm',(.20,.17,.15),.95,noise=.1,scale=2);box('lt',(0,0,-.05),(6,6,.1),wood('ltm',(.14,.07,.035),(.21,.11,.055),.45,(1.2,9,9)),0);box('bk',(0,2.2,1.5),(6,.1,3),w,0);k=wood('lmr',(.16,.075,.03),(.25,.13,.055));box('lm',(1.05,1.75,1.1),(1.3,.7,2.2),k,.01);box('lmd',(1.05,1.39,1.1),(1.1,.02,2.0),mat('gelapl',(.012,.010,.010),1),0);[box('bjl',(.72+.11*i,1.50,1.55),(.08,.20,.72),mat(f'bjl{i%4}',[(.17,.095,.045),(.30,.32,.34),(.22,.10,.09),(.12,.16,.18)][i%4],.95),.02) for i in range(7)];dunia((.20,.28,.48),.10);lampu((-1.15,-.35,1.55),(.05,.1,.95),27,.35,(1,.66,.34));lampu((1.6,.9,1.9),(0,.3,1.1),18,.7,(.38,.55,1));kr=mat('kortk',(.30,.17,.08),.9,noise=.15,scale=7,bump=.3,bscale=30)
    krn=mat('krn',(.7,.62,.5),.9);gambar(krn,'koran.png')
    if shot=='A6':
        K=putri(3);K.o.location=(0,.30,0);KR=lembar('kr',.36,.496,krn);kb_=mat('krb',(.7,.62,.5),.9);gambar(kb_,'belakang.png');KB=lembar('krb',.36,.496,kb_,KR);KB.location=(0,.002,0);KB.rotation_euler=(0,0,pi);MV.append(KR);tm_=mat('airmt',(.66,.44,.32),.06,coat=1);TT_=sph('am',(0,0,-5),.0027,tm_,(.75,.45,1.7));TT_.visible_shadow=False;MV.append(TT_);[box('kd',p,q,kr,.004) for p,q in(((0,-.36,.05),(.5,.36,.02)),((0,-.54,.14),(.5,.012,.20)),((-.25,-.36,.14),(.012,.36,.20)),((.25,-.36,.14),(.012,.36,.20)))]
        def upd(t):
            hz=K.H['upperleg01.L'].z;fz=K.H['foot.L'].z;s=sn(t*3);j=.0022*sn(t*47)*min(1,t/.8);u=ez(t/1.4);bpy.context.view_layer.update();cK=V((0,-.22+j,.60));KR.location=cK;KR.rotation_euler=(.95,0,pi+j*3);K.pose(dict(root=((0,.12,.30-hz),(.04,0,0)),spine=(.16+.012*s,0,0),neck=(.16,0,0),head=(.20-.05*u,.04,.03),look=(0,-.26+.10*u),cemas=.25+.15*u,naik=.35+.35*u,lid=.10-.05*u,jaw=.05+.13*u+.03*sn(t*9)*u,bahu=.05+.06*u,**{'foot.L':((.12,.42,.07),(.25,-1,-.1),(1.2,0,0)),'foot.R':((-.12,.42,.07),(-.25,-1,-.1),(1.2,0,0)),'hand.L':(li(K,cK+V((.20,.02,.0))),(1,.2,-.6),(-.45,-.8,.25),(-.2,.3,1)),'hand.R':(li(K,cK+V((-.20,.02,.0))),(-1,.2,-.6),(.45,-.8,.25),(.2,.3,1)),'curl.L':(.3,.5,.55,.6,.6),'curl.R':(.3,.5,.55,.6,.6)}));bpy.context.view_layer.update();hm=K.o.matrix_world@K.pm['head']@K.rest['head'].inverted();e=K.eyeC[1];v=min(1,max(0,(t-.85)/1.1));z=e.z-.014-.052*v**1.4;x=e.x-.004-.007*v;r=K.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];TT_.location=hm@((r or V((x,-.1,z)))+V((0,-.0006,0))) if t>.80 else V((0,0,-5));kamera((-.24,-1.20,1.02),(-.16,-.98,1.00),(.0,.05,.80),(.0,.08,.85),t/1.67,44,(0,.06,1.05),2.4,t)
    else:
        box('mj',(0,0,.28),(2,2,.04),kr,0);sl=mat('slg',(.25,.55,.62),.95,bump=.6,bscale=22,sheen=.4);gambar(sl,'selimut.png');vs=[];fs=[];n=40
        for j in range(n+1):
            for i in range(n+1):x=-.42+.84*i/n;y=-.30+.62*j/n;vs.append(V((x,y,.312+.035*nz.fractal(V((x*5,y*5,1)),.8,2,4)+.012*sn(x*24+y*9))))
            if j:
                for i in range(n):q=(j-1)*(n+1)+i;fs.append((q,q+1,q+n+2,q+n+1))
        o=ob('sl',vs,fs,sl);u_=o.data.uv_layers.new().data
        for l in o.data.loops:c=o.data.vertices[l.vertex_index].co;u_[l.index].uv=(c.x*2.2,c.y*2.2)
        N=sl.node_tree.nodes;L=sl.node_tree.links;B_=bsdf(sl);src=B_.inputs['Base Color'].links[0].from_socket;tc=N.new('ShaderNodeNewGeometry');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=7;no.inputs['Detail'].default_value=6;L.new(tc.outputs['Position'],no.inputs['Vector']);sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Position'],sp.inputs[0]);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';L.new(no.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.55;L.new(sp.outputs[0],ad.inputs[2]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.44;mr.inputs[2].default_value=.54;L.new(ad.outputs[0],mr.inputs[0]);mx_=N.new('ShaderNodeMix');mx_.data_type='RGBA';L.new(mr.outputs[0],mx_.inputs[0]);L.new(src,mx_.inputs[6]);mx_.inputs[7].default_value=(.018,.011,.008,1);L.new(mx_.outputs[2],B_.inputs['Base Color'])
        KR=lembar('kr',.36,.496,krn);KR.location=(-.03,.0,.372);KR.rotation_euler=(-pi/2+.03,.0,.05);K=putri(3);K.o.location=(.02,-.86,-.42);K.o.rotation_euler=(0,0,pi);lampu((-.5,.5,1.1),(0,0,.35),9,.3,(1,.68,.38))
        def upd(t):
            j=.0025*sn(t*47);u=ez(t/1.2);bpy.context.view_layer.update();T1=V((.155,-.215,.405)).lerp(V((.197,-.278,.400)),u)+V((j,0,0));K.pose(dict(root=((0,-.05,0),(.35,0,0)),spine=(.3,0,0),**{'hand.R':(li(K,T1),ld(K,V((1,-.4,.3))),ld(K,V((-.55,1,-.16))),ld(K,V((0,-.1,-1)))),'curl.R':(.2,.10,.25,.34,.42),'hand.L':((.3,.1,.8),(1,.5,0))}));kamera((-.02,-.26,1.12),(-.02,-.18,1.02),(-.03,.06,.37),(-.03,.02,.37),t/1.67,40,(-.02,.02,.38),4.,t,.002)
elif shot=='B0':   # malam kebakaran, dari luar
    exec(compile("def rumahk"+_vi.split("def rumahk",1)[1].split("def bakar",1)[0],'rumahk','exec'));N1['full']=1;box('lt',(0,4,-.05),(40,40,.1),mat('tnh',(.075,.062,.05),.9,noise=.3,scale=6,bump=.5,bscale=30),0);dunia((.035,.06,.14),.55);E_=rumahk(0,5.2,(.42,.36,.28));bsdf(bpy.data.materials['gent']).inputs['Base Color'].default_value=(.10,.035,.02,1)
    for x,y,z,w_,h_ in((-1.35,5.05,.75,1.25,2.6),(1.35,5.05,.75,1.25,2.6),(0,5.10,.05,1.1,2.5),(-1.4,5.9,2.9,2.4,3.0),(.2,6.6,3.3,3.0,3.9),(1.5,6.0,2.9,2.2,2.8),(-.5,5.6,2.75,1.8,1.9),(.8,5.5,2.7,1.7,2.0)):apr(x,y,z,w_,h_)
    lapi((-1.3,4.4,1.6),(-.6,1,.6),130);lapi((1.3,4.4,1.8),(.6,1,.6),130);lapi((0,5,5.2),(0,1,0),160,1.8);lampu((-2.6,-2.6,3.4),(0,1,1),60,1.4,(.30,.45,1));H=ayah(0);OR=[orang(i) for i in range(3)];bpy.context.view_layer.update()
    def lari(h,w,am=.42,spx=1.,**k):
        s=sn(w);hz=h.H['upperleg01.L'].z;p=dict(root=((.02*s,0,-.06+.035*abs(cs(w))),(.22,0,.06*s)),spine=(.10,0,-.12*s),neck=(-.10,0,.05*s),head=(-.08,0,0),cemas=1,naik=.9,lid=-.35,jaw=.4,**{'hand.L':((.24,-.10+.30*s,1.08+.08*s),(.6,1,-.4),(0,-.7,.8),(-1,0,0)),'hand.R':((-.24,-.10-.30*s,1.08-.08*s),(-.6,1,-.4),(0,-.7,.8),(1,0,0)),'curl.L':.8,'curl.R':.8});p.update(jl(h,w,am,tinggi=.28));p.update(k);h.pose(p)
    def upd(t):
        bakar(t);H.o.location=(.02,-.35+2.65*t,0);H.o.rotation_euler=(0,0,pi);lari2(H,t*2*pi*1.45+.6)
        for i,(q,x0,y0,vx,vy) in enumerate(zip(OR,(-.55,.62,1.35),(3.1,2.6,3.5),(-.45,.42,.30),(-2.0,-1.9,-1.8))):q.o.location=(x0+vx*t,y0+vy*t,0);q.o.rotation_euler=(0,0,math.atan2(vx,-vy));lari2(q,t*2*pi*1.4+i*1.3,.95)
        kamera((.35,-3.0,.95),(.10,-2.0,1.15),(0,3,1.75),(0,4,1.75),ez(t/1.7)*.9,30,None,2.8,t,.02)
elif shot=='B1':   # lorong penuh asap
    N1['full']=1;w=mat('dkb',(.36,.24,.17),.95,noise=.35,scale=2.5,bump=.3,bscale=14);box('lt',(0,3,-.05),(2.2,12,.1),wood('ltb',(.10,.05,.03),(.17,.09,.05),.7,(1,9,9)),0);[box('sm',(s*1.05,3,1.5),(.1,12,3),w,0) for s in(-1,1)];box('pf',(0,3,2.75),(2.2,12,.1),mat('pfb',(.12,.08,.06),1,noise=.4,scale=3),0);dunia((.8,.30,.10),.06);[box('bl',(R.uniform(-.8,.8),2.2+i*.9,2.55-.2*(i%2)),(2.0,.10,.12),mat('arang',(.025,.018,.015),.95,noise=.4,scale=12),0,rot=(0,R.uniform(-.25,.25),0)) for i in range(4)]
    for x,y,z,w_,h_,r_ in((-.92,1.6,0,1.6,2.2,pi/2-.25),(.92,2.8,0,1.8,2.5,-pi/2+.25),(-.9,4.2,0,1.6,2.4,pi/2-.3),(0,6.6,0,2.2,3.0,0),(.75,.55,0,.8,1.0,-1.0),(-.3,5.6,1.6,1.6,1.3,0)):apr(x,y,z,w_,h_,r_)
    lapi((-.8,1.6,1.0),(.2,1.2,1.2),36);lapi((.85,2.6,1.4),(0,1.4,1.3),44);lapi((0,5.5,1.6),(0,1,1.2),110);lampu((.3,-1.6,2.2),(0,1,1.2),9,.8,(.45,.55,.9));H=ayah(0)
    def upd(t):
        bakar(t);w_=t*2*pi*1.05;s=sn(w_);bt=max(0,sn(t*9))*.10;H.o.location=(.06*sn(t*2),2.35-.95*t,0);p=dict(root=((.03*s,0,-.10),(.16,0,.05*s)),spine=(.24+bt,.05,-.06*s),neck=(.0,0,.18*sn(t*3)),head=(-.05+bt,.05,.28*sn(t*3)),cemas=1,naik=.4,lid=.18,jaw=.12,bahu=.2,**{'hand.R':((-.02,-.27,1.42-.06),(-1,-.2,-.1),(1,-.25,.25),(0,1,.1)),'curl.R':.35,'hand.L':((.225-.03*s,-.20-.13*s,1.10+.07*s),(.35,1,-.7),(-.28,-.80,.62),(-1,-.1,-.1)),'curl.L':(.5,.72,.80,.86,.90)});p.update(jl(H,w_,.24,tinggi=.12));H.pose(p);m_=H.pm['head']@H.rest['head'].inverted();M_=m_@V((0,-.150,1.440));p['hand.R']=(tuple(M_+V((-.085,-.012,-.035))),(-1,-.1,-.9),(1,-.05,.35),(0,1,.1));H.pose(p);kamera((.12,-1.05,1.20),(-.05,-1.35,1.30),(0,1.6,1.32),(0,1.2,1.32),t/1.25,32,None,2.8,t,.03)
elif shot=='B2':   # pintu didobrak
    N1['full']=1;kamarapi();E_=emp((0,1.93,0));dv=pintu(E_,'') if 0 else None;k=wood('pntb',(.12,.055,.025),(.20,.10,.045));bpy.data.objects.remove(next(o for o in bpy.data.objects if o.name=='bk'));w=bpy.data.materials['dkb'];[box('bk',(s*1.5,2.0,1.5),(2.0,.1,3),w,0) for s in(-1,1)];box('bk',(0,2.0,2.62),(1.1,.1,.9),w,0);EN=emp((-.49,1.95,0));box('dn',(.49,0,1.07),(.97,.05,2.12),k,.01,par=EN);[box('dp',(.49,-.03,z),(.70,.02,.75),k,.01,par=EN) for z in(.55,1.55)];[apr(x,y,0,w_,h_) for x,y,w_,h_ in((-.6,3.6,1.8,2.7),(.6,3.9,1.8,3.0),(0,4.5,2.6,3.2))];lapi((0,3.4,1.8),(0,0,.9),420,1.1);lapi((.3,3.0,.5),(0,1,1),60);H=ayah(0);SP=[(sph('pc',(0,0,-9),R.uniform(.006,.02),mat('arang',(.025,.018,.015),.95)),R.uniform(-.5,.5),R.uniform(.3,2),R.uniform(-1.2,1.2),R.uniform(-4,-1.5),R.uniform(-.5,2.2)) for _ in range(30)]
    def upd(t):
        bakar(t);h_=5/24;q=max(0,t-h_);EN.rotation_euler=(0,0,-1.75*(1-math.exp(-13*q))+.02*sn(t*80)*(t<h_)*(t>.12));u=ez((q)/.45);H.o.location=(.02,2.75-.55*u,0);w_=ez(q/.3);p=dict(root=((0,0,-.06),(.12*w_-.1*(1-w_),0,-.25)),spine=(.12,0,-.1),neck=(0,0,.15),head=(-.02,0,.15),cemas=1,naik=.8,lid=-.35,jaw=.4,**{'hand.L':((.235,-.16-.08*u,1.06),(.35,1,-.7),(-.25,-.85,.50),(-1,-.1,-.1)),'hand.R':(tuple(V((-.17,-.50,1.17)).lerp(V((-.21,-.30,1.16)),ez((q-.35)/.5))),(-.7,.5,-1),tuple(V((.05,-.25,1)).lerp(V((.25,-.75,.65)),ez((q-.35)/.5))),tuple(V((.1,-1,-.2)).lerp(V((1,-.2,-.1)),ez((q-.35)/.5)))),'curl.L':(.5,.70,.78,.84,.88),'curl.R':.12+.45*ez((q-.35)/.5)});p.update(jl(H,1.2,.26,tinggi=.1));H.pose(p)
        for o,x,z,vx,vy,vz in SP:o.location=(x+vx*q,1.9+vy*q,z+vz*q-4.9*q*q) if q>0 else (0,0,-9)
        kamera((.12,-1.55,.95),(.12,-1.55,.95),(0,2,1.32),(0,2,1.32),0,30,None,2.8,t,.03 if t>h_ else .006)
elif shot=='C0':   # KETUKAN: bayi
    N1['full']=1;kamarapi();bahanapi(.5);boks();K=bayi();terlentang(K,0,-.26,.555,1.);[apr(x,y,z,w_,h_,r_) for x,y,z,w_,h_,r_ in((-.95,1.0,0,1.3,2.0,.15),(.95,1.1,0,1.3,2.2,-.15),(0,1.7,0,2.4,2.5,0),(-1.5,.2,0,1.2,1.7,.9),(1.5,.1,0,1.2,1.8,-.9),(-.62,.75,0,.7,1.0,.2),(.66,.70,0,.7,1.1,-.2))];lapi((-1.2,.8,1.2),(0,.1,.55),20);lapi((1.2,.8,1.4),(0,.1,.55),20);lampu((.15,-.7,1.95),(0,.15,.6),6.5,.45,(1,.78,.58));bpy.context.view_layer.update();KP=K.o.matrix_world@((K.eyeC[0]+K.eyeC[1])*.5)
    def upd(t):
        bakar(t);b_=1-.9*max(0,1-abs(t-1.32)/.09) ;u=1-(1-min(1,t/2.15))**2.2;tbayi(K,t,head=(.10,.03,.04*sn(t*1.4)),look=(.03*sn(t*1.1),.20),lid=(-.30 if b_>.5 else .75),naik=.45,cemas=.15,jaw=.10+.03*sn(t*3));kamera(tuple(KP+V((.08,-.62,.92))),tuple(KP+V((.01,-.17,.42))),tuple(KP+V((0,-.10,0))),tuple(KP+V((0,-.012,-.01))),u,42,tuple(KP),2.8,t,.006)
elif shot=='C1':   # mata bayi: dua tangan yang masih mulus
    N1['full']=1;kamarapi();bahanapi(.6);[apr(x,y,z,w_,h_,r_) for x,y,z,w_,h_,r_ in((-1.3,.5,.2,1.6,2.6,1.0),(1.3,.5,.2,1.6,2.6,-1.0),(-.9,-1.4,.3,1.6,2.4,2.5),(.9,-1.4,.3,1.6,2.4,-2.5),(0,-1.9,.6,2.2,2.6,pi))]
    lapi((-1.1,.4,1.3),(0,-.4,1.4),38);lapi((1.1,.3,1.5),(0,-.4,1.4),44);lapi((0,-1.4,2.4),(0,-.5,1.5),46);lampu((.1,.45,.75),(0,-.35,1.45),7,.4,(1,.76,.55));H=ayah(0);H.o.location=(0,-.82,0);H.o.rotation_euler=(0,0,pi)
    def upd(t):
        bakar(t);u=ez((t-.12)/1.45);s=sn(t*4);bpy.context.view_layer.update();TL,TR=[V((sg*.33,-.44,1.02)).lerp(V((sg*.150,-.36,.955)),u) for sg in(-1,1)];d=lambda sg:ld(H,V((-.30*sg,.85,-.10)));diri(H,root=((0,-.02,-.05),(.32,0,0)),spine=(.46,0,.01*s),neck=(.18,0,0),head=(.20,.10+.03*s,.04),look=(0,-.10),cemas=1.0,naik=.45,lid=.06,jaw=.10+.04*s,senyum=.35*ez((t-.7)/.8),**{'hand.L':(li(H,TL),(1,.3,-.3),d(-1),ld(H,V((1,.25,.15)))),'hand.R':(li(H,TR),(-1,.3,-.3),d(1),ld(H,V((-1,.25,.15)))),'curl.L':(.12,.16,.20,.25,.30),'curl.R':(.12,.16,.20,.25,.30)});kamera((0,.10,.60),(0,.08,.62),(0,-.62,1.40),(0,-.62,1.385),t/2.1,30,(0,-.30,1.25),5.6,t,.010)
elif shot=='C2':   # balok jatuh, ditahan
    N1['full']=1;kamarapi();boks();K=bayi();terlentang(K,0,-.18,.555,1.);tbayi(K,0,lid=.2);[apr(x,y,z,w_,h_,r_) for x,y,z,w_,h_,r_ in((-1.3,1.3,0,1.8,2.6,.1),(.2,1.8,0,2.2,2.4,0),(1.5,1.2,0,1.6,2.4,-.2),(-1.6,.2,0,1.2,1.5,.9),(1.7,-.2,0,1.0,1.4,-.9))];lapi((-1.3,1.0,1.5),(0,0,1),52);lapi((1.5,.9,1.3),(0,0,1),46);lampu((-1.0,-1.9,1.9),(0,0,1),18,.8,(1,.70,.48));H=ayah(0);H.o.location=(-.52,.05,0);H.o.rotation_euler=(0,0,pi/2);BL=emp();bm=mat('arangb',(.022,.015,.012),.95,noise=.5,scale=9,bump=1,bscale=16);box('bl',(0,0,0),(2.3,.13,.15),bm,.01,par=BL);_N=bm.node_tree.nodes;_L=bm.node_tree.links;_B=bsdf(bm);_c=_N.new('ShaderNodeTexCoord');_v=_N.new('ShaderNodeTexVoronoi');_v.feature='DISTANCE_TO_EDGE';_v.inputs['Scale'].default_value=26;_n=_N.new('ShaderNodeTexNoise');_n.inputs['Scale'].default_value=5;_n.inputs['Detail'].default_value=5;_L.new(_c.outputs['Object'],_n.inputs['Vector']);_mx=_N.new('ShaderNodeVectorMath');_mx.operation='MULTIPLY_ADD';_L.new(_n.outputs[1],_mx.inputs[0]);_mx.inputs[1].default_value=(.12,)*3;_L.new(_c.outputs['Object'],_mx.inputs[2]);_L.new(_mx.outputs[0],_v.inputs['Vector']);_r=_N.new('ShaderNodeMapRange');_r.inputs[1].default_value=0;_r.inputs[2].default_value=.020;_r.inputs[3].default_value=1;_r.inputs[4].default_value=0;_L.new(_v.outputs[0],_r.inputs[0]);_q=_N.new('ShaderNodeMapRange');_q.inputs[1].default_value=.52;_q.inputs[2].default_value=.62;_L.new(_n.outputs[0],_q.inputs[0]);_m=_N.new('ShaderNodeMath');_m.operation='MULTIPLY';_L.new(_r.outputs[0],_m.inputs[0]);_L.new(_q.outputs[0],_m.inputs[1]);_g=_N.new('ShaderNodeMath');_g.operation='MULTIPLY';_L.new(_m.outputs[0],_g.inputs[0]);_g.inputs[1].default_value=2.2;_L.new(_g.outputs[0],_B.inputs['Emission Strength']);_B.inputs['Emission Color'].default_value=(1,.16,.015,1);[apr(x,0,.04,.7,.75,0,BL) for x in(-.8,-.2,.45,.9)];BLl=lapi((.3,-.3,1.9),(-.2,0,1.0),24,.5);HT_=TB(2)
    def upd(t):
        bakar(t);q=t-HT_;jt=min(1,max(0,(t-HT_+.34)/.34));z=2.85-1.285*jt**2 if q<0 else 1.565-.055*math.exp(-6*q)*cs(q*26)*1.0-.02*min(1,q);r_=.55*(1-jt)+.10;BL.location=(.22,-.02,z);BL.rotation_euler=(.0,r_-.04,.12);a_=ez((t-HT_+.42)/.30);im=math.exp(-5*max(0,q))*(q>0);s=sn(t*40)*.006*(q>0);bpy.context.view_layer.update();T1=V((-.12,-.16,1.02)).lerp(V((-.30,-.150,z-.108 if q>-.05 else 1.40)),a_);T2=V((-.12,.16,1.02)).lerp(V((-.20,.045,z-.112 if q>-.05 else 1.40)),a_);diri(H,root=((0,-.02,-.10-.05*im),(.10+.05*im,0,0)),spine=(.16+.10*im,0,s),neck=(-.05-.25*a_,0,0),head=(-.05-.22*a_,.08,0),cemas=1.1,naik=-.1+.4*(1-a_),lid=.30*a_+.25*im,jaw=.15+.45*a_,bahu=.22*a_,**{'hand.R':(li(H,T1),(-1,.2,-.5),ld(H,V((.7,-.1,.35)).lerp(V((.75,.42,.14)),a_)),ld(H,V((-.1,0,1)))),'hand.L':(li(H,T2),(1,.2,-.5),ld(H,V((.7,.1,.35)).lerp(V((.75,-.42,.14)),a_)),ld(H,V((-.1,0,1)))),'curl.L':.25,'curl.R':.25,'foot.L':((.14,-.10,H.H['foot.L'].z),(.12,-1,0)),'foot.R':((-.14,.34,H.H['foot.L'].z),(-.12,-1,0))});kamera((.42,-2.35,1.22),(.30,-2.02,1.16),(-.12,0,1.18),(-.10,0,1.14),t/2.1,33,None,2.8,t,.008+.05*im)
elif shot=='C3':   # keluar dari api, gerak lambat
    exec(compile("def rumahk"+_vi.split("def rumahk",1)[1].split("def bakar",1)[0],'rumahk','exec'));N1['full']=1;box('lt',(0,4,-.05),(40,40,.1),mat('tnh',(.075,.062,.05),.9,noise=.3,scale=6,bump=.5,bscale=30),0);dunia((.035,.06,.14),.45);E_=rumahk(0,4.4,(.42,.36,.28));[apr(*q) for q in((-1.35,4.25,.75,1.3,2.6),(1.35,4.25,.75,1.3,2.6),(0,4.33,.05,1.15,2.6),(-1.2,5.0,2.8,2.3,2.8),(1.2,5.0,2.8,2.3,2.8),(0,5.6,3.1,3,3.5),(-2.3,3.4,0,1.3,1.2),(2.3,3.5,0,1.3,1.1))];lapi((0,4.0,1.7),(0,.5,1.2),300,1.2);lapi((-1.4,3.6,1.6),(0,1,1.2),130);lapi((1.4,3.6,1.6),(0,1,1.2),130);lampu((-.9,-2.6,1.9),(0,.6,1.3),62,.9,(1,.72,.52));H=ayah(0);bsdf(bpy.data.materials['ayah_baju']).inputs['Base Color'].links and None;K=bayi()
    def upd(t):
        bakar(t*1.0);w_=t*2*pi*.70+.4;s=sn(w_);H.o.location=(.02*s,2.35-.80*t,0);p=dict(root=((.02*s,0,-.05+.02*abs(cs(w_))),(.08,0,.05*s)),spine=(.10,0,-.05*s),neck=(.08,0,0),head=(.16-.05*ez((t-1.2)/.8),.10,.06),look=(.05,-.15),cemas=1.1,naik=.5,lid=.12,jaw=.14,bahu=.08,**peluk(H,K,t));p.update(jl(H,w_,.24,tinggi=.12));H.pose(p);taruhbayi(H,K);tbayi(K,t,lid=.55,head=(.05,0,-.30));kamera((.18,-2.35,1.02),(.05,-1.95,1.22),(0,1.6,1.40),(0,1.0,1.32),t/2.15,38,(0,H.o.location.y-.15,1.3),2.8,t,.006)
elif shot=='FK':   # foto untuk koran
    N1['full']=1;dunia((.5,.5,.5),.35);box('lt',(0,2,-.05),(12,12,.1),mat('ltf',(.12,.11,.10),.9),0);w=mat('dkf',(.16,.14,.13),.95,noise=.5,scale=2.5);box('bk',(0,2.6,1.5),(8,.1,3),w,0);[box('ku',(x,1.9,z),(2.4,.12,.14),mat('arf',(.02,.02,.02),1,noise=.4,scale=9),.01,rot=(0,r_,0)) for x,z,r_ in((-.9,1.7,.6),(.95,1.55,-.5),(-1.1,1.1,-.2),(1.1,2.0,.25))];box('pt',(-.95,2.5,1.0),(.8,.1,2.0),mat('gf',(.01,.01,.01),1),0);lampu((-1.0,-2.2,1.9),(0,0,1.3),95,.8,(1,1,1));lampu((1.6,.9,2.2),(0,0,1.4),40,.5,(1,1,1));H=ayah(0);K=bayi()
    perban(H)
    def upd(t):
        diri(H,neck=(.06,0,-.04),head=(.05,.04,-.05),cemas=.8,naik=.3,lid=.1,**peluk(H,K,t));taruhbayi(H,K);tbayi(K,t,lid=.8,head=(.05,0,-.35));kamera((0,-2.5,1.30),(0,-2.5,1.30),(.0,0,1.30),(.0,0,1.30),0,52,(0,-.2,1.3),5.6,0,0)
elif shot=='C4':   # jari kecil menggenggam
    N1['full']=1;bahanapi(.40);dunia((.6,.28,.12),.07);[apr(*q) for q in((-.5,1.3,-.3,1.1,1.6),(.5,1.4,-.3,1.2,1.7),(0,1.8,-.4,2,2.0))];lapi((-.6,.7,.5),(0,0,.0),9,.4);lapi((.7,.6,.3),(0,0,.0),8,.4);lampu((-.1,-.8,.6),(-.05,0,0),7,.35,(1,.80,.62));H=ayah(0);K=bayi(0);bl=mat('slk',(.25,.55,.62),.95,bump=.5,bscale=25,sheen=.5);gambar(bl,'selimut.png');box('sl',(0,.32,-.20),(1.6,.5,.12),mat('slk2',(.18,.42,.48),.95,bump=.6,bscale=22,sheen=.5),.05)
    def upd(t):
        bakar(t);s=sn(t*2*pi/2.1);g=ez(t/.8);H.o.location=(-.62,-.08,-1.12);H.o.rotation_euler=(0,0,pi/2);bpy.context.view_layer.update();T1=V((-.135,0,.012+.002*s));diri(H,root=((0,0,0),(.12,0,0)),spine=(.1,0,0),**{'hand.R':(li(H,T1),(-1,.3,-.6),ld(H,V((1,.04,-.02))),ld(H,V((.05,1,-.45)))),'curl.R':(.35,.06,.62,.74,.82),'hand.L':((.4,.3,.9),(1,.5,0))});bpy.context.view_layer.update();EV=lambda n,d:float(os.environ.get(n,d))
        fg=lambda n,h=H:(h.o.matrix_world@h.pm[n]).translation;uj=lambda n,h=H:h.o.matrix_world@h.pm[n]@h.rest[n].inverted()@h.TL[n];p1,p2=fg('finger2-2.R'),uj('finger2-3.R');ax=(p2-p1).normalized();tj=p1.lerp(p2,EV('TJ',.34));K.o.matrix_world=__import__('mathutils').Matrix();bpy.context.view_layer.update();nk=K.H['neck01'].z
        q_=EV('Q1',.62)-.16*(1-g);tbayi(K,t,**{'hand.R':((-.115,-.150,nk-.03),(-1,.2,-.6),(0,-.25,1),(0,-1,-.25)),'curl.R':(EV('Q0',1.0)*(.6+.4*g),q_,q_+.03,q_+.06,q_+.09),'hand.L':((.16,.02,nk-.20),(1,.3,-.4))});bpy.context.view_layer.update()
        kn=[fg(f'finger{i}-1.R',K) for i in(2,3,4,5)];ct=sum((fg(f'finger{i}-{j}.R',K) for i in(2,3,4,5) for j in(1,2,3)),V())+sum((uj(f'finger{i}-3.R',K) for i in(2,3,4,5)),V());ct/=16;a2=(kn[0]-kn[3]).normalized()*EV('SG',1);wr=fg('wrist.R',K)-ct;wr=(wr-a2*wr.dot(a2)).normalized();tw=V((0,EV('WY',-.5),-1));tw=(tw-ax*tw.dot(ax)).normalized()
        from mathutils import Matrix as Mx
        A_=Mx((a2,wr,a2.cross(wr))).transposed();B_=Mx((ax,tw,ax.cross(tw))).transposed();R3=B_@A_.transposed();tip=tj;K.o.rotation_mode='QUATERNION';K.o.matrix_world=Mx.Translation(tj+V((0,0,0)))@R3.to_4x4()@Mx.Translation(-ct)
        kamera((.01,-.50,.10),(.01,-.42,.07),(-.012,0,-.018),(-.012,0,-.018),t/2.1,60,tuple(tip),3.2,t,.002)
elif shot in('D0','D1','D2','D3'):   # wisuda
    matahari((1,.80,.55),2.7,(-4,-2.6,3.4),((.66,.76,.92),.60),.04);box('lt',(0,6,-.05),(40,30,.1),mat('pvw',(.46,.42,.37),.8,noise=.08,scale=4),0);w=mat('gdw',(.74,.68,.58),.9,noise=.05,scale=2);box('gd',(0,14,3.5),(26,.4,7),w,0);[cyl('kl',(-9+3*i,13.0,3.2),.32,6.4,mat('klm',(.82,.78,.70),.8),bev=0) for i in range(7)];[box('jw',(-7.5+3*i,13.7,3),(1.5,.1,3.4),mat('jww',(.18,.22,.26),.15,coat=.7),0) for i in range(6)];[sph('dn',(x,y,z),r_,mat(f'dnw{i%2}',[(.07,.18,.045),(.10,.24,.06)][i%2],.85,noise=.5,scale=8,bump=.6,bscale=18),noise=.6,seed=20+i) for i,(x,y,z,r_) in enumerate(((-5,10,3.4,1.6),(5.2,10.5,3.6,1.7),(-7,9,2.6,1.4),(7,9.4,2.8,1.4)))]
    for i in range(46):x=R.uniform(-5,5);y=R.uniform(8,12.5);z=R.uniform(2.6,6);sph('bln',(x,y,z),.14,mat(f'bl{(i//2)%4}',[(.85,.62,.22),(.80,.78,.74),(.55,.16,.16),(.20,.30,.48)][(i//2)%4],.25,coat=.7),(1,1,1.2)) if i%2 else None
    GR=[]
    if shot in('D0','D1'):
        for i,(x,y,r_) in enumerate(((-1.35,3.6,.5),(-1.9,4.2,1.2),(1.5,3.9,-.6),(2.1,4.4,-1.4),(-.9,5.6,2.6),(1.0,6.0,2.9))):
            q=putri(4,f'gr{i}') if i in(0,2,4) else orang(i);q.o.location=(x,y,0);q.o.rotation_euler=(0,0,r_);GR.append(q)
    if shot=='D0':
        H=ayah(2);H.o.location=(.0,1.5,0);lampu((-1.6,-1.2,2.2),(0,1.4,1.3),40,1.1,(1,.88,.74));Q=[putri(4,'fg0'),orang(2)];Q[0].o.location=(-.95,-.10,0);Q[0].o.rotation_euler=(0,0,1.9);Q[1].o.location=(.50,-.10,0);Q[1].o.rotation_euler=(0,0,-2.0);HM[:]=[H]+Q+GR
        def upd(t):
            s=sn(t*2.6)
            for i,q in enumerate(Q+GR):diri(q,root=((.012*sn(t*2.2+i),0,0),(0,0,.04*sn(t*1.8+i))),head=(0,.04*sn(t*2.4+i*2),.10*sn(t*1.5+i)),senyum=1.2)
            diri(H,root=((.004*s,0,.002*s),(0,0,0)),neck=(.0,0,.04),head=(-.02,.06,.05),look=(.06,.02),senyum=.85+.2*ez(t/1.6),cemas=.75,naik=.45,lid=.10,**saku(H));kamera((.05,-2.3,1.48),(.03,-1.75,1.48),(0,1.5,1.38),(0,1.5,1.42),t/2.15,48,(0,1.4,1.5),2.0,t,.004)
    elif shot=='D1':
        N1['full']=1;K=putri(4);lampu((-1.5,-1.8,2.2),(0,.6,1.3),44,1.1,(1,.90,.78));HM[:]=[K]+GR
        def upd(t):
            w_=t*2*pi*.95;s=sn(w_);K.o.location=(.0,1.75-.72*t,0)
            for i,q in enumerate(GR):diri(q,root=((.012*sn(t*2.2+i),0,0),(0,0,.04*sn(t*1.8+i))),head=(0,.04*sn(t*2.4+i*2),.10*sn(t*1.5+i)),senyum=1.2)
            p=dict(root=((.012*s,0,-.02+.012*abs(cs(w_))),(.03,0,.05*s)),neck=(-.02,0,0),head=(-.02,.04,.02),cemas=.35,naik=.5,senyum=.55,lid=.06,jaw=.10+.04*sn(t*5),bahu=.05,**{'hand.L':((.215,-.05+.10*s,.80),(.5,1,0),(0,-.25,-1),(-1,0,0)),'hand.R':((-.215,-.05-.10*s,.80),(-.5,1,0),(0,-.25,-1),(1,0,0)),'curl.L':.45,'curl.R':.45});p.update(jl(K,w_,.17,tinggi=.07));K.pose(p);kamera((.05,-1.30,1.42),(.03,-1.42,1.42),(0,1.6,1.32),(0,.6,1.34),t/2.15,44,(0,K.o.location.y-.08,1.45),2.2,t,.006)
    else:
        H=ayah(2);K=putri(4);H.o.location=(-.33,0,0);H.o.rotation_euler=(0,0,pi/2-.42);K.o.location=(.33,0,0);K.o.rotation_euler=(0,0,-pi/2+.42);lampu((-.3,-2.2,2.2),(0,0,1.3),46,1.1,(1,.90,.78));bpy.context.view_layer.update();hz=H.H['upperleg01.L'].z
        def upd(t):
            t0=t;t=t+(3 if nama=='D3' else 1.3 if nama=='D2b' else 0)
            u=ez((t-.35)/1.15);k=ez((t-1.2)/.8);s=sn(t*2.4);bpy.context.view_layer.update();sk=saku(H);PG=V((.0,-.20,1.065+.003*s));res={}
            for q,sg,dy in(('.L',1,.055),('.R',-1,-.055)):p0=wd(H,sk['hand'+q][0]);p1=PG+V((-.088,dy,-.014));m_=p0.lerp(p1,u)+V((0,-.10,.02))*sn(pi*u);res['hand'+q]=(li(H,m_),(sg,.4,-.5),tuple(V(ld(H,(1,-dy*2.5,.10)))*u+V((0,-.25,-1))*(1-u)),tuple(V(ld(H,(0,-.1,1 if q=='.R' else 1)))*u+V((-sg,0,0))*(1-u)));res['curl'+q]=.8-.50*u
            kr={}
            for q,sg,dy in(('.L',1,-.060),('.R',-1,.060)):p0=wd(K,(sg*.24,-.10,.92));w_=ez((t-.05)/.40);p1=(wd(H,sk['hand.L' if dy>0 else 'hand.R'][0])+V((.12,-.06,.05))).lerp(PG+V((float(os.environ.get('GX','-.005')),dy*float(os.environ.get('GY','.6')),float(os.environ.get('GZ','.042')))),u);kr['hand'+q]=(li(K,p0.lerp(p1,w_)),(sg,.4,-.5),ld(K,(-1,-dy*2,-.05)),ld(K,(0,.0,-1)));c_=.25+.25*u;kr['curl'+q]=(c_*(1-u)+u*float(os.environ.get('GT','-.4')),c_,c_+.04*u,c_+.08*u,c_+.12*u)
            diri(H,neck=(.10-.06*k,0,-.02),head=(.22*(1-k)+.02,.03,.0),look=(0,-.12*(1-k)),cemas=1.1,naik=.55,senyum=.25+.75*k,lid=.20-.12*k,jaw=0,**res);diri(K,neck=(.08,0,0),head=(.16-.12*ez((t-.9)/.6)+.015*s,-.05,0),look=(0,-.10*(1-k)),cemas=.35,naik=.5,senyum=.45+.35*k,lid=.14,jaw=.05+.15*abs(sn(t*7.4))*(t>.55),bahu=.05,**kr);kamera((.0,-2.15,1.36),(.0,-1.72,1.36),(0,0,1.24),(0,0,1.28),ez(t/2.5),42,(0,-.10,1.35),3.2,t,.004) if nama=='D2' else kamera((.05,-1.12,1.24),(.03,-.98,1.21),(-.01,-.20,1.065),(-.01,-.20,1.065),t0/3,62,(0,-.24,1.07),3.0,t0,.002)
_upd=upd
def upd(t):_T[0]=t;_upd(t)
shot2=shot;_tail=_p.split("if not S.camera",1)[1].replace("C.transparent_max_bounces=6","C.transparent_max_bounces=20")
if not S.camera:upd(0)
sh_=shot;shot=nama
if nama=='A5b':lampu((-1.5,7.0,2.2),(.05,8.7,1.35),34,.7,(1,.72,.46))
if nama=='A6':lampu((-.75,-.75,.95),(0,.03,.88),4.2,.35,(1,.74,.48))
if nama=='D2b':lampu((.2,-1.6,1.8),(-.3,0,1.45),12,.6,(1,.86,.70))
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_tail,'akhir','exec'))
