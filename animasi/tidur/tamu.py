"""12 tamu 'Pura-pura Tidur' (dijalankan setelah tokoh_KUNCI_v7.py)"""
_W=[  # muka, hijab, motif, rok, berat, kulit, tua, kacamata
 ([('head/head-oval',.5),('nose/nose-scale-horiz-incr',.2),('mouth/mouth-scale-horiz-incr',.3)],(.12,.42,.44),'bunga_pink.png',(.03,.10,.10),.15,(.60,.43,.33),.45),
 ([('head/head-round',.8),('nose/nose-scale-horiz-incr',.35),('mouth/mouth-lowerlip-volume-incr',.4)],(.82,.55,.12),'bunga_ungu.png',(.12,.05,.16),.9,(.68,.50,.39),.8),
 ([('head/head-triangular',.5),('nose/nose-point-up',.4),('chin/chin-prominent-incr',.2)],(.80,.78,.72),'bunga_pink.png',(.05,.14,.13),-.1,(.72,.54,.43),.3),
 ([('head/head-square',.45),('nose/nose-volume-incr',.3),('mouth/mouth-scale-horiz-decr',.3)],(.16,.24,.52),'bunga_ungu.png',(.10,.05,.17),.5,(.56,.40,.30),1.0),
 ([('head/head-oval',.2),('head/head-fat-incr',.4),('nose/nose-scale-vert-decr',.3)],(.62,.16,.10),'bunga_pink.png',(.04,.12,.11),.6,(.64,.47,.36),.55)]
def ibu2(i):
    X,hj,mt,rk,w,tn,tu=_W[i];X=X+D2('eyes/eye-scale-incr',.9+.1*(i%3))+D2('cheek/cheek-volume-incr',.15*(i%4));h=emak(f'tw{i}',X,hj,mt,rk,w,tn,f'tw{i}',tua=tu);h.nk0=.15+.1*(i%3);return h
_M=[  # muka, berat, tua, kemeja(tint batik), peci, kumis, rambut
 ([('head/head-round',.6),('nose/nose-scale-horiz-incr',.3)],.55,.6,(.55,.75,1.35),1,0,'short02'),
 ([('head/head-square',.5),('nose/nose-volume-incr',.2),('chin/chin-prominent-incr',.3)],-.1,.9,(1.2,.55,.50),1,1,'short02'),
 ([('head/head-oval',.5),('nose/nose-scale-vert-incr',.3)],.1,.2,(.55,1.05,.65),0,0,'short02'),
 ([('head/head-triangular',.4),('head/head-fat-incr',.3)],.8,.5,(1.15,.95,.55),0,1,'short01')]
def bapak2(i):
    X,w,tu,tn,pc,km,rb=_M[i];nm=f'tm{i}';X=X+[('macrodetails/asian-male-young',-tu),('macrodetails/asian-male-old',tu),('neck/neck-double-decr',.6)]+D2('eyes/eye-scale-incr',.8);X+=[('stomach/stomach-pregnant-incr',.6)] if w>.5 else []
    Tokoh.cv=.90;Tokoh.lgn=1.05;h=Tokoh(nm,skin=KL_,shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=True,extra=X,weight=w);buang(h,'baju','celana','bulu');h.cm0,h.nk0=0,.2;h.u=0
    dasar(h,'middleage_lightskinned_male_diffuse' if tu>.4 else 'young_lightskinned_male_diffuse3',[(.66,.50,.40),(.60,.45,.36),(.70,.52,.40),(.62,.46,.36)][i]);km and kumis2(h,(.03,.027,.025))
    pakai(h,'ramb',f'hair/{rb}/{rb}',helai_(nm+'_ramb',f'hair/{rb}/{rb}_diffuse.png',(.24,.21,.19) if i!=1 else (.7,.66,.62),.5,abu=.3 if i==1 else 0),sub=1);pc and peci_(h)
    def btk(m):
        s=ubin(m,'batik.png',4.6);x=m.node_tree.nodes.new('ShaderNodeVectorMath');x.operation='MULTIPLY';m.node_tree.links.new(s,x.inputs[0]);x.inputs[1].default_value=tn;return x.outputs[0]
    b='clothes/male_casualsuit03/male_casualsuit03';m=bajuuv(nm+'_baju',b,(btk,-2,.0),((.022,.022,.026),.03,.35),.5);o,dl=pakai(h,'baju',b,m,sub=1);h.shirt=o;istirahat(o,h.H['lowerleg01.L'].z);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y);HM.append(h);return h
def wartawan():
    h=bapak2(2);m=bpy.data.materials['tm2_baju'];x=[n for n in m.node_tree.nodes if n.type=='VECT_MATH' and n.operation=='MULTIPLY'][0];m.node_tree.links.remove(x.inputs[0].links[0]);x.inputs[0].default_value=(.045,.11,.26);x.inputs[1].default_value=(1,1,1);return h
def bocah():   # anak kecil yang ikut-ikutan
    X=[('head/head-round',.7),('head/head-age-decr',.4)]+D2('eyes/eye-scale-incr',.8)+D2('cheek/cheek-volume-incr',.6);h=Tokoh('bocah',age='child',skin=KL_,shirt=(.75,.06,.04),pants=(.05,.10,.28),hair=None,extra=X,weight=.4);buang(h,'bulu');kulit_(h,'young_lightskinned_male_diffuse3',(.70,.53,.41));h.cm0,h.nk0=.1,.5;h.u=0
    alisnya(h,'eyebrow011',helai_('bc_alis','eyebrows/eyebrow011/eyebrow011.png',(.42,.33,.28),.8,alfa=1.5));pakai(h,'bulum','eyelashes/eyelashes01/eyelashes01',helai_('bc_bulu','eyelashes/eyelashes01/eyelashes01.png'),sub=0);pakai(h,'ramb','hair/short02/short02',helai_('bc_ramb','hair/short02/short02_diffuse.png',(.22,.18,.16)),sub=1);h.o.scale=(.80,)*3;HM.append(h);return h
for _i in range(5):globals()[f'tw{_i}']=lambda i=_i:ibu2(i)
for _i in range(4):globals()[f'tm{_i}']=lambda i=_i:bapak2(i)
