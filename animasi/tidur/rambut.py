def garisrambut(h,x,y,z,g):
    e,R,y0,y1=g;yy=(y-y0)/(y1-y0);X_=(0,.17,.23,.285,.31,.40,.46,.60,.70,.84,1.2);Z_=(.58,.56,.36,.25,.08,-.20,-.20,-.24,-.46,-.60,-.64);return e.z+R*float(np.interp(yy,X_,Z_))+.02*R*sn(x*110)
def rambutberdiri(h,col=(.013,.010,.009)):   # potongan spiky: rambut mengalir dari pusaran di belakang kepala ke depan, duri di puncak & belakang
    e=(h.eyeC[0]+h.eyeC[1])*.5;hp=h.headP;y0,y1=float(hp[:,1].min()),float(hp[:,1].max());R=h.top-e.z;C=V((0,(y0+y1)/2+.05*(y1-y0),e.z+.15*R));rg=np.random.default_rng(int(os.environ.get('RSD','4')));vs=[];fs=[];n_=0;gr=(e,R,y0,y1)
    xk=max(abs(q[0]) for q in hp if abs(q[2]-e.z-.42*R)<.012);kup=lambda x,y,z:abs(x)>xk+.0015 and z<e.z+.24*R and .43<(y-y0)/(y1-y0)<.80;h.kup=kup;kulitkepala(h,gr);YY=lambda p:(p.y-y0)/(y1-y0);U=rg.uniform
    def muka(d):
        d=d.normalized();r=h.bv.ray_cast(C+d*.5,-d);return (r[0],r[1] if r[1].dot(d)>0 else -r[1]) if r[0] else (None,None)
    W_=muka(V((.012,.62,.80)))[0]
    def alir(p,n):   # arah sisir: menjauhi pusaran + sedikit turun
        a=p-W_;a=a.normalized() if a.length>1e-5 else V((0,-1,0));bl=min(1,max(0,(YY(p)-.55)/.3));a=a*(1-.35*bl)+V((0,-.35*(1-bl),-.30-.75*bl));cb=min(1,max(0,(.62-YY(p))/.08))*min(1,max(0,(.42-(p.z-e.z)/R)/.25));a=a*(1-.8*cb)+V((0,-.10,-1))*cb;a-=n*a.dot(n);return a.normalized() if a.length>1e-5 else V((0,-1,0))
    F=[]
    while len(F)<900:   # gumpalan halus yang mengikuti sisiran
        d=V((rg.normal(),rg.normal(),rg.normal()+.35)).normalized();p,n=muka(d)
        if p and p.z>e.z-1.1*R:f=alir(p,n);f=(f+f.cross(n)*rg.normal()*.24).normalized();F.append((d,p,n,f,U(.8,1.2),U(.003,.0085)))
    FD=np.array([tuple(q[0]) for q in F]);G=[]
    while len(G)<330:   # duri lancip
        d=V((rg.normal(),rg.normal()+.35,abs(rg.normal())*1.1-.25)).normalized();p,n=muka(d)
        if not p:continue
        yy=YY(p);z_=(p.z-e.z)/R
        if not(z_>.60 or yy>.70 and z_>.10) or yy<.13 or any(d.dot(q[0])>.9968 for q in G):continue
        pk=max(0,1-(p-W_).length/.065);D=n*(.50+.10*pk)+alir(p,n)*.62+V((0,0,.06))+V(rg.normal(size=3))*.30;G.append((d,p,D.normalized(),U(.018,.031)*(1.10 if yy>.45 else .92)*(1 if z_>.60 else .8)))
    GD=np.array([tuple(q[0]) for q in G]);PN=[]
    for ly,(a,b,li,st) in enumerate(((.23,.34,.001,.0066),(.32,.45,.0045,.0075),(.44,.60,.009,.009))):   # lapisan poni
        xs=-.080+ly*.003
        while xs<.080:PN.append((xs,U(a,b),rg.normal()*.005,li+U(0,.004),ly));xs+=st*U(.7,1.3)
    N=int(os.environ.get('NH','30000'));ts=(0,.22,.48,.76,1)
    while n_<N:
        d=V(rg.normal(size=3)).normalized();p,n=muka(d)
        if not p:continue
        yy=YY(p);ln=garisrambut(h,p.x,p.y,p.z,gr)
        if p.z<ln or kup(*p) or (.425<yy<.62 and p.z<e.z+.10*R):continue
        u=min(1,(p.z-ln)/(.07*R))
        if rg.random()>.45+.55*u:continue
        z_=(p.z-e.z)/R;w=U(.00035,.0006);i=int((GD@np.array(d)).argmax());q=G[i];dk=q[0].dot(d)
        if yy<.30 and z_>.50 and rg.random()<(.72 if yy<.20 else .38):   # poni
            ly=0 if rg.random()<.45 else 1 if rg.random()<.55 else 2;g=min((q for q in PN if q[4]==ly),key=lambda q:abs(q[0]-p.x*1.03));tz=e.z+g[1]*R+U(-.002,.004);r=h.bv.ray_cast(V((g[0]+g[2],-.6,tz)),V((0,1,0)))
            if not r[0]:continue
            uj=r[0]+V((p.x-g[0],0,0))*.15+V((0,-.0045-U(0,.0015)-g[3],g[3]*.2));m1=muka(((p-C).normalized()*.55+(uj-C).normalized()*.45))[0]
            if not m1:continue
            tb=U(.005,.011)+g[3]*.75;md=m1+(m1-C).normalized()*tb+V((0,-.004,.003));w*=1.1
        elif dk>.9976 and rg.random()<.8:   # duri
            L=q[3]*U(.7,1.08);uj=(p+q[2]*L).lerp(q[1]+q[2]*q[3]*U(.85,1.05),.86);w*=.8;md=p+n*L*.36+alir(p,n)*L*.22
        else:   # mengikuti sisiran
            c=F[int((FD@np.array(d)).argmax())];tk=min(1,max(0,(yy-.62)/.2))*min(1,max(0,(.35-z_)/.5));L=(.016+.020*min(1,max(0,(z_+.15)/.6)))*(1-.35*tk*min(1,max(0,(.05-z_)/.3)))*c[4]*U(.8,1.1)*(.40+.60*min(1,(p.z-ln)/(.45*R)) if yy<.60 else 1)
            if kup(*(p+c[3]*L)):L*=.45
            sb=yy<.5 and z_<.25;w*=.75 if sb else 1;L*=.8 if sb else 1;t1=(p+c[3]*L).lerp(c[1]+c[3]*L,.12 if sb else .50);a=h.bv.find_nearest(t1)[0];b_=h.bv.find_nearest(p+c[3]*L*.5)[0]
            if not a or not b_:continue
            lf=c[5]*(.25 if z_<.15 and yy<.6 else .7 if yy<.55 and z_<.45 else 1)+U(0,.002)+.002*tk;uj=a+n*lf;md=b_+n*(lf*1.25+.002)
        sd=(uj-p).cross(n);sd=sd.normalized() if sd.length>1e-7 else V((1,0,0));b=len(vs)
        for t,k in zip(ts,(1,1,.95,.7,.1)):c=(p-n*.0008)*(1-t)**2+md*2*t*(1-t)+uj*t*t;vs+=[c-sd*w*k,c+n*w*k,c+sd*w*k]
        for j in range(4):f=b+3*j;fs+=[(f,f+1,f+4,f+3),(f+1,f+2,f+5,f+4)]
        n_+=1
    return h.headobj('rambut2',vs,fs,mat(h.name+'_rbt',col,.42),0)
