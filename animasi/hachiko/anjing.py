"""Hachiko: anjing Akita buatan sendiri. Bentuk = gabungan halus gumpalan (SDF) -> jala, tulang sendiri, bulu per helai yang ikut badan.
Hadap -y, z atas, satuan meter. anjing(umur) umur: 'kecil','muda','dewasa','tua'. h.pose(dict)"""
DOGC='/home/user/animasi/hachiko/model/'
_rx=lambda a:M.Rotation(a,3,'X');_ry=lambda a:M.Rotation(a,3,'Y');_rz=lambda a:M.Rotation(a,3,'Z')
PRM=dict(   # panjang badan, tinggi kaki, tebal, skala kepala, moncong, mata, kuping, ekor, skala akhir, pucat
 dewasa=dict(b=1.,k=.94,tb=1.13,hs=1.17,mz=1.,em=1.,ku=1.,ek=1.05,s=.96,pu=0.),
 muda=dict(b=.93,k=.90,tb=1.05,hs=1.22,mz=.92,em=1.10,ku=1.0,ek=.92,s=.82,pu=0.),
 kecil=dict(b=.70,k=.52,tb=.98,hs=1.36,mz=.62,em=1.38,ku=.80,ek=.55,s=.46,pu=.05),
 tua=dict(b=1.,k=.93,tb=1.12,hs=1.17,mz=1.,em=1.10,ku=1.,ek=1.,s=.96,pu=.30))
def _kap(P,a,b,ra,rb):
    a=np.array(a,np.float32);b=np.array(b,np.float32);d=b-a;t=np.clip(((P-a)@d)/max(1e-9,d@d),0,1);return np.sqrt(((P-a-t[:,None]*d)**2).sum(1))-(ra+(rb-ra)*t)
def _elp(P,c,r):
    r=np.array(r,np.float32);q=(P-np.array(c,np.float32))/r;k=np.sqrt((q*q).sum(1));k2=np.sqrt(((q/r)**2).sum(1))+1e-9;return k*(k-1)/k2
def rangka(u):
    q=PRM[u];b,k,hs,mz=q['b'],q['k'],q['hs'],q['mz'];tb=q['tb'];zb=.045+.475*k   # tinggi pinggul/bahu
    nn=.70 if u=='kecil' else .92;J=dict(pinggul=(0,.23*b,zb+.05),punggung=(0,.02*b,zb+.055),dada=(0,-.17*b,zb+.045),leher=(0,-.27*b,zb+.085),kepala=(0,-.27*b-.125*nn,zb+.085+.165*nn*(.8+.2*hs)))
    H=np.array(J['kepala']);J['rahang']=tuple(H+np.array([0,-.055,-.030])*hs)
    for g,n in((1,'L'),(-1,'R')):
        J['bahu'+n]=(g*.078*tb,-.215*b,zb-.02);J['siku'+n]=(g*.088*tb,-.165*b,.035+.30*k);J['tgn'+n]=(g*.082*tb,-.190*b,.035+.115*k);J['tpk'+n]=(g*.082*tb,-.205*b,.034)
        J['paha'+n]=(g*.072*tb,.235*b,zb-.01);J['lutut'+n]=(g*.092*tb,.150*b,.035+.285*k);J['tumit'+n]=(g*.082*tb,.305*b,.035+.135*k);J['tpb'+n]=(g*.082*tb,.275*b,.034)
    e=q['ek'];p=np.array([0,.31*b,zb+.085]);J['ek0']=tuple(p);a=1.15
    for i in range(1,8):p=p+np.array([0,cs(a),sn(a)])*.072*e;J[f'ek{i}']=tuple(p);a+=.70
    return J,q
IND=dict(pinggul=None,punggung='pinggul',dada='punggung',leher='dada',kepala='leher',rahang='kepala',**{f'ek{i}':('pinggul' if i==0 else f'ek{i-1}') for i in range(7)})
for _n in 'LR':IND.update({'bahu'+_n:'dada','siku'+_n:'bahu'+_n,'tgn'+_n:'siku'+_n,'tpk'+_n:'tgn'+_n,'paha'+_n:'pinggul','lutut'+_n:'paha'+_n,'tumit'+_n:'lutut'+_n,'tpb'+_n:'tumit'+_n})
TUL=list(IND)
def gumpal(J,q):   # [(tulang,jenis,data,k)]
    t=q['tb'];hs=q['hs'];mz=q['mz'];A=lambda n:np.array(J[n]);H=A('kepala');h=lambda x,y,z:tuple(H+np.array([x,y,z])*hs);G=[];kc=1 if q['k']>.7 else 0;b=q['b']
    G+=[('dada','e',(A('dada')+[0,-.02*b,-.055],(.112*t,.165*b,.150*t)),.05),('punggung','e',(A('punggung')+[0,.02*b,-.045],(.102*t,.175*b,.118*t)),.06),('pinggul','e',(A('pinggul')+[0,.01,-.035],(.100*t,.125*b,.118*t)),.05)]
    G+=[('leher','k',(A('leher')+[0,.03,-.045],H+np.array([0,.035,-.03])*hs,.112*t,.086*hs),.05),('dada','e',(A('leher')+[0,.0,-.12],(.085*t,.075,.105*t)),.05)]
    # kepala akita: tengkorak lebar, pipi penuh, moncong pendek tebal
    G+=[('kepala','e',(h(0,-.012,.018),np.array([.080,.088,.070])*hs),.03),('kepala','e',(h(0,-.052,.036),np.array([.050,.040,.034])*hs),.03)]
    for g in(1,-1):G+=[('kepala','e',(h(g*.045,-.018,-.022),np.array([.046,.056,.048])*hs),.028),('kepala','e',(h(g*.052,.012,-.030),np.array([.036,.046,.046])*hs),.030),('kepala','e',(h(g*.028,-.074,.026),np.array([.017,.016,.011])*hs),.012)]
    m=.105*mz;G+=[('kepala','k',(h(0,-.070,-.012),h(0,-.070-m,-.016),.039*hs,.0265*hs),.022),('kepala','e',(h(0,-.066-m,-.017),np.array([.0285,.026,.0215])*hs),.014)]
    for g,n in((1,'L'),(-1,'R')):
        G+=[('bahu'+n,'k',(A('bahu'+n)+[0,.0,.03],A('siku'+n),.066*t,.040*t),.035),('siku'+n,'k',(A('siku'+n),A('tgn'+n),.037*t,.027*t),.02),('tgn'+n,'k',(A('tgn'+n),A('tpk'+n)+[0,0,.004],.027*t,.026*t),.015),('tpk'+n,'e',(A('tpk'+n)+[0,-.022,-.006],(.033*t,.045*t,.027)),.015)]
        G+=[('paha'+n,'k',(A('paha'+n)+[0,.0,.0],A('lutut'+n),.092*t,.052*t),.035),('lutut'+n,'k',(A('lutut'+n),A('tumit'+n),.050*t,.027*t),.025),('tumit'+n,'k',(A('tumit'+n),A('tpb'+n)+[0,0,.004],.026*t,.025*t),.015),('tpb'+n,'e',(A('tpb'+n)+[0,-.024,-.006],(.032*t,.046*t,.026)),.015)]
        for f in(-1,0,1):
            for a_,L in(('tpk',1),('tpb',1)):c=A(a_+n)+[f*.017*t,-.055*t-.004*(f==0),-.010];G.append((a_+n,'e',(c,(.0125*t,.018*t,.0155)),.006))
    e=q['ek']**.6
    for i in range(7):G.append((f'ek{i}','k',(A(f'ek{i}'),A(f'ek{i+1}'),(.030+.022*sn(i/7*pi))*e,(.030+.022*sn((i+1)/7*pi))*e*(1 if i<6 else .6)),.02))
    return G
def rahangg(J,q):
    H=np.array(J['kepala']);hs=q['hs'];m=.100*q['mz'];h=lambda x,y,z:tuple(H+np.array([x,y,z])*hs);return [('rahang','k',(h(0,-.052,-.047),h(0,-.056-m,-.043),.027*hs,.0165*hs),.01)]
def nilai(P,G):
    d=None
    for _,j,a,k in G:
        x=_kap(P,*a) if j=='k' else _elp(P,*a)
        if d is None:d=x
        else:hh=np.maximum(k*1.6-np.abs(d-x),0)/(k*1.6);d=np.minimum(d,x)-hh*hh*k*1.6*.25
    return d
def jalasdf(G,r,lo,hi):
    from skimage.measure import marching_cubes
    ax=[np.arange(lo[i],hi[i]+r,r,dtype=np.float32) for i in range(3)];n=[len(a) for a in ax];V_=np.empty(n,np.float32)
    for i in range(n[0]):
        Y,Z=np.meshgrid(ax[1],ax[2],indexing='ij');P=np.stack([np.full(Y.size,ax[0][i],np.float32),Y.ravel(),Z.ravel()],1);V_[i]=nilai(P,G).reshape(n[1],n[2])
    v,f,nr,_=marching_cubes(V_,0,spacing=(r,)*3);v=v+np.array(lo);e=1e-3;g=np.stack([nilai((v+np.eye(3)[i]*e).astype(np.float32),G)-nilai((v-np.eye(3)[i]*e).astype(np.float32),G) for i in range(3)],1);g/=np.linalg.norm(g,axis=1)[:,None]+1e-9;return v,f[:,::-1].copy(),g
def bobotan(P,G,s=.026):
    W=np.zeros((len(P),len(TUL)),np.float32)
    for b,j,a,k in G:x=_kap(P,*a) if j=='k' else _elp(P,*a);i=TUL.index(b);W[:,i]=np.maximum(W[:,i],np.exp(-np.maximum(x+.02,0)/s))
    ix=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,ix,1);w/=w.sum(1)[:,None]+1e-12;return ix,w
_ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
EMS=np.array([.50,.245,.082]);PTH=np.array([.80,.70,.56]);GLP=np.array([.24,.115,.045])
def warnabulu(P,N_,ix,w,J,q):   # emas di punggung & kepala, krem di moncong, pipi, dada, perut, kaki, bawah ekor
    H=np.array(J['kepala']);hs=q['hs'];b=[TUL[i] for i in ix[:,0]];h=(P-H)/hs;kp=np.array([x in('kepala','rahang') for x in b]);kk=np.array([x[:-1] in('tgn','tpk','tumit','tpb') for x in b]);le=np.array([x[:-1] in('siku','lutut') for x in b]);ek=np.array([x[:2]=='ek' for x in b])
    pu=_ss(.25,-.45,N_[:,2])*.95                                    # sisi bawah krem
    dd=_ss(-.25,-.75,N_[:,1])*(P[:,1]<J['dada'][1])*.9;pu=np.maximum(pu,dd)
    ax=np.abs(h[:,0]);mk=np.maximum(_ss(-.078,-.100,h[:,1])*_ss(.012,-.004,h[:,2]+.10*(h[:,1]+.10)),np.maximum(_ss(-.012,-.034,h[:,2]),_ss(.034,.052,ax)*_ss(.010,-.016,h[:,2])*(h[:,1]<.03)))
    al=np.exp(-(((ax-.026)/.010)**2+((h[:,2]-.044)/.009)**2))*(h[:,1]<-.03)*.75;mk=np.maximum(mk,al)
    pu=np.where(kp,mk,pu);pu=np.where(kk,1.,pu);pu=np.where(le,np.maximum(pu,.35+.6*_ss(.30,.14,P[:,2]/max(.6,q['k']))),pu);pu=np.where(ek,_ss(-.15,.45,-(N_[:,1]*0)+np.where(N_[:,2]<0,.7,0)+.0)*.8,pu)
    C=EMS+(GLP-EMS)*(.45*_ss(.35,.95,N_[:,2])*(~kp)*(~kk))[:,None];C=np.where((kp&(h[:,1]<-.02)&(ax<.014))[:,None],C*.92,C);C=C+(PTH-C)*pu[:,None]
    tua=q['pu'];mt=np.where(kp,_ss(.055,-.01,h[:,2])*.55+.45,.55)*tua;C=C+(np.array([.72,.65,.56])-C)*mt[:,None];return C.astype(np.float32)
def modelanjing(u):
    f=f'{DOGC}{u}.npz'
    if os.path.exists(f):return dict(np.load(f))
    os.makedirs(DOGC,exist_ok=True);J,q=rangka(u);G=gumpal(J,q);v,fc,n=jalasdf(G,.0055 if q['k']>.7 else .0045,(-.24,-.66,-.01),(.24,.66,1.02));ix,w=bobotan(v,G);c=warnabulu(v,n,ix,w,J,q)
    G2=rahangg(J,q);v2,f2,n2=jalasdf(G2,.0035,(-.08,-.75,.2),(.08,0,1.));H=np.array(J['kepala'])
    # tempat mata: titik permukaan muka, bola mata sedikit masuk
    hv=(v-H)/q['hs'];d_=np.hypot(hv[:,0]-.0345,hv[:,2]-.0125)+np.where(hv[:,1]>-.03,1,0);pm=v[np.argmin(d_)];nm_=n[np.argmin(d_)];em=(pm-H)-nm_*.0150*q['hs']*q['em']*.42
    # bulu
    rg=np.random.default_rng(7);T=v[fc];ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);ct=T.mean(1);h=(ct-H)/q['hs'];hd=np.linalg.norm(h-np.array([0,-.06,0]),axis=1)<.13;B0=ix[fc[:,0],0];kk=np.isin(B0,[TUL.index(x+s) for x in('tgn','tpk','tumit','tpb') for s in 'LR']);ro=ar*np.where(hd,3.2,np.where(kk,1.7,1.));NS_=95000;k=rg.choice(len(fc),NS_,p=ro/ro.sum());r1=np.sqrt(rg.random(NS_));r2=rg.random(NS_);bc=np.stack([1-r1,r1*(1-r2),r1*r2],1);p=(T[k]*bc[...,None]).sum(1);nn=(n[fc[k]]*bc[...,None]).sum(1);nn/=np.linalg.norm(nn,axis=1)[:,None];iv=fc[k][np.arange(NS_),bc.argmax(1)]
    bi=ix[iv,0];h=(p-H)/q['hs'];nm=np.array(TUL)[bi];D_=np.tile(np.array([0,1.,-.35]),(NS_,1));L=np.full(NS_,.036);kp=np.isin(nm,['kepala','rahang']);lh=nm=='leher'
    D_[kp]=(h[kp]-np.array([0,-.16,-.01]));D_[kp]/=np.linalg.norm(D_[kp],axis=1)[:,None];L[kp]=.0125+.030*_ss(-.055,.045,h[kp,1]+.55*np.maximum(0,np.abs(h[kp,0])-.045));D_[lh]=[0,.75,-.75];L[lh]=.046
    for s in 'LR':
        for x,l in(('bahu',.028),('siku',.015),('tgn',.010),('tpk',.007),('paha',.034),('lutut',.020),('tumit',.010),('tpb',.007)):m=nm==x+s;D_[m]=[0,.25,-1] if x not in('tpk','tpb') else [0,-.8,-.4];L[m]=l
    for i in range(7):m=nm==f'ek{i}';a=np.array(J[f'ek{i+1}'])-np.array(J[f'ek{i}']);D_[m]=a/np.linalg.norm(a);L[m]=.050*q['ek']**.4
    kk2=L<.017;m=(nm=='dada')&(nn[:,1]<-.2);D_[m]=[0,-.1,-1];L[m]=.044
    L*=(.85 if q['k']>.7 else .80)*rg.uniform(.75,1.2,NS_);Sg=nilai
    D_=D_-nn*(D_*nn).sum(1)[:,None];D_/=np.linalg.norm(D_,axis=1)[:,None]+1e-6;cl=np.stack([np.sin(p[:,0]*170+p[:,2]*90),np.sin(p[:,1]*150+1),np.sin(p[:,2]*160+p[:,1]*110+2)],1)*.16;D_=D_+cl+rg.normal(size=(NS_,3))*.13;D_-=nn*(D_*nn).sum(1)[:,None];D_/=np.linalg.norm(D_,axis=1)[:,None]+1e-6;sd=np.cross(D_,nn);an=np.where(kp|kk2,.62,.46);wd=np.clip(L*.045,.0009,.0017)*rg.uniform(.8,1.25,NS_)
    a1=(nn*np.sin(an)[:,None]+D_*np.cos(an)[:,None]);p0=p-nn*.0015;p1=p0+a1*(L*.55)[:,None];p2=p1+(D_*.93+nn*.10+np.array([0,0,-.12]))*(L*.50)[:,None]
    S_=np.stack([p0-sd*wd[:,None],p0+sd*wd[:,None],p1+sd*(wd*.8)[:,None],p1-sd*(wd*.8)[:,None],p2],1)
    cb=c[iv]*rg.uniform(.80,1.22,(NS_,1));cs_=np.stack([cb*.62,cb*.62,cb*1.0,cb*1.0,np.minimum(cb*1.25+.02,1)],1)
    ok=np.ones(NS_,bool)
    for g in(1,-1):ok&=np.linalg.norm(p-H-em*np.array([g,1,1]),axis=1)>.0178*q['hs']*q['em']
    ho=H+np.array([0,-.066-.105*q['mz']-.024,-.008])*q['hs'];ok&=np.linalg.norm(p-ho,axis=1)>.019*q['hs']
    R=dict(v=v.astype(np.float32),f=fc.astype(np.int32),n=n.astype(np.float32),ix=ix,w=w,c=c,v2=v2.astype(np.float32),f2=f2.astype(np.int32),n2=n2.astype(np.float32),hs=S_[ok].astype(np.float32),hn=nn[ok].astype(np.float32),hc=cs_[ok].astype(np.float32),em=em.astype(np.float32),hi=ix[iv][ok],hw=w[iv][ok]);np.savez_compressed(f,**R);print('model',u,len(v),ok.sum(),flush=True);return R
def _jalacepat(n,v,f,m,smooth=1):
    me=bpy.data.meshes.new(n);k=f.shape[1];me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32));me.update(calc_edges=True);me.materials.append(m);smooth and me.shade_smooth();o=bpy.data.objects.new(n,me);S.collection.objects.link(o);return o
def _atv(me,n,a):
    x=me.attributes.get(n) or me.attributes.new(n,'FLOAT_VECTOR','POINT');x.data.foreach_set('vector',np.asarray(a,np.float32).ravel())
def bahanbulu():
    m=bpy.data.materials.get('bulu_a')
    if m:return m
    m=mat('bulu_a',(.5,.3,.1),.62);q=Simpul(m);B=bsdf(m);q.warna(q('ShaderNodeAttribute',attribute_name='wr',out=1));nr=q('ShaderNodeAttribute',attribute_name='nr',out=1);vn=m.node_tree.nodes.new('ShaderNodeVectorMath');vn.operation='NORMALIZE';
    ge=m.node_tree.nodes.new('ShaderNodeNewGeometry');dt=m.node_tree.nodes.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';q.L.new(nr,dt.inputs[0]);q.L.new(ge.outputs['Incoming'],dt.inputs[1]);k=q.mt('MULTIPLY',q.mt('MAXIMUM',q.mt('SUBTRACT',.40,dt.outputs['Value']),0.),1.25);sc=m.node_tree.nodes.new('ShaderNodeVectorMath');sc.operation='SCALE';q.L.new(ge.outputs['Incoming'],sc.inputs[0]);q.L.new(k,sc.inputs['Scale']);ad=m.node_tree.nodes.new('ShaderNodeVectorMath');ad.operation='ADD';q.L.new(nr,ad.inputs[0]);q.L.new(sc.outputs[0],ad.inputs[1]);q.L.new(ad.outputs[0],vn.inputs[0]);q.L.new(vn.outputs[0],B.inputs['Normal']);B.inputs['Specular IOR Level'].default_value=.22;B.inputs['Sheen Weight'].default_value=.35;B.inputs['Sheen Roughness'].default_value=.45;t=q('ShaderNodeBsdfTranslucent',{0:q('ShaderNodeAttribute',attribute_name='wr',out=1)});neg=m.node_tree.nodes.new('ShaderNodeVectorMath');neg.operation='SCALE';neg.inputs['Scale'].default_value=-1;q.L.new(vn.outputs[0],neg.inputs[0]);q.L.new(neg.outputs[0],t.node.inputs['Normal']);x=m.node_tree.nodes.new('ShaderNodeAddShader');out=next(n_ for n_ in m.node_tree.nodes if n_.type=='OUTPUT_MATERIAL');q.L.new(B.outputs[0],x.inputs[0]);q.L.new(t,x.inputs[1]);q.L.new(x.outputs[0],out.inputs[0]);return m
class Anjing:
    def __init__(s,u='dewasa'):
        s.u=u;s.J,s.q=rangka(u);D=s.D=dict(modelanjing(u));_h=D['hc'].copy();_h[:,:2]*=1.42;D['hc']=_h;s.sk=s.q['s'];s.par={k:p for k,p in IND.items()};m=bahanbulu();s.o=_jalacepat('anj',D['v'],D['f'],m);_atv(s.o.data,'wr',D['c']*.80);nh=len(D['hs']);i=np.arange(nh)[:,None]*5;s.b=_jalacepat('anjbulu',D['hs'].reshape(-1,3),np.concatenate([i+[[0,1,2]],i+[[0,2,3]],i+[[3,2,4]]]),m,0);_atv(s.b.data,'wr',D['hc'].reshape(-1,3));s.rh=_jalacepat('anjrh',D['v2'],D['f2'],m);_atv(s.rh.data,'wr',np.tile(PTH*.72,(len(D['v2']),1)));s.kepala()
    def kepala(s):
        q=s.q;hs=q['hs'];H=np.array(s.J['kepala']);s.em=[];s.lid=[];E=lambda n:emp();s.ek=emp();s.er=emp();hit=mat('hdg',(.006,.005,.006),.42,coat=.12,bump=.18,bscale=260);bsdf(hit).inputs['Specular IOR Level'].default_value=.3;R=.0150*hs*q['em'];mt=mat('mta',(.030,.012,.005),.05,coat=1.);pp=mat('pup',(.004,.003,.003),.05,coat=1.);kl=mat('klp'+s.u,(.36,.185,.075) if q['pu']<.3 else (.42,.29,.19),.75,sheen=.3);kg_=mat('klpg',(.030,.018,.013),.5);gl=NS('kilat',(1,.97,.92),5.)
        s.pm=[];s.mp=[]
        for g in(1,-1):
            c=(g*float(s.D['em'][0]),float(s.D['em'][1]),float(s.D['em'][2]));e=emp(c);e.parent=s.ek;e.rotation_euler=(0,0,g*.42);i=emp((0,0,0));i.parent=e;sph('bm',(0,0,0),R,mt,par=i);sph('bp',(0,-R*.44,0),R*.62,pp,par=i);o1=sph('kl',(-.30*R*1,-R*.93,R*.38),R*.17,gl,par=e);o2=sph('kl2',(.32*R,-R*.95,-R*.22),R*.075,gl,par=e)
            for o in(o1,o2):o.visible_shadow=False;o.visible_diffuse=False
            L=[]
            for a in(1,-1):   # kelopak: separuh bola
                vs=[];fs=[];nu,nv=20,8;r=R*1.10
                for j in range(nv+1):
                    for k in range(nu+1):f=pi*k/nu;t=pi/2*j/nv;vs.append((r*cs(f),-r*sn(f)*cs(t),a*r*sn(f)*sn(t)))
                fs=[((nu+1)*j+k,(nu+1)*j+k+1,(nu+1)*(j+1)+k+1,(nu+1)*(j+1)+k) for j in range(nv) for k in range(nu)];o=ob('klp',vs,fs,kl,e);o.data.materials.append(kg_);[setattr(o.data.polygons[z_],'material_index',1) for z_ in range(nu)];L.append(o)
            s.em.append((e,i));s.lid.append(L);s.mp+=[o1,o2]
        # hidung
        m=.105*q['mz'];c=(0,(-.066-m-.0225)*hs,-.0075*hs);o=sph('hd',c,.0165*hs,hit,(1.12,.78,.82),par=s.ek)
        for g in(1,-1):sph('hl',(g*.0075*hs,c[1]-.0112*hs,c[2]-.0025*hs),.0036*hs,mat('hll',(.001,.001,.001),.9),(1,.7,1.15),par=s.ek)
        ld=mat('ldh',(.62,.17,.17),.35,coat=.4);jh=np.array(s.J['rahang'])-H;s.ld=emp();s.ld.parent=s.er;s.jh=jh;yy=-.045*hs-m*.45*hs
        s.lt=sph('ldo',(0,(-.030-.055*q['mz'])*hs,.008*hs),.017*hs,ld,(.95,2.5*max(.75,q['mz']),.30),par=s.er)
        sph('rgg',(0,(-.022-.05*q['mz'])*hs,.004*hs),.0165*hs,mat('rgd',(.03,.006,.008),.8),(1.05,2.6*max(.75,q['mz']),.42),par=s.er)
        # kuping: segitiga tebal condong ke depan
        s.kup=[];cl=warnak=(EMS*(1-.45*q['pu'])+np.array([.7,.62,.52])*.45*q['pu']);ml=mat('kpl_'+s.u,tuple(cl*.92),.8,sheen=.4,noise=.12,scale=60);md=mat('kpd',(.55,.34,.27),.8);K=q['ku']*hs;bl=bahanbulu();rg=np.random.default_rng(4)
        for g in(1,-1):
            e=emp((g*.050*hs,-.004*hs,.062*hs));e.parent=s.ek;vs=[];fs=[];nz_=10;nr=16
            def tk(z,a,r_=1.):   # penampang kuping pada tinggi z 0..1
                w=.034*K*(1-z)**.72*(1+.10*sn(z*pi))+.002*K;return V((w*cs(a)*r_+g*.004*K*z,(.40*w*sn(a) if sn(a)>0 else -.05*w*sn(a)*0+.10*w*sn(a)-.0+.30*w*(1-cs(a)**2)*.8)*r_-.016*K*z*z,.074*K*z-.012*K*(1-z)))
            for j in range(nz_+1):
                for k in range(nr):vs.append(tk(j/nz_,2*pi*k/nr))
                if j:fs+=[((j-1)*nr+k,(j-1)*nr+(k+1)%nr,j*nr+(k+1)%nr,j*nr+k) for k in range(nr)]
            ob('kp',vs,fs,ml,e)
            hv=[];hc=[];hn=[]
            for _ in range(2600):
                z=rg.random()**1.15*.97;a=rg.uniform(0,2*pi);p=tk(z,a);dl=(-sn(a)*-1);dp=sn(a)<-.15;up=(tk(min(1,z+.05),a)-p).normalized();n_=V((cs(a),sn(a)*1.2,.12)).normalized();tl=up.cross(n_).normalized();l=K*rg.uniform(.007,.014)*(1.5 if dp and abs(cs(a))>.75 else .8);w=.0010*K;d_=(up*.9+n_*.35+tl*rg.normal()*.25).normalized();hv+=[p-tl*w,p+tl*w,p+d_*l*.6+tl*w*.7,p+d_*l*.6-tl*w*.7,p+d_*l+up*l*.15];cc=(np.array([.60,.40,.31]) if dp and abs(cs(a))<.62 else cl)*rg.uniform(.8,1.2);hc+=[cc*.7,cc*.7,cc,cc,cc*1.15];hn+=[tuple(n_)]*5
            i=np.arange(2600)[:,None]*5;o=_jalacepat('kpb',np.array([tuple(v) for v in hv],np.float32),np.concatenate([i+[[0,1,2]],i+[[0,2,3]],i+[[3,2,4]]]),bl,0);_atv(o.data,'wr',np.array(hc));o.parent=e;s.kup.append((e,o,np.array(hn,np.float32)))
    def pose(s,p):
        """root(x,y,z geser pinggul) rz arah; pit angguk badan, rol; sp(x,y,z) lengkung punggung; lh, kp (x,y,z) leher & kepala; rh rahang; ku/kuL/kuR kuping turun 0..1; ek(x,z) ekor (x+: lurus/turun, z: kibas); lid 0..1; lk(x,z)
        dL dR bL bR = ((x,y,z) telapak lokal badan (tanpa skala akhir), sudut pergelangan)"""
        J={k:V(v) for k,v in s.J.items()};g=p.get;G={};X={};sp=g('sp',(0,0,0));RT_=_rz(0);E=lambda e:Euler(e).to_matrix();loc=dict(pinggul=E((g('pit',0),g('rol',0),g('yw',0))),punggung=E([a*.5 for a in sp]),dada=E([a*.5 for a in sp]),leher=E(g('lh',(0,0,0))),kepala=E(g('kp',(0,0,0))),rahang=_rx(g('rh',0)*.55));ek=g('ek',(0,0))
        for i in range(7):loc[f'ek{i}']=E((-ek[0]*(.55 if i==0 else .24)+g('ekg',0)*.05*i,0,ek[1]*(.55 if i==0 else .16)))
        r=V(g('root',(0,0,0)))
        for b in TUL:
            pa=IND[b]
            if b[:-1] in('bahu','siku','tgn','tpk','paha','lutut','tumit','tpb'):continue
            X[b]=(J[b]+r) if pa is None else X[pa]+G[pa]@(J[b]-J[pa]);G[b]=(G[pa] if pa else M.Identity(3))@loc.get(b,M.Identity(3))
        for n in 'LR':
            sg=1 if n=='L' else -1
            for a,b_,c,t,key,pol,ib in(('bahu','siku','tgn','tpk','d',V((sg*.10,1,-.1)),'dada'),('paha','lutut','tumit','tpb','b',V((sg*p.get('ltx',.16),-1,p.get('ltz',.35))),'pinggul')):
                A,B_,C,T=J[a+n],J[b_+n],J[c+n],J[t+n];df=(tuple(T),0.);tg,an=g(key+n,df)[:2];tg=V(tg);tw=g(key+n,df)[2] if len(g(key+n,df))>2 else 0;Rt=_rz(tw)@_rx(an);ps=C-T;hk=tg+Rt@ps;hp=X[ib]+G[ib]@(A-J[ib]);l1,l2=(B_-A).length,(C-B_).length;dv=hk-hp;d=min(max(dv.length,abs(l1-l2)+.004),(l1+l2)*.998);dv.normalize();ca=(l1*l1+d*d-l2*l2)/(2*l1*d);ca=max(-1,min(1,ca));sd=(pol-dv*pol.dot(dv)).normalized();kn=hp+(dv*ca+sd*math.sqrt(1-ca*ca))*l1;en=hp+dv*d;xx=V((1,0,0));ax=sd.cross(dv)
                hx=lambda v:(xx-v*xx.dot(v));rs=lambda q:basis(q,hx(q.normalized()));lat=(G[ib]@xx)
                pr=lambda q,o:basis(q,(lat-q.normalized()*lat.dot(q.normalized())))
                X[a+n]=hp;G[a+n]=pr(kn-hp,0)@rs(B_-A).inverted();X[b_+n]=kn;G[b_+n]=pr(en-kn,0)@rs(C-B_).inverted();X[c+n]=en;tp=en-Rt@ps;G[c+n]=Rt;X[t+n]=tp;G[t+n]=_rz(tw)@_rx(g('tk'+key+n,an*.0))
        sk=s.sk;W0=M.Translation(V(g('pos',(0,0,0))))@_rz(g('rz',0)).to_4x4()@M.Scale(sk,4);s.W0=W0;Mt=np.zeros((len(TUL),3,4),np.float32);R3=np.zeros((len(TUL),3,3),np.float32);w3=np.array(_rz(g('rz',0)))
        for i,b in enumerate(TUL):R3[i]=w3@np.array(G[b]);m4=W0@M.Translation(X[b])@G[b].to_4x4()@M.Translation(-J[b]);Mt[i]=np.array(m4)[:3]
        s.X=X;s.G=G;s.W=lambda b,q=None:W0@(X[b]+G[b]@(V(q) if q else V()))
        D=s.D
        def kulit(v,ix,w,n):
            A=(Mt[ix]*w[...,None,None]).sum(1);N_=np.einsum('nij,nj->ni',(R3[ix]*w[...,None,None]).sum(1),n)
            return A,N_
        A,N_=kulit(D['v'],D['ix'],D['w'],D['n']);v=np.einsum('nij,nj->ni',A[:,:,:3],D['v'])+A[:,:,3];s.o.data.vertices.foreach_set('co',v.ravel());_atv(s.o.data,'nr',N_);s.o.data.update();s.vv=v
        A,N_=kulit(None,D['hi'],D['hw'],D['hn']);v=np.einsum('nij,nkj->nki',A[:,:,:3],D['hs'])+A[:,None,:,3];s.b.data.vertices.foreach_set('co',v.astype(np.float32).ravel());_atv(s.b.data,'nr',np.repeat(N_,5,0));s.b.data.update()
        i=TUL.index('rahang');v=D['v2']@Mt[i][:,:3].T+Mt[i][:,3];s.rh.data.vertices.foreach_set('co',v.astype(np.float32).ravel());_atv(s.rh.data,'nr',D['n2']@R3[i].T);s.rh.data.update()
        s.ek.matrix_world=s.K=W0@M.Translation(X['kepala'])@G['kepala'].to_4x4();s.er.matrix_world=W0@M.Translation(X['rahang'])@G['rahang'].to_4x4();lk=g('lk',(0,0));ld=max(0,min(1,g('lid',0)));bl=g('belo',0)
        s.lt.location.y=(-.030-.055*s.q['mz'])*s.q['hs']-.020*g('ldh',0)*s.q['hs'];s.lt.rotation_euler=(.25*g('ldh',0),0,0)
        for (e,i_),L,sg in zip(s.em,s.lid,(1,-1)):i_.rotation_euler=(-lk[1],0,lk[0]);L[0].rotation_euler=(-1.0-.15*bl+ld*1.36+.30*g('sedih',0),sg*(-.05+.30*g('sedih',0))*(1-ld),0);L[1].rotation_euler=(1.12-.72*ld-.25*g('sipit',0),0,0)
        for o in s.mp:o.scale=(max(.001,1-1.6*ld) if ld<.6 else .001,)*3
        KM=np.array((_rz(g('rz',0))@G['kepala']))
        for (e,o,hn),sg,n in zip(s.kup,(1,-1),'LR'):kd=g('ku'+n,g('ku',0));lp=g('lp'+n,g('lp',0));e.rotation_euler=(.22-.62*kd+.35*lp,sg*(.16+.55*kd+1.15*lp),-sg*(.22+.35*kd));e.scale=(1,1,1-.12*lp);_atv(o.data,'nr',hn@(KM@np.array(e.rotation_euler.to_matrix())).T)
def kepalasaja(h):   # buang badan (tersembunyi di mantel)
    D=h.D=dict(h.D);ok=np.isin(D['ix'][:,0],[TUL.index('kepala'),TUL.index('leher')]);fk=ok[D['f']].all(1);hk=np.isin(D['hi'][:,0],[TUL.index('kepala'),TUL.index('leher')]);D['f']=D['f'][fk];D['hs'],D['hn'],D['hc'],D['hi'],D['hw']=[D[k][hk] for k in('hs','hn','hc','hi','hw')]
    m=bahanbulu();bpy.data.objects.remove(h.o);bpy.data.objects.remove(h.b);h.o=_jalacepat('anj',D['v'],D['f'],m);_atv(h.o.data,'wr',D['c']*.80);n=len(D['hs']);i=np.arange(n)[:,None]*5;h.b=_jalacepat('anjbulu',D['hs'].reshape(-1,3),np.concatenate([i+[[0,1,2]],i+[[0,2,3]],i+[[3,2,4]]]),m,0);_atv(h.b.data,'wr',D['hc'].reshape(-1,3))
def salju(h,k=.8,b=0):   # salju menempel di punggung & kepala
    D=h.D;f=lambda n:(_ss(.35,.8,n[:,2])*k)[:,None];c=D['c']*.80;c=c+(np.array([.85,.88,.94])-c)*f(D['n']);_atv(h.o.data,'wr',c);q=np.repeat(f(D['hn'])[:,None],5,1)*(np.random.default_rng(1).random((len(D['hn']),1,1))<.75);c=D['hc']+(np.array([.88,.91,.96])-D['hc'])*q;_atv(h.b.data,'wr',c.reshape(-1,3))
def basah(h,k=.55):_atv(h.o.data,'wr',h.D['c']*.8*k);_atv(h.b.data,'wr',h.D['hc'].reshape(-1,3)*k)
def perunggu(h,m):
    for o in(h.o,h.b,h.rh):o.data.materials.clear();o.data.materials.append(m)
    for e in(h.ek,h.er):
        for o in e.children_recursive:
            if o.type=='MESH':o.data.materials.clear();o.data.materials.append(m)
    for o in h.mp:o.hide_render=True
def anjing(u='dewasa'):h=Anjing(u);DOG.append(h);return h
DOG=[]
def berdiri(h,**k):return dict(k)
def duduk_a(h,**k):   # duduk tegak: pantat di tanah, lutut naik di samping perut, telapak belakang rata menghadap depan
    J=h.J;b=h.q['b'];kk=h.q['k'];tb=h.q['tb'];z=J['pinggul'][2];d_=kk>.7;pt=.86 if d_ else .62;hz=.172 if d_ else .118;sz=J['bahuL'][2]*(.985 if d_ else 1.);
    c=np.array(J['bahuL'])-np.array(J['pinggul']);ys=lambda q:(c[1]*cs(q)+c[2]*sn(q),-c[1]*sn(q)+c[2]*cs(q))
    y_,z_=ys(pt);hz=max(hz,sz-z_);yh=.085*b;r={'ltz':1.5,'ltx':.42,'root':(0,yh-J['pinggul'][1],hz-z),'pit':-pt,'sp':(-.10,0,0),'lh':(.40,0,0),'kp':(.64 if d_ else .42,0,0),'ek':(-.55,.0)}
    yb=yh+y_
    for n,sg in(('L',1),('R',-1)):r['d'+n]=((sg*.066*tb,yb+.012,.034),0.);r['b'+n]=((sg*.135*tb,yh-(.235 if d_ else .20)*b,.034),-1.42,sg*.24)
    r.update(k);return r
def rebah(h,**k):   # tiarap, dagu di atas kaki depan
    J=h.J;b=h.q['b'];z=J['pinggul'][2];r={'root':(0,0,-(z-.155)),'pit':.02,'lh':(.62,0,0),'kp':(-.40,0,0),'ek':(2.6,.35)}
    for n,sg in(('L',1),('R',-1)):r['d'+n]=((sg*.075,J['tpk'+n][1]-.18*b,.032),1.35);r['b'+n]=((sg*.15*h.q['tb'],J['tpb'+n][1]-.15*b,.034),-1.12,sg*.3)
    r.update(k);return r
def jalan_a(h,f,L=.17,H=.055,lari=0,**k):   # f = fase (putaran); langkah kaki lawan
    J=h.J;kk=h.q['k'];L*=kk**.6*h.q['b'];r={}
    fa=dict(dL=0,bR=.05,dR=.5,bL=.55) if not lari else dict(dL=.0,dR=.12,bL=.52,bR=.62)
    for key,o in fa.items():
        n=key[1];T=J[('tpk' if key[0]=='d' else 'tpb')+n];u=(f+o)%1;st_=.58 if not lari else .40
        if u<st_:q=u/st_;y=-L+2*L*q;zz=0;an=.25*(q-.5)*(1 if key[0]=='b' else 1)
        else:q=(u-st_)/(1-st_);e=q*q*(3-2*q);y=L-2*L*e;zz=H*sn(pi*q)*kk;an=(.95 if key[0]=='d' else .75)*sn(pi*q)
        r[key]=((T[0]*.85,T[1]+y,T[2]+zz+max(0,an)*.02),an)
    b=sn(4*pi*f);r['root']=(0,0,(.008*b-.012) if not lari else .035*sn(2*pi*f+.6)-.03);r['pit']=.0 if not lari else .13*sn(2*pi*f+2.2);r['sp']=(0,0,.05*sn(2*pi*f)) if not lari else (.20*sn(2*pi*f+.9),0,0);r['lh']=(.05+.03*b,0,0) if not lari else (.28-.10*sn(2*pi*f+2.2),0,0);r['kp']=(.02-.02*b,0,0) if not lari else (-.12,0,0);r['ek']=(.0,.16*sn(2*pi*f)) if not lari else (.45,.25*sn(4*pi*f));r.update(k);return r
