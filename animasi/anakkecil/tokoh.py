"""Bu Rini (tetangga gaya), Dodo 5 tahun, suaminya. Mamah diambil dari ../tetangga"""
_tt=open('/home/user/animasi/tetangga/tokoh.py').read();exec(compile(_tt,'tokohT','exec'))
RBR=os.environ.get('RBR','long01')
def burini():
    X=[('head/head-diamond',.30),('head/head-fat-incr',.12),('nose/nose-point-up',.35),('nose/nose-scale-horiz-incr',.12),('mouth/mouth-scale-horiz-incr',.35),('mouth/mouth-upperlip-volume-incr',.45),('mouth/mouth-lowerlip-volume-incr',.45),('chin/chin-prominent-incr',.2),('neck/neck-double-decr',1.),('macrodetails/asian-female-young',-.2),('macrodetails/asian-female-old',.2)]+D2('eyes/eye-scale-incr',.85)+D2('cheek/cheek-bones-incr',.5)
    Tokoh.lgn=1.05;Tokoh.cv=.78;h=Tokoh('burini',female=True,age='young',skin=KL_,shirt=(.42,.03,.20),pants=(.03,.03,.04),hair=None,long=True,extra=X,weight=.30);buang(h,'bulu')
    dasar(h,'young_lightskinned_female_diffuse3',(.80,.60,.47),'eyebrow002',(.26,.17,.13),'eyelashes03' if os.path.exists(MHA+'eyelashes/eyelashes03') else 'eyelashes02',tebal=4.);h.cm0,h.nk0=.0,.35;h.lid0=.06
    pakai(h,'ramb',f'hair/{RBR}/{RBR}',helai_('br_ramb',f'hair/{RBR}/{RBR}_diffuse.png',(.50,.27,.15),.42),sub=1);kulitrambut(h);daster(h,'../anakkecil/macan.png',3.2,h.H['foot.L'].z+.06)
    em=mat('emas',(.80,.55,.14),.22,metal=1);z=h.H['neck01'].z;nk=h.H['neck01']
    HM.append(h);return h
def dodo():
    X=[('head/head-round',.85),('head/head-age-decr',.45),('head/head-fat-incr',.30),('head/head-scale-horiz-incr',.8),('head/head-scale-vert-incr',.7),('head/head-scale-depth-incr',.8)]+D2('eyes/eye-scale-incr',1.)+D2('cheek/cheek-volume-incr',.9);Tokoh.lgn=1.05;Tokoh.cv=.90
    h=Tokoh('dodo',age='child',skin=KL_,shirt=(.86,.50,.03),pants=(.10,.16,.09),hair=None,extra=X,weight=.55);buang(h,'bulu');kulit_(h,'young_lightskinned_male_diffuse3',(.80,.62,.49));h.cm0,h.nk0=.25,.45;h.lid0=.0;h.u=0
    alisnya(h,'eyebrow011',helai_('dd_alis','eyebrows/eyebrow011/eyebrow011.png',(.36,.28,.23),.8,alfa=2.));pakai(h,'bulum','eyelashes/eyelashes02/eyelashes02',helai_('dd_bulu','eyelashes/eyelashes02/eyelashes02.png'),sub=0);rb=os.environ.get('RDD','short02');pakai(h,'ramb',f'hair/{rb}/{rb}',helai_('dd_ramb',f'hair/{rb}/{rb}_diffuse.png',(.17,.13,.11),.40),sub=1);h.o.scale=(.74,)*3;HM.append(h);return h
def suami(kumiskucing=1):
    X=[('head/head-round',.5),('head/head-fat-incr',.35),('nose/nose-scale-horiz-incr',.35),('macrodetails/asian-male-young',-.4),('macrodetails/asian-male-old',.4),('stomach/stomach-pregnant-incr',.5)]+D2('eyes/eye-scale-incr',.5);Tokoh.cv=.90;Tokoh.lgn=1.05
    h=Tokoh('suami',skin=KL_,shirt=(.82,.80,.74),pants=(.10,.12,.20),hair=None,extra=X,weight=.6);buang(h,'bulu');h.cm0,h.nk0=0,.2;h.u=0;dasar(h,'middleage_lightskinned_male_diffuse',(.68,.51,.40),tebal=2.);pakai(h,'ramb','hair/short01/short01',helai_('sm_ramb','hair/short01/short01_diffuse.png',(.17,.15,.14),.5),sub=1)
    if kumiskucing:coretmuka(h)
    HM.append(h);return h
def coretmuka(h):   # kumis kucing, hidung, dan lingkaran mata dari spidol: pita tipis menempel kulit
    mc=h.P[:13380][h.L[:13380]>.6].mean(0);e=(h.eyeC[0]+h.eyeC[1])*.5;vs=[];fs=[];nz_=float(mc[2]+.030)
    def garisk(P,w=.0023):
        b=len(vs);L=[]
        for x,z in P:
            r=h.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))
            if r[0]:n=r[1] if r[1].y<0 else -r[1];L.append((r[0]+n*.0012,n))
        for i,(p,n) in enumerate(L):
            d=(L[min(i+1,len(L)-1)][0]-L[max(0,i-1)][0]).normalized();s=d.cross(n).normalized()*w;q=len(vs);vs.extend([p-s,p+s])
            if i:fs.append((q-2,q-1,q+1,q))
    for s in(-1,1):
        for k in(-1,0,1):garisk([(s*(.020+.034*u),nz_-.004+k*(.004+.012*u)) for u in np.linspace(0,1,14)])
        c=[q for q in h.eyeC if q.x*s>0][0];garisk([(c.x+.027*cs(a),c.z+.001+.026*sn(a)) for a in np.linspace(0,2*pi,40)],.0025)
    for r in np.linspace(.001,.0085,7):garisk([(r*cs(a),nz_+.010+.8*r*sn(a)) for a in np.linspace(0,2*pi,20)],.0012)
    h.headobj('coret',vs,fs,mat('spidolh',(.012,.012,.018),.35),0)
