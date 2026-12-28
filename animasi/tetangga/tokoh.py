"""Pemain Anak Tetangga: Mamah muda berhijab hijau + gamis bunga, Rio, Mamah Rio"""
def kulitrambut(h,geser=0.):   # kulit kepala digelapkan supaya pelipis tidak botak
    e=(h.eyeC[0]+h.eyeC[1])*.5;hp=h.headP;y0,y1=float(hp[:,1].min()),float(hp[:,1].max());R=h.top-e.z;xk=max(abs(q[0]) for q in hp if abs(q[2]-e.z-.42*R)<.012)
    h.kup=lambda x,y,z:abs(x)>xk+.0015 and z<e.z+.24*R and .43<(y-y0)/(y1-y0)<.80
    kulitkepala(h,(e+V((0,0,geser*R)),R,y0,y1))
def daster(h,motif,sk,bawah):
    bm=h.shirt.data.materials[0];istirahat(h.shirt);bakul(bm,ubin(bm,motif,sk));rok3(h,(.4,.2,.3),bawah);o=[q for q in h.o.children if 'rok' in q.name][0];istirahat(o);o.data.materials[0]=bm
HJW=(.030,.235,.150)   # hijau zamrud
def mamah():
    X=[('head/head-oval',.55),('head/head-fat-incr',.10),('nose/nose-scale-horiz-decr',.15),('nose/nose-point-up',.30),('nose/nose-volume-decr',.2),('mouth/mouth-scale-horiz-incr',.30),('mouth/mouth-upperlip-volume-incr',.25),('mouth/mouth-lowerlip-volume-incr',.30),('chin/chin-prominent-incr',.15),('chin/chin-bones-decr',.2),('neck/neck-double-decr',1.),('macrodetails/asian-female-young',-.15),('macrodetails/asian-female-old',.15)]+D2('eyes/eye-scale-incr',.95)+D2('eyes/eye-height2-incr',.25)+D2('eyes/eye-bag-decr',.5)+D2('cheek/cheek-bones-incr',.3)
    global AY
    Tokoh.lgn=1.05;Tokoh.cv=.74;h=Tokoh('mamah',female=True,age='young',skin=KL_,shirt=(.4,.2,.5),pants=(.2,.1,.1),hair=None,long=True,extra=X,weight=.10);buang(h,'bulu')
    dasar(h,'young_lightskinned_female_diffuse3',(.76,.575,.455),'eyebrow011',(.30,.22,.18),'eyelashes02',tebal=5.);h.cm0,h.nk0=.02,.25;h.lid0=.05;h.ank=False
    a_=AY;AY=RD;hijab_(h,'mm_hj',HJW,panjang=.24,kunci='mamah',ciput=tuple(c*.45 for c in HJW));AY=a_
    daster(h,'../tetangga/daster.png',2.6,h.H['foot.L'].z+.05);HM.append(h);return h
RMR=os.environ.get('RMR','ponytail01')
def mamahrio():
    X=[('head/head-round',.60),('head/head-fat-incr',.35),('nose/nose-scale-horiz-incr',.25),('nose/nose-point-up',.15),('mouth/mouth-angles-up',.35),('mouth/mouth-lowerlip-volume-incr',.2),('macrodetails/asian-female-young',-.3),('macrodetails/asian-female-old',.3)]+D2('eyes/eye-scale-incr',.8)+D2('cheek/cheek-volume-incr',.5)
    Tokoh.lgn=1.05;Tokoh.cv=.80;h=Tokoh('mamrio',female=True,age='young',skin=KL_,shirt=(.05,.30,.22),pants=(.03,.035,.05),hair=None,long=True,extra=X,weight=.45);buang(h,'bulu')
    dasar(h,'middleage_lightskinned_female_diffuse',(.70,.52,.41),'eyebrow002',(.40,.31,.26),'eyelashes01');h.cm0,h.nk0=.05,.2;h.lid0=.06
    pakai(h,'ramb',f'hair/{RMR}/{RMR}',helai_('mr_ramb',f'hair/{RMR}/{RMR}_diffuse.png',(.42,.28,.21),.42),sub=1);kulitrambut(h);kacamata(h);bsdf(mat('kcm',(.02,.02,.022),.3,metal=.7)).inputs['Base Color'].default_value=(.02,.02,.022,1);daster(h,'batik.png',4.2,h.H['foot.L'].z+.10);HM.append(h);return h
def rio():
    X=[('head/head-oval',.55),('head/head-scale-horiz-decr',.15),('nose/nose-scale-horiz-incr',.10),('nose/nose-scale-vert-incr',.15),('chin/chin-prominent-decr',.10),('mouth/mouth-scale-horiz-decr',.05),('neck/neck-double-decr',1.),('chin/chin-jaw-drop-decr',.4)]+D2('eyes/eye-scale-incr',.55)+D2('eyes/eye-bag-decr',.2)
    Tokoh.cv=.90;Tokoh.lgn=1.05;h=Tokoh('rio',skin=KL_,shirt=(.8,.8,.8),pants=(.05,.05,.06),hair=None,sleeve=.4,extra=X,weight=-.30);buang(h,'baju','celana','bulu');h.cm0,h.nk0=.10,.15;h.u=0
    dasar(h,'young_lightskinned_male_diffuse3',(.80,.615,.49),'eyebrow008',(.40,.33,.28));rb=os.environ.get('RR','short02');pakai(h,'ramb',f'hair/{rb}/{rb}',helai_('rio_ramb',f'hair/{rb}/{rb}_diffuse.png',(.17,.14,.13),.40),sub=1)
    b='clothes/male_casualsuit06/male_casualsuit06';o,dl=pakai(h,'baju',b,bajuuv('rio_baju',b,((.62,.61,.58),.42,.60),((.13,.12,.10),.03,.35),.585),sub=1);lt=h.H['lowerleg01.L'].z+.055;potong(o,lt);h.shirt=o;istirahat(o,h.H['upperleg01.L'].z-.12);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:(p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y) or p.z<lt+.05);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.004;d.offset=1;kacamata(h);HM.append(h);return h
