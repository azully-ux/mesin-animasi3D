import json as _js,wave as _wv
_VO=_js.load(open(TD+'suara.json'))
def mulut(*L):   # gerak mulut dari keras-pelannya suara asli; L = (kunci, mulai)
    E=[]
    for k,t0 in L:
        f,a,b=_VO[k];w=_wv.open(f);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;x=x[int(a*sr):int(b*sr)];h=sr//60;e=np.sqrt(np.array([(x[i:i+2*h]**2).mean() for i in range(0,len(x)-h,h)]));e=np.convolve(e,[.25,.5,.25],'same');E.append((t0,e/np.percentile(e,92)))
    def f(t):
        r=0
        for t0,e in E:
            i=(t-t0+.03)*60
            if 0<=i<len(e)-1:r=max(r,float(min(1.1,e[int(i)]))**.8)
        return r
    return f
def hal(s,t,k=.6):return nz.noise(V((t*k+s*13.7,s*5.1,s*2.3)))*1.6   # gerak acak halus, tidak berulang
def kedip(s,t):
    q=(t+s*1.37)%(2.7+.9*((s*.618)%1));return max(0,1-abs(q-.10)/.085)
def tamu(h,o,t,s,lean=.2,mk=None,leher=.10,kpala=.14,toleh=0.,look=(0,-.06),**kw):   # tamu hidup: mengamati, sesekali makan sekali
    u=(t-mk)/2.5 if mk is not None else -9;m=ez(u/.30) if u<.42 else 1-ez((u-.42)/.34);m=m if 0<u<1 else 0;ky=0
    if mk is not None:
        z=t-mk-1.1
        if z>0:ky=(.045+.035*hal(s+3,t,2.2))*(1+sn(z*11.3+.8*hal(s,t)))*max(0,1-z/6)
        if .22<u<.42:ky=max(ky,.20*(1-abs(u-.32)/.10))
    b=dict(spine=(lean+.012*hal(s,t),0,.025*hal(s+1,t,.4)),neck=(leher+.02*hal(s+2,t),0,.04*hal(s+4,t,.5)+toleh*.4),head=(kpala+.035*hal(s+5,t,.7),.07*hal(s+6,t,.45),.07*hal(s+7,t,.5)+toleh*.6),look=(look[0]+.05*hal(s+8,t,.9),look[1]),naik=.25+.25*hal(s+9,t,.8),cemas=.5*hal(s,0),jaw=.02+max(0,ky),lid=max(.03,kedip(s,t)));b.update(kw)
    dl,dr=None,None
    if mk is None:diri(h,**b);return
    diri(h,**b);inv=lambda b_:h.pm[b_]@h.rest[b_].inverted();hd=inv('head')@V((0,h.headP[:,1].min()-.012,h.eyeC[0].z-.078*h.top/1.6));dn=inv('spine02')@V((-.13,-.25,h.H['spine02'].z-.04));f=(h.pm['head'].to_3x3()@h.rest['head'].to_3x3().inverted()@V((0,-1,0)))
    b['hand.R']=(tuple(dn.lerp(hd+f*.085+V((-.05,0,-.055)),m)),(-1,.35,-.6),(.45,.15,.9),(.3,1,.1));b['curl.R']=(.5,.55,.7,.8,.85);b['hand.L']=(tuple(inv('spine02')@V((.10,-.24,h.H['spine02'].z-.07))),(1,.35,-.6),(-1,-.2,.1),(0,.3,1));b['curl.L']=.4;diri(h,**b)
    if o:up();g=(h.o.matrix_world@h.pm['finger2-3.R']).translation;q=(h.o.matrix_world@h.pm['finger1-3.R']).translation;o.location=(g+q)*.5+V((0,0,.018)) if u<.36 else V((0,0,-5));ff=(h.o.rotation_euler.to_matrix()@f);o.rotation_euler=ff.to_track_quat('X','Z').to_euler()
def bulu_tutup(h):   # mata terpejam: helai bulu mata digambar satu-satu di garis kelopak, di atas kulit
    asl=[o for o in h.o.children if 'bulum' in o.name][0];R0=np.array([v.co[:] for v in asl.data.vertices]);h.pose({'lid':1.});up();dg=bpy.context.evaluated_depsgraph_get();mb=h.body.evaluated_get(dg).to_mesh();from mathutils.bvhtree import BVHTree
    T=BVHTree.FromPolygons([v.co.copy() for v in mb.vertices],[tuple(p.vertices) for p in mb.polygons]);me=bpy.data.meshes.new_from_object(asl.evaluated_get(dg),depsgraph=dg);R1=np.array([v.co[:] for v in me.vertices]);vs=[];fs=[];r_=np.random.default_rng(4)
    kul=lambda x,z:(lambda r:r.y if r is not None else None)(T.ray_cast(V((x,-.8,z)),V((0,1,0)))[0])
    for c in h.eyeC:
        m=(abs(R0[:,0]-c[0])<.03)&(R0[:,2]>c[2]);A=R0[m];x0_,x1_=A[:,0].min(),A[:,0].max();X_=[];Z_=[];G_=[];zz=np.linspace(c[2]-.016,c[2]+.004,81)   # garis temu kelopak = lekukan terdalam
        for x in np.linspace(x0_*.92+x1_*.08,x0_*.08+x1_*.92,25):
            y=np.array([kul(x,z) or 0 for z in zz]);g=y[6:-6]-(y[:-12]+y[12:])/2;k=int(np.argmax(g));X_.append(x);Z_.append(zz[k+6]);G_.append(g[k])
        X_=np.array(X_);Z_=np.array(Z_);ok=np.ones(len(X_),bool)
        for _ in range(4):co=np.polyfit(X_[ok],Z_[ok],2,w=np.array(G_)[ok]);d_=abs(Z_-np.polyval(co,X_));ok=d_<max(.0009,np.median(d_)*1.8)
        print('garis',[round(1000*(z-c[2]),1) for z in Z_],ok.sum(),co);xc=(x0_+x1_)/2;hw=(x1_-x0_)/2;sg=1 if c[0]>0 else -1
        for i in range(46):
            u=-.94+1.9*i/45+r_.uniform(-.012,.012);x0=xc+hw*u;z0=np.polyval(co,x0);lu=u*sg;L=(.0040+.0026*max(0,lu)-.0014*max(0,-lu))*r_.uniform(.85,1.12);dx=(.42*u+.10*sg)+r_.uniform(-.10,.10);P_=[]
            for k in range(6):
                w=k/5;x=x0+dx*L*w;z=z0-L*(w-.32*w*w)*.95+.0002;y=kul(x,z)
                if y is None:break
                P_.append(V((x,y-.00025-.0021*w**1.4,z)))
            if len(P_)<6:continue
            n0=len(vs)
            for k,p in enumerate(P_):
                t_=.00017*(1-.88*(k/5)**1.3)
                for q in range(3):vs.append(p+V((t_*cs(q*2.094),0,t_*sn(q*2.094))) if k<1 else p+V((t_*cs(q*2.094),t_*sn(q*2.094),0)))
                if k:
                    for q in range(3):a=n0+3*(k-1)+q;b=n0+3*(k-1)+(q+1)%3;fs.append((a,b,b+3,a+3))
    o=h.headobj('_bulututup',vs,fs,mat('bulutt',(.012,.008,.006),.6),0);h.bt=(asl,o);print('helai bulu',len(vs)//18)
_tidur0=tidur
def tidur(h,t,**k):
    if not hasattr(h,'bt') and h.name=='kamu':bulu_tutup(h)
    _tidur0(h,t,**k)
    if hasattr(h,'bt'):m=k.get('lid',1.)>.8;h.bt[0].hide_render=m;h.bt[1].hide_render=not m
def rokduduk(h,col,zd,yl,lt=.06):   # rok panjang posisi duduk
    for o in list(h.o.children):
        if o.name.startswith(h.name) and 'rok' in o.name:q=np.array([v.co[:] for v in o.data.vertices]);bpy.data.objects.remove(o)
    r=q[112:224];rx=np.abs(r[:,0]).max();ry=(r[:,1].max()-r[:,1].min())/2;cy=(r[:,1].max()+r[:,1].min())/2+.012;print('pinggang',rx,ry,cy,r[:,2].mean()-h.H['upperleg01.L'].z)
    J=[((0,cy,zd+.19),(0,0,1),rx-.012,ry-.010),((0,cy,zd+.222),(0,0,1),rx-.006,ry-.004),((0,cy,zd+.224),(0,0,1),rx+.002,ry+.004),((0,cy,zd+.190),(0,0,1),rx+.012,ry+.012),((0,.040,zd+.150),(0,0,1),.196,.145),((0,.03,zd+.105),(0,-.45,.9),.212,.150),((0,-.06,zd+.085),(0,-.92,.4),.215,.105),((0,-.18,zd+.082),(0,-1,.05),.212,.088),((0,-.30,zd+.082),(0,-1,0),.205,.084),((0,yl+.055,zd+.066),(0,-.85,-.5),.200,.088),((0,yl+.01,zd-.01),(0,-.35,-.95),.198,.088),((0,yl+.0,zd-.14),(0,0,-1),.202,.092),((0,yl+.0,(zd+lt)/2-.04),(0,.03,-1),.212,.105),((0,yl-.0,lt+.03),(0,0,-1),.225,.120),((0,yl-.0,lt),(0,0,-1),.228,.122),((0,yl,lt+.004),(0,0,-1),.215,.110)]
    vs=[];fs=[];N=112
    for j,(c,d,rx,ry) in enumerate(J):
        d=V(d).normalized();n=V((1,0,0)).cross(d).normalized()
        for i in range(N):
            f=2*pi*i/N;am=max(0,(j-8)/6);bw=max(0,-sn(f)) if 5<j<10 else 0;q=1+am*(.030*sn(f*9+.6*sn(f*2))+.012*sn(f*23+1));p=V(c)+V((1,0,0))*(rx*q*cs(f))+n*(ry*q*sn(f));
            if 5<=j<=9:p.z=max(p.z,zd+.004)
            if 6<=j<=9:p.z-=.016*cs(p.x/.2*pi/2)**2*(1 if p.z>zd+.10 else 0)   # cekungan di antara paha
            vs.append(p)
        if j:
            for i in range(N):a=(j-1)*N+i;b=(j-1)*N+(i+1)%N;fs.append((a,b,b+N,a+N))
    o=ob('rokdd',vs,fs,mat('rokdd',col,.88,bump=.12,bscale=600,sheen=.2),h.o);o.data.shade_smooth();m=o.modifiers.new('U','SUBSURF');m.levels=m.render_levels=1;return o
