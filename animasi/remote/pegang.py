from scipy.optimize import least_squares
class Genggaman:   # hitung genggaman sekali di ruang istirahat (relatif pergelangan), jari menempel ke remote
    def __init__(s,h,rem,q='.R',miring=None,geser=None,cari=0):
        s.h=h;s.q=q;s.rem=rem;H=h.H;TL=h.TL;EV_=lambda k,d:[float(x) for x in os.environ.get(k,d).split(',')]
        wr=V(H['wrist'+q]);s.r0=V(H['finger3-1'+q])-wr;pn=s.r0.cross(V(H['finger5-1'+q])-V(H['finger2-1'+q]));s.pn=pn=pn if pn.dot(V((-1 if q=='.L' else 1,0,-1)))>0 else -pn
        inn=pn.normalized();mid=(V(H['finger2-1'+q])+V(H['finger5-1'+q]))*.5;ax=(V(H['finger2-1'+q])-V(H['finger5-1'+q]));ax=(ax-inn*ax.dot(inn)).normalized();fw=s.r0-inn*s.r0.dot(inn);fw=(fw-ax*fw.dot(ax)).normalized();s.ax,s.fw,s.inn=ax,fw,inn
        th=EV_('GMIR','.25')[0] if miring is None else miring;g=EV_('GGES','-.008,-.002,.0145') if geser is None else geser
        Y=ax*cs(th)+fw*sn(th);X=Y.cross(inn);s.kn=1 if X.dot(fw)<0 else -1;s.R=M((X,Y,inn)).transposed();s.p=mid+fw*g[0]+ax*g[1]+inn*(g[2]+rem.H/2);s.T0=M.Translation(s.p)@s.R.to_4x4()
        s.ROT={}
        for f,(y,z) in zip((2,3,4,5),((.022,-.004),(.001,.001),(-.019,.002),(-.037,.001))):s.ROT[f]=s.jari(f,V((-s.kn*(rem.W/2+.0062),0,z)),y)
        s.J={};x=None
        for nm in('play','pause','mundur','cepat','volk') if not cari else ('play','pause','mundur','volk'):
            b=rem.b[nm].location;s.J[nm]=s.jempol(V((b.x,b.y,rem.H/2+.0105)),nm);cari or s.J.__setitem__(nm+'^',s.jempol(V((b.x,b.y-.004,rem.H/2+.0215)),nm+'^'))
    def fk(s,f,rots):
        H,TL,q=s.h.H,s.h.TL,s.q;b=[f'finger{f}-{i}{q}' for i in(1,2,3)];p=[V(H[b[0]])];A=M.Identity(3)
        for i in range(3):A=A@rots[i];n=V(H[b[i+1]]) if i<2 else V(TL[b[2]]);p.append(p[-1]+A@(n-V(H[b[i]])))
        return p,A
    def lok(s,p):return s.R.transposed()@(p-s.p)
    def tembus(s,pp,r):   # seberapa dalam titik jari masuk ke badan remote
        o=[]
        for a,b in zip(pp,pp[1:]):
            for u in(.25,.5,.75,1.):
                q=s.lok(a.lerp(b,u));d=min(s.rem.W/2+r-abs(q.x),s.rem.L/2+r-abs(q.y),s.rem.H/2+r-abs(q.z));o.append(max(0,d))
        return o
    def jari(s,f,tj,y):
        rem_=s.rem
        H,TL,q=s.h.H,s.h.TL,s.q;d=[(V(H[f'finger{f}-{i+1}{q}']) if i<3 else V(TL[f'finger{f}-3{q}']))-V(H[f'finger{f}-{i}{q}']) for i in(1,2,3)];ax=[x.cross(s.pn).normalized() for x in d];n=s.pn.normalized()
        def rot(v):return [M.Rotation(v[3],3,n)@M.Rotation(v[0],3,ax[0]),M.Rotation(v[1],3,ax[1]),M.Rotation(v[2],3,ax[2])]
        def e(v):
            p,_=s.fk(f,rot(v));t=s.lok(p[-1]);return [80*max(0,abs(-s.kn*t.x-(rem_.W/2+.003))-.0055),80*max(0,abs(t.z-.006)-.007),10*(t.y-y),.22*(v[2]-.6*v[1]),.10*(v[0]-.15),.25*v[3]]+[150*x for x in s.tembus(p,.0068)]
        best=min((least_squares(e,diff_step=2e-3,x0=[a,b,.6*b,0],bounds=([-.35,0,0,-.35],[1.5,1.9,1.2,.35])) for a,b in((-.3,.05),(-.3,1.),(0,1.5),(-.2,.5))),key=lambda r:r.cost);p,_=s.fk(f,rot(best.x));s.C=getattr(s,'C',0)+best.cost;s.log(f,best,s.lok(p[-1]),p,.0068);return rot(best.x)
    def jempol(s,tj,nm):
        H,TL,q=s.h.H,s.h.TL,s.q;d=[(V(H[f'finger1-{i+1}{q}']) if i<3 else V(TL[f'finger1-3{q}']))-V(H[f'finger1-{i}{q}']) for i in(1,2,3)];tw=(-s.ax*.7+s.pn.normalized()*.55).normalized();ax=[x.cross(tw).normalized() for x in d];pad=(tw-d[2].normalized()*tw.dot(d[2].normalized())).normalized()
        def rot(v):
            w=V(v[:3]);a=w.length;return [M.Rotation(a,3,w/a) if a>1e-6 else M.Identity(3),M.Rotation(v[3],3,ax[1]),M.Rotation(v[4],3,ax[2])]
        def e(v):
            p,A=s.fk(1,rot(v));t=s.lok(p[-1]);b=s.R.transposed()@(A@pad);return [90*(t[i]-tj[i]) for i in(0,1,2)]+[.22*b.x,.22*b.y,.30*min(0,-b.z-.75)]+[.10*x for x in v[:3]]+[.10*(v[3]-.25),.12*(v[4]-.25)]+[130*x for x in s.tembus(p[1:],.0085)]
        best=min((least_squares(e,diff_step=2e-3,x0=x0,bounds=([-1.6]*3+[-.25,-.35],[1.6]*3+[1.1,1.1])) for x0 in([0,0,0,.2,.2],list(s.pn.normalized()*.5)+[.3,.2],list(-s.pn.normalized()*.5)+[.3,.2],list(s.ax*.5)+[.2,.2],list(-s.fw*.5)+[.3,.3],list(s.fw*.5)+[.3,.3])),key=lambda r:r.cost);p,_=s.fk(1,rot(best.x));s.C+=best.cost*(1. if nm in('pause','cepat','mundur','play','volk') else 0);s.log(nm,best,s.lok(p[-1])-tj,p[1:],.0085);return [r.to_quaternion() for r in rot(best.x)]
    def log(s,nm,b,t,p,r):
        if os.environ.get('GLOG'):print('GG',nm,'biaya %.4f'%b.cost,'ujung',[round(1000*x,1) for x in t],'tembus mm',round(1000*max(s.tembus(p,r)),1),'sudut',[round(float(x),2) for x in b.x],flush=True)
    def tangan(s,T):   # T: letak remote yang diinginkan (lokal badan) -> letak pergelangan
        X=T@s.T0.inverted();return tuple(X@V(s.h.H['wrist'+s.q])),X.to_3x3()@s.r0,X.to_3x3()@s.pn
    def pasang(s,jp):   # jp: [(nama,bobot),...] posisi jempol
        h=s.h;q=s.q;G0=h.pm['wrist'+q].to_3x3()@h.rest['wrist'+q].to_3x3().inverted();G={'wrist'+q:G0};Q=None;tot=0
        for nm,w in jp:
            if w<=0:continue
            tot+=w;Q=[x.copy() for x in s.J[nm]] if Q is None else [a.slerp(b,w/tot) for a,b in zip(Q,s.J[nm])]
        for b in h.order:
            if not(b.startswith('finger') and b.endswith(q)):continue
            f,i=int(b[6]),int(b[8])-1;pa=h.par[b];r=Q[i].to_matrix() if f==1 else s.ROT[f][i];g=G.get(pa) or h.pm[pa].to_3x3()@h.rest[pa].to_3x3().inverted();G[b]=g@r;head=h.pm[pa]@(h.rest[pa].inverted()@h.H[b]);h.pm[b]=M.Translation(head)@(G[b].to_4x4()@h.rest[b].to_3x3().to_4x4())
            h.o.pose.bones[b].matrix_basis=(h.pm[pa]@h.rest[pa].inverted()@h.rest[b]).inverted()@h.pm[b]
        up();X=h.pm['wrist'+q]@h.rest['wrist'+q].inverted();s.rem.e.matrix_world=h.o.matrix_world@X@s.T0
