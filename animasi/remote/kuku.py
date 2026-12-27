from mathutils.bvhtree import BVHTree
def kuku(h):   # kuku mengikuti lengkung ujung jari
    F=[[i for i,_ in q] for q in base()['F']['body']];T=BVHTree.FromPolygons([V(p) for p in h.P],F);m=mat('kuku',(.52,.25,.155),.24,coat=.5);m2=mat('kuku2',(.90,.80,.72),.25,coat=.5)
    for q in('.R','.L'):
        pn=(V(h.H['finger3-1'+q])-V(h.H['wrist'+q])).cross(V(h.H['finger5-1'+q])-V(h.H['finger2-1'+q]));pn=(pn if pn.dot(V((-1 if q=='.L' else 1,0,-1)))>0 else -pn).normalized();ax=(V(h.H['finger2-1'+q])-V(h.H['finger5-1'+q])).normalized()
        for f in(1,2,3,4,5):
            b=f'finger{f}-3{q}';a,e=V(h.H[b]),V(h.TL[b]);d=(e-a).normalized();up_=-(-ax*.7+pn*.55) if f==1 else -pn;up_=(up_-d*up_.dot(d)).normalized();sd=d.cross(up_);w=(.0060,.0045,.0047,.0045,.0038)[f-1];L=(.0125,.0100,.0105,.0100,.0085)[f-1]
            h0=T.ray_cast(e+d*.03,-d);tip=e+d*max(-.004,((h0[0]-e).dot(d) if h0[0] else 0));vs=[];fs=[];mi=[];n=10
            for j in range(n+1):
                v=j/n;ww=w*min(1,math.sqrt(max(.0,1-(max(0,(.30-v)/.30))**2.2))+.12)*(1-.22*max(0,(v-.8)/.2)**2)
                for i in range(n+1):
                    s=i/n*2-1;c=tip-d*(.0052+L*(1-v))+sd*s*ww*.96;r=T.ray_cast(c+up_*.03,-up_);p=r[0] if r[0] else c;vs.append(p+up_*(.00055*(1-abs(s)**4)-.0002*(v<.05)))
                    if i and j:k=j*(n+1)+i;fs.append([(x,-1) for x in(k-n-2,k-n-1,k,k-1)])
            o=h.mesh('kuku'+b,np.array([list(x) for x in vs]),fs,m,W={b:np.ones(len(vs))},sub=1)
