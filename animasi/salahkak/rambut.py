"""Rambut panjang yang beneran bergerak: helai-helai disimulasikan (verlet) mengikuti gerak kepala + angin.
R=Rambut(h,...); R.siap(fungsi_pose, jumlah_gambar) ; R.pasang(gambar)"""
class Rambut:
    def __init__(s,h,wr=(.030,.016,.010),L=.46,n=132,seed=3,w=.052,dahi=1.02):
        from mathutils.bvhtree import BVHTree
        for o in h.o.children:
            if any(q in o.name for q in RBT):o.hide_render=True
        s.h=h;e=(V(h.eyeC[0])+V(h.eyeC[1]))/2;Q=h.headP;q=Q[np.abs(Q[:,2]-e.z-.03)<.02];y0,y1=q[:,1].min(),q[:,1].max();s.C=np.array([0,(y0+y1)/2+.004,e.z+.028]);s.E=np.array([np.abs(q[:,0]).max()+.012,(y1-y0)/2+.012,h.top-e.z-.028+.016]);R=np.random.default_rng(seed);s.n=n;s.K=13;s.J=9
        # tiap helai: dari belahan di puncak, menyusuri kulit kepala, lalu jatuh bebas
        i=np.arange(n);lap=i%2;sg=np.where((i//2)%2==0,1,-1);u=((i//4)+.5+R.uniform(-.3,.3,n))/(n/4);u=np.clip(u,0,1);a=dahi+(pi-dahi)*u   # sudut dari depan: samping muka -> belakang
        s.a=a*sg;s.ur=np.argsort(s.a%(2*pi));s.lap=lap;ya=-.62+1.25*u**1.1;z=np.zeros(n);pt=np.stack([sg*.02+z,ya,np.sqrt(np.maximum(.05,1-ya**2))],1);el=-.18-.10*lap+R.uniform(-.08,.08,n);rm=np.stack([np.sin(s.a)*np.cos(el),-np.cos(s.a)*np.cos(el),np.sin(el)],1)
        w_=np.linspace(0,1,s.J)[None,:,None];p=pt[:,None]*(1-w_)+rm[:,None]*w_;p/=np.linalg.norm(p,axis=2,keepdims=True);tb=1.0+.045*(1-lap)[:,None,None]+R.uniform(-.012,.02,(n,1,1))+.05*np.sin(w_*pi)*(1-lap)[:,None,None];s.kp=s.C+p*s.E*tb   # titik di kepala (ruang istirahat)
        s.L=(L*(1-.10*lap)+R.uniform(-.045,.03,n))*(1-.10*(1-u));s.d=s.L/(s.K-1);s.w=w*R.uniform(.8,1.25,n)*(1+.10*lap);s.sd=np.stack([np.cos(s.a),np.sin(s.a),z],1);s.ph=R.uniform(0,6.28,n);s.bf=np.stack([np.sin(s.a),-np.cos(s.a),z],1)
        nk=h.H['neck01'];s.nz=nk.z;s.sh=(np.array(h.H['upperarm01.L']),np.array(h.H['upperarm01.R']))
        s.tg=16;S6=7;M=s.J+s.tg-1;s.M=M;s.S6=S6;fs=[]
        for k in range(n):
            b=k*M*S6
            for j in range(M-1):
                for c in range(S6):A=b+j*S6+c;B=b+j*S6+(c+1)%S6;fs.append((A,B,B+S6,A+S6))
            fs.append(tuple(b+(M-1)*S6+c for c in range(S6)))
        # alas gelap supaya kulit kepala tak kelihatan
        N=48;JJ=12;s.al=[];b0=n*M*S6
        for j in range(JJ+1):
            for q_ in range(N):
                f=2*pi*q_/N;d=abs(((f+pi)%(2*pi))-pi);kk=ez((d-.86)/.22);bw=(1-kk)*.50+kk*(-.40);v=j/JJ;b=bw+(pi/2-bw)*v;s.al.append(s.C+np.array([sn(f)*cs(b),-cs(f)*cs(b),sn(b)])*s.E*1.005)
            if j:
                for q_ in range(N):A=b0+(j-1)*N+q_;B=b0+(j-1)*N+(q_+1)%N;fs.append((A,B,B+N,A+N))
        s.al=np.array(s.al);nm='gdr%d'%int(1000*sum(wr));m=mat(nm,wr,.30,coat=.55);bsdf(m).inputs['Coat Roughness'].default_value=.18;NN=m.node_tree.nodes;Lk=m.node_tree.links;at=NN.new('ShaderNodeAttribute');at.attribute_name='ht';nn=NN.new('ShaderNodeTexNoise');nn.noise_dimensions='1D';nn.inputs['Scale'].default_value=9;nn.inputs['Detail'].default_value=4;Lk.new(at.outputs['Fac'],nn.inputs['W']);r=NN.new('ShaderNodeValToRGB');E_=r.color_ramp.elements;E_[0].position=.32;E_[1].position=.72;E_[0].color=(*[c*.35 for c in wr],1);E_[1].color=(*[c*2.6 for c in wr],1);Lk.new(nn.outputs[0],r.inputs[0]);Lk.new(r.outputs[0],bsdf(m).inputs['Base Color']);bp=NN.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.004;Lk.new(nn.outputs[0],bp.inputs['Height']);Lk.new(bp.outputs[0],bsdf(m).inputs['Normal'])
        nv=b0+len(s.al);me=bpy.data.meshes.new('gdr');me.from_pydata([(0,0,0)]*nv,[],fs);me.materials.append(m);s.o=bpy.data.objects.new('gdr',me);S.collection.objects.link(s.o);me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool));q=me.attributes.new('ht','FLOAT','POINT');v=np.zeros(nv);cc=np.tile(np.abs(np.arange(S6)/S6*2-1),M);v[:b0]=(cc[None]*1.6+np.arange(n)[:,None]*7.13).ravel();q.data.foreach_set('value',v);s.cache=None
    def mats(s):
        up();h=s.h;return np.array(h.o.matrix_world@h.pm['head']@h.rest['head'].inverted()),np.array(h.o.matrix_world@h.pm['spine01']@h.rest['spine01'].inverted())
    def rm(s,T,p):return p@T[:3,:3].T+T[:3,3]
    def siap(s,pose,nf,angin=None,sub=10,berat=9.8,awal=1.2,kaku=.16,rapat=.10):
        """pose(t) menggerakkan tokoh; angin(t,P)->percepatan (n,K,3) atau None"""
        H=[];B=[]
        for f in range(nf):pose(f/24);a,b=s.mats();H.append(a);B.append(b)
        n,K=s.n,s.K;pre=int(awal*24);dt=1/24/sub;P=None;s.cache=[]
        ist=np.stack([s.kp[:,-1]+np.array([0,0,-1.])*s.d[:,None]*k+s.bf*(.004*k*(k<4)+.016*(k>=4)) for k in range(K)],1)
        for f in range(-pre,nf):
            f0=max(0,f);f1=min(nf-1,f0+1) if f>=0 else 0
            for q in range(sub):
                w=q/sub;T=H[f0]*(1-w)+H[f1]*w;Tb=B[f0]*(1-w)+B[f1]*w;t=(f+w)/24;rt=s.rm(T,s.kp[:,-1]);tk=s.rm(T,s.kp[:,-2])
                if P is None:b_=s.bf@T[:3,:3].T;P=np.stack([rt+(b_*.55+np.array([0,0,-.83]))*s.d[:,None]*k for k in range(K)],1);O=P.copy()
                A=np.zeros_like(P);A[...,2]=-berat
                if angin is not None:s.vel=(P-O)/dt;s.pg=rt;A=A+angin(t,P,s)
                vv=(P-O)*(.987 if f>=-2 else .90);O=P.copy();P=P+vv+A*dt*dt;P[:,0]=rt
                # arah pangkal mengikuti kulit kepala, pelan-pelan lurus ke bawah
                tj=s.rm(T,s.kp[:,-1]+s.bf*.004+np.array([0,0,-1.])*s.d[:,None]);P[:,1]=P[:,1]*(1-kaku)+tj*kaku
                c=s.rm(T,s.C);Rm=T[:3,:3];g0,g1=s.rm(Tb,s.sh[0]),s.rm(Tb,s.sh[1]);ax=(g1-g0);l2=ax@ax;by=Tb[:3,1]/np.linalg.norm(Tb[:3,1]);bz=Tb[:3,2]/np.linalg.norm(Tb[:3,2]);bx=np.cross(by,bz);bc=(g0+g1)/2
                for Y in(P,O):   # helai bertetangga saling menempel jadi satu tirai
                    D=Y-Y[:,:1];G=D[s.ur];G=(G+np.roll(G,1,0)+np.roll(G,-1,0)+np.roll(G,2,0)+np.roll(G,-2,0)+np.roll(G,3,0)+np.roll(G,-3,0))/7;D[s.ur]=D[s.ur]*(1-rapat)+G*rapat;Y[:]=D+Y[:,:1]
                for it in range(4):
                    for k in range(1,K):
                        d=P[:,k]-P[:,k-1];l=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;e=d*(1-s.d[:,None]/l)
                        if k==1:P[:,k]-=e
                        else:P[:,k]-=e*.5;P[:,k-1]+=e*.5
                    P[:,0]=rt
                    # kepala
                    q_=(P[:,1:]-c)@Rm/(s.E*(1.04-.02*s.lap[:,None,None]));r=np.linalg.norm(q_,axis=2,keepdims=True);m=r<1;D_=np.where(m,c+(q_/np.maximum(r,1e-6)*(s.E*(1.04-.02*s.lap[:,None,None])))@Rm.T-P[:,1:],0);P[:,1:]+=D_;O[:,1:]+=D_
                    # leher + bahu + punggung
                    v_=P[:,1:]-bc;x=v_@bx;y=v_@by-.012;z=v_@bz;up_=np.clip((z-.02)/.11,0,1);pd=getattr(s,'pad',0);rx=(.215+pd)*(1-up_)+(.062+pd)*up_;ry=(.128+pd+.012*(1-s.lap[:,None]))*(1-up_)+(.066+pd*.4)*up_;q2=np.sqrt((x/rx)**2+(y/ry)**2)+1e-9;m=(q2<1)&(z<.17)&(z>-.75);k_=np.where(m,1/q2-1,0);D_=((x*k_)[...,None]*bx+(y*k_)[...,None]*by);P[:,1:]+=D_;O[:,1:]+=D_*.98
            if f>=-1:s.cache.append(P.copy()) if f>=0 or not s.cache else None
        s.cache=s.cache[-nf:];s.HT=H
    def pasang(s,f):
        P=s.cache[min(f,len(s.cache)-1)];T=s.HT[min(f,len(s.HT)-1)];A=s.rm(T,s.kp.reshape(-1,3)).reshape(s.n,s.J,3);K=s.K;x=np.linspace(0,K-1,s.tg);i=np.minimum(x.astype(int),K-2);u=(x-i)[None,:,None];Z=np.concatenate([A[:,-2:-1]*.3+P[:,:1]*.7,P,2*P[:,-1:]-P[:,-2:-1]],1);p0,p1,p2,p3=Z[:,i],Z[:,i+1],Z[:,i+2],Z[:,i+3]
        G=.5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3);J=np.concatenate([A,G[:,1:]],1);M=s.M
        tg=np.gradient(J,axis=1);tg/=np.linalg.norm(tg,axis=2,keepdims=True)+1e-9;sd=s.sd@T[:3,:3].T;sd=sd if sd.ndim==3 else sd[:,None];sd=sd-(sd*tg).sum(2,keepdims=True)*tg;sd/=np.linalg.norm(sd,axis=2,keepdims=True)+1e-9;v=np.linspace(0,1,M)
        if hasattr(s,'th'):   # kuncir mengembang: helai mengelilingi sumbu ekor
            u1=(np.array([1.,0,0])@T[:3,:3].T)[None,None];u1=u1-(u1*tg).sum(2,keepdims=True)*tg;u1/=np.linalg.norm(u1,axis=2,keepdims=True)+1e-9;u2=np.cross(tg,u1);c_,s_=np.cos(s.th)[:,None,None],np.sin(s.th)[:,None,None];fl=np.interp(v,[0,.33,.40,.58,.80,.93,1],[0,0,.006,.040,.046,.030,.010])[None,:,None]*s.rr[:,None,None];J=J+fl*(c_*u1+s_*u2);kt=np.interp(v,[.33,.45],[0,1])[None,:,None];sd=sd*(1-kt)+(-s_*u1+c_*u2)*kt;sd=sd-(sd*tg).sum(2,keepdims=True)*tg;sd/=np.linalg.norm(sd,axis=2,keepdims=True)+1e-9
        nr=np.cross(tg,sd)
        lb=np.interp(v,[0,.12,.45,.8,1],[.6,1,1.1,.95,.22])[None,:]*s.w[:,None];tb=np.interp(v,[0,.15,.6,1],[.0045,.0075,.0085,.003])[None,:]*np.ones((s.n,1));f_=2*pi*np.arange(s.S6)/s.S6
        gl=(getattr(s,'gel',.0035)*np.sin(v*(22 if not hasattr(s,'gel') else 26)+getattr(s,'phs',s.ph)[:,None])*np.clip((v-(.3 if not hasattr(s,'gel') else .42))*(2 if not hasattr(s,'gel') else 5),0,1))[...,None]*(sd if not hasattr(s,'gel') else (np.array([1.,0,0])@T[:3,:3].T)[None,None]);W=(J+gl)[:,:,None]+(lb[...,None,None]*np.cos(f_)[None,None,:,None]*.5)*sd[:,:,None]+(tb[...,None,None]*np.sin(f_)[None,None,:,None])*nr[:,:,None]
        self=np.concatenate([W.reshape(-1,3),s.rm(T,s.al)]);s.o.data.vertices.foreach_set('co',self.astype(np.float32).ravel());s.o.data.update()
class Kuncir(Rambut):
    """rambut disisir ke belakang lalu dikuncir; samping dicukur tipis (cukur=1). Simulasinya sama dengan Rambut"""
    def __init__(s,h,wr=(.36,.155,.034),L=.60,n=120,seed=5,cukur=1):
        super().__init__(h,wr=wr,L=L,n=n,seed=seed,w=.034);R=np.random.default_rng(seed);z=np.zeros(n);g=np.linspace(-1,1,n)[R.permutation(n)]
        if cukur:x=g*.66;pt=np.stack([x,-.86+.16*np.abs(g)**2+R.uniform(0,.10,n),z+.52],1);md=np.stack([x*1.12,z+.12,z+1.],1)
        else:a=g*1.75;el=.74-.80*np.abs(g)**1.7+R.uniform(-.05,.05,n);pt=np.stack([np.sin(a)*np.cos(el),-np.cos(a)*np.cos(el),np.sin(el)],1);md=np.stack([g*.98,z+.25,1.0-.95*np.abs(g)**1.3],1)
        th=2*pi*np.arange(n)/n;rr=np.sqrt(R.uniform(.15,1,n));kn=np.stack([.17*np.cos(th)*rr+.10*g,z+1.,-.22+.16*np.sin(th)*rr],1);nn=lambda q:q/np.linalg.norm(q,axis=2,keepdims=True)
        w=np.linspace(0,1,s.J)[None,:,None];pt,md,kn=(q/np.linalg.norm(q,axis=1,keepdims=True) for q in(pt,md,kn));p=nn(pt[:,None]*(1-w)**2+2*md[:,None]*w*(1-w)*1.15+kn[:,None]*w*w);tb=(.945 if cukur else .925)+R.uniform(0,.03,(n,1,1))*np.minimum(1,w*4)+(.075 if cukur else .095)*np.sin(np.minimum(1,w*1.6)*pi/2);tb=tb;s.kp=s.C+p*s.E*tb
        s.L=L*(1+R.uniform(-.16,.05,n));s.d=s.L/(s.K-1);s.ur=np.arange(n);s.lap=np.arange(n)%2;s.bf=np.stack([.55*np.cos(th)*rr,z+1.,.0*z],1);s.w=.030*R.uniform(.7,1.3,n)
        k=np.interp(np.arange(s.M),[0,s.J-1,s.J+2,s.M],[0,0,1,1])[None,:,None];s.sd=nn(np.array([1.,0,0])*(1-k)+np.stack([np.cos(th*.5),np.sin(th*.5),z],1)[:,None]*k)
        s.th,s.rr=th,rr;s.gel=.014;s.pad=.042;s.phs=R.uniform(-.5,.5,n)+.6*np.cos(th);dk=s.al-s.C;s.al=s.C+dk*.962
        [setattr(r_.color_ramp.elements[0],'color',(wr[0]*.16,wr[1]*.12,wr[2]*.1,1)) for r_ in s.o.data.materials[0].node_tree.nodes if r_.type=='VALTORGB'];me=s.o.data;nnn=lambda q:q/np.linalg.norm(q)
        if cukur:
            m=mat('cukur',(.13,.075,.05),.8);me.materials.append(m);b=n*s.M*s.S6;ix=np.zeros(len(me.polygons),int)
            for i,q in enumerate(me.polygons):
                if q.vertices[0]>=b:ix[i]=1
            me.polygons.foreach_set('material_index',ix)
        c=s.C+nnn(np.array([0,1,-.22]))*s.E*1.05;vs=[];fs=[]
        for i in range(28):
            a=2*pi*i/28
            for q in range(6):f=2*pi*q/6;r=.026+.009*cs(f);vs.append(V((c[0]+r*cs(a),c[1]+.012+.010*sn(f)-.0*r,c[2]+r*sn(a))));fs.append((6*i+q,6*i+(q+1)%6,6*((i+1)%28)+(q+1)%6,6*((i+1)%28)+q))
        s.kr=ob('karet',vs,fs,mat('karet',(.02,.02,.025),.6))
    def pasang(s,f):super().pasang(f);s.kr.matrix_world=Matrix_(s.HT[min(f,len(s.HT)-1)].tolist())
from mathutils import Matrix as Matrix_
