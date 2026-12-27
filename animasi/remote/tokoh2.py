RB_=os.environ.get('RB2','short02');BJ_=os.environ.get('BJ2','male_casualsuit02')
def teman(perban=0):   # sahabat: muka & baju beda dari tokoh utama
    X=[('head/head-square',.35),('head/head-fat-incr',.10),('nose/nose-scale-horiz-incr',.35),('nose/nose-scale-vert-decr',.2),('mouth/mouth-scale-horiz-incr',.35),('mouth/mouth-angles-up',.3),('mouth/mouth-lowerlip-volume-incr',.2),('neck/neck-double-decr',1.),('chin/chin-jaw-drop-decr',.4)]+D2('eyes/eye-scale-incr',.75)+D2('cheek/cheek-volume-incr',.15)
    Tokoh.cv=.90;Tokoh.lgn=1.05;h=Tokoh('teman',skin=KL_,shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=True,extra=X,weight=.12);buang(h,'baju','celana','bulu');h.cm0,h.nk0=.15,.25;h.u=0
    dasar(h,'young_lightskinned_male_diffuse3',(.60,.44,.34));pakai(h,'ramb',f'hair/{RB_}/{RB_}',helai_('tn_ramb',f'hair/{RB_}/{RB_}_diffuse.png',(.20,.165,.15),.45),sub=1)
    b=f'clothes/{BJ_}/{BJ_}';o,dl=pakai(h,'baju',b,bajuuv('tn_baju',b,((.42,.055,.045),.25,.75),((.030,.050,.115),.03,.45),.5),sub=1);h.shirt=o;istirahat(o,h.H['upperleg01.L'].z-.12);nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y)
    o,dl=pakai(h,'sepatu','clothes/shoes01/shoes01',kain_('tn_spt','clothes/shoes01/shoes01',rough=.5,sheen=0),sub=1);buangtubuh(h,dl)
    if perban:
        P=h.P;w=np.zeros(len(P))
        for n,q in h.W.items():
            if n in('wrist.R','lowerarm02.R','finger1-1.R') or n[:6]=='finger' and n.endswith('-1.R') and n[6]!='1':w[:len(q)]+=q
            if n[:6]=='finger' and n.endswith('-2.R') and n[6]!='1':w[:len(q)]+=q*.4
            if n=='lowerarm01.R':w[:len(q)]+=q*.35
        F=[f for f in ([i for i,_ in q] for q in base()['F']['body']) if min(w[i] for i in f)>.45];N_=np.zeros((len(P),3))
        for f in F:p=P[f];n=np.cross(p[2]-p[0],p[-1]-p[1]);N_[f]+=n/(np.linalg.norm(n)+1e-9)
        ix=sorted({i for f in F for i in f});mp={i:k for k,i in enumerate(ix)};N_/=np.linalg.norm(N_,axis=1,keepdims=True)+1e-9;Q=P[ix]+N_[ix]*.0055;m=mat('prb',(.86,.84,.79),.95,bump=.5,bscale=900,sheen=.3);W={n:q[ix] for n,q in h.W.items() if q[ix].max()>0}
        t=m.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');wv=t.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=15;wv.inputs['Distortion'].default_value=2.2;wv.inputs['Detail'].default_value=1;wv.wave_profile='SAW';wv.bands_direction='DIAGONAL';t.links.new(tc.outputs['Object'],wv.inputs['Vector']);r=t.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=.50;r.inputs[4].default_value=.90;t.links.new(wv.outputs['Fac'],r.inputs[0]);c=t.nodes.new('ShaderNodeCombineColor');[t.links.new(r.outputs[0],c.inputs[i]) for i in range(3)];t.links.new(c.outputs[0],bsdf(m).inputs['Base Color'])
        o=h.mesh('perban',Q,[[(mp[i],-1) for i in f] for f in F],m,W=W,sub=1);d=o.modifiers.new('T','SOLIDIFY');d.thickness=.004;d.offset=0
    HM.append(h);return h
class Pov:   # kamera = mata; tokoh menghadap -Y lokal
    def __init__(s,x,y,yaw=pi,remote=1,z=0,**k):
        h=s.h=kamu();h.o.location=(x,y,z);h.o.rotation_euler=(0,0,yaw);s.E=V((0,float(h.headP[:,1].min())-.012,h.eyeC[0].z));s.r=Remote(**k) if remote else None;s.p={};kuku(h);s.r and MV.append(s.r.e)
        for o in h.o.children:
            if any(q in o.name for q in('ramb','alis','bulu','rmb','duri')):o.hide_render=True
    def kam(s,tg,lens=25,dof=None,f=5.6,d=(0,0,0),roll=0):
        up();m=s.h.o.matrix_basis;cam(m@(s.E+V(d)),m@V(tg),lens,dof,f)
        if roll:S.camera.rotation_euler.rotate_axis('Z',roll)
    def pose(s,kanan=None,kiri=None,geser_=(.023,.012,0),jp=(('play^',1),),**k):
        z=s.E.z;p={'hand.R':((-.26,-.02,.80),(-.5,1,0)),'hand.L':((.26,-.02,.80),(.5,1,0))};p.update(k)
        if kanan:   # letak & arah remote dihitung dulu, baru tangan menyesuaikan
            if not hasattr(s,'G'):s.G=Genggaman(s.h,s.r)
            G=s.G;w,fd,pd=[V(x) for x in kanan];fd.normalize();inn=(pd-fd*pd.dot(fd)).normalized();ax=inn.cross(fd)*(1 if G.inn.cross(G.fw).dot(G.ax)>0 else -1);X=ax.cross(inn);T=M.Translation(w+fd*(G.r0.length+geser_[0]-.012)+ax*(.012+geser_[1])+inn*(.0135+s.r.H/2))@M((X,ax,inn)).transposed().to_4x4()
            w,fd,pd=G.tangan(T);p['hand.R']=(w,tuple(s.siku) if hasattr(s,'siku') else (-1,.25,-1.1),tuple(fd),tuple(pd))
        if kiri:p['hand.L']=(tuple(kiri[0]),(1,.35,-.8),tuple(kiri[1]),tuple(kiri[2]))
        diri(s.h,**p);up()
        if kanan and s.r:s.G.pasang(jp)
    def ujung(s,q='.L',f='finger2-3'):
        up();h=s.h;return h.pm[f+q]@h.rest[f+q].inverted()@V(h.TL[f+q])   # lokal badan
    def telunjuk(s,kanan,tj,arah,telapak,curl,geser_=(.023,.012,0),**k):   # ujung telunjuk kiri tepat di titik tj (lokal)
        w=V(tj)-V(arah).normalized()*.17
        for _ in range(3):s.pose(kanan,(w,arah,telapak),geser_,**{'curl.L':curl},**k);w=w+(V(tj)-s.ujung())
        s.pose(kanan,(w,arah,telapak),geser_,**{'curl.L':curl},**k)
