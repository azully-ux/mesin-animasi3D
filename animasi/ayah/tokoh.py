"""Tokoh versi bagus: kulit, rambut, alis, bulu mata, baju dari aset MakeHuman + hijab hasil simulasi kain."""
import numpy as np,os,sys
MHA='/home/user/animasi/aset/mh/'
def _mhclo(f):
    fit=[];sc={};dl=[];m=None
    for l in open(f):
        p=l.split()
        if not p or p[0][0]=='#':continue
        if p[0] in('x_scale','y_scale','z_scale'):sc[p[0][0]]=(int(p[1]),int(p[2]),float(p[3]));m=None;continue
        if p[0]=='verts':m='v';continue
        if p[0]=='material':continue
        if p[0]=='delete_verts':m='d';continue
        if m and not (p[0].lstrip('-').isdigit()):m=None;continue
        if m=='v' and len(p)>=9 or m=='v' and len(p)==1:fit.append([int(p[0]),int(p[1]),int(p[2])]+[float(x) for x in p[3:9]] if len(p)>=9 else [int(p[0])]*3+[1,0,0,0,0,0])
        elif m=='d':
            q=l.replace('-',' - ').split();i=0
            while i<len(q):
                if i+2<len(q) and q[i+1]=='-':dl+=range(int(q[i]),int(q[i+2])+1);i+=3
                else:dl.append(int(q[i]));i+=1
    return np.array(fit),sc,dl
def _tex(m,f,cs=None):
    t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f,check_existing=True)
    if cs:t.image.colorspace_settings.name=cs
    return t
def pakai(h,nm,jalur,m,sub=1,geser=0,buangmuka=None):   # pasang aset .mhclo pada tubuh h
    d=MHA+jalur;fit,sc,dl=_mhclo(d+'.mhclo');z=np.load(d+'.npz');v=h.v;ix=fit[:,:3].astype(int);k=[1,1,1]
    for i,q in enumerate('xyz'):
        if q in sc:a,b,c=sc[q];k[i]=abs(v[a][i]-v[b][i])/c
    q=(v[ix]*fit[:,3:6,None]).sum(1)+fit[:,6:9]*np.array(k);foot=v[0,1]-h.P[0,2]*10/h.skl;q=cvt(q-[0,foot,0])*h.skl
    W={b:(w[ix]*fit[:,3:6]).sum(1).clip(0,1) for b,w in h.W.items()};nf=[]
    for a,b in zip(z['fvert'],z['fuvs']):f=[(int(i),int(j)) for i,j in zip(a,b)];nf.append(f if f[3][0]!=f[0][0] else f[:3])
    if buangmuka:nf=[f for f in nf if not buangmuka(q[[i for i,_ in f]].mean(0))]
    o=h.mesh(nm,q,nf,m,W=W,uv=z['texco'],sub=sub);return o,dl
def kain_(nm,jalur,tint=(1,1,1),sat=1.,rough=.85,sheen=.25,val=1.):
    m=mat(nm,(.5,.5,.5),rough,sheen=sheen);B=bsdf(m);N=m.node_tree.nodes;L=m.node_tree.links;b=os.path.basename(jalur);t=_tex(m,MHA+jalur+'_diffuse.png' if os.path.exists(MHA+jalur+'_diffuse.png') else MHA+jalur+'.png');hs=N.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=sat;hs.inputs['Value'].default_value=val;L.new(t.outputs[0],hs.inputs['Color']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(hs.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*tint,1);L.new(x.outputs[2],B.inputs['Base Color'])
    f=MHA+jalur+'_normal.png'
    if os.path.exists(f):n=_tex(m,f,'Non-Color');nm_=N.new('ShaderNodeNormalMap');nm_.inputs[0].default_value=.8;L.new(n.outputs[0],nm_.inputs[1]);L.new(nm_.outputs[0],B.inputs['Normal'])
    return m
ARAH=(160,8,1)
def helai_(nm,f,col=(1,1,1),rough=.42,gain=1.,abu=0.,alfa=1.):   # rambut/alis/bulu mata bertekstur alfa
    m=mat(nm,(.1,.1,.1),rough);B=bsdf(m);N=m.node_tree.nodes;L=m.node_tree.links;t=_tex(m,MHA+f);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(t.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*[c*gain for c in col],1);y=N.new('ShaderNodeMix');y.data_type='RGBA';L.new(x.outputs[2],y.inputs[6]);y.inputs[7].default_value=(.42,.41,.39,1);y.inputs[0].default_value=0
    if abu:
        tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1;no.inputs['Detail'].default_value=4;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=ARAH;L.new(tc.outputs['UV'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.66-.36*abu;r.inputs[2].default_value=.80-.30*abu;r.inputs[4].default_value=.35+.6*abu;L.new(no.outputs[0],r.inputs[0]);L.new(r.outputs[0],y.inputs[0])
    L.new(y.outputs[2],B.inputs['Base Color']);a=N.new('ShaderNodeMath');a.operation='MULTIPLY';a.use_clamp=True;L.new(t.outputs[1],a.inputs[0]);a.inputs[1].default_value=alfa;L.new(a.outputs[0],B.inputs['Alpha']);return m
def kulit_(h,f,tint=(1,1,1),val=1.,sat=1.):   # kulit bertekstur dengan hamburan cahaya
    m=h.body.data.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);t=_tex(m,MHA+'skins/textures/'+f+'.png');hs=N.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=sat;hs.inputs['Value'].default_value=val;L.new(t.outputs[0],hs.inputs['Color']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(hs.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*tint,1);L.new(x.outputs[2],B.inputs['Base Color']);B.inputs['Roughness'].default_value=.46;B.inputs['Subsurface Weight'].default_value=.18;B.inputs['Subsurface Scale'].default_value=.008;B.inputs['Specular IOR Level'].default_value=.38
def alisnya(h,no,m):
    [bpy.data.objects.remove(o) for o in h.br];o,_=pakai(h,'alis',f'eyebrows/{no}/{no}',m,sub=0);o.shape_key_add(name='B');a=o.shape_key_add(name='cemas');b=o.shape_key_add(name='naik');c=h.eyeC[0]
    for k,v in enumerate(o.data.vertices):
        u=(abs(v.co.x)-abs(c.x)+.021)/.047;d=V((0,-.0012,0));a.data[k].co=v.co+V((0,-.0006,.0042*(1-u)-.002*u));b.data[k].co=v.co+V((0,-.0004,.0040))
    for q in o.data.vertices:q.co.y-=.0006
    h.br=[o]
class Tokoh(Human):
    lid0=.06;lidk=.5;lgn=1.05;cv=.90;cm0=0;nk0=0
    def __init__(s,*a,**k):s.skl=k.get('scale',1.);super().__init__(*a,**k)
    def pose(s,p):
        p=dict(p);p['lid']=p.get('lid',0)*(1 if p.get('lid',0)>.5 or p.get('lid',0)<0 else s.lidk)+(s.lid0 if p.get('lid',0)<=.5 else 0);p['cemas']=s.cm0+p.get('cemas',0)*.7;p['naik']=s.nk0+p.get('naik',0)*.8;super().pose(p)
def buangtubuh(h,dl,sisa=lambda p:False):   # hapus kulit yang tertutup baju
    import bmesh
    from mathutils.kdtree import KDTree
    d=set(dl);kd=KDTree(len(h.P));[kd.insert(V(p),i) for i,p in enumerate(h.P)];kd.balance();bm=bmesh.new();bm.from_mesh(h.body.data);bu=[v for v in bm.verts if kd.find(v.co)[1] in d and not sisa(v.co)];bmesh.ops.delete(bm,geom=bu,context='VERTS');bm.to_mesh(h.body.data);bm.free()
D2=lambda n,w:[(f'{n.split("/")[0]}/{s}-{n.split("/")[1]}',w) for s in 'lr']
def mukaayah(u):
    X=[('head/head-rectangular',.35),('head/head-scale-horiz-decr',.10),('chin/chin-width-incr',.25) if 0 else ('chin/chin-bones-incr',.35),('chin/chin-height-incr',.15),('nose/nose-scale-horiz-incr',.10),('nose/nose-point-up',.10),('nose/nose-volume-decr',.15),('mouth/mouth-scale-horiz-incr',.10),('mouth/mouth-lowerlip-volume-incr',.2),('neck/neck-double-decr',1.),('head/head-fat-decr',.55),('chin/chin-jaw-drop-decr',.5),('chin/chin-prominent-incr',.25),('chin/chin-width-incr',.25),('neck/neck-scale-depth-decr',.25),('mouth/mouth-angles-up',.25)]
    X+=D2('cheek/cheek-volume-decr',.35)+D2('eyes/eye-height2-incr',.15)+D2('eyes/eye-scale-incr',.10)+D2('eyes/eye-epicanthus-out',.3)+D2('eyes/eye-bag-decr',.5)+D2('cheek/cheek-bones-incr',.35);return X
def brewok(h,k=.5):   # bayangan brewok tipis di rahang & kumis
    me=h.body.data;at=me.attributes.new('jgt','FLOAT','POINT');mc=h.P[:13380][h.L[:13380]>.6].mean(0);e=h.eyeC[0];ys=mc[1]
    for i,v in enumerate(me.vertices):
        x,y,z=abs(v.co.x),v.co.y,v.co.z;dz=z-mc[2];w=0
        if y<ys+.115 and -.075<dz<.05:
            batas=-.012+.95*max(0,y-ys-.030)+.10*x;w=max(0,min(1,(batas-dz)/.012+.5))*max(0,min(1,(dz+.068)/.02))
            km=math.exp(-((dz-.0165)/.0058)**2)*(x<.033)*max(0,1-(x/.034)**6);w=max(w,km*.95);bb=max(0,min(1,(math.hypot(x/.031,(dz)/.0115)-.85)/.35));w*=bb if dz<.009 else 1
        at.data[i].value=w
    m=me.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);src=B.inputs['Base Color'].links[0].from_socket;A=N.new('ShaderNodeAttribute');A.attribute_name='jgt';tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=420;no.inputs['Detail'].default_value=2;L.new(tc.outputs['Object'],no.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.40;r.inputs[2].default_value=.62;r.inputs[3].default_value=.35;L.new(no.outputs[0],r.inputs[0]);q=N.new('ShaderNodeMath');q.operation='MULTIPLY';L.new(A.outputs['Fac'],q.inputs[0]);L.new(r.outputs[0],q.inputs[1]);q2=N.new('ShaderNodeMath');q2.operation='MULTIPLY';L.new(q.outputs[0],q2.inputs[0]);q2.inputs[1].default_value=k;x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(q2.outputs[0],x.inputs[0]);L.new(src,x.inputs[6]);x.inputs[7].default_value=(.045,.032,.027,1) if h.u<2 else (.30,.275,.25,1);L.new(x.outputs[2],B.inputs['Base Color'])
def kumis2(h,col=(.016,.012,.010)):   # kumis tebal dari ratusan helai
    mc=h.P[:13380][h.L[:13380]>.6].mean(0);rg=np.random.default_rng(5);vs=[];fs=[];wt=[]
    for _ in range(1250):
        u=rg.uniform(-1,1);a=abs(u);x=.0315*u;z=mc[2]+.0172-.0075*a**1.7+rg.uniform(-.55,.85)*.0048*(1-.55*a**1.5);r=h.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))
        if not r[0]:continue
        p=r[0];n=r[1];n=n if n.y<0 else -n;g=(1 if u>0 else -1);d=V((g*(.25+.75*a)+rg.normal()*.16,0,-(.95-.55*a)+rg.normal()*.10));d-=n*d.dot(n);d.normalize();sd=d.cross(n);L=rg.uniform(.0055,.0085);w=rg.uniform(.00022,.00036);b=len(vs)
        for t,q in((0,1),(.4,1),(.75,.7),(1,.1)):c=p+n*(-.0004+.0030*sn(min(1,t*1.15)*2.6)+rg.uniform(0,.0006))+d*L*t;vs+=[c-sd*w*q,c+n*w*q,c+sd*w*q]
        for k in range(3):e=b+3*k;fs+=[(e,e+1,e+4,e+3),(e+1,e+2,e+5,e+4)]
    return h.headobj('kumis',vs,fs,mat(h.name+'_kms',col,.5),0)
def ayah(u):   # 0 muda (malam kebakaran), 1 paruh baya, 2 tua — gagah & kasual
    tua=[0,.10,.85][u];X=mukaayah(u)+[('macrodetails/asian-male-young',-tua*.6),('macrodetails/asian-male-old',tua*.6),('macrodetails/universal-male-young-averagemuscle-averageweight',-tua-.55),('macrodetails/universal-male-young-maxmuscle-averageweight',.55),('macrodetails/universal-male-old-averagemuscle-averageweight',tua)]
    h=Tokoh('ayah',age='young',skin=(.43,.225,.13),shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=u>0,sleeve=.4,extra=X);buang(h,'baju','celana','bulu')
    kulit_(h,['young_lightskinned_male_diffuse3','young_lightskinned_male_diffuse3','old_lightskinned_male_diffuse'][u],[(.64,.47,.36),(.64,.47,.36),(.74,.60,.50)][u]);h.u=u;brewok(h,[.0,.8,.85][u]);u==0 and kumis2(h)
    alisnya(h,'eyebrow008',helai_('ay_alis','eyebrows/eyebrow008/eyebrow008.png',(.5,.42,.36) if u<2 else (1.6,1.55,1.5),.8));pakai(h,'bulum','eyelashes/eyelashes01/eyelashes01',helai_('ay_bulu','eyelashes/eyelashes01/eyelashes01.png'),sub=0)
    r=os.environ.get('RB') or ['short04','short04','short04'][u];pakai(h,'ramb',f'hair/{r}/{r}',helai_('ay_ramb',f'hair/{r}/{r}_diffuse.png',(.26,.215,.19) if u<2 else (1,.96,.90),.45,abu=[0,0,.6][u]),sub=1)
    b=['male_casualsuit06','male_casualsuit05','male_casualsuit05'][u];o,dl=pakai(h,'baju',f'clothes/{b}/{b}',kain_('ay_baju',f'clothes/{b}/{b}',sat=.9),sub=1);h.shirt=o;nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y)
    o,dl=pakai(h,'sepatu','clothes/shoes01/shoes01',kain_('ay_spt','clothes/shoes01/shoes01',rough=.45,sheen=0),sub=1);buangtubuh(h,dl)
    if u:luka(h)
    HM.append(h);return h

# --- hijab: cincin wajah -> tepi kain, dijatuhkan dengan simulasi lalu disimpan
def hijab_(h,nm,warna,panjang=.36,lebar=1.,kunci='',rough=.85,sheen=.35,cinch=1,ciput=None):
    e=h.eyeC[0];hp=h.headP;cy=float(hp[:,1].mean());k=h.H['neck01'].z/1.35;kh=(h.top-e.z)/.115;NA,NR=128,56;f=f'{AY}hijab/{kunci}.npz';from mathutils.bvhtree import BVHTree
    xh=max(abs(p[0]) for p in hp if abs(p[2]-e.z-.045*kh)<.012)+.001;PE=h.P.copy();kp_=(PE[:,2]>e.z-.10*kh);PE[kp_,0]=np.clip(PE[kp_,0],-xh,xh);tel=[i for i in range(13380) if kp_[i] and abs(h.P[i,0])>xh-.004 and abs(h.P[i,2]-e.z)<.06*kh and h.P[i,1]>hp[:,1].min()+.07*kh];buangtubuh(h,tel)
    kepala=BVHTree.FromPolygons([tuple(p) for p in PE],[[i for i,_ in q] for q in base()['F']['body']]);jw=h.H['jaw'].z;mc=h.P[:13380][h.L[:13380]>.6].mean(0);dagu=min(p[2] for p,j in zip(h.P[:13380],h.W['jaw'][:13380]) if j>.5 and abs(p[0])<.010 and p[1]<mc[1]+.022);dahi=e.z+.046*kh;lb=max(abs(p[0]) for p in hp if abs(p[2]-e.z)<.02)
    z0=(dahi+dagu)/2;W=np.zeros((NR,NA));yf=float(min(p[1] for p in hp if abs(p[2]-e.z-.03*kh)<.012));tepi=[]
    for a in range(NA):   # tepi kain = irisan kulit di sekeliling wajah
        q=2*pi*a/NA;c_,s_=cs(q),sn(q);yy=yf+kh*(.018*max(0,s_)**2+.030*max(0,-s_)**2+.054*c_*c_);o_=V((0,yy,z0));d=V((c_,0,s_));hit=kepala.ray_cast(o_+d*(.13 if s_<.2 else .2)*kh,-d)[0];tepi.append(hit or o_+d*.07*kh)
    for _ in range(3):tepi=[sum((tepi[(i+j)%NA] for j in range(-3,4)),V())/7 for i in range(NA)]
    tepi=[p+(p-V((0,p.y,z0))).normalized()*.0045 for p in tepi]
    if os.path.exists(f) and not os.environ.get('HJ'):Q=np.load(f)['q']
    else:
        C0=V((0,cy+.004,e.z+.022*kh));tm_=1.42;Lk=.098*kh*1.45;ank=h.ank;zn=dagu-(.010 if ank else .036)*k;lw=np.array([p for i,p in enumerate(h.P[:13380]) if abs(p[2]-zn)<.012*k and abs(p[0])<.10*k and h.W['neck01'][i]+h.W['neck02'][i]+h.W['neck03'][i]>.3]);sv=np.array([v.co[:] for v in h.shirt.data.vertices]);lw=np.vstack([lw,sv[(np.abs(sv[:,2]-zn)<.014*k)&(np.abs(sv[:,0])<.075*k)]]) if ank else lw;y0_,y1_=lw[:,1].min(),lw[:,1].max();ny=float((y0_+y1_)/2);Rn=float(np.abs(lw[:,0]).max())+(.022 if ank else .011);el=(float(y1_-y0_)/2+.011)/Rn;lipat=float(os.environ.get('LP','.09'))
        def kpl(t,ph):
            d=V((sn(t)*sn(ph),-sn(t)*cs(ph),cs(t)));r=[]
            for dt,dp in((0,0),(.12,0),(-.12,0),(0,.15),(0,-.15),(-.2,.1),(-.2,-.1)):
                t_,p_=t+dt,ph+dp;q=V((sn(t_)*sn(p_),-sn(t_)*cs(p_),cs(t_)));hit=kepala.ray_cast(C0+q*.4,-q)[0];r.append((hit-C0).length if hit else .11*kh)
            return C0+d*(max(np.mean(r),r[0])+.006)
        _m={}
        def jubah(s,ph):   # kepala pas -> jatuh lurus dari pipi -> melebar di bahu
            if s<Lk:return kpl(s/Lk*tm_,ph)
            kk=round(ph,2)
            if kk not in _m:_m[kk]=kpl(tm_,ph)
            P1=_m[kk];d=s-Lk;N_=V((Rn*sn(ph),ny-.002-Rn*el*cs(ph)-(.022*k*max(0,cs(ph))**2 if ank else 0),zn));ln=(N_-P1).length
            if d<ln:
                u_=d/ln;q=P1.lerp(N_,u_);o_=V((q.x,q.y-ny,0)).normalized();return q+o_*.020*k*sn(pi*u_)*(.4+.6*abs(sn(ph)))
            d-=ln;d2=.15*k;rr=Rn+.90*min(d,d2)+.50*max(0,d-d2);z=zn-(.12 if ank else .30)*min(d,d2)-.86*max(0,d-d2);g=min(1,d/.07);rr*=1+lipat*g*(sn(ph*7+.9+1.4*sn(ph))+.6*sn(ph*13+2));return V((rr*sn(ph),ny-.002-rr*(el+(1.10-el)*g)*cs(ph)-(.022*k*max(0,cs(ph))**2 if ank else 0),z))
        def balik(p):   # titik tepi wajah -> (s,ph)
            ph=math.atan2(p.x,-(p.y-C0.y));b=min(((jubah(s,ph)-p).length,s) for s in np.linspace(.01,Lk+.16*k,220));return b[1],ph
        S1=Lk+.11*k+panjang;Q=[];pl=[balik(p) for p in tepi];sf_=[]
        for r in range(NR):
            u=r/(NR-1);uu=u**1.15
            for a in range(NA):
                s,ph=pl[a];A=V((s*cs(ph),s*sn(ph)));q=2*pi*a/NA;pe=q+pi/2;B_=V((S1*cs(pe),S1*sn(pe)))*(1+.10*cs(pe));c=A.lerp(B_,uu);sx=c.length;px=math.atan2(c.y,c.x);j=jubah(sx,px);w=min(1,u/.07);j=tepi[a].lerp(j,ez(w)) if u<.07 else j;Q.append(j)
        Rg=[]
        for a in range(NA):   # baris kain yang ditarik ke leher
            Rg.append(min(range(2,NR),key=lambda r:abs(Q[r*NA+a].z-(zn-.004))))
        pin_=[];Tg=[]
        for r in range(NR):
            for a in range(NA):
                q=Q[r*NA+a];ph=math.atan2(q.x,-(q.y-ny));tg=q;w=0
                if r<2:w=1.
                elif q.z>e.z+.02*kh:w=.5
                elif cinch and abs(r-Rg[a])<=1:w=float(os.environ.get('PN','.35')) 
                pin_.append(w);Tg.append(tg)
        Q=[tuple(q) for q in Q];fc=[(r*NA+i,r*NA+(i+1)%NA,(r+1)*NA+(i+1)%NA,(r+1)*NA+i) for r in range(NR-1) for i in range(NA)]
        for _ in range(14):   # haluskan sambungan di bawah dagu
            G_=np.array(Q).reshape(NR,NA,3);H_=G_.copy();H_[2:-1]=(G_[2:-1]*2+G_[1:-2]+G_[3:]+np.roll(G_,1,1)[2:-1]+np.roll(G_,-1,1)[2:-1])/6;m_=((G_[...,2]<dagu+.03)&(G_[...,2]>zn-.02))[...,None];Q=[tuple(x) for x in np.where(m_,H_,G_).reshape(-1,3)]
        # tubuh penabrak dalam pose berdiri, lengan turun
        sd=[q for q in h.shirt.modifiers if q.type=='SOLIDIFY'];[setattr(q,'show_viewport',False) for q in sd];h.pose({**POSH(h)});bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();kol=[]
        PB=np.zeros((len(h.P),4));PB[:,:3]=PE;PB[:,3]=1;PM=np.zeros((len(h.P),3))
        for b,w in h.W.items():
            ii=np.where(w>.001)[0];Mx=np.array(h.pm[b]@h.rest[b].inverted());PM[ii]+=w[ii,None]*(PB[ii]@Mx.T)[:,:3]
        bf=[[i for i,_ in q] for q in base()['F']['body']];me=bpy.data.meshes.new('kolb');me.from_pydata([tuple(p) for p in PM],[],bf);bo=bpy.data.objects.new('kolb',me);bpy.context.collection.objects.link(bo);kol.append(bo)
        for o in (h.shirt,):
            if o:ev=o.evaluated_get(dg);m2=bpy.data.meshes.new_from_object(ev);bo=bpy.data.objects.new('kols',m2);bpy.context.collection.objects.link(bo);kol.append(bo)
        [setattr(q,'show_viewport',True) for q in sd]
        for bo in kol:bo.modifiers.new('K','COLLISION');bo.collision.thickness_outer=.007;bo.collision.thickness_inner=.02;bo.collision.cloth_friction=14
        me=bpy.data.meshes.new('kain');me.from_pydata(Q,[],fc);co=bpy.data.objects.new('kain',me);bpy.context.collection.objects.link(co);g=co.vertex_groups.new(name='pin')
        for r in range(NR):
            for a in range(NA):
                w=pin_[r*NA+a]
                if w>0:g.add([r*NA+a],w,'REPLACE')
        co.shape_key_add(name='B');sk=co.shape_key_add(name='leher')
        for i_,tg in enumerate(Tg):sk.data[i_].co=tg
        sk.value=0;sk.keyframe_insert('value',frame=1);sk.value=1;sk.keyframe_insert('value',frame=24)
        md=co.modifiers.new('C','CLOTH');c=md.settings;c.quality=7;c.mass=.22;c.tension_stiffness=18;c.compression_stiffness=12;c.shear_stiffness=6;c.bending_stiffness=.10;c.air_damping=1.6;c.vertex_group_mass='pin';c.pin_stiffness=1.;md.collision_settings.collision_quality=3;md.collision_settings.distance_min=.0035;md.collision_settings.use_self_collision=False;md.point_cache.frame_start=1;md.point_cache.frame_end=56
        S_=bpy.context.scene;f0=S_.frame_current
        for fr in range(1,57):S_.frame_set(fr);co.evaluated_get(bpy.context.evaluated_depsgraph_get())
        ev=co.evaluated_get(bpy.context.evaluated_depsgraph_get());Q=np.array([v.co[:] for v in ev.data.vertices]);S_.frame_set(f0)
        pk=[BVHTree.FromPolygons([v.co[:] for v in bo.data.vertices],[p.vertices[:] for p in bo.data.polygons]) for bo in kol];jrk=[.007,.0105]
        for ul in range(5):   # dorong kain yang tembus keluar lalu haluskan
            G_=Q.reshape(NR,NA,3).copy()
            if ul<4:
                H_=G_.copy();H_[1:-1]=(G_[1:-1]*2+G_[:-2]+G_[2:]+np.roll(G_,1,1)[1:-1]+np.roll(G_,-1,1)[1:-1])/6;kena=np.zeros((NR,NA));Q=G_.reshape(-1,3)
            for i in range(2*NA,NR*NA):
                if Q[i,2]>dagu+.01:continue
                for t_,j_ in zip(pk,jrk):
                    c_,n_,_,ds=t_.find_nearest(V(Q[i]))
                    if c_ and ds<.09:
                        g=(V(Q[i])-c_).dot(n_)
                        if g<j_:Q[i]+=np.array(n_)*(j_-g)*1.;ul<4 and kena.__setitem__((i//NA,i%NA),1)
            if ul<4:
                kb=kena.copy()
                for _ in range(3):kb=np.maximum.reduce([kb,np.roll(kb,1,1),np.roll(kb,-1,1),np.vstack([kb[1:],kb[-1:]]),np.vstack([kb[:1],kb[:-1]])])
                G_=Q.reshape(NR,NA,3).copy();H_=G_.copy();H_[1:-1]=(G_[1:-1]*2+G_[:-2]+G_[2:]+np.roll(G_,1,1)[1:-1]+np.roll(G_,-1,1)[1:-1])/6;H_[-1]=(G_[-1]*2+np.roll(G_[-1],1,0)+np.roll(G_[-1],-1,0))/4;Q=np.where(kb[...,None]>0,H_,G_).reshape(-1,3)
        G_=Q.reshape(NR,NA,3).copy();lx=np.abs(G_[...,0])>xh-.022;tl=lx&(G_[...,2]<e.z+.05*kh)&(G_[...,2]>e.z-.085*kh);dg_=(G_[...,2]<dagu+.012)&(G_[...,2]>zn-.045*k)&(np.abs(G_[...,0])<.075*k)&(G_[...,1]<ny)
        for it in range(40):
            H_=G_.copy();H_[1:-1]=(G_[1:-1]*2+G_[:-2]+G_[2:]+np.roll(G_,1,1)[1:-1]+np.roll(G_,-1,1)[1:-1])/6;m_=tl|(dg_&(it<14));m_[:2]=False;G_=np.where(m_[...,None],H_,G_)
        Q=G_.reshape(-1,3)
        for bo in kol+[co]:bpy.data.objects.remove(bo)
        os.makedirs(AY+'hijab',exist_ok=True)
        # kembalikan ke pose dasar memakai bobot kain
        bw=bobot_(h,Q,PM,dagu);Mt=np.zeros((len(Q),4,4))
        for b,w in bw.items():Mt+=w[:,None,None]*np.array(h.pm[b]@h.rest[b].inverted())
        Q=np.stack([np.linalg.solve(m,np.append(q,1))[:3] for m,q in zip(Mt,Q)]);np.savez(f,q=Q,**{'w_'+b:w for b,w in bw.items()});h.pose({})
    z=np.load(f);bw={k_[2:]:z[k_] for k_ in z.files if k_[:2]=='w_'};m=mat(nm,warna,rough,sheen=sheen,bump=.10,bscale=900)
    fc=[[(r*NA+i,-1),(r*NA+(i+1)%NA,-1),((r+1)*NA+(i+1)%NA,-1),((r+1)*NA+i,-1)] for r in range(NR-1) for i in range(NA)];o=h.mesh('hijab',Q,fc,m,W=bw,sub=1);d=o.modifiers.new('S','SOLIDIFY');d.thickness=.0022;d.offset=1;o.modifiers.move(len(o.modifiers)-1,1);h.hj=o
    if ciput:   # ciput: dalaman tipis yang mengintip di dahi
        mc_=mat(nm+'_cpt',ciput,.9,sheen=.2,bump=.15,bscale=1200);vs=[];ff=[];K_=[a for a in range(NA) if sn(2*pi*a/NA)>.05]
        for n_,a in enumerate(K_):
            p=V(Q[a]);d=(p-V((0,p.y,z0))).normalized();tb=.0085*kh*min(1,sn(2*pi*a/NA)/.35)
            for t_ in(-.004,tb*.5,tb):
                r=kepala.find_nearest(p-d*t_);vs.append(r[0]+r[1]*(.0016 if t_<tb else .0004))
            if n_:o_=3*n_;ff+=[(o_-3+j,o_-2+j,o_+1+j,o_+j) for j in(0,1)]
        h.headobj('cpt',vs,ff,mc_,1)
    # lipatan tepi (pinggiran dijahit) di sekeliling wajah
    vs=[];ff=[]
    for a in range(NA):
        p=V(Q[a]);n=(p-V((0,cy,z0)));n.y=0;n.normalize()
        for j in range(6):b=2*pi*j/6;vs.append(p+n*(.0030*cs(b)-.0018)+V((0,-.0021*sn(b)-.0004,0)))
        for j in range(6):ff.append((a*6+j,a*6+(j+1)%6,((a+1)%NA)*6+(j+1)%6,((a+1)%NA)*6+j))
    h.headobj('hjt',vs,ff,m,1);return o
POSH=lambda h:{'hand.L':((.19*h.H['neck01'].z/1.35,-.06,h.H['upperleg01.L'].z-.02),(.5,1,0)),'hand.R':((-.19*h.H['neck01'].z/1.35,-.06,h.H['upperleg01.L'].z-.02),(-.5,1,0))}
def bobot_(h,Q,PM,dagu):
    from mathutils.kdtree import KDTree
    bd=sorted({i for f in base()['F']['body'] for i,_ in f});kd=KDTree(len(bd));[kd.insert(V(PM[i]),i) for i in bd];kd.balance();k=h.H['neck01'].z/1.35;R_={}
    nm=['head','neck02','spine01','spine02','clavicle.L','clavicle.R','upperarm01.L','upperarm01.R'];out={b:np.zeros(len(Q)) for b in nm}
    WB=np.zeros((8,len(h.P)))
    for b,wt in h.W.items():
        t=b if b in nm else ('spine01' if b.startswith(('neck','head','jaw','eye','orb')) else 'upperarm01'+b[-2:] if b.startswith(('lowerarm','wrist','finger')) else 'spine02');WB[nm.index(t)]+=wt
    a_=.85
    for i,q in enumerate(Q):
        w=ez(min(1,max(0,(q[2]-(dagu-.075*k))/(.080*k))));N_=kd.find_n(V(q),24);g=1/(np.array([n[2] for n in N_])+.012);x=(WB[:,[n[1] for n in N_]]*g).sum(1);x/=x.sum()
        for b,xx in zip(nm,x):
            if b.startswith('upperarm'):out['spine01'][i]+=(1-w)*xx*(1-a_);xx*=a_
            out[b][i]+=(1-w)*xx
        out['head'][i]+=w
    return out
def rok3(h,col,bawah):   # rok panjang, baju dimasukkan ke pinggang
    import bmesh
    k=h.H['upperleg01.L'].z/.93;wz=h.H['upperleg01.L'].z;kk=k**.8;zt=wz+.125*k;bt=[h.H[b].x for b in('lowerarm01.L',)][0]*.80;S_=np.array([v.co[:] for v in h.shirt.data.vertices]);S_=S_[np.abs(S_[:,0])<.235*kk]
    def uk(z):q=S_[np.abs(S_[:,2]-z)<.02*k];return (np.abs(q[:,0]).max(),(q[:,1].max()-q[:,1].min())/2,(q[:,1].max()+q[:,1].min())/2)
    a0=uk(zt);a1=uk(zt-.05*k);bm=bmesh.new();bm.from_mesh(h.shirt.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<zt-.050*k and abs(v.co.x)<.235*kk],context='VERTS');bm.to_mesh(h.shirt.data);bm.free()
    zz=[zt-.02*k,zt,zt-.001*k,zt-.030*k,zt-.032*k,zt-.10*k,zt-.25*k,(zt-.25*k+bawah)/2,bawah+.02,bawah,bawah+.004];rx=[a0[0]+.002,a0[0]+.004,a0[0]+.0065,a1[0]*.5+a0[0]*.5+.0085,a0[0]*.5+a1[0]*.5+.009,max(a1[0]+.016,.172*kk),.206*kk,.224*kk,.246*kk,.246*kk,.236*kk];ra=a0[1]/a0[0];vs=[];fs=[];m_=112
    for j,(r_,z) in enumerate(zip(rx,zz)):
        u=min(1,max(0,(j-4)/3));e_=ra*(1-u)+.86*u;cy=a0[2]*(1-u)+(h.H['spine05'].y+.004)*u
        for i in range(m_):f=2*pi*i/m_;am=max(0,(j-4)/6)**.9;q=1+am*(.035*sn(f*9+.6*sn(f*2))+.012*sn(f*23+1));vs.append(V((r_*q*cs(f),cy+r_*q*e_*sn(f),z)))
        if j:
            for i in range(m_):p=(j-1)*m_+i;w=(j-1)*m_+(i+1)%m_;fs.append((p,w,w+m_,p+m_))
    m=mat(h.name+'_rok2',col,.88,bump=.12,bscale=600,sheen=.2);pasang(h,'rok',(vs,fs),m,'spine05');buang(h,'celana')
def mukaputri(tk):
    if tk<2:return [('head/head-age-decr',.42),('head/head-round',.35),('nose/nose-scale-horiz-decr',.35),('nose/nose-scale-vert-decr',.35),('nose/nose-point-up',.35),('mouth/mouth-angles-up',.5),('mouth/mouth-scale-horiz-decr',.35),('mouth/mouth-upperlip-volume-decr',.35),('mouth/mouth-lowerlip-volume-decr',.25)]+D2('eyes/eye-scale-incr',.7)+D2('eyes/eye-height2-incr',.10)+D2('eyes/eye-bag-decr',.6)+D2('cheek/cheek-volume-incr',.42)
    X=[('head/head-oval',.45),('nose/nose-scale-horiz-decr',.25),('nose/nose-scale-vert-decr',.20),('nose/nose-point-up',.30),('nose/nose-volume-decr',.25),('mouth/mouth-angles-up',.45),('mouth/mouth-scale-horiz-decr',.15),('mouth/mouth-upperlip-volume-incr',.25),('mouth/mouth-lowerlip-volume-incr',.25),('chin/chin-bones-decr',.35),('chin/chin-height-decr',.20),('head/head-scale-horiz-decr',.10)]
    X+=D2('eyes/eye-scale-incr',.35 if tk>1 else .5)+D2('eyes/eye-height2-incr',.25)+D2('eyes/eye-epicanthus-out',.2)+D2('eyes/eye-bag-decr',.6)+D2('eyes/eye-corner2-up',.25)+(D2('cheek/cheek-volume-incr',.45) if tk<2 else D2('cheek/cheek-bones-incr',.2));return X
def putri(tk,nm='putri',muka=None,warnahj=None):   # 0 SD, 1 SMP, 2 SMA, 3 dewasa, 4 wisuda
    pt=(.80,.80,.78);rk=[(.42,.012,.016),(.02,.035,.13),(.16,.165,.18),(.10,.075,.07),(.010,.010,.013)][tk];bj=[pt,pt,pt,(.36,.17,.16),(.010,.010,.013)][tk];hj=warnahj or [pt,pt,pt,(.60,.40,.34),(.70,.60,.47)][tk]
    Tokoh.lgn=.96 if tk==4 else 1.05;Tokoh.cv=.80 if tk==4 else .90
    X=(muka or mukaputri(tk))+([] if tk<2 else []);h=Tokoh(nm,female=True,age='child' if tk<2 else 'young',skin=KL_,shirt=bj,pants=rk,hair=None,long=True,extra=X,weight=-.15 if tk<2 else -.35);buang(h,'bulu')
    kulit_(h,'young_lightskinned_female_diffuse3',(.80,.63,.51));alisnya(h,'eyebrow011',helai_('pt_alis','eyebrows/eyebrow011/eyebrow011.png',(.42,.33,.28),.8,alfa=1.5));h.cm0,h.nk0=.28,.25;h.lid0=.12 if tk<2 else .08;l='eyelashes01' if tk<2 else 'eyelashes02';pakai(h,'bulum',f'eyelashes/{l}/{l}',helai_('pt_bulu',f'eyelashes/{l}/{l}.png'),sub=0)
    bsdf(bpy.data.materials['mata']).inputs['Coat Weight'].default_value=.25
    h.ank=tk<2
    kunci=f'{nm if muka else "putri"}{0 if tk<2 else 1 if tk<4 else 2}'
    if os.environ.get('HJ')!='0':hijab_(h,nm+'_hj',hj,panjang=[.28,.28,.33,.33,.31][tk],kunci=kunci,ciput=None if tk<3 else tuple(c*.45 for c in hj))
    if tk==4 and getattr(h,'hj',None):   # baju di balik hijab dimasukkan supaya tidak nembus saat lengan diangkat
        from mathutils.bvhtree import BVHTree
        hm_=h.hj.data;bv=BVHTree.FromPolygons([v.co.copy() for v in hm_.vertices],[tuple(p.vertices) for p in hm_.polygons]);nb=0
        for o_ in [o for o in h.o.children_recursive if 'baju' in o.name]:
            for v in o_.data.vertices:
                r=bv.find_nearest(v.co)
                if r[0] is not None and r[3]<.05 and bv.ray_cast(v.co-v.normal*.01,v.normal,.07)[0] is not None:v.co-=v.normal*.014;nb+=1
        print('dtk masuk',nb)
    if tk==4:
        nk=h.H['neck01'].z;strip(h,h.shirt,(.010,.010,.013),lambda mt,x,y,z:mt('MULTIPLY',mt('MULTIPLY',mt('LESS_THAN',mt('ABSOLUTE',mt('SUBTRACT',mt('ABSOLUTE',x),.085)),.030),mt('LESS_THAN',y,float(h.H['spine02'].y))),mt('GREATER_THAN',z,nk-.80)))
        e=h.eyeC[0];cy=float(h.headP[:,1].mean());z=h.top+.016;bk=mat('togah',(.012,.012,.015),.75,sheen=.5);rx=np.abs(h.headP[:,0]).max()+.016;ry=(h.headP[:,1].max()-h.headP[:,1].min())/2+.013;vs=[];fs=[];n=40
        for j,(q_,zz) in enumerate(((1.0,-.062),(1.02,-.050),(1.0,-.02),(.93,-.004),(.5,0),(.01,0))):
            for i in range(n):f=2*pi*i/n;vs.append(V((rx*q_*cs(f),cy+.006+ry*q_*sn(f),z+zz+(.020*-sn(f)+.004)*(j<3)*(1-.4*j))))
            if j:fs+=[((j-1)*n+i,(j-1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i) for i in range(n)]
        h.headobj('tpt',vs,fs,bk,1);d=.112;vs=[V((x*d*.71-y*d*.71,cy+x*d*.71+y*d*.71,z+q_-.02*(x*d*.71+y*d*.71)/d)) for q_ in(0,.008) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];h.headobj('tpk',vs,[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],bk,0);gd=mat('emast',(.80,.50,.12),.45,metal=.3);sx=.108;[h.headobj('kncr',*ell((sx+.004*cs(i*1.3),cy-.05+.004*sn(i*1.3),z-.060),(.0016,.0016,.034),8,8),gd,0) for i in range(9)];h.headobj('tl1',*ell((sx,cy-.05,z-.012),(.0022,.0022,.028),8,8),gd,0);h.headobj('tl3',*ell((sx,cy-.05,z-.028),(.006,.006,.007),10,8),gd,0);h.headobj('tali',*ell((sx/2,cy-.026,z+.010),(.064,.0025,.0025),10,8),gd,0).data;h.headobj('knc',*ell((0,cy,z+.010),(.008,.008,.004),12,8),gd,0)
    rok3(h,rk,h.H['foot.L'].z+(.10 if tk<4 else .05))
    sepatu(h,mat('sptpt',(.015,.015,.017),.35,coat=.4));h.o.scale=([.80,1.,1,1,1][tk],)*3
    HM.append(h);return h

def siswa(i,female=1):
    X=[[('head/head-round',.7),('nose/nose-scale-horiz-incr',.2)],[('head/head-square',.5),('nose/nose-scale-horiz-decr',.2)],[('head/head-triangular',.6)]][i%3]+[('head/head-age-decr',.4)]+D2('eyes/eye-scale-incr',.45)+D2('eyes/eye-height2-incr',.3)+D2('cheek/cheek-volume-incr',.4)
    if female:h=putri(0,f'sw{i}',X);bsdf(h.body.data.materials[0]);return h
    h=Tokoh(f'sw{i}',age='child',skin=KL_,shirt=(.80,.80,.78),pants=(.42,.012,.016),hair=None,extra=X);buang(h,'bulu');kulit_(h,'young_lightskinned_male_diffuse3',(.72,.55,.43));h.cm0,h.nk0=.2,.2;alisnya(h,'eyebrow011',helai_('sw_alis','eyebrows/eyebrow011/eyebrow011.png',(.42,.33,.28),.8,alfa=1.5));pakai(h,'bulum','eyelashes/eyelashes01/eyelashes01',helai_('sw_bulu','eyelashes/eyelashes01/eyelashes01.png'),sub=0);pakai(h,'ramb','hair/short02/short02',helai_('sw_ramb','hair/short02/short02_diffuse.png',(.22,.18,.16)),sub=1);sepatu(h,mat('sptpt',(.015,.015,.017),.35,coat=.4));h.o.scale=(.80,)*3;HM.append(h);return h
def orang(i):
    X=[('head/'+['head-round','head-square','head-triangular','head-oval'][i%4],.7),('nose/nose-scale-horiz-incr',[.4,.1,.3,.2][i%4])];h=Tokoh(f'or{i}',age='young',skin=KL_,shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=i%4!=1,sleeve=.4,weight=[.3,-.2,.1,.5][i%4],extra=X);buang(h,'baju','celana','bulu');h.cm0,h.nk0=.1,.1;h.u=0
    kulit_(h,['young_lightskinned_male_diffuse2','middleage_lightskinned_male_diffuse2'][i%2],[(.70,.53,.42),(.80,.64,.53),(.62,.46,.36),(.74,.57,.46)][i%4]);alisnya(h,'eyebrow008',helai_('or_alis','eyebrows/eyebrow008/eyebrow008.png',(.5,.42,.36),.8));pakai(h,'bulum','eyelashes/eyelashes01/eyelashes01',helai_('or_bulu','eyelashes/eyelashes01/eyelashes01.png'),sub=0);r=['short02','short01','short02','short02'][i%4];pakai(h,'ramb',f'hair/{r}/{r}',helai_('or_ramb_'+r,f'hair/{r}/{r}_diffuse.png',(.24,.20,.18)),sub=1)
    b=['male_casualsuit03','male_casualsuit06','male_casualsuit01','male_casualsuit02'][i%4];o,dl=pakai(h,'baju',f'clothes/{b}/{b}',kain_('or_baju_'+b,f'clothes/{b}/{b}',[(1,.9,.8),(.35,.45,.55),(1,1,1),(1,1,1)][i%4],sat=.8),sub=1);h.shirt=o;nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.16 and abs(p.x)<.075 and p.y<nk.y);o,dl=pakai(h,'sepatu','clothes/shoes01/shoes01',kain_('ay_spt','clothes/shoes01/shoes01',rough=.45,sheen=0),sub=1);buangtubuh(h,dl);HM.append(h);return h
MUKA2=[[('head/head-round',.7),('nose/nose-scale-horiz-incr',.25)]+D2('eyes/eye-scale-incr',.2),[('head/head-square',.4),('nose/nose-volume-decr',.3)]+D2('eyes/eye-scale-incr',.3),[('head/head-triangular',.5),('mouth/mouth-scale-horiz-incr',.3)]+D2('cheek/cheek-volume-incr',.4)]
_putri=putri
def putri(tk,nm='putri',muka=None,warnahj=None):
    if nm[:2] in('gr','fg') and muka is None:i={'gr0':0,'gr2':1,'gr4':2,'fg0':1}[nm];return _putri(tk,'gr%d'%i,MUKA2[i],[(.42,.18,.16),(.16,.22,.32),(.30,.36,.26)][i])
    return _putri(tk,nm,muka,warnahj)
_bayi=bayi
def bayi(*a,**k):
    h=_bayi(*a,**k);kulit_(h,'young_lightskinned_female_diffuse3',(1.0,.80,.68),sat=.9)
    for o in [o for o in h.o.children_recursive if o.name.startswith(('albay','rambut','hair'))]:bpy.data.objects.remove(o)
    e=(h.eyeC[0]+h.eyeC[1])*.5;hp=h.headP;y0,y1=float(hp[:,1].min()),float(hp[:,1].max());R=h.top-e.z;C=V((0,(y0+y1)/2+.10*(y1-y0),e.z+.10*R));rg=np.random.default_rng(8);vs=[];fs=[]
    def helai(p,n,d,L,w,ang):   # satu helai tipis mengikuti kulit
        d=d-n*d.dot(n)
        if d.length<1e-5:return
        d.normalize();sd=d.cross(n);b=len(vs)
        for t,q in((0,1),(.35,1),(.7,.8),(1,.15)):
            c=p+n*(ang*sn(min(1,t*1.1)*2.5)+.0002)+d*L*t;r=h.bv.find_nearest(c)
            if r[0] and (c-r[0]).dot(r[1])<.0002:c=r[0]+r[1]*.0003
            vs.extend([c-sd*w*q,c+n*w*q,c+sd*w*q])
        for k_ in range(3):g=b+3*k_;fs.extend([(g,g+1,g+4,g+3),(g+1,g+2,g+5,g+4)])
    U=V((.008,C.y+.35*(y1-C.y),h.top));n_=0
    for _ in range(26000):
        d=V(rg.normal(size=3)).normalized();r=h.bv.ray_cast(C+d*.4,-d)
        if not r[0]:continue
        p=r[0];n=r[1] if r[1].dot(d)>0 else -r[1];yy=(p.y-y0)/(y1-y0);ln=e.z+R*(.70-.95*min(1,max(0,(yy-.16)/.42)))+.05*R*sn(p.x*160);u=(p.z-ln)/(.22*R)
        if p.z<e.z+.24*R and yy<.80:continue   # jangan tumbuh di telinga
        if u<0 or rg.random()>min(1,u)**1.3:continue
        al=(p-U)+V((rg.normal()*.012,rg.normal()*.012,0));helai(p,n,al+V((0,0,-.02)),rg.uniform(.009,.016)*(.5+.5*min(1,u)),rg.uniform(.00012,.00020),rg.uniform(.0006,.0022));n_+=1
        if n_>7000:break
    mr=mat('rbbayi',(.030,.018,.012),.5);h.headobj('rbb',vs,fs,mr,0);vs=[];fs=[]
    for c,sg in zip(h.eyeC,(1,-1)):   # alis halus tipis
        for _ in range(150):
            u=rg.beta(1.5,1.4);x=c.x+sg*(-.0085+.0215*u);z=c.z+.0142+.0026*sn(u*2.8)-.0012*u+rg.normal()*.0009*(1-.5*u);r=h.bv.ray_cast(V((x,-.5,z)),V((0,1,0)))
            if r[0]:n=r[1] if r[1].y<0 else -r[1];helai(r[0],n,V((sg*1.,0,.55-.9*u+rg.normal()*.15)),rg.uniform(.0022,.0034),rg.uniform(.00006,.00011),.0002)
    h.headobj('alb',vs,fs,mat('alisb2',(.20,.105,.062),.8),0);print('dtk rambut bayi',n_);return h

def lari2(h,w,laju=1.,**k):   # siklus lari: lutut naik, siku 90 derajat dekat badan, ayunan berlawanan kaki
    fz=h.H['foot.L'].z;s=sn(w);c=cs(w);p=dict(root=((0,0,-.055+.045*abs(sn(w+.55))),(.16,0,.07*s)),spine=(.12,0,-.20*s),neck=(-.10,0,.07*s),head=(-.10,0,.05*s),cemas=1,naik=.5,lid=.0,jaw=.30)
    def kaki(f):
        q=(f/(2*pi))%1
        if q<.36:u=q/.36;return -.36+.80*u,.0+.05*max(0,u-.7)/.3,(.0-.0+.75*max(0,(u-.55)/.45),0,0)
        u=(q-.36)/.64;y=.44+.16*sn(pi*min(1,u*1.6))*(u<.62)-.80*ez(u);return y,.05+.52*sn(pi*min(1,u*1.12))**1.2*(1-.45*u),(1.15*(1-u)**.6*cs(u*1.3)-.12*u,0,0)
    for q,sg,f in(('.L',1,w+pi/2),('.R',-1,w+pi/2+pi)):y,z,r=kaki(f);p['foot'+q]=((sg*.075,y*laju,fz+z*laju),(sg*.06,-1,.15),r)
    p.update(k);h.pose(p)
    for q,sg in(('.L',1),('.R',-1)):
        if 'hand'+q in k:continue
        B=h.pm['upperarm01'+q].translation;l1=(h.H['lowerarm01'+q]-h.H['upperarm01'+q]).length;l2=(h.H['wrist'+q]-h.H['lowerarm01'+q]).length
        a=-.22+.72*(-sg)*s*(1 if 1 else 0);bk=1.62+.18*(-sg)*s;E_=B+V((sg*.055,-sn(a),-cs(a))).normalized()*l1;d=V((-sg*(.16+.16*max(0,a)),-sn(a+bk),-cs(a+bk))).normalized();T=E_+d*l2;pl=(E_-(B+T)/2);p['hand'+q]=(tuple(T),tuple(pl.normalized()),tuple(d),(-sg*1.,-.12,-.05));p['curl'+q]=(.55,.80,.86,.92,.95)
    h.pose(p)
def peluk(H,K,t,k_=.92,buai=0):   # pose lengan menimang bayi; panggil sebelum & sesudah pose
    return {'hand.L':((-.075,-.335,1.035+buai),(1,.55,-.35),(-1,-.12,-.06),(0,.25,1)),'hand.R':((-.215,-.285,.985+buai),(-1,.55,-.35),(.86,-.42,.16),(-.1,.35,1)),'curl.L':(.25,.36,.40,.44,.48),'curl.R':(.25,.34,.38,.42,.46)}
def taruhbayi(H,K,k_=.92,buai=0):
    bpy.context.view_layer.update();mt=H.o.matrix_world@H.pm['spine02']@H.rest['spine02'].inverted();Z=V((.88,-.10,.40)).normalized();F=V((-.08,-.62,.78));F=(F-Z*F.dot(Z)).normalized();Y=-F;X=Y.cross(Z);hd=V((.150,-.250,1.250+buai));e=(K.eyeC[0]+K.eyeC[1])*.5;L=e.z*k_
    from mathutils import Matrix
    K.o.rotation_mode='QUATERNION';R3=Matrix((X,Y,Z)).transposed().to_4x4();K.o.matrix_world=mt@Matrix.Translation(hd-Z*L)@R3@Matrix.Diagonal((k_,k_,k_,1))
def perban(h):   # perban putih di tangan & lengan bawah
    me=h.body.data;at=me.attributes.new('pbn','FLOAT','POINT');g={q.index:q.name for q in h.body.vertex_groups}
    for i,v in enumerate(me.vertices):
        w=0
        for q in v.groups:
            n=g[q.group]
            if n.startswith('wrist') or (n.startswith('finger') and n[8]=='1' or n.startswith('finger') and n[8]=='2'):w+=q.weight
            elif n.startswith('lowerarm01'):s_=n[-2:];a=h.H['lowerarm01'+s_];b=h.H['wrist'+s_];w+=q.weight*(((v.co-a).dot(b-a)/(b-a).length_squared)>.45)
        at.data[i].value=min(1,w)
    m=me.materials[0];N=m.node_tree.nodes;L=m.node_tree.links;B=bsdf(m);src=B.inputs['Base Color'].links[0].from_socket;A=N.new('ShaderNodeAttribute');A.attribute_name='pbn';tc=N.new('ShaderNodeTexCoord');wv=N.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=26;wv.inputs['Distortion'].default_value=2.5;L.new(tc.outputs['Object'],wv.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.0;r.inputs[2].default_value=.25;r.inputs[3].default_value=.45;L.new(wv.outputs[1],r.inputs[0]);cb=N.new('ShaderNodeVectorMath');cb.operation='SCALE';cb.inputs[0].default_value=(.88,.86,.80);L.new(r.outputs[0],cb.inputs['Scale']);st=N.new('ShaderNodeMath');st.operation='GREATER_THAN';L.new(A.outputs['Fac'],st.inputs[0]);st.inputs[1].default_value=.5;x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(st.outputs[0],x.inputs[0]);L.new(src,x.inputs[6]);L.new(cb.outputs[0],x.inputs[7]);L.new(x.outputs[2],B.inputs['Base Color'])
