"""Pemain 'Kota di Atas Daun': kepala digedein sedikit lewat tulang kepala supaya kocak & ekspresif"""
KEP=1.0;_pose0=Human.pose
# warna kulit dari foto pesanan: L01 (light) & LM01.5 (light-medium), dibagi rata-rata tekstur kulitnya
L01,LM15=(.880,.617,.497),(.880,.571,.328);_TK={'young_lightskinned_male':(.631,.386,.262),'middleage_lightskinned_male':(.694,.429,.279),'middleage_lightskinned_female':(.644,.386,.254)};_kul0=kulit_
def kulit_(h,f,tint=(1,1,1),*a,**k):
    u=max(.35,min(1,(.80-tint[0])/.24));c=[(p+(q-p)*u)*.90 for p,q in zip(L01,LM15)];t=next((v for n,v in _TK.items() if f.startswith(n)),(.65,.39,.265));return _kul0(h,f,tuple(x/y for x,y in zip(c,t)),*a,**k)
def _posek(s,p):   # kepala membesar dari pangkal leher; k_mata: mata melotot
    p=dict(p);k=getattr(s,'kps',1.)*p.pop('besar',1.);mt=p.pop('melotot',1.);_pose0(s,p)
    if k!=1.:
        hj=s.pm['head'].translation.copy();X=M.Translation(hj)@M.Diagonal((k,k,k,1))@M.Translation(-hj)
        for b in s.order:
            if b=='head' or b=='jaw' or b[:3] in('eye','orb'):s.pm[b]=X@s.pm[b]
        pa=s.par['head'];par=s.pm[pa]@s.rest[pa].inverted()@s.rest['head'];s.o.pose.bones['head'].matrix_basis=par.inverted()@s.pm['head']
    for q in('.L','.R'):s.o.pose.bones['eye'+q].scale=(mt,)*3
Human.pose=_posek
BOCAH=lambda a:[('macrodetails/asian-male-young',-a),('macrodetails/asian-male-child',a),('macrodetails/universal-male-young-averagemuscle-averageweight',-a),('macrodetails/universal-male-child-averagemuscle-averageweight',a)]
def rambutan(h,r,wr=(.22,.18,.16),abu=0):pakai(h,'ramb',f'hair/{r}/{r}',helai_(h.name+'_ramb',f'hair/{r}/{r}_diffuse.png',wr,.5,abu=abu),sub=1)
def bajunya(h,atas,bawah,pendek=1,kode='male_casualsuit06',zb=.585):
    b=f'clothes/{kode}/{kode}';k=h.H['neck01'].z/1.35;m=bajuuv(h.name+'_bajuu',b,(atas,.5,.70) if kode[-1]=='6' else (atas,.12,.7),(bawah,.03,.35),.5);o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o
    if pendek:lt=h.H['lowerleg01.L'].z+.055*k;potong(o,lt)
    istirahat(o,h.H['upperleg01.L'].z-.12*k);nk=h.H['neck01'];buangtubuh(h,dl,(lambda p:(p.z>nk.z-.16*k and abs(p.x)<.075 and p.y<nk.y) or p.z<lt+.05) if pendek else (lambda p:p.z>nk.z-.16*k and abs(p.x)<.075 and p.y<nk.y));d=o.modifiers.new('T','SOLIDIFY');d.thickness=.004;d.offset=1
def sepatu14(h,c1=(.95,.95,.92)):
    o,dl=pakai(h,'sepatu','clothes/shoes04/shoes04',kain_(h.name+'_spt','clothes/shoes04/shoes04',c1,rough=.5,sheen=0,sat=.3,val=1.6),sub=1);buangtubuh(h,dl);h.sol=max(0,-min(v.co.z for v in o.data.vertices))
def kamu(nm='kamu'):   # tokoh utama umur ~14: badan remaja kecil, pipi lebih penuh, mata lebih besar, kaos biru langit
    X=BOCAH(.52)+[('head/head-oval',.15),('head/head-age-decr',.35),('chin/chin-triangle',.25),('nose/nose-scale-horiz-decr',.20),('nose/nose-point-up',.30),('nose/nose-volume-decr',.35),('mouth/mouth-scale-horiz-decr',.05),('mouth/mouth-upperlip-volume-decr',.35),('mouth/mouth-angles-up',.45),('neck/neck-double-decr',1.),('torso/torso-scale-horiz-decr',.5)]+D2('eyes/eye-scale-incr',1.45)+D2('eyes/eye-height2-incr',.40)+D2('eyes/eye-bag-decr',.8)+D2('cheek/cheek-volume-incr',.30)
    Tokoh.cv=.90;h=Tokoh(nm,skin=(.52,.285,.165),shirt=WARNA_MC(),pants=(.05,.075,.13),hair=None,sleeve=.4,extra=X,weight=0);buang(h,'baju','celana','bulu');h.cm0,h.nk0=.15,.25;h.u=0;h.kps=1.20
    dasar(h,'young_lightskinned_male_diffuse3',(.76,.56,.43),'eyebrow001',(.42,.34,.29),tebal=3.);alishelai(h);rambutberdiri(h);bajunya(h,WARNA_MC(),(.88,.42,.05));sepatu14(h,(1.,.95,.9));h.o.scale=(.98,)*3;HM.append(h);return h
def bocil(nm='bocil',baju=(.98,.55,.03),cel=(.60,.05,.05),i=0,rb='short02'):
    X=[[('head/head-round',.8),('nose/nose-scale-horiz-incr',.3)],[('head/head-square',.5)],[('head/head-triangular',.6)]][i%3]+[('head/head-age-decr',.5),('mouth/mouth-angles-up',.4)]+D2('eyes/eye-scale-incr',1.0)+D2('eyes/eye-height2-incr',.3)+D2('cheek/cheek-volume-incr',.8)
    h=Tokoh(nm,age='child',skin=KL_,shirt=baju,pants=cel,hair=None,extra=X);buang(h,'baju','celana','bulu');h.cm0,h.nk0=.2,.3;h.kps=1.20;h.u=0;kulit_(h,'young_lightskinned_male_diffuse3',(.70,.51,.39) if i%2 else (.80,.61,.48));alisnya(h,'eyebrow011',helai_('sw_alis','eyebrows/eyebrow011/eyebrow011.png',(.42,.33,.28),.8,alfa=1.5));pakai(h,'bulum','eyelashes/eyelashes01/eyelashes01',helai_('sw_bulu','eyelashes/eyelashes01/eyelashes01.png'),sub=0);rambutan(h,rb);bajunya(h,baju,cel);sepatu14(h,(.95,.25,.2) if i%2 else (.3,.8,.4));h.o.scale=(.80,)*3;HM.append(h);return h
def dewasa(nm,X,w,tua,kulit,ramb,baju,cel,kumis=0,abu=0,kps=1.17,wr=(.24,.21,.19),pendek=0):
    SPT[0]=1;h=orang(nm,X+D2('eyes/eye-scale-incr',.6),w,tua,kulit,ramb,baju,cel,kumis,abu,wr);h.kps=kps;h.nk0=.3;return h
def handukleher(h,c=(.95,.95,.90)):
    nk=h.H['neck01'];P=h.P;m=mat('hdkl',c,.95,sheen=.6,bump=.6,bscale=300);vs=[];fs=[];N=40
    for i in range(N+1):
        a=pi*(-.12+1.24*i/N);u=abs(i/N-.5)*2;x=.098*cs(a);y=nk.y+.018+.075*sn(a);z=nk.z-.012+.018*sn(a);w=.030
        if u>.80:k=(u-.80)/.2;z-=.20*k;y-=.045*k+.02;x=math.copysign(.085+.01*k,x)
        for d,e in((-1,0),(0,.010),(1,0)):vs.append(V((x*(1+.10*(d*(1-u))+e),y+(-.02 if u>.8 else .012)*d*0,z+w*d*(1 if u<.8 else .2)))+V((d*.03*(u>.80),0,0)))
        if i:b=3*i;fs+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
    o=h.headobj('hdkl',vs,fs,m,1);o.vertex_groups['head'].name='spine01';d=o.modifiers.new('T','SOLIDIFY');d.thickness=.010
def celemek(h,c=(.90,.10,.06)):   # kain di depan badan
    m=mat(h.name+'_clmk',c,.85,sheen=.2);vs=[];fs=[];P=h.P;Z=np.linspace(h.H['spine02'].z+.02,h.H['lowerleg01.L'].z+.10,16);R0=[]
    for j,z in enumerate(Z):
        w=.10+.10*min(1,j/4)
        for i in range(13):
            x=w*(-1+i/6);q=P[(np.abs(P[:13380,0] if 0 else P[:,0])<.03+abs(x))&(np.abs(P[:,2]-z)<.03)&(np.abs(P[:,0])>max(0,abs(x)-.03))&(np.abs(P[:,0])<.22)];y=(q[:,1].min() if len(q) else -.1)-.034;y=min(y,-.10-.02*(j>6));vs.append(V((x,y+.35*max(0,abs(x)-.13),z)))
        if j:fs+=[((j-1)*13+i,(j-1)*13+i+1,j*13+i+1,j*13+i) for i in range(12)]
    o=h.headobj('clmk',vs,fs,m,1);g=o.vertex_groups['head'];g.name='spine05';g2=o.vertex_groups.new(name='spine02')
    for i in range(len(vs)):u=max(0,1-(i//13)/6);g.add([i],1-u,'REPLACE');g2.add([i],u,'REPLACE')
def abangbakso():
    h=dewasa('abk',[('head/head-round',.7),('head/head-fat-incr',.5),('nose/nose-scale-horiz-incr',.45),('nose/nose-volume-incr',.3)],.55,.25,(.60,.43,.32),None,(.90,.86,.78),(.12,.13,.17),1);topi(h) if 0 else pecil(h,(.93,.93,.90));handukleher(h,(.98,.30,.25));celemek(h,(.10,.45,.32));return h
def pecil(h,c):   # topi kain bundar
    z0=h.eyeC[0].z+.045;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();cy=(y0+y1)/2;ry=(y1-y0)/2+.012;rx=np.abs(q[:,0]).max()+.012;top=h.top+.012-z0;vs=[];fs=[];N=56
    for j in range(9):
        u=j/8*1.5708;k=abs(cs(u))**.45 if j<8 else .01
        for n in range(N):a=2*pi*n/N;vs.append(V((rx*k*cs(a),cy+ry*k*sn(a),z0+top*sn(u)-.012*sn(a)*(1-j/8))))
        if j:fs+=[((j-1)*N+n,(j-1)*N+(n+1)%N,j*N+(n+1)%N,j*N+n) for n in range(N)]
    h.headobj('pecil',vs,fs,mat(h.name+'_pcl',c,.9,sheen=.3),1)
def topihansip(h,c=(.05,.22,.08)):   # helm bundar hansip
    z0=h.eyeC[0].z+.040;q=h.headP[(h.headP[:,2]>z0-.012)&(h.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();cy=(y0+y1)/2;ry=(y1-y0)/2+.022;rx=np.abs(q[:,0]).max()+.024;top=h.top+.03-z0;vs=[];fs=[];N=64;PR=[(1.22,-.012),(1.23,-.006),(1.10,.004),(1.02,.018)]+[(cs(u)**.7,.02+(top-.02)*sn(u)) for u in np.linspace(.12,1.56,8)]
    for j,(k,z) in enumerate(PR):
        for n in range(N):a=2*pi*n/N;vs.append(V((rx*k*cs(a),cy+ry*k*sn(a),z0+z-.012*sn(a))))
        if j:fs+=[((j-1)*N+n,(j-1)*N+(n+1)%N,j*N+(n+1)%N,j*N+n) for n in range(N)]
    h.headobj('helmh',vs,fs,mat('helmh',c,.28,coat=.8),1);t=[]
    vs=[];fs=[]
    for j,(k,z) in enumerate(((1.035,.020),(1.045,.024),(1.03,.040))):
        for n in range(N):a=2*pi*n/N;vs.append(V((rx*k*cs(a),cy+ry*k*sn(a),z0+z-.012*sn(a))))
        if j:fs+=[((j-1)*N+n,(j-1)*N+(n+1)%N,j*N+(n+1)%N,j*N+n) for n in range(N)]
    h.headobj('pitah',vs,fs,mat('pitah',(1,.75,.05),.4),1)
def hansip():
    h=dewasa('hsp',[('head/head-square',.6),('head/head-fat-incr',.35),('nose/nose-scale-horiz-incr',.6),('nose/nose-volume-incr',.4),('stomach/stomach-pregnant-incr',.6)],.45,.55,(.56,.40,.30),None,(.16,.42,.10),(.10,.26,.07),1,.2);topihansip(h);return h
def kakek():
    h=dewasa('kkk',[('head/head-oval',.5),('nose/nose-volume-incr',.4),('ears/l-ear-scale-incr',.7),('ears/r-ear-scale-incr',.7)],-.25,1.0,(.70,.53,.42),'short04',(.55,.20,.55),(.25,.14,.08),0,.5,wr=(.75,.72,.68));kulit_tua(h);kumis2(h,(.75,.73,.70));peci_(h);return h
WRG=[('w0',(.95,.20,.25),(.10,.12,.25),'short01',.1),('w1',(.10,.62,.35),(.25,.20,.15),'short02',.3),('w2',(.98,.72,.10),(.15,.10,.30),'short03',-.1),('w3',(.75,.25,.80),(.12,.20,.22),'short03',.0),('w4',(.98,.45,.15),(.08,.10,.12),'short04',.5)]
def warga(i):
    n,b,c,r,w=WRG[i%5];h=dewasa(n,[('head/'+['head-round','head-square','head-triangular','head-oval'][i%4],.6),('nose/nose-scale-horiz-incr',[.4,.1,.5,.2][i%4]),('mouth/mouth-scale-horiz-incr',.2*(i%3))],w,[.1,.3,.0,.1,.4][i%5],[(.62,.46,.36),(.74,.57,.46),(.56,.41,.31),(.66,.50,.39),(.70,.53,.42)][i%5],r,b,c,i%2);return h
def ibuk(i=0):h=ibu() if not i else tante();h.kps=1.14;h.nk0=.3;return h
