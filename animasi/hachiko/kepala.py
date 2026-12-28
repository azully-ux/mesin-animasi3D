"""Kepala Profesor: dipahat sendiri (SDF), bukan MakeHuman. Muka bulat hangat, rambut cepak beruban di pelipis, kumis tebal, mata ramah.
Koordinat lokal: x kanan-kiri, -y depan, z atas, (0,0,0) tengah tengkorak setinggi mata. pasangkepala(h) memasang ke tulang kepala & membuang kepala lama"""
KPS=1.17
def _gkep():
    G=[('e',((0,.014,.040),(.081,.098,.084)),.03),('e',((0,-.026,-.030),(.070,.068,.084)),.035),('e',((0,-.070,.050),(.052,.026,.034)),.03)]
    G+=[('k',((0,.018,-.055),(0,.040,-.185),.058,.062),.03),('e',((0,-.056,-.097),(.036,.033,.024)),.026),('e',((0,-.028,-.102),(.042,.044,.022)),.03)]
    for s in(1,-1):
        G+=[('e',((s*.040,-.062,-.034),(.030,.026,.027)),.022),('e',((s*.045,-.026,-.074),(.030,.042,.032)),.03),('e',((s*.030,-.082,.027),(.027,.012,.0095)),.016),
            ('e',((s*.0122,-.1005,-.0315),(.0082,.0098,.0076)),.006)]
    G+=[('k',((0,-.090,.012),(0,-.105,-.022),.0080,.0100),.012),('e',((0,-.1085,-.0265),(.0128,.0120,.0108)),.008)]
    G+=[('e',((0,-.092,-.051),(.026,.0085,.012)),.012),('e',((0,-.0905,-.0705),(.0185,.0085,.0060)),.006),('e',((0,-.088,-.0565),(.022,.008,.005)),.006)]
    return G
def _nkep(P):
    d=None;hal=lambda a,b,k:(lambda h:np.minimum(a,b)-h*h*k*.25)(np.maximum(k-np.abs(a-b),0)/k)
    for j,a,k in _gkep():x=_kap(P,*a) if j=='k' else _elp(P,*a);d=x if d is None else hal(d,x,k*1.6)
    for s in(1,-1):
        x=_elp(P,(s*.0315,-.099,.0045),(.0205,.022,.0145));k=.014;h=np.maximum(k-np.abs(d+x),0)/k;d=np.maximum(d,-x)+h*h*k*.25      # rongga mata
    x=_elp(P,(0,-.092,-.0632),(.0225,.028,.0016));k=.002;h=np.maximum(k-np.abs(d+x),0)/k;d=np.maximum(d,-x)+h*h*k*.25   # celah mulut
    for s in(1,-1):    # telinga
        c=np.array([s*.0850,.014,-.006]);q=P-c;a=s*.42;qx=q[:,0]*cs(a)-q[:,1]*sn(a);qy=q[:,0]*sn(a)+q[:,1]*cs(a);Q=np.stack([qx,qy,q[:,2]-.12*0],1).astype(np.float32);e=_elp(Q,(0,0,0),(.0075,.0185,.0310));e2=_elp(Q,(s*.0065,-.002,.004),(.0060,.0115,.0200));h=np.maximum(.004-np.abs(e+e2),0)/.004;e=np.maximum(e,-e2)+h*h*.001;d=hal(d,e,.008)
        d=hal(d,_elp(Q,(0,-.003,-.026),(.0060,.0085,.0085)),.006)
    return d
def modelkepala():
    f=HK+'model/prof_kepala.npz'
    if os.path.exists(f):return dict(np.load(f))
    from skimage.measure import marching_cubes
    lo=(-.108,-.140,-.175);hi=(.108,.122,.134);r=.0020;ax=[np.arange(lo[i],hi[i]+r,r,dtype=np.float32) for i in range(3)];n=[len(a) for a in ax];V_=np.empty(n,np.float32)
    for i in range(n[0]):Y,Z=np.meshgrid(ax[1],ax[2],indexing='ij');V_[i]=_nkep(np.stack([np.full(Y.size,ax[0][i],np.float32),Y.ravel(),Z.ravel()],1)).reshape(n[1],n[2])
    v,fc,_,_=marching_cubes(V_,0,spacing=(r,)*3);v=(v+np.array(lo)).astype(np.float32);e=8e-4;I=np.eye(3,dtype=np.float32)*e;g=np.stack([_nkep(v+I[i])-_nkep(v-I[i]) for i in range(3)],1);g/=np.linalg.norm(g,axis=1)[:,None]+1e-9;fc=fc[:,::-1].copy();x,y,z=v.T;ax_=np.abs(x)
    G=lambda cx,cy,cz,s:np.exp(-(((ax_-cx)**2+(y-cy)**2+(z-cz)**2)/(2*s*s)))
    c=np.tile(np.array([.56,.315,.200]),(len(v),1));m=lambda c,w,k:c+(np.array(k)-c)*np.clip(w,0,1)[:,None]
    c=m(c,.55*G(.043,-.082,-.030,.017),(.60,.21,.135));c=m(c,.60*G(0,-.128,-.028,.013),(.60,.20,.13));c=m(c,.7*G(.090,.014,-.006,.022),(.60,.22,.15))
    c=m(c,.40*G(.0315,-.088,-.012,.011),(.42,.20,.145));c=m(c,.35*G(.0315,-.085,.013,.010),(.46,.23,.155))
    bb=np.exp(-((x/.021)**4+((z+.0640)/.0125)**2))*(y<-.080);c=m(c,.85*bb,(.52,.165,.13))
    jg=np.exp(-((z+.085)/.032)**2)*(y<.0)*(y>-.2);c=m(c,.22*jg,(.33,.24,.21))                                    # bayangan cukuran
    dl=(np.abs(z+.0632)<.0030)&(ax_<.0215)&(y>-.0935)&(y<-.05);c[dl]=(.05,.012,.012)
    # garis rambut
    hh=.062-.030*_ss(.030,.066,ax_)-.052*_ss(.064,.080,ax_);rb=_ss(-.006,.006,z-hh-.55*(np.maximum(0,y+.02))*-1.3-.0)*_ss(-.075,-.045,z+0*y)
    rb=np.where(y>.030,_ss(-.075,-.060,z),rb);tl=(np.abs(ax_-.088)<.014)&(np.abs(y-.012)<.026)&(np.abs(z+.008)<.034)&(ax_>.0815);rb[tl]=0;c=m(c,.80*rb,(.045,.040,.038))
    # rambut cepak
    rg=np.random.default_rng(3);T=v[fc];ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);wr=rb[fc].mean(1)
    def sebar(w,N,L,arah,warna,tb,an):
        k=rg.choice(len(fc),N,p=ar*w/(ar*w).sum());r1=np.sqrt(rg.random(N));r2=rg.random(N);bc=np.stack([1-r1,r1*(1-r2),r1*r2],1);p=(T[k]*bc[...,None]).sum(1);nn=(g[fc[k]]*bc[...,None]).sum(1);nn/=np.linalg.norm(nn,axis=1)[:,None];D_=arah(p)+rg.normal(size=(N,3))*.22;D_-=nn*(D_*nn).sum(1)[:,None];D_/=np.linalg.norm(D_,axis=1)[:,None]+1e-6;sd=np.cross(D_,nn);l=L(p)*rg.uniform(.75,1.2,N);an=an(p) if callable(an) else an;a1=nn*np.sin(an)[...,None]+D_*np.cos(an)[...,None];w_=tb*rg.uniform(.8,1.25,N)[:,None]
        p0=p-nn*.0008;p1=p0+a1*(l*.55)[:,None];p2=p1+(D_*.95+nn*.05)*(l*.5)[:,None];S_=np.stack([p0-sd*w_,p0+sd*w_,p1+sd*w_*.8,p1-sd*w_*.8,p2],1);cb=warna(p,N);return S_.astype(np.float32),nn.astype(np.float32),np.stack([cb*.6,cb*.6,cb,cb,cb*1.2],1).astype(np.float32)
    def arr(p):   # disisir ke samping belakang dari belahan kiri
        q=np.stack([np.where(p[:,0]>.030,.9,-.75),np.full(len(p),.65),np.full(len(p),-.25)],1);s_=np.abs(p[:,0])>.066;q[s_]=[0,.65,-.75];q[p[:,1]>.06]=[0,.3,-1];return q
    def wrr(p,N):u=np.clip(_ss(.050,-.02,p[:,2])*.55+.07,0,1);b=rg.random(N)<u;return np.where(b[:,None],np.array([.42,.40,.38]),np.array([.050,.042,.038]))*rg.uniform(.75,1.25,(N,1))
    R1=sebar(wr**2,42000,lambda p:.006+.016*_ss(.0,.06,p[:,2]),arr,wrr,.00042,lambda p:np.where(p[:,2]>.045,.36,.24))
    cm=v[fc].mean(1);kx=np.abs(cm[:,0]);wk=((cm[:,2]<-.0415+.0*kx)&(cm[:,2]>-.0600-.20*np.maximum(0,kx-.012))&(kx<.034)&(cm[:,1]<-.070)&(g[fc[:,0]][:,1]<-.1)).astype(float)
    def ark(p):s_=np.sign(p[:,0]+rg.normal(size=len(p))*.002);u=np.clip(np.abs(p[:,0])/.03,0,1);return np.stack([s_*(.25+1.1*u),np.zeros(len(p)),-1.0+.62*u],1)
    def wkk(p,N):b=rg.random(N)<.24;return np.where(b[:,None],np.array([.40,.37,.34]),np.array([.075,.060,.050]))*rg.uniform(.75,1.25,(N,1))
    R2=sebar(wk,5200,lambda p:.0125+.006*np.clip(np.abs(p[:,0])/.03,0,1),ark,wkk,.00040,lambda p:.62-.25*np.clip(np.abs(p[:,0])/.03,0,1))
    wb=((np.abs(cm[:,2]-(.0290+.0045*np.sin(np.clip((kx-.012)/.042,0,1)*2.4)))<.0042*(1.1-.6*np.clip((kx-.015)/.04,0,1)))&(kx>.013)&(kx<.052)&(cm[:,1]<-.05)).astype(float)
    def arb(p):s_=np.sign(p[:,0]);return np.stack([s_*1.,np.full(len(p),.15),np.where(np.abs(p[:,0])<.022,.6,-.12)],1)
    R3=sebar(wb,2600,lambda p:np.full(len(p),.0085),arb,wkk,.00036,.42)
    D=dict(v=v,f=fc.astype(np.int32),n=g.astype(np.float32),c=c.astype(np.float32),kl=(v[:,2]<-.0632).astype(np.float32))
    for i,R in enumerate((R1,R2,R3)):D[f's{i}'],D[f'sn{i}'],D[f'sc{i}']=R
    np.savez_compressed(f,**D);print('kepala',len(v),flush=True);return D
def _kulitk():
    m=mat('kulitk',(.6,.35,.22),.46,sss=.10,bump=.10,bscale=900);q=Simpul(m);q.warna(q('ShaderNodeAttribute',attribute_name='wr',out=1));B=bsdf(m);B.inputs['Coat Weight'].default_value=.06;B.inputs['Sheen Weight'].default_value=.12;return m
class Kepala:
    def __init__(s,h,topi=0):
        D=s.D=modelkepala();s.e=emp();s.e.parent=h.o;s.h=h;k=_kulitk();s.o=_jalacepat('kpr',D['v'],D['f'],k);_atv(s.o.data,'wr',D['c']);bl=bahanbulu();s.b=[]
        for i in range(3):
            S_=D[f's{i}'];n_=D[f'sn{i}'];c=D[f'sc{i}']
            if i==0 and topi:ok=S_[:,0,2]<.040;S_,n_,c=S_[ok],n_[ok],c[ok]
            n=len(S_);j=np.arange(n)[:,None]*5;o=_jalacepat(f'kpr{i}',S_.reshape(-1,3),np.concatenate([j+[[0,1,2]],j+[[0,2,3]],j+[[3,2,4]]]),bl,0);_atv(o.data,'wr',c.reshape(-1,3));s.b.append([o,S_,n_])
        for o in[s.o]+[b[0] for b in s.b]:o.parent=s.e
        # mata
        R=s.R=.0152;pt=mat('mtp',(.80,.76,.70),.12,coat=.9);ir=mat('mti',(.085,.036,.014),.10,coat=1.);pp=mat('pup',(.004,.003,.003),.05,coat=1.);gl=NS('kilat',(1,.97,.92),5.);kk=mat('klpk',(.50,.262,.168),.5,sss=.08);bu=mat('blmk',(.012,.009,.008),.8);s.mt=[]
        for g in(1,-1):
            e=emp((g*.0315,-.0790,.0040));e.parent=s.e;i=emp((0,0,0));i.parent=e;sph('mt',(0,0,0),R,pt,par=i);o=sph('ir',(0,-R*.30,0),R*.745,ir,par=i);sph('pu',(0,-R*.655,0),R*.405,pp,par=i);a=sph('kl',(-.17*R,-R*1.0,R*.24),R*.12,gl,par=e);b=sph('kl2',(.20*R,-R*1.02,-R*.18),R*.05,gl,par=e)
            for x in(a,b):x.visible_shadow=x.visible_diffuse=False
            L=[]
            for a_ in(1,-1):
                vs=[];fs=[];nu,nv=26,9;r=R*1.075
                for j in range(nv+1):
                    for k_ in range(nu+1):f=pi*k_/nu;t=(pi*.62)*j/nv;w=r*(1+.012*(j==0));vs.append((w*cs(f)*1.05,-w*sn(f)*cs(t),a_*w*sn(f)*sn(t)))
                fs=[((nu+1)*j+k_,(nu+1)*j+k_+1,(nu+1)*(j+1)+k_+1,(nu+1)*(j+1)+k_) for j in range(nv) for k_ in range(nu)];l=ob('klk',vs,fs,kk,e);l.modifiers.new('s','SOLIDIFY').thickness=.0011;L.append(l)
                if a_==1:
                    vs=[];fs=[]
                    for k_ in range(nu+1):f=pi*k_/nu;q=V((r*cs(f)*1.05,-r*sn(f),0));d=q.normalized();vs+=[q*1.0+V((0,0,.0008)),q+d*.0017*sn(f)+V((g*.0011*max(0,g*cs(f)),0,-.0006))]
                    ob('blm',vs,[(2*k_,2*k_+1,2*k_+3,2*k_+2) for k_ in range(nu)],bu,l)
            s.mt.append((e,i,L,(a,b)))
    def atur(s,p):
        g=p.get;jw=g('jaw',0);sm=g('senyum',0);cm=g('cemas',0);nk=g('naik',0);lid=max(0,min(1.,g('lid',0)));lk=g('look',(0,0))
        def lengk(P,kl=None):   # senyum, rahang, pipi
            x,y,z=P[...,0],P[...,1],P[...,2];ax=np.abs(x);sg=np.sign(x);Q=P.copy();dp=_ss(-.045,-.078,y)
            low=(z<-.0632) if kl is None else kl>.5;w=low*_ss(.056,.022,ax)*_ss(.0,-.050,y)*_ss(-.150,-.105,z);w=np.where(low,np.maximum(w,_ss(.075,.03,ax)*_ss(.02,-.04,y)*_ss(-.15,-.10,z)*.8),0);a=.30*jw;yy=y-.010;zz=z+.040;Q[...,1]+=w*(yy*cs(a)+zz*sn(-a)*-1*-1-yy)*1.;Q[...,2]+=w*(yy*sn(a)*1.+zz*cs(a)-zz)
            u=np.exp(-(((ax-.026)/.013)**2+((z+.062)/.014)**2))*dp;Q[...,0]+=sg*.0050*sm*u;Q[...,2]+=.0075*sm*u;Q[...,1]+=.0025*sm*u
            c=np.exp(-(((ax-.043)/.017)**2+((z+.030)/.016)**2))*_ss(-.03,-.06,y);Q[...,2]+=.0055*max(0,sm)*c;Q[...,1]-=.0038*max(0,sm)*c
            b=np.exp(-((z-.029)/.013)**2)*_ss(-.03,-.06,y);ii=np.exp(-((ax-.015)/.012)**2);Q[...,2]+=b*(.0050*nk+cm*(.0065*ii-.0022*_ss(.03,.05,ax)));Q[...,0]-=sg*b*ii*.0018*cm
            return Q
        D=s.D;s.o.data.vertices.foreach_set('co',lengk(D['v'],D['kl']).astype(np.float32).ravel());s.o.data.update();R=np.array((s.h.o.matrix_basis@s.e.matrix_basis).to_3x3().normalized()) if 1 else None
        for i,(o,S_,n) in enumerate(s.b):
            if i:
                r=lengk(S_[:,:1,:],np.zeros((len(S_),1)))-S_[:,:1,:];o.data.vertices.foreach_set('co',(S_+r).astype(np.float32).ravel())
            _atv(o.data,'nr',np.repeat(n@R.T,5,0));o.data.update()
        for (e,i,L,kl),sg in zip(s.mt,(1,-1)):
            sq=max(0,sm)*.30;i.rotation_euler=(-lk[1],0,lk[0]);L[0].rotation_euler=(-.56+.76*lid+.10*max(0,cm),-sg*(.10+.10*cm)*(1-lid),0);L[1].rotation_euler=(.66-.44*lid-sq*.9,sg*.05,0)
            for o in kl:o.scale=(max(.001,1-1.5*lid) if lid<.6 else .001,)*3
def topiprof(par,c=(.115,.072,.042)):   # fedora wol buatan sendiri
    m=wol('tpw',c,sheen=.45);e=emp();e.parent=par;N=56;K=[(1.36,1.40,-.004,.010),(1.52,1.58,-.001,.020),(1.54,1.60,.002,.022),(1.35,1.38,.003,.012),(1.03,1.03,.004,0),(1.01,1.01,.018,0),(1.00,1.00,.050,0),(.95,.96,.078,0),(.84,.88,.094,0),(.62,.72,.099,0),(.30,.42,.092,0),(.02,.05,.088,0)];vs=[];fs=[]
    for j,(kx,ky,z,cu) in enumerate(K):
        for i in range(N):
            a=2*pi*i/N;x=.0955*kx*cs(a);y=.1160*ky*sn(a);zz=z+cu*(abs(cs(a))**2.2*1.0-.30*max(0,-sn(a))**3)
            if j>5:t=min(1,(z-.018)/.06);fr=max(0,-sn(a))**1.;x*=1-.20*t*fr*(1-.4*abs(cs(a)));zz+=.010*t*max(0,-sn(a))-.020*max(0,1-abs(x)/.030)*(j>8)
            vs.append((x,y,zz))
        if j:fs+=[((j-1)*N+i,(j-1)*N+(i+1)%N,j*N+(i+1)%N,j*N+i) for i in range(N)]
    o=ob('tpr',vs,fs,m,e);o.modifiers.new('s','SOLIDIFY').thickness=.0035;d=o.modifiers.new('d','SUBSURF');d.levels=d.render_levels=1;vs=[];fs=[]
    for j,z in enumerate((.006,.031)):
        for i in range(N):a=2*pi*i/N;t=max(0,(z-.018)/.06);vs.append((.0955*1.030*cs(a)*(1-.2*t*max(0,-sn(a))*(1-.4*abs(cs(a)))),.1160*1.028*sn(a),z))
    fs=[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)];ob('tpr2',vs,fs,mat('pita',(.028,.018,.014),.45,sheen=.3),e);return e
def pasangkepala(h,topi=0):
    import bmesh
    for o in list(h.o.children):
        n=o.name
        if o is h.body or any(x in n for x in('jas','baju','celana','sepatu','mantel')):continue
        o.hide_render=True
    hd=h.W['head']+h.W['jaw']+h.W.get('neck03',0)+h.W.get('neck02',0)+sum(h.W[b] for b in h.W if b.startswith(('eye','orb')));from mathutils.kdtree import KDTree
    kd=KDTree(len(h.P));[kd.insert(V(p),i) for i,p in enumerate(h.P)];kd.balance();bm=bmesh.new();bm.from_mesh(h.body.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if hd[kd.find(v.co)[1]]>.45],context='VERTS');bm.to_mesh(h.body.data);bm.free()
    k=Kepala(h,topi);c=(h.eyeC[0]+h.eyeC[1])*.5;h.kpl=k;h.KP0=M.Translation((0,float(h.headP[:,1].mean())+.004,c.z+.004))@M.Scale(KPS,4);h.tp=None
    if topi:h.tp=topiprof(k.e);h.tp.location=(0,.010,.053);h.tp.rotation_euler=(-.09,.03,0)
    lama=h.pose
    def pose(p):
        lama(p);k.e.matrix_basis=h.pm['head']@h.rest['head'].inverted()@h.KP0;k.atur(p)
    h.pose=pose;h.pose({});return k
