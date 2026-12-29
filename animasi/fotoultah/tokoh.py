"""Pemain Foto Ulang Tahun: gaya agak menyeramkan (mata besar, pipi cekung, kulit pucat). Yang paling seram tetap hantunya."""
_tt=open('/home/user/animasi/tetangga/tokoh.py').read();exec(compile(_tt,'tokohT','exec'))
def matakhusus(h,nm,col=None,iris=None):   # salinan bahan mata khusus tokoh ini
    for o in h.o.children:
        if 'mata' in o.name and o.type=='MESH':
            m=bpy.data.materials['mata'].copy();m.name=nm;o.data.materials[0]=m;B=bsdf(m)
            if col:
                for i in('Base Color','Alpha'):
                    for l in list(B.inputs[i].links):m.node_tree.links.remove(l)
                B.inputs['Base Color'].default_value=(*col,1);B.inputs['Alpha'].default_value=1;B.inputs['Roughness'].default_value=.04;B.inputs['Coat Weight'].default_value=1
def cekung(h,k=.75,r=1.15,col=(.13,.055,.075)):   # lingkar gelap di sekitar mata + pipi
    me=h.body.data;a=me.attributes.new('ckg','FLOAT','POINT');w=np.zeros(len(me.vertices),np.float32);C=[V(c) for c in h.eyeC]
    for i,v in enumerate(me.vertices):
        for c in C:
            d=v.co-c
            if d.y<.05 and abs(d.x)<.08 and abs(d.z)<.08:q=math.sqrt((d.x/.030)**2+((d.z+.004)/.024)**2)/r;w[i]=max(w[i],k*max(0,min(1,1.75-q)))
    a.data.foreach_set('value',w);m=me.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);A=N.new('ShaderNodeAttribute');A.attribute_name='ckg';x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(A.outputs['Fac'],x.inputs[0]);i=B.inputs['Base Color']
    if i.links:L.new(i.links[0].from_socket,x.inputs[6])
    else:x.inputs[6].default_value=i.default_value
    x.inputs[7].default_value=(*col,1);L.new(x.outputs[2],i)
XK=[('head/head-oval',.25),('head/head-fat-decr',.45),('chin/chin-triangle',.35),('chin/chin-prominent-incr',.25),('nose/nose-scale-depth-incr',.55),('nose/nose-volume-decr',.45),('nose/nose-scale-horiz-decr',.30),('nose/nose-hump-incr',.12),('neck/neck-double-decr',1.),('chin/chin-jaw-drop-decr',.5)]
def mamahh():   # Mamah: kurus, mata besar lelah, tetap hangat
    global AY
    X=[('head/head-oval',.7),('head/head-fat-decr',.55),('head/head-scale-horiz-decr',.25),('head/head-scale-vert-incr',.25),('chin/chin-triangle',.45),('nose/nose-scale-horiz-decr',.35),('nose/nose-point-up',.15),('nose/nose-volume-decr',.4),('mouth/mouth-scale-horiz-incr',.35),('mouth/mouth-upperlip-volume-decr',.2),('neck/neck-double-decr',1.),('macrodetails/asian-female-young',-.35),('macrodetails/asian-female-old',.35)]+D2('eyes/eye-scale-incr',1.75)+D2('eyes/eye-height2-incr',.55)+D2('cheek/cheek-bones-incr',.9)+D2('cheek/cheek-volume-decr',.7)
    Tokoh.lgn=1.05;Tokoh.cv=.74;h=Tokoh('mamah',female=True,age='young',skin=KL_,shirt=(.4,.2,.5),pants=(.1,.05,.06),hair=None,long=True,extra=X,weight=-.35);buang(h,'bulu')
    dasar(h,'young_lightskinned_female_diffuse3',(.80,.66,.58),'eyebrow011',(.22,.17,.15),'eyelashes02',tebal=5.);h.cm0,h.nk0=.12,.25;h.lid0=.02;h.ank=False
    W_=(.20,.035,.055);a_=AY;AY=RD;hijab_(h,'mm_hj',W_,panjang=.26,kunci='mamahh',ciput=tuple(c*.4 for c in W_));AY=a_
    daster(h,'bunga_ungu.png',4.6,h.H['foot.L'].z+.05);cekung(h,.42,1.1,(.20,.09,.09));HM.append(h);return h
def bocah(sedih=0,s=1.,nm='bocah',botak=0):   # kamu waktu kecil: kaos biru langit, kepala & mata besar
    X=[('head/head-oval',.5),('head/head-age-decr',.35),('head/head-fat-decr',.25),('head/head-scale-horiz-incr',.55),('head/head-scale-vert-incr',.6),('head/head-scale-depth-incr',.6),('chin/chin-triangle',.4),('neck/neck-double-decr',1.)]+D2('eyes/eye-scale-incr',1.9)+D2('eyes/eye-height2-incr',.5);Tokoh.lgn=1.05;Tokoh.cv=.90
    h=Tokoh(nm,age='child',skin=KL_,shirt=WARNA_MC(),pants=(.05,.075,.13),hair=None,extra=X,weight=-.25);buang(h,'bulu');kulit_(h,'young_lightskinned_male_diffuse3',(.82,.67,.57));h.cm0,h.nk0=.25,.35;h.lid0=.0;h.u=0
    alisnya(h,'eyebrow011',helai_('bc_alis','eyebrows/eyebrow011/eyebrow011.png',(.30,.24,.20),.8,alfa=2.));pakai(h,'bulum','eyelashes/eyelashes02/eyelashes02',helai_('bc_bulu','eyelashes/eyelashes02/eyelashes02.png'),sub=0)
    if not botak:pakai(h,'ramb','hair/short02/short02',helai_('bc_ramb','hair/short02/short02_diffuse.png',(.10,.085,.08),.42),sub=1);kulitrambut(h)
    cekung(h,.62 if sedih else .30,1.15);h.o.scale=(s,)*3;HM.append(h);return h
def remaja():   # kamu umur 16
    h=kamu();cekung(h,.35,1.1);return h
PCT=(.40,.43,.42)
def kusam(m,gelap=(.10,.09,.075),sk=5.,k=.75,bump=.5,urat=0):   # noda, kerut, dan urat pada bahan yang sudah ada
    N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);i=B.inputs['Base Color'];A=N.new('ShaderNodeAttribute');A.attribute_name='rest'
    def ns(sc,det,dis=0.,z=1.):
        p=N.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(1,1,z);L.new(A.outputs['Vector'],p.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Distortion'].default_value=dis;L.new(p.outputs[0],n.inputs['Vector']);return n.outputs[0]
    def rmp(s_,lo,hi,a,b_):r=N.new('ShaderNodeMapRange');L.new(s_,r.inputs[0]);[setattr(r.inputs[q],'default_value',v) for q,v in zip((1,2,3,4),(lo,hi,a,b_))];return r.outputs[0]
    def camp(f,warna):
        x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(f,x.inputs[0])
        if i.links:L.new(i.links[0].from_socket,x.inputs[6])
        else:x.inputs[6].default_value=i.default_value
        x.inputs[7].default_value=(*warna,1);L.new(x.outputs[2],i)
    camp(rmp(ns(sk,7,1.2,.45),.44,.70,0,k),gelap)
    if urat:   # urat tipis kebiruan
        n=ns(9.,3,2.2);t=N.new('ShaderNodeMath');t.operation='SUBTRACT';L.new(n,t.inputs[0]);t.inputs[1].default_value=.5;t2=N.new('ShaderNodeMath');t2.operation='ABSOLUTE';L.new(t.outputs[0],t2.inputs[0]);camp(rmp(t2.outputs[0],.0,.016,urat,0),(.07,.09,.16))
    bn=N.new('ShaderNodeBump');bn.inputs['Strength'].default_value=bump;bn.inputs['Distance'].default_value=.004;L.new(ns(34 if urat else 16,9,.6,.35 if not urat else 2.2),bn.inputs['Height'])
    if B.inputs['Normal'].links:L.new(B.inputs['Normal'].links[0].from_socket,bn.inputs['Normal'])
    L.new(bn.outputs[0],B.inputs['Normal'])
def hantu(muka=1):   # Yang Membelakangi: menjulang, botak, abu-abu, lengan sampai lutut, baju putih kusam
    X=XK+[('head/head-scale-vert-incr',.7),('head/head-scale-horiz-decr',.35),('neck/neck-scale-vert-incr',1.5),('neck/neck-scale-horiz-decr',1.),('neck/neck-scale-depth-decr',.9),('mouth/mouth-scale-horiz-incr',1.5),('mouth/mouth-angles-up',1.2),('mouth/mouth-upperlip-volume-decr',.9),('mouth/mouth-lowerlip-volume-decr',.9),('torso/torso-scale-horiz-decr',1.),('macrodetails/asian-male-young',-.35),('macrodetails/asian-male-old',.35)]+D2('eyes/eye-scale-incr',2.2)+D2('eyes/eye-height2-incr',1.1)+D2('cheek/cheek-bones-incr',1.2)+D2('cheek/cheek-volume-decr',1.4)
    X+=D2('armslegs/upperarm-scale-vert-incr',1.7)+D2('armslegs/lowerarm-scale-vert-incr',2.6)+D2('armslegs/hand-fingers-length-incr',3.2)+D2('armslegs/lowerleg-scale-vert-incr',1.4)+D2('armslegs/upperleg-scale-vert-incr',.6)
    h=Tokoh('hantu',skin=PCT,shirt=(.27,.26,.215),pants=(.40,.38,.33),hair=None,sleeve=.80,extra=X,weight=-1.);buang(h,'bulu','celana');istirahat(h.body);kulit_(h,'middleage_lightskinned_male_diffuse',(.40,.50,.52),sat=.22);h.cm0,h.nk0=-.2,.3;h.lid0=0;h.lidk=1;h.u=0
    [bpy.data.objects.remove(o) for o in h.br];h.br=[];matakhusus(h,'matahantu',(.002,.002,.003));cekung(h,.93,1.25,(.016,.012,.016));kusam(h.body.data.materials[0],(.085,.10,.115),7.,.6,.55,.45)
    for o in h.o.children:
        if 'gigi' in o.name:
            for v in o.data.vertices:v.co.x*=.80;v.co.y+=.004
            o.data.materials[0]=mat('gigih',(.34,.27,.13),.35,noise=.5,scale=90)
    istirahat(h.shirt);rok3(h,(.40,.385,.33),h.H['lowerleg01.L'].z-.24);o=[q for q in h.o.children if 'rok' in q.name][0];z0=min(v.co.z for v in o.data.vertices)
    for v in o.data.vertices:   # ujung kain compang-camping
        a=math.atan2(v.co.y,v.co.x);u=max(0,1-(v.co.z-z0)/.35);v.co.z+=u*u*(.10*nz.noise(V((a*2.5,1,0)))+.07*nz.noise(V((a*9,4,0)))+.05*nz.noise(V((a*24,7,0))));v.co.x*=1-.22*u;v.co.y*=1-.18*u
    istirahat(o);o.data.materials[0]=h.shirt.data.materials[0];kusam(h.shirt.data.materials[0],(.060,.048,.034),4.2,.97,1.);HM.append(h);return h
LGH=lambda s,h:((s*.27,.10,h.H['upperleg01.L'].z-.26),(s*.4,1,0),(0,-.08,-1),(-s,0,0))   # lengan hantu menggantung
def dirih(h,putar=0.,bungkuk=.42,t=0,**k):   # putar: rad kepala berputar ke belakang; bungkuk: badan melengkung
    g=.006*sn(t*1.7);p=dict(root=((0,0,0),(0,0,0)),spine=(bungkuk+g,0,.02*sn(t*.9)),neck=(.10,0,putar*.50),head=(-.18,0,putar*.50),jaw=.0,senyum=2.0,naik=.4,**{'hand.L':LGH(1,h),'hand.R':LGH(-1,h),'curl.L':.16,'curl.R':.12});p.update(k);diri(h,**p)
