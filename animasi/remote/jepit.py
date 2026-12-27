class Jepit(Genggaman):   # jari kiri menjepit gorengan: 3 jari di satu sisi, jempol di sisi lain, tanpa tembus
    def __init__(s,h,obj,rad,q='.L',maju=.088,luar=.034):
        s.h=h;s.q=q;s.obj=obj;s.rad=V(rad);H=h.H;wr=V(H['wrist'+q]);s.r0=V(H['finger3-1'+q])-wr;pn=s.r0.cross(V(H['finger5-1'+q])-V(H['finger2-1'+q]));s.pn=pn=pn if pn.dot(V((-1 if q=='.L' else 1,0,-1)))>0 else -pn
        inn=pn.normalized();i2,i3=V(H['finger2-1'+q]),V(H['finger3-1'+q]);mid=(i2+i3)*.5;ax=i2-V(H['finger5-1'+q]);ax=(ax-inn*ax.dot(inn)).normalized();fw=s.r0-inn*s.r0.dot(inn);fw=(fw-ax*fw.dot(ax)).normalized();s.ax,s.fw,s.inn=ax,fw,inn;s.C=0
        s.R=M((fw,ax,inn)).transposed();
        if s.R.determinant()<0:s.R=M((fw,-ax,inn)).transposed()
        s.sy=1 if s.R.col[1].dot(ax)>0 else -1;s.p=mid+fw*maju+inn*luar+ax*.004;s.T0=M.Translation(s.p)@s.R.to_4x4();rx,ry,rz=rad
        s.bersama(maju,luar)
    def bersama(s,maju,luar):   # letak benda + semua jari dihitung sekaligus: ujung jari pas di permukaan, tidak ada yang masuk
        H,TL,q=s.h.H,s.h.TL,s.q;n=s.pn.normalized();R0=s.R.copy();mid=s.p-s.fw*maju-s.inn*luar;D={f:[(V(H[f'finger{f}-{i+1}{q}']) if i<3 else V(TL[f'finger{f}-3{q}']))-V(H[f'finger{f}-{i}{q}']) for i in(1,2,3)] for f in(1,2,3,4,5)};AX={f:[x.cross(s.pn).normalized() for x in D[f]] for f in(2,3,4,5)};tw=(-s.ax*.7+n*.55).normalized();AT=[x.cross(tw).normalized() for x in D[1]];rx,ry,rz=s.rad
        jr=lambda f,v:[M.Rotation(v[3],3,n)@M.Rotation(v[0],3,AX[f][0]),M.Rotation(v[1],3,AX[f][1]),M.Rotation(v[2],3,AX[f][2])]
        def jm(v):w=V(v[:3]);a=w.length;return [M.Rotation(a,3,w/a) if a>1e-6 else M.Identity(3),M.Rotation(v[3],3,AT[1]),M.Rotation(v[4],3,AT[2])]
        def letak(o):w=V(o[3:6]);a=w.length;s.R=(M.Rotation(a,3,w/a) if a>1e-6 else M.Identity(3))@R0;s.p=mid+s.fw*o[0]+s.ax*o[1]+s.inn*o[2]
        def e(v):
            letak(v[:6]);o=[4*(v[0]-.075),4*(v[1]-.018),4*(v[2]-.05)]+[.10*x for x in v[3:6]]
            for k,f in enumerate((2,3,4)):
                w=v[6+4*k:10+4*k];p,_=s.fk(f,jr(f,w));t=s.lok(p[-1]);o+=[150*(s.sd(t)-.0078),60*max(0,t.z+rz*.75),35*(t.x+(.30)*rx),25*(t.y-s.sy*(.018,0,-.018)[k]),.12*(w[0]-.4),.18*(w[2]-.6*w[1]),.25*w[3]]+[170*x for x in s.tembus(p,.0074)]
            w=v[18:23];p,_=s.fk(1,jm(w));t=s.lok(p[-1]);o+=[150*(s.sd(t)-.0096),60*max(0,rz*.75-t.z),30*(t.x+.32*rx),20*(t.y-s.sy*.006)]+[.07*x for x in w[:3]]+[.10*(w[3]-.2),.12*(w[4]-.2)]+[170*x for x in s.tembus(p[1:],.0092)];return o
        lo=[-.02,-.05,.015,-1.6,-1.6,-1.6]+[-.45,0,0,-.35]*3+[-1.4]*3+[-.25,-.35];hi=[.13,.09,.11,1.6,1.6,1.6]+[1.5,1.9,1.2,.35]*3+[1.4]*3+[1.1,1.1];B=None
        for o0 in([.07,.02,.05,0,0,0],[.06,.02,.05]+list(s.ax*.7),[.06,.02,.05]+list(-s.ax*.7),[.06,.03,.05]+list(s.fw*.7),[.06,.03,.05]+list(-s.fw*.7)):
            for tb_ in([0,0,0],list(-s.ax*.4)):
                r=least_squares(e,o0+[.3,.5,.3,0]*3+tb_+[.2,.2],bounds=(lo,hi),diff_step=2e-3,max_nfev=45);B=r if B is None or r.cost<B.cost else B
        v=B.x;e(v);s.T0=M.Translation(s.p)@s.R.to_4x4();qt=lambda R_:[x.to_quaternion() for x in R_];s.ROT={};s.LP={};s.C=B.cost
        for k,f in enumerate((2,3,4)):w=v[6+4*k:10+4*k];s.ROT[f]=qt(jr(f,w));s.LP[f]=qt(jr(f,[max(-.4,w[0]-.50),max(0,w[1]-.35),max(0,w[2]-.25),w[3]]));s.lg(f,B,s.fk(f,jr(f,w))[0],None,.0074)
        w=v[14:18];s.ROT[5]=qt(jr(5,[w[0]+.25,w[1]+.35,w[2]+.2,-.1]));s.LP[5]=qt(jr(5,[max(-.3,w[0]-.3),w[1]*.8,w[2]*.8,-.1]));w=v[18:23];s.JP=qt(jm(w));s.LJ=[a_.slerp(M.Identity(3).to_quaternion(),1.) for a_ in s.JP];s.lg(1,B,s.fk(1,jm(w))[0][1:],None,.0092)
        if os.environ.get('GLOG'):print('BENDA',[round(float(x),3) for x in v[:6]],'jarak ujung mm',[round(1000*s.sd(s.lok(s.fk(f,(jr(f,v[6+4*k:10+4*k])))[0][-1])),1) for k,f in enumerate((2,3,4))],round(1000*s.sd(s.lok(s.fk(1,jm(w))[0][-1])),1),flush=True)
    def tb(s,x,y):rx,ry,rz=s.rad;return rz*math.sqrt(max(.05,1-(x/rx)**2-(y/ry)**2))
    def sd(s,q):
        a=V([q[i]/s.rad[i] for i in range(3)]).length;b=V([q[i]/s.rad[i]**2 for i in range(3)]).length;return a*(a-1)/max(b,1e-6)
    def tembus(s,pp,r):return [max(0,r-s.sd(s.lok(a.lerp(b,u)))) for a,b in zip(pp,pp[1:]) for u in(.25,.5,.75,1.)]
    def jr(s,f,tj):
        H,TL,q=s.h.H,s.h.TL,s.q;d=[(V(H[f'finger{f}-{i+1}{q}']) if i<3 else V(TL[f'finger{f}-3{q}']))-V(H[f'finger{f}-{i}{q}']) for i in(1,2,3)];ax=[x.cross(s.pn).normalized() for x in d];n=s.pn.normalized()
        def rot(v):return [M.Rotation(v[3],3,n)@M.Rotation(v[0],3,ax[0]),M.Rotation(v[1],3,ax[1]),M.Rotation(v[2],3,ax[2])]
        def e(v):
            p,_=s.fk(f,rot(v));t=s.lok(p[-1]);return ([90*(t[i]-tj[i]) for i in(0,1,2)] if tj else [.6*(v[0]-.55),.6*(v[1]-.95),0])+[.20*(v[2]-.6*v[1]),.06*(v[0]-.4),.3*v[3]]+[170*x for x in s.tembus(p,.0074)]
        b=min((least_squares(e,diff_step=2e-3,x0=[a,c,.6*c,0],bounds=([-.45,0,0,-.35],[1.5,1.9,1.2,.35])) for a,c in((-.2,.4),(.2,.6),(.5,.9),(.8,.2))),key=lambda r:r.cost);p,_=s.fk(f,rot(b.x));s.lg(f,b,p,tj,.0074);return [r.to_quaternion() for r in rot(b.x)]
    def jm(s,tj):
        H,TL,q=s.h.H,s.h.TL,s.q;d=[(V(H[f'finger1-{i+1}{q}']) if i<3 else V(TL[f'finger1-3{q}']))-V(H[f'finger1-{i}{q}']) for i in(1,2,3)];tw=(-s.ax*.7+s.pn.normalized()*.55).normalized();ax=[x.cross(tw).normalized() for x in d];pad=(tw-d[2].normalized()*tw.dot(d[2].normalized())).normalized()
        def rot(v):w=V(v[:3]);a=w.length;return [M.Rotation(a,3,w/a) if a>1e-6 else M.Identity(3),M.Rotation(v[3],3,ax[1]),M.Rotation(v[4],3,ax[2])]
        def e(v):
            p,A=s.fk(1,rot(v));t=s.lok(p[-1]);b=s.R.transposed()@(A@pad);return [90*(t[i]-tj[i]) for i in(0,1,2)]+[.25*b.x,.25*b.y,.4*max(0,b.z+.6)]+[.08*x for x in v[:3]]+[.10*(v[3]-.25),.12*(v[4]-.25)]+[170*x for x in s.tembus(p[1:],.0092)]
        b=min((least_squares(e,diff_step=2e-3,x0=x0,bounds=([-1.6]*3+[-.25,-.35],[1.6]*3+[1.1,1.1])) for x0 in([0,0,0,.2,.2],list(s.pn.normalized()*.5)+[.3,.2],list(-s.pn.normalized()*.5)+[.3,.2],list(s.ax*.5)+[.2,.2],list(-s.ax*.6)+[.2,.2],list(-s.fw*.5)+[.3,.3],list(s.fw*.5)+[.3,.3])),key=lambda r:r.cost);p,_=s.fk(1,rot(b.x));s.lg(1,b,p[1:],tj,.0092);return [r.to_quaternion() for r in rot(b.x)]
    def lg(s,f,b,p,tj,r):
        if os.environ.get('GLOG'):print('JP',f,'biaya %.4f'%b.cost,'meleset mm',round(1000*(s.lok(p[-1])-tj).length,1) if tj else '-','tembus mm',round(1000*max(s.tembus(p,r)),1),[round(float(x),2) for x in b.x],flush=True)
    def pasang(s,buka):   # buka 0=menjepit 1=terbuka ; mengembalikan letak benda (dunia)
        h=s.h;q=s.q;G={'wrist'+q:h.pm['wrist'+q].to_3x3()@h.rest['wrist'+q].to_3x3().inverted()}
        for b in h.order:
            if not(b.startswith('finger') and b.endswith(q)):continue
            f,i=int(b[6]),int(b[8])-1;pa=h.par[b];a,c=(s.JP,s.LJ) if f==1 else (s.ROT[f],s.LP[f]);r=a[i].slerp(c[i],buka).to_matrix();g=G.get(pa) or h.pm[pa].to_3x3()@h.rest[pa].to_3x3().inverted();G[b]=g@r;hd=h.pm[pa]@(h.rest[pa].inverted()@h.H[b]);h.pm[b]=M.Translation(hd)@(G[b].to_4x4()@h.rest[b].to_3x3().to_4x4())
            h.o.pose.bones[b].matrix_basis=(h.pm[pa]@h.rest[pa].inverted()@h.rest[b]).inverted()@h.pm[b]
        up();return h.o.matrix_world@h.pm['wrist'+q]@h.rest['wrist'+q].inverted()@s.T0
