N1['full']=1
matahari((1,.84,.62),3.0,(-2.6,.6,2.4),((.74,.80,.90),.55),.05);box('lt',(0,1,-.05),(9,9,.1),mat('btn',(.40,.37,.33),.9,noise=.2,scale=5,bump=.5,bscale=40),0)
_bt=buangtubuh;buangtubuh=lambda *a,**k:None;H=ayah(1);buangtubuh=_bt
for v in H.shirt.data.vertices:   # lengan jaket ditarik ke atas (digulung) supaya tangan terlihat jelas
    q='.L' if v.co.x>0 else '.R';a=H.H['lowerarm01'+q];b=H.H['wrist'+q];d=b-a;u=(v.co-a).dot(d)/d.length_squared;r=v.co-(a+d*u)
    if abs(v.co.x)>abs(a.x)*.80 and u>-.3:
        u2=u if u<.05 else .05+(u-.05)*float(os.environ.get('GL','.80'));v.co=a+d*u2+r*(1-.16*min(1,max(0,u+.3)))
K=putri(0);K.o.location=(0,.16,0);diri(K,head=(.25,0,0));bpy.context.view_layer.update()
buang(K,'celana')
for o in bpy.data.objects:
    if o.type=='MESH' and any(m_ and m_.name=='putri_rok2' for m_ in o.data.materials):
        zs=[v.co.z for v in o.data.vertices];print('rok',o.name,min(zs),max(zs));z0=min(zs)
        for v in o.data.vertices:
            if v.co.z<z0+.210:v.co.z=z0+.210+(v.co.z-z0)*.02
        d_=o.modifiers.new('halus','SUBSURF');d_.levels=d_.render_levels=2;o.data.shade_smooth()
for o in list(bpy.data.objects):
    if o.type=='MESH' and any(m_ and m_.name=='sptpt' for m_ in o.data.materials):o.hide_render=True
hit=mat('kanvas',(.028,.030,.036),.78,noise=.10,scale=60,bump=.35,bscale=260,sheen=.25);put=mat('solp',(.80,.79,.75),.55,bump=.1,bscale=60);tal=mat('talip',(.90,.89,.86),.8,bump=.5,bscale=420);kks=mat('kaus',(.84,.84,.82),.95,bump=.5,bscale=180,sheen=.4);kjm=mat('karetj',(.050,.051,.055),.42,bump=.15,bscale=90,coat=.15);cin=mat('cincin',(.55,.55,.56),.3,metal=.9)
SS=[0,.04,.12,.22,.32,.42,.54,.68,.80,.90,.97,1.];WW=[.012,.023,.030,.031,.0305,.0315,.035,.0385,.0375,.031,.018,.004];HH=[.040,.060,.068,.066,.064,.060,.052,.043,.037,.031,.022,.012];LL=.205;WW2=[.030,.030,.030,.0305,.0305,.0315,.035,.0385,.0390,.0390,.0390,.0390]
iw=lambda s,A:float(np.interp(s,SS,A))
def halus(A,n=60):
    x=np.linspace(0,1,n);y=np.interp(x,SS,A);k=np.array([1,2,3,2,1])/9;return x,np.convolve(np.pad(y,2,'edge'),k,'valid')
def buat_sepatu(cx,heel,rz):
    E=emp((cx,heel,0));E.rotation_euler=(0,0,rz);n=72;xs=.5-.5*np.cos(np.pi*np.linspace(0,1,n));w=np.interp(xs,*halus(WW2));hh=np.interp(xs,*halus(HH));w=w*np.sqrt(np.clip(1-np.clip((xs-.76)/.24,0,1)**2.3,0,1))*np.sqrt(np.clip(1-np.clip((.13-xs)/.13,0,1)**2.2,0,1))+.0006;n=len(xs);M_=28
    def tab(f,lo,m,nm,sub=1):
        vs=[];fs=[]
        for j in range(n):
            for i in range(M_+1):vs.append(f(j,i/M_))
            if j:
                for i in range(M_):p=(j-1)*(M_+1)+i;fs.append((p,p+1,p+M_+2,p+M_+1))
        o=ob(nm,vs,fs,m,E);d=o.modifiers.new('D','SUBSURF');d.levels=d.render_levels=sub;return o
    pw=lambda v,e:math.copysign(abs(v)**e,v)
    tab(lambda j,u:V((w[j]*pw(cs(pi*u),.75),-xs[j]*LL,.014+hh[j]*pw(sn(pi*u),.72))),0,hit,'kv')
    # sol: pita tepi + alas
    ot=[(w[j]+.0045,-xs[j]*LL-.0050*float(np.clip((xs[j]-.80)/.2,0,1))) for j in range(n)];tp=[(a_,b_) for a_,b_ in ot]+[(-a_,b_) for a_,b_ in ot[::-1]];k=len(tp);vs=[];fs=[];pr=((.96,.0),(1.,.004),(1.,.018),(.965,.0215),(.86,.0215))
    for f_,z in pr:vs+=[V((a_*f_,(b_+LL/2)*(1-(1-f_)*.35)-LL/2,z)) for a_,b_ in tp]
    for r_ in range(len(pr)-1):fs+=[(r_*k+i,r_*k+(i+1)%k,(r_+1)*k+(i+1)%k,(r_+1)*k+i) for i in range(k)]
    ob('sol',vs,fs,put,E)
    # tutup jari karet
    vs=[];fs=[];js=[j for j in range(n) if xs[j]>.84]
    for a_,j in enumerate(js):
        for i in range(M_+1):u=i/M_;vs.append(V(((w[j]+.0014)*pw(cs(pi*u),.75),-xs[j]*LL-.001,.014+(hh[j]+.0014)*pw(sn(pi*u),.72))))
        if a_:
            for i in range(M_):p=(a_-1)*(M_+1)+i;fs.append((p,p+1,p+M_+2,p+M_+1))
    ob('kj',vs,fs,kjm,E)
    pt_=lambda s,x:(lambda W_,H_:V((x,-s*LL,.014+H_*max(0,1-(abs(x)/W_)**(2/.75))**.36)))(float(np.interp(s,xs,w)),float(np.interp(s,xs,hh)))
    # lidah & kaus kaki
    ob('ld',*ell((0,-.27*LL,.090),(.019,.0065,.028),24,14),hit,E).rotation_euler=(0,0,0)
    vs=[];fs=[];m=28
    for j in range(16):
        z=.055+.012*j;r_=(.0265+.0035*(j/15)+.0012*sn(j*2.1)*(j<6))
        for i in range(m):f=2*pi*i/m;q=1+.012*sn(f*14);vs.append(V((r_*q*cs(f),-.17*LL+r_*1.12*q*sn(f),z)))
        if j:fs+=[((j-1)*m+i,(j-1)*m+(i+1)%m,j*m+(i+1)%m,j*m+i) for i in range(m)]
    ob('kk',vs,fs,kks,E)
    vs=[];fs=[]   # bibir kerah
    for i in range(32):
        f=2*pi*i/32;c=V((.0290*cs(f),-.175*LL+.0335*sn(f),.080+.004*max(0,sn(f))));d=V((cs(f),sn(f),0))
        for j in range(8):g=2*pi*j/8;vs.append(c+d*.0035*cs(g)+V((0,0,.0045*sn(g))))
        for j in range(8):fs.append((i*8+j,i*8+(j+1)%8,((i+1)%32)*8+(j+1)%8,((i+1)%32)*8+j))
    ob('kr',vs,fs,hit,E)
    return E,pt_
def tali(n,pts,r=.0017,gep=.55,par=None):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;c.resolution_u=8;sp=c.splines.new('NURBS');sp.points.add(len(pts)-1);sp.use_endpoint_u=True;sp.order_u=4
    for q,p in zip(sp.points,pts):q.co=(*p,1)
    c.materials.append(tal);o=bpy.data.objects.new(n,c);bpy.context.collection.objects.link(o);o.parent=par;return o
def ubah(o,pts):
    for q,p in zip(o.data.splines[0].points,pts):q.co=(*p,1)
FL=K.o.matrix_world@K.H['foot.L'];FR=K.o.matrix_world@K.H['foot.R'];SP_=[]
for F_,rz in((FL,.10),(FR,-.10)):
    E,pt_=buat_sepatu(F_.x*.72,F_.y+.045,rz);SP_.append((E,pt_));RS=[.40,.47,.54,.61]
    for s_ in RS:
        for sg in(-1,1):p=pt_(s_,sg*.0165);o=ob('ci',*ell((0,0,0),(.0030,.0030,.0014),12,8),cin,E);o.location=p+V((0,0,.0006));o.rotation_euler=(0,sg*.55,0)
    up=V((0,0,.0022))
    for a_,b_ in zip(RS,RS[1:]):
        for sg in(-1,1):tali('sl',[pt_(a_+(b_-a_)*q,sg*(.0165-.033*q))+up*(1.0+.5*(sg>0)*(1-abs(2*q-1))) for q in(0,.17,.34,.5,.66,.83,1)],par=E)
    tali('sl',[pt_(RS[-1],x)+up for x in(-.0165,-.01,0,.01,.0165)],par=E)
E1,pt1=SP_[0];E2,pt2=SP_[1];bpy.context.view_layer.update();KN=pt1(.385,0)+V((0,0,.0045))
def pita(sg,b,h):   # satu putaran pita; b = panjang
    return [KN+V((sg*x*b,y,z)) for x,y,z in((0,0,0),(.30,.010,.004+h*.4),(.72,.017,.004+h),(1.03,.008,.002+h),(1.0,-.006,h*.8),(.66,-.010,.002+h*.7),(.28,-.005,.002+h*.3),(0,0,.001))]
LA=[tali('lp',pita(sg,.04,.004),.0018,par=E1) for sg in(-1,1)];LB=[tali('ek',[KN+V((sg*x,y,z)) for x,y,z in((0,0,0),(.010,-.012,.002),(.020,-.026,-.006),(.024,-.040,-.014))],.0017,par=E1) for sg in(-1,1)];ob('sp_',*ell(tuple(KN),(.0052,.0042,.0036),16,10),tal,E1)
# sepatu satunya sudah terikat rapi
K2=pt2(.385,0)+V((0,0,.0045));_k=KN;KN=K2;[tali('lp2',pita(sg,.030,-.002),.0018,par=E2) for sg in(-1,1)];[tali('ek2',[K2+V((sg*x,y,z)) for x,y,z in((0,0,0),(.010,-.012,.0),(.020,-.026,-.010),(.024,-.040,-.018))],.0017,par=E2) for sg in(-1,1)];ob('sp_',*ell(tuple(K2),(.0052,.0042,.0036),16,10),tal,E2);KN=_k
KW=E1.matrix_world@KN;print('simpul',KW)
H.o.location=(KW.x,KW.y-.47,0);H.o.rotation_euler=(0,0,pi);lampu((KW.x-.9,KW.y-.5,1.0),KW,5.5,.35,(1,.84,.64));lampu((KW.x+.9,KW.y+.2,.7),KW,2.4,.4,(.80,.90,1))
buang(H,'celana');[setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='MESH' and any(m_ and m_.name=='sptay' for m_ in o.data.materials)]
import bmesh   # sudut pandang Ayah: cuma lengan bawah & tangan yang perlu ada
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.parent==H.o:
        g={q.index for q in o.vertex_groups if q.name.startswith(('lowerarm','wrist','finger'))};tl=o.data.texspace_location.copy();tz=o.data.texspace_size.copy();o.data.use_auto_texspace=False;o.data.texspace_location=tl;o.data.texspace_size=tz;bm=bmesh.new();bm.from_mesh(o.data);dl=bm.verts.layers.deform.active
        if dl:
            bu=[v for v in bm.verts if sum(w for k_,w in v[dl].items() if k_ in g)<(.55 if o==H.body else .12)];bmesh.ops.delete(bm,geom=bu,context='VERTS');bm.to_mesh(o.data)
        else:o.hide_render=True
        bm.free()
def upd(t):
    tr=sum(ez((t-a_)/.55)*(1-ez((t-b_)/.45)) for a_,b_ in((.25,1.05),(1.55,2.35)));lp=ez((t-2.55)/.8);b=.030+.012*tr+.002*lp;h=.010*(1-lp)+.004*tr;s=sn(t*2.3)*.0008
    for o,sg in zip(LA,(-1,1)):ubah(o,pita(sg,b,h))
    bpy.context.view_layer.update();hz=H.H['upperleg01.L'].z;ft=H.H['foot.L'].z;p={}
    for q,sx in(('.L',-1),('.R',1)):
        ujung=E1.matrix_world@(KN+V((sx*b*1.0,.004,h+.003)))
        W0=ujung+V((sx*.052,-.088,.040+s));W1=KW+V((sx*.088,-.105,.030+s));m_=W0.lerp(W1,lp);d0=V((-sx*float(os.environ.get('DX','.35')),.88,-.32));d1=V((-sx*.22,.96,-.12))
        p['hand'+q]=(li(H,m_),ld(H,V((sx*.30,-1,.35))),ld(H,d0.lerp(d1,lp)),ld(H,V((-sx*float(os.environ.get('PX','.62')),-.05,-1)).lerp(V((-sx*1.0,-.02,-.55)),lp)));p['curl'+q]=(float(os.environ.get('JT','1.1'))*(1-lp)+.15*lp,.66-.46*lp,.74-.50*lp,.82-.54*lp,.88-.56*lp)
    P_=lambda:H.pose(dict(root=((0,.02,.17-hz),(.42,0,0)),spine=(.42,0,0),neck=(-.1,0,0),head=(0,0,0),**{'foot.L':((.20,-.16,ft),(.6,-1,.3)),'foot.R':((-.20,.26,.09),(-.6,-1,-.5),(1.1,0,0))},**p))
    H.o.location=(KW.x,KW.y-.47,0);ujl=lambda n:H.o.matrix_world@H.pm[n]@H.rest[n].inverted()@H.TL[n]
    for _ in range(4):
        P_();bpy.context.view_layer.update()
        for q,sx in(('.L',-1),('.R',1)):
            uj=E1.matrix_world@(KN+V((sx*(b*1.03+.004),.002,h+.004)));tg=uj.lerp(KW+V((sx*.034,.004,-.010)),lp);c_=(ujl('finger1-3'+q)+ujl('finger2-3'+q)*1.6)/2.6;a_=p['hand'+q];p['hand'+q]=(tuple(V(a_[0])+li(H,tg)-li(H,c_)) if 0 else tuple(V(a_[0])+(V(li(H,tg))-V(li(H,c_)))),)+tuple(a_[1:])
    P_();bpy.context.view_layer.update();print('sisa',round(t,2),[round((((ujl('finger1-3'+q)+ujl('finger2-3'+q)*1.6)/2.6)-(E1.matrix_world@(KN+V((sx*(b*1.03+.004),.002,h+.004)))).lerp(KW+V((sx*.034,.004,-.010)),lp)).length,3) for q,sx in(('.L',-1),('.R',1))]);u=t/4.3;geser(KW+V((-.018,-.25,.43)),KW+V((.015,-.215,.365)),KW+V((0,-.022,.0)),KW+V((0,-.022,.004)),u,38,KW+V((0,-.03,.02)),7.0,t,.0025)
