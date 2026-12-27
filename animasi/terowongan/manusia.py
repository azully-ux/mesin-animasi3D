"""Manusia dari mesh dasar MakeHuman (CC0) + baju prosedural + rig sederhana dengan IK analitik."""
import bpy, json, math, numpy as np, os
from mathutils import Vector as V, Matrix as M, Euler
D=os.environ.get('MH','/home/user/makehumancommunity/makehuman/makehuman/data')
_c={}
def base():
    if _c: return _c
    v=[];vt=[];F={};g=None
    for l in open(D+'/3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': v.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': vt.append([float(x) for x in p[1:3]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f': F.setdefault(g,[]).append([[int(y or 0)-1 for y in x.split('/')[:2]] for x in p[1:]])
    _c.update(v=np.array(v),vt=np.array(vt),F=F,sk=json.load(open(D+'/rigs/default.mhskel')),w=json.load(open(D+'/rigs/default_weights.mhw'))['weights'])
    ev=[];et=[];ef=[]
    for l in open(D+'/eyes/high-poly/high-poly.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': ev.append(1)
        elif p[0]=='vt': et.append([float(x) for x in p[1:3]])
        elif p[0]=='f': ef.append([[int(y)-1 for y in x.split('/')[:2]] for x in p[1:]])
    fit=[];on=False;sc={}
    for l in open(D+'/eyes/high-poly/high-poly.mhclo'):
        p=l.split()
        if p and p[0] in('x_scale','y_scale','z_scale'): sc[p[0][0]]=(int(p[1]),int(p[2]),float(p[3]))
        if on and len(p)==9: fit.append([int(p[0]),int(p[1]),int(p[2])]+[float(x) for x in p[3:]])
        if p and p[0]=='verts': on=True
    _c.update(et=np.array(et),ef=ef,fit=np.array(fit),esc=sc); return _c
_t={}
def target(n):
    if n not in _t:
        a=np.array([[float(x) for x in l.split()] for l in open(f'{D}/targets/{n}.target') if l.strip() and l[0]!='#']).reshape(-1,4);_t[n]=(a[:,0].astype(int),a[:,1:])
    return _t[n]
cvt=lambda a:np.stack([a[:,0],-a[:,2],a[:,1]],1)*.1
KEEP=['root','spine05','spine04','spine03','spine02','spine01','neck01','neck02','neck03','head','jaw']+[b+s for s in('.L','.R') for b in['clavicle','upperarm01','lowerarm01','wrist','upperleg01','lowerleg01','foot','eye','orbicularis03','orbicularis04']+[f'finger{i}-{j}' for i in range(1,6) for j in(1,2,3)]]

def mat(name,color,rough=.6,sss=0,noise=0,scale=40,bump=0,bscale=60,sheen=0,metal=0,coat=0,trans=0,emit=0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=next(n for n in N if n.type=='BSDF_PRINCIPLED')
    c=(*color,1);b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if sss: b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.012
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if coat: b.inputs['Coat Weight'].default_value=coat
    if trans: b.inputs['Transmission Weight'].default_value=trans
    if emit: b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=emit
    if noise or bump: tc=N.new('ShaderNodeTexCoord')
    if noise:
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],n.inputs['Vector'])
        r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=1-noise;r.inputs['To Max'].default_value=1+noise;L.new(n.outputs[0],r.inputs[0])
        x=N.new('ShaderNodeVectorMath');x.operation='SCALE';x.inputs[0].default_value=color;L.new(r.outputs[0],x.inputs['Scale']);L.new(x.outputs[0],b.inputs['Base Color'])
    if bump:
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bscale;n.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],n.inputs['Vector'])
        q=N.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.01;L.new(n.outputs[0],q.inputs['Height']);L.new(q.outputs[0],b.inputs['Normal'])
    return m
def basis(d,h):
    z=d.normalized();x=(h-z*h.dot(z)).normalized();return M((x,z.cross(x),z)).transposed()

class Human:
    def __init__(s,name,female=False,age='young',weight=0.,shape=None,skin=(.42,.205,.11),shirt=(.05,.17,.34),pants=(.16,.15,.13),hair='pendek',hairc=(.012,.009,.008),long=False,sleeve=.62,detail=1,extra=(),scale=1.,tipis=False):
        s.tipis=tipis
        B=base();sx='female' if female else 'male';v=B['v'].copy()
        T=[(f'macrodetails/asian-{sx}-{age}',1.),(f'macrodetails/universal-{sx}-{age}-averagemuscle-averageweight',1-abs(weight))]
        if weight: T.append((f"macrodetails/universal-{sx}-{age}-averagemuscle-{'max' if weight>0 else 'min'}weight",abs(weight)))
        for n,w in T+list(extra):
            if os.path.exists(f'{D}/targets/{n}.target'): i,d=target(n);v[i]+=d*w
            else: print('target hilang',n)
        s.name=name;s.v=v;J=B['sk']['joints'];bones=B['sk']['bones'];jp={k:v[i].mean(0) for k,i in J.items()}
        foot=v[[i for f in B['F']['body'] for i,_ in f]][:,1].min();P=cvt(v-[0,foot,0])*scale
        jp={k:V(cvt((q-[0,foot,0])[None])[0]*scale) for k,q in jp.items()}
        # --- rangka ---
        arm=bpy.data.armatures.new(name);s.o=bpy.data.objects.new(name,arm);bpy.context.collection.objects.link(s.o);bpy.context.view_layer.objects.active=s.o;bpy.ops.object.mode_set(mode='EDIT')
        def anc(b):
            while b and b not in KEEP: b=bones[b]['parent']
            return b or 'root'
        end={'upperarm01':'lowerarm01','lowerarm01':'wrist','upperleg01':'lowerleg01','lowerleg01':'foot'}
        for b in KEEP:
            e=arm.edit_bones.new(b);e.head=jp[bones[b]['head']];k=b[:-2]
            e.tail=jp[bones[end[k]+b[-2:]]['head']] if k in end else jp[bones[b]['tail']]
            if (e.tail-e.head).length<.004: e.tail=e.head+V((0,-.02,0))
        for b in KEEP:
            p=bones[b]['parent'] and anc(bones[b]['parent'])
            if b!='root': arm.edit_bones[b].parent=arm.edit_bones[p]
        bpy.ops.object.mode_set(mode='OBJECT')
        s.rest={b.name:b.matrix_local.copy() for b in arm.bones};s.par={b.name:b.parent.name if b.parent else None for b in arm.bones}
        s.H={b.name:b.head_local.copy() for b in arm.bones};s.TL={b.name:b.tail_local.copy() for b in arm.bones};s.order=[b.name for b in arm.bones]
        W={b:np.zeros(len(P)) for b in KEEP}
        for b,l in B['w'].items():
            a=np.array(l);W[anc(b)][a[:,0].astype(int)]+=a[:,1]
        tot=sum(W.values());tot[tot==0]=1
        for b in W: W[b]/=tot
        s.P=P;s.W=W;s.dt=detail
        # --- bagian tubuh ---
        body=B['F']['body'];z=P[:,2];mx=V;hip=s.H['upperleg01.L'].z;ut=lambda a,b,q:((q-np.array(s.H[a]))@np.array(s.H[b]-s.H[a]))/(s.H[b]-s.H[a]).length_squared
        armw=sum(W[b+q] for q in('.L','.R') for b in('upperarm01','lowerarm01','wrist'))+sum(W[b] for b in W if b.startswith('finger'));legw=sum(W[b+q] for q in('.L','.R') for b in('upperleg01','lowerleg01','foot'))
        side=lambda q:'.L' if q else '.R'
        ua=np.where(P[:,0]>0,ut('upperarm01.L','lowerarm01.L',P),ut('upperarm01.R','lowerarm01.R',P));la=np.where(P[:,0]>0,ut('lowerarm01.L','wrist.L',P),ut('lowerarm01.R','wrist.R',P))
        nk=s.H['neck01'].z;slv=(la<getattr(s,'lgn',.93)) if long else (ua<sleeve)
        shirtv=((armw<.5)|slv)&(z>hip-.03)&(W['head']<.3)&(z<nk+.012)
        lp=z>s.H['foot.L'].z+.02 if long else z>s.H['lowerleg01.L'].z+.03
        pantv=lp&(z<hip+.13)&(armw<.3)
        TG=B['F']['helper-tights']
        cov=lambda m,f:all(m[i] for i,_ in f)
        s.cov=((armw<.5)|((la<getattr(s,'cv',.9)) if long else (ua<sleeve-.13)))&(z>hip)&(z<nk-.055)&(W['head']<.3)|((z<hip+.1)&(armw<.3)&(z>(s.H['foot.L'].z+.05 if long else s.H['lowerleg01.L'].z+.08)))
        fb=[f for f in body if not cov(s.cov,f)]
        if hair not in('pendek',None):   # bagian kepala yang tertutup hijab dibuang supaya tidak tembus
            hw=W['head']+W['neck01']+W['neck02']+W['neck03'];ys=P[W['head']>.5][:,1];ym=ys.min()+.40*(ys.max()-ys.min());hid=(P[:,1]>ym)&(z>nk-.25)&(np.abs(P[:,0])<.21)|(hw>.5)&(z>s.H['eye.L'].z+.075)|((z<s.H['eye.L'].z-.118)&(z>nk-.25)&(np.abs(P[:,0])<.21));hid=hid|((hw>.5)&(z>s.H['eye.L'].z-.02)&((P[:,0]/.058)**2+((z-s.H['eye.L'].z+.0215)/.0765)**2>getattr(s,'elips',99.)));fb=[f for f in fb if not cov(hid,f)]
        sk=mat(name+'_kulit',skin,.48,.12,.07,18,.12,420);s.body=s.mesh('tubuh',P,fb,sk,sub=detail)
        s.lips(sk,skin)
        s.shirt=s.cloth('baju',TG,shirtv,mat(name+'_baju',shirt,.85,noise=.06,scale=9,bump=.25,bscale=14,sheen=.25),.0155,lambda p:.012*np.clip((nk-.2-p[:,2])/.35,0,1))
        s.pants=s.cloth('celana',TG,pantv,mat(name+'_celana',pants,.9,noise=.08,scale=12,bump=.3,bscale=16,sheen=.2),.009,lambda p:.02*np.clip((hip-p[:,2])/.3,0,1))
        # mata & bulu mata
        E=B['fit'];ix=E[:,:3].astype(int);sc=[abs(v[a][k]-v[b][k])/d for k,(a,b,d) in enumerate((B['esc'][q] for q in'xyz'))]
        q=(v[ix]*E[:,3:6,None]).sum(1)+E[:,6:]*np.array(sc);q=cvt(q-[0,foot,0])*scale
        em=bpy.data.materials.get('mata')
        if not em:
            em=mat('mata',(1,1,1),.08,coat=.6);t=em.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(D+'/eyes/materials/brown_eye.png')
            bb=next(n for n in em.node_tree.nodes if n.type=='BSDF_PRINCIPLED');em.node_tree.links.new(t.outputs[0],bb.inputs['Base Color'])
            em.node_tree.links.new(t.outputs[1],bb.inputs['Alpha'])
        ew={b:np.zeros(len(q)) for b in('eye.L','eye.R')};ew['eye.L'][q[:,0]>0]=1;ew['eye.R'][q[:,0]<=0]=1
        s.mesh('mata',q,B['ef'],em,W=ew,uv=B['et'],sub=0)
        lash=mat('bulumata',(.01,.008,.008),.7)
        s.mesh('bulu',P,[f for g in B['F'] if 'eyelash' in g for f in B['F'][g]],lash,sub=0)
        s.mesh('gigi',P,B['F']['helper-upper-teeth']+B['F']['helper-lower-teeth'],mat('gigi',(.8,.77,.68),.25),sub=0)
        s.mesh('lidah',P,B['F']['helper-tongue'],mat('lidah',(.5,.12,.12),.4),sub=0)
        s.face_info(B);s.brows(mat(name+'_alis',hairc,.8))
        if hair=='pendek': s.hair(body,mat(name+'_rambut',hairc,.42,noise=.3,scale=70,bump=.9,bscale=90))
        elif hair: s.hijab(body,mat(name+'_hijab',hair,.85,bump=.2,bscale=12,sheen=.3))
        s.pose({})
    def mesh(s,n,P,F,m,W=None,uv=None,sub=1,solid=0,smooth_mod=False):
        W=W or s.W;used=sorted({i for f in F for i,_ in f});mp={o:k for k,o in enumerate(used)}
        me=bpy.data.meshes.new(s.name+n);me.from_pydata([tuple(P[i]) for i in used],[],[[mp[i] for i,_ in f] for f in F]);me.materials.append(m)
        if uv is None: uv=base()['vt']
        if len(F) and F[0][0][1]>=0:
            u=me.uv_layers.new().data;k=0
            for f in F:
                for _,t in f: u[k].uv=uv[t];k+=1
        me.shade_smooth();o=bpy.data.objects.new(s.name+n,me);bpy.context.collection.objects.link(o);o.parent=s.o
        for b,w in W.items():
            idx=[k for k,i in enumerate(used) if w[i]>.001]
            if idx:
                g=o.vertex_groups.new(name=b)
                for k in idx: g.add([k],float(w[used[k]]),'REPLACE')
        a=o.modifiers.new('A','ARMATURE');a.object=s.o;a.use_deform_preserve_volume=n in('baju','celana')
        if smooth_mod: c=o.modifiers.new('C','CORRECTIVE_SMOOTH');c.iterations=8;c.factor=.5
        if solid: d=o.modifiers.new('S','SOLIDIFY');d.thickness=solid;d.offset=0
        if sub: d=o.modifiers.new('D','SUBSURF');d.levels=d.render_levels=sub
        return o
    def cloth(s,n,TG,mask,m,off,extra):
        F=[f for f in TG if all(mask[i] for i,_ in f)];P=s.P.copy();us=sorted({i for f in F for i,_ in f});nb={i:set() for i in us}
        for f in F:
            for k in range(4): a,b=f[k][0],f[(k+1)%4][0];nb[a].add(b);nb[b].add(a)
        for _ in range(6):
            Q=P.copy()
            for i in us: Q[i]=P[i]*.5+P[list(nb[i])].mean(0)*.5
            P=Q
        nr=np.zeros_like(P)
        for f in F:
            a,b,c,d=[P[x[0]] for x in f];k=np.cross(c-a,d-b)
            for i,_ in f: nr[i]+=k
        nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
        P=P+nr*(off+extra(P))[:,None]
        return s.mesh(n,P,F,m,sub=s.dt,solid=.005,smooth_mod=True)
    def face_info(s,B):
        g=lambda n:s.P[sorted({i for f in B['F'][n] for i,_ in f})]
        s.eyeC=[V(g('helper-l-eye').mean(0)),V(g('helper-r-eye').mean(0))];s.eyeR=(g('helper-l-eye').max(0)-g('helper-l-eye').min(0)).max()/2
        hd=s.P[sorted({i for f in B['F']['body'] for i,_ in f if s.W['head'][i]>.5})];s.top=hd[:,2].max();s.headP=hd
    def lips(s,m,skin):
        J=base()['sk']['bones'];w=base()['w'];me=s.body.data;a=me.color_attributes.new('bibir','FLOAT_COLOR','POINT');used=sorted({i for f in [1] for i in []})
        L=np.zeros(len(s.P))
        for b in('oris01','oris02','oris03.L','oris03.R','oris05','oris06','oris07.L','oris07.R'):
            if b in w: q=np.array(w[b]);L[q[:,0].astype(int)]+=q[:,1]
        s.L=L;co=np.array([v.co for v in me.vertices]);
        from mathutils.kdtree import KDTree
        kd=KDTree(len(s.P));[kd.insert(V(p),i) for i,p in enumerate(s.P[:13380])];kd.balance()
        for k,p in enumerate(co): a.data[k].color=(min(1,L[kd.find(V(p))[1]]*1.0),0,0,1)
        # bentuk senyum: sudut bibir ditarik ke samping-atas, pipi sedikit naik
        lp=s.P[:13380][L[:13380]>.6];s.sm=None
        if len(lp):
            mc=lp.mean(0);hw=np.abs(lp[:,0]).max();s.body.shape_key_add(name='B');s.sm=s.body.shape_key_add(name='senyum')
            for k,p in enumerate(co):
                if p[1]>mc[1]+.06 or abs(p[2]-mc[2])>.07:continue
                sg=1 if p[0]>0 else -1;d2=((abs(p[0])-hw*.95)**2+(p[2]-mc[2])**2+((p[1]-mc[1])*.6)**2);w1=math.exp(-d2/(2*.011**2));ck=math.exp(-(((abs(p[0])-hw*1.35)/.016)**2+((p[2]-mc[2]-.026)/.016)**2)/2)
                s.sm.data[k].co=V(p)+V((sg*.0075*w1,.003*w1-.003*ck,.0085*w1+.004*ck))
        N=m.node_tree.nodes;K=m.node_tree.links;b=next(n for n in N if n.type=='BSDF_PRINCIPLED');src=b.inputs['Base Color'].links[0].from_socket
        at=N.new('ShaderNodeAttribute');at.attribute_name='bibir';se=N.new('ShaderNodeSeparateColor');K.new(at.outputs[0],se.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.55;mr.inputs['From Max'].default_value=1.;K.new(se.outputs[0],mr.inputs[0])
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA';K.new(mr.outputs[0],mx.inputs[0]);K.new(src,mx.inputs[6]);mx.inputs[7].default_value=(skin[0]*.9,skin[1]*.55,skin[2]*.6,1);K.new(mx.outputs[2],b.inputs['Base Color'])
    def headobj(s,n,verts,faces,m,sub=1):
        me=bpy.data.meshes.new(s.name+n);me.from_pydata([tuple(x) for x in verts],[],faces);me.materials.append(m);me.shade_smooth();o=bpy.data.objects.new(s.name+n,me);bpy.context.collection.objects.link(o)
        o.parent=s.o;g=o.vertex_groups.new(name='head');g.add(list(range(len(verts))),1,'REPLACE');a=o.modifiers.new('A','ARMATURE');a.object=s.o
        if sub: d=o.modifiers.new('D','SUBSURF');d.levels=d.render_levels=sub
        return o
    def brows(s,m):
        from mathutils.bvhtree import BVHTree
        t=BVHTree.FromPolygons([tuple(p) for p in s.P],[[i for i,_ in f] for f in base()['F']['body']]);s.bv=t;s.br=[]
        for k,(c,sg) in enumerate(zip(s.eyeC,(1,-1))):
            vs=[];fs=[];N=9
            for i in range(N):
                u=i/(N-1);x=c.x+sg*(-.021+.047*u);z=c.z+.0235+.0055*math.sin(u*2.6)-.004*u*u;h=.0042*(1-u**2.2)*(.75+.25*min(1,u*5))+.0006
                for q in(-1,1):
                    r=t.ray_cast(V((x,-.5,z+q*h)),V((0,1,0)))[0];r=r or V((x,c.y,z));vs+=[r+V((0,-.0032,0)),r+V((0,.003,0))]
                if i:
                    a=4*i-4;b=4*i;fs+=[(a,b,b+2,a+2),(a+1,a+3,b+3,b+1),(a,a+1,b+1,b),(a+2,b+2,b+3,a+3)]
            o=s.headobj(f'alis{k}',vs,fs,m,1);o.shape_key_add(name='B');kk=o.shape_key_add(name='cemas');k2=o.shape_key_add(name='naik')
            for i in range(N):
                u=i/(N-1)
                for j in range(4): kk.data[4*i+j].co.z+=.009*(1-u)-.003*u;kk.data[4*i+j].co.y-=.001;k2.data[4*i+j].co.z+=.008;k2.data[4*i+j].co.y-=.0005
            s.br.append(o)
    def hair(s,body,m):
        e=s.eyeC[0];top=s.top;cy=s.headP[:,1].mean();fy=s.headP[:,1].min();by=s.headP[:,1].max()
        P=s.P;u=(P[:,1]-fy)/(by-fy);line=np.where(u<.42,e.z+.066-.02*np.clip((np.abs(P[:,0])-.045)/.03,0,1),np.where(u<.58,e.z+.012,e.z+.012-.075*np.clip((u-.80)/.18,0,1)))
        ear=(np.abs(P[:,0])>.066)&(P[:,2]<e.z+.028)&(u>.40)&(u<.80)
        ok=(P[:,2]>line)&(s.W['head']>.5)&~ear;F=[f for f in body if all(ok[i] for i,_ in f)];us=sorted({i for f in F for i,_ in f});mp={i:k for k,i in enumerate(us)}
        C=np.array([0,cy,e.z+.02]);cnt={};rng=np.random.default_rng(3)
        for f in F:
            for a in range(4): q=tuple(sorted((f[a][0],f[(a+1)%4][0])));cnt[q]=cnt.get(q,0)+1
        ed={i for q,c in cnt.items() if c==1 for i in q};vs=[]
        for i in us:
            d=P[i]-C;d/=np.linalg.norm(d);t=np.clip((P[i][2]-line[i])/.05,0,1);vs.append(P[i]+d*(.001 if i in ed else (.007+.013*t)*(.28 if s.tipis else 1)))
        s.headobj('rambut',vs,[[mp[i] for i,_ in f] for f in F],m,1)
        # helai: kerucut pipih yang menyapu dari pusar ke depan
        hv=[];hf=[];kr=np.array([.01,cy+.045,top]);sel=[k for k,i in enumerate(us) if i not in ed]
        for n in range(520 if s.dt else 0):
            p=np.array(vs[sel[rng.integers(len(sel))]])+rng.normal(size=3)*.004
            if p[2]<e.z+.035 and p[1]<cy+.06: continue
            nr=p-C;nr/=np.linalg.norm(nr);p=p-nr*.004
            d=p-kr;d-=nr*(d@nr);d/=np.linalg.norm(d)+1e-6;d=d+rng.normal(size=3)*.22+np.array([0,-.25,0]);d-=nr*(d@nr);d/=np.linalg.norm(d);sd=np.cross(d,nr);L=rng.uniform(.026,.046)*(1 if p[2]>e.z+.05 else .55);wd=rng.uniform(.0035,.007);b=len(hv)
            for t,ww in((0,.7),(.35,1),(.7,.7),(1,.05)):
                c=p+d*L*t+nr*(.007*math.sin(t*2.6)-.006*t*t);hv+=[c-sd*wd*ww,c+nr*.0022*ww,c+sd*wd*ww]
            for k in range(3): a=b+3*k;hf+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
        if hv: s.headobj('helai',hv,hf,m,0)
    def peci(s):
        # ukuran & posisi diambil dari penampang kepala setinggi dahi, sedikit condong ke belakang
        z0=s.eyeC[0].z+.056;q=s.headP[(s.headP[:,2]>z0-.012)&(s.headP[:,2]<z0+.02)];y0,y1=q[:,1].min(),q[:,1].max();c=(y0+y1)/2;ry=(y1-y0)/2+.0075;rx=np.abs(q[:,0]).max()+.0075;top=s.top+.012-z0;vs=[];fs=[];N=48
        for r,(k,h,t) in enumerate(((.985,.004,0),(1.,0,0),(1.,.004,0),(.975,top-.004,1),(.955,top,1),(.90,top-.003,1),(.5,top-.006,1),(.01,top-.006,1))):
            for n in range(N):
                a=6.28319*n/N;x=rx*k*math.cos(a);y=ry*k*math.sin(a);vs.append(V((x,c+y,z0+h-.020*(y/ry)*(1-t)-.006*(y/ry)*t)))
            if r:
                for n in range(N):a0=(r-1)*N+n;a1=(r-1)*N+(n+1)%N;fs.append((a0,a1,a1+N,a0+N))
        s.headobj('peci',vs,fs,mat('peci',(.012,.012,.014),.85,sheen=.5),0)
    def hijab(s,body,m):
        e=s.eyeC[0];cy=float(s.headP[:,1].mean());ch=s.H['jaw'].z;vs=[];fs=[];N=40;R=[]
        fw=.058;zt=e.z+.055;zb=e.z-.098;cz=(zt+zb)/2;hh=(zt-zb)/2;y0=float(s.headP[:,1].min())
        rings=9
        for r in range(rings):
            q=r/(rings-1)
            for k in range(N):
                a=2*math.pi*k/N;cx,sz=math.cos(a),math.sin(a)
                o=V((fw*cx,y0+.028+.03*abs(cx)**2+.012*max(0,sz),cz+hh*sz))
                A=min(1,q/.6);x=cx*(fw+(.099-fw)*math.sin(A*1.57));y=y0+.028+.03*abs(cx)**2+(cy+.0-y0)*A;z=cz+sz*(hh+(.125-hh)*math.sin(A*1.57))+.018*A
                p=V((x,y,z)) if q<=.6 else V((x*math.cos((q-.6)/.4*1.55),cy+.0+.122*math.sin((q-.6)/.4*1.55),cz+.018+(z-cz-.018)*math.cos((q-.6)/.4*1.55)))
                vs.append(o if r==0 else p)
                if r: a0=(r-1)*N+k;a1=(r-1)*N+(k+1)%N;fs.append((a0,a1,a1+N,a0+N))
        s.headobj('hijab',vs,fs,m,1)
        nz=s.H['neck01'].z;vs=[];fs=[];top=e.z-.082
        for r in range(8):
            q=r/7;z=top-(top-nz+.17)*q;w=.07+.15*q**1.15;d=.085+.105*q**.9
            for k in range(N):
                a=2*math.pi*k/N;f=1+.03*math.sin(a*7+q*3)*q;zz=z-(.05*q if math.sin(a)<-.2 else 0)+.06*q*abs(math.cos(a))**3
                vs.append(V((w*math.cos(a)*f,cy+.012*(1-q)+.035*q+d*math.sin(a)*f,zz)))
                if r: a0=(r-1)*N+k;a1=(r-1)*N+(k+1)%N;fs.append((a0,a1,a1+N,a0+N))
        o=s.headobj('kerudung',vs,fs,m,1);o.vertex_groups.remove(o.vertex_groups['head']);H=o.vertex_groups.new(name='head');S=o.vertex_groups.new(name='spine01')
        for k in range(len(vs)): q=(k//N)/7;H.add([k],max(0,1-q*2),'REPLACE');S.add([k],min(1,q*2),'REPLACE')
    # ---------- pose ----------
    def pose(s,p):
        """root:(pos,euler) spine:euler neck:euler head:euler jaw lid look:(x,z) cemas naik; hand.L/R:(pos,pole[,arah,telapak]) foot.L/R:(pos,pole[,euler]) curl.L/R"""
        G={};pm={};rp,re=p.get('root',((0,0,0),(0,0,0)));I=M.Identity(3);tr={}
        E=lambda e:Euler(e).to_matrix();sp=p.get('spine',(0,0,0));nk=p.get('neck',(0,0,0));loc={}
        for b in('spine05','spine04','spine03','spine02','spine01'): loc[b]=E([x/5 for x in sp])
        for b in('neck01','neck02','neck03'): loc[b]=E([x/3 for x in nk])
        loc['head']=E(p.get('head',(0,0,0)));loc['jaw']=E((p.get('jaw',0)*.42,0,0))
        lk=p.get('look',(0,0));lid=p.get('lid',0)
        for q in('.L','.R'): loc['eye'+q]=E((-lk[1],0,lk[0]));loc['orbicularis03'+q]=E((lid*.62,0,0));loc['orbicularis04'+q]=E((-lid*.1,0,0))
        for q,sg in(('.L',1),('.R',-1)): loc['clavicle'+q]=E((0,-sg*p.get('bahu',0),0))
        for b in s.order:
            q=b[-2:];k=b[:-2];pa=s.par[b]
            if pa is None: G[b]=E(re);head=V(s.H[b])+V(rp)
            else: head=pm[pa]@(s.rest[pa].inverted()@s.H[b]);G[b]=G[pa]@loc.get(b,I)
            ik=None
            if k=='upperarm01' and 'hand'+q in p: ik=(p['hand'+q],'lowerarm01','wrist',V((0,1,-.15)))
            if k=='upperleg01' and 'foot'+q in p: ik=(p['foot'+q],'lowerleg01','foot',V((0,-1,0)))
            if ik:
                (tp,pol,*_),mid,en,hint=ik;tp=V(tp);pol=V(pol);A,B2,C=s.H[b],s.H[mid+q],s.H[en+q];l1,l2=(B2-A).length,(C-B2).length;dv=tp-head;d=min(max(dv.length,abs(l1-l2)+.01),(l1+l2)*.9985);dv.normalize()
                a=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))));side=(pol-dv*pol.dot(dv)).normalized();kn=head+(dv*math.cos(a)+side*math.sin(a))*l1;en_p=head+dv*d
                G[b]=basis(kn-head,side)@basis(B2-A,hint).inverted();tr[mid+q]=basis(en_p-kn,side)@basis(C-B2,hint).inverted()
            if b in tr: G[b]=tr[b]
            if k=='foot' and 'foot'+q in p: t=p['foot'+q];G[b]=E(t[2]) if len(t)>2 else E((0,0,re[2]))
            if k=='wrist':
                h=p.get('hand'+q)
                if h and len(h)>2:
                    r0=(s.H['finger3-1'+q]-s.H['wrist'+q]);pn=r0.cross(s.H['finger5-1'+q]-s.H['finger2-1'+q])*(1 if q=='.L' else -1);pn=pn if pn.dot(V((-1 if q=='.L' else 1,0,-1)))>0 else -pn
                    G[b]=basis(V(h[2]),V(h[3]))@basis(r0,pn).inverted()
            if k.startswith('finger'):
                f=int(k[6]);r0=(s.TL[f'finger3-1{q}']-s.H['wrist'+q]);pn=(s.H['finger3-1'+q]-s.H['wrist'+q]).cross(s.H['finger5-1'+q]-s.H['finger2-1'+q]);pn=pn if pn.dot(V((-1 if q=='.L' else 1,0,-1)))>0 else -pn
                c=p.get('curl'+q,.25);c=c[f-1] if isinstance(c,(tuple,list)) else c*(.45 if f==1 else 1);d=(s.TL[b]-s.H[b]);G[b]=G[pa]@M.Rotation(c*1.35,3,d.cross(pn).normalized())
            R=G[b].to_4x4()@s.rest[b].to_3x3().to_4x4();pm[b]=M.Translation(head)@R
            par=pm[pa]@s.rest[pa].inverted()@s.rest[b] if pa else s.rest[b];s.o.pose.bones[b].matrix_basis=par.inverted()@pm[b]
        for o in s.br: o.data.shape_keys.key_blocks['cemas'].value=p.get('cemas',0);o.data.shape_keys.key_blocks['naik'].value=p.get('naik',0)
        if s.sm:s.sm.value=p.get('senyum',0)
        s.pm=pm
