"""Kepala kartun buatan sendiri: permukaan halus dari gumpalan, kelopak & mulut dipotong di shader, mimik bebas.
Satuan kepala: 1 = setengah lebar kepala. x kanan-kiri, -y depan, z atas."""
from mathutils.bvhtree import BVHTree
def _sx(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.maximum(a,b)+h*h*k*.25
def _ell(d,c,r):   # jarak keluar sinar dari titik asal terhadap elipsoid
    r=np.array(r,float)*np.ones(3);D=d/r;C=np.array(c)/r;A=(D*D).sum(1);B=D@C;q=B*B-A*(C@C-1);return (B+np.sign(q)*np.sqrt(np.abs(q)))/A
MUKA0=dict(R=.125,mx=.395,my=-.70,mz=.05,Re=.300,rahang=(.84,.80,.62),rz=-.36,pipi=.38,px=.47,pz=-.34,dagu=.24,dz=-.76,hid=.125,hz=-.20,mul=-.50,ml=.25,tinggi=1.0,kup=.27,wd=.90,lt=.78,lb=.76)
class Kepala:
    def __init__(s,h,kulit,iris=(.042,.015,.007),rona=.55,bercak=0,**k):
        s.h=h;F=s.F={**MUKA0,**k};R=s.R=F['R']/h.f;s.kulit=kulit;s.c=np.array(h.H['head'])+np.array([0,F.get('oy',-.010),F.get('oz',.70)*F['R']])*1.;s.c[2]=h.H['head'].z+F.get('oz',.62)*R;s.c[1]=h.H['head'].y+F.get('oy',-.16)*R
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=1);o=bpy.context.object;d=np.array([v.co for v in o.data.vertices]);d/=np.linalg.norm(d,axis=1)[:,None];s.P0=s.bentuk(d);me=o.data;fs=[tuple(p.vertices) for p in me.polygons];bpy.data.objects.remove(o)
        m=s.m=mat(h.name+'_muka',kulit,.5);s.o=h.headobj('kepala',s.dunia_(s.P0),fs,m,0);_attrv(s.o,'rst',s.P0);s.bahan(rona,bercak);s.w_=s.bobot()
        s.bv=BVHTree.FromPolygons([V(p) for p in s.dunia_(s.P0)],fs);h.bv=s.bv;h.headP=s.dunia_(s.P0);h.top=h.headP[:,2].max();h.eyeC=[V(s.dunia_(np.array([[sg*F['mx'],F['my'],F['mz']]]))[0]) for sg in(1,-1)];h.eyeR=F['Re']*R
        s.mata(iris);s.mulutdalam();s.kuping()
    def dunia_(s,p):return p*s.R+s.c
    def bentuk(s,d):
        F=s.F;T=F['tinggi'];r=_ell(d,(0,.10,.16*T),(1.0,1.05,.98*T));r=_sx(r,_ell(d,(0,-.14,F['rz']),F['rahang']),.55)
        for g in(1,-1):r=_sx(r,_ell(d,(g*F['px'],-.44,F['pz']),F['pipi']),.32)
        r=_sx(r,_ell(d,(0,-.52,F['dz']),F['dagu']),.30)
        for g in(1,-1):r=_sx(r,_ell(d,(g*F['mx'],F['my'],F['mz']),F['Re']*1.075),.12)
        r=_sx(r,_ell(d,(0,-.99+.03*F.get('hm',0),F['hz']),(F['hid']*1.12,F['hid']*1.15,F['hid'])),.13)
        for g in(1,-1):r=_sx(r,_ell(d,(g*F['hid']*.78,-.93,F['hz']-.025),F['hid']*.62),.06)
        return d*r[:,None]
    def muka(s,x,z):   # titik permukaan di depan pada (x,z) satuan kepala + normal
        p=V(s.dunia_(np.array([[x,-3,z]]))[0]);r=s.bv.ray_cast(p,V((0,1,0)));return (r[0],r[1] if r[1].y<0 else -r[1]) if r[0] else (V(s.dunia_(np.array([[x,0,z]]))[0]),V((0,-1,0)))
    def bobot(s):
        P=s.P0;F=s.F;dp=np.clip(-P[:,1]*2,0,1);g=lambda x,z,a,b:np.exp(-(((np.abs(P[:,0])-x)/a)**2+((P[:,2]-z)/b)**2))*dp;lo=np.clip((F['mul']+.05-P[:,2])/.16,0,1);lo=lo*lo*(3-2*lo)*np.clip((.35-P[:,1])/.7,0,1)
        return dict(rahang=lo,pipi=g(F['px']+.02,F['mul']+.22,.22,.18),sudut=g(F['ml']+.10,F['mul']+.05,.13,.12),bibir=g(0,F['mul'],.20,.13),gem=g(F['px'],F['mul']+.05,.26,.24))
    def bahan(s,pipi,bercak):
        m=s.m;q=s.q=Simpul(m);B=bsdf(m);F=s.F;s.V={}
        def nil(n,v=0.):o=q('ShaderNodeValue',label=n);o.default_value=v;s.V[n]=o;return o
        a=q('ShaderNodeAttribute',attribute_name='rst',out=1);nx=m.node_tree.nodes.new('ShaderNodeSeparateXYZ');q.L.new(a,nx.inputs[0]);x,y,z=nx.outputs;dep=q.mt('LESS_THAN',y,-.15);mt=q.mt;ad=lambda a,b:mt('ADD',a,b);sb=lambda a,b:mt('SUBTRACT',a,b);ml=lambda a,b:mt('MULTIPLY',a,b)
        # mata: lubang di antara dua lengkung
        hole=None;las=None;lip=None
        for g,n in((1,'L'),(-1,'R')):
            U=mt('DIVIDE',ml(sb(x,g*F['mx']),g),F['Re']);W=mt('DIVIDE',sb(z,F['mz']),F['Re']);u2=mt('POWER',mt('DIVIDE',mt('ABSOLUTE',U),F['wd']),2.4);ar=mt('POWER',mt('MAXIMUM',sb(1.,u2),0.),.5)
            t=ad(ad(ml(nil('a'+n,F['lt']),ar),nil('c'+n)),ml(nil('m'+n),U));b=ad(sb(nil('d'+n),ml(nil('b'+n,F['lb']),ar)),ml(nil('n'+n),U));dl=mt('LESS_THAN',mt('ABSOLUTE',U),F['wd']);h_=ml(ml(mt('LESS_THAN',W,t),mt('GREATER_THAN',W,b)),dl);hole=h_ if hole is None else mt('MAXIMUM',hole,h_)
            dt=sb(W,mt('MAXIMUM',t,b));tk=ml(.115,ad(.35,ml(.65,mt('SQRT',mt('MAXIMUM',sb(1.,mt('POWER',mt('DIVIDE',mt('ABSOLUTE',sb(U,.12)),1.12),2.)),0.)))));l=ml(ml(mt('LESS_THAN',dt,tk),mt('GREATER_THAN',dt,-.03)),mt('LESS_THAN',mt('ABSOLUTE',sb(U,.03)),F['wd']*1.02));las=l if las is None else mt('MAXIMUM',las,l)
            fl=q('ShaderNodeMapRange',{0:mt('ABSOLUTE',sb(dt,.30)),1:0.,2:.07,3:.30,4:0.});fl=ml(ml(fl,dl),nil('lip'+n,1.));lip=fl if lip is None else mt('MAXIMUM',lip,fl)
        # mulut
        u=mt('DIVIDE',sb(x,nil('mcx')),nil('mw',F['ml']));u2=mt('MULTIPLY',u,u);ar=mt('POWER',mt('MAXIMUM',sb(1.,mt('POWER',mt('ABSOLUTE',u),nil('mp',2.2))),0.),.62);kv=ad(nil('mz',F['mul']),ml(nil('mk',.08),u2));tp=ad(kv,ml(nil('mt',.012),ar));bt=sb(kv,ml(nil('mb',.012),ar));dl=mt('LESS_THAN',mt('ABSOLUTE',u),1.);mh=ml(ml(mt('LESS_THAN',z,tp),mt('GREATER_THAN',z,bt)),dl);hole=mt('MAXIMUM',hole,mh)
        q.hub(sb(1.,ml(hole,dep)),B.inputs['Alpha'])
        at=q('ShaderNodeAttribute',attribute_name='rona',out=2);P=s.P0;g=lambda x0,z0,a,b:np.exp(-(((np.abs(P[:,0])-x0)/a)**2+((P[:,2]-z0)/b)**2))*(P[:,1]<-.1);_attr(s.o,'rona',np.clip(g(F['px']+.05,F['pz']+.02,.24,.17)+.65*g(0,F['hz'],.15,.11),0,1))
        c=q.campur(ml(at,pipi),s.kulit,(min(1,s.kulit[0]*1.15),s.kulit[1]*.50,s.kulit[2]*.48));no=q('ShaderNodeTexNoise',{'Vector':a,'Scale':3.,'Detail':3.});c=q.campur(q('ShaderNodeMapRange',{0:no,1:.3,2:.7,3:0.,4:.16}),c,tuple(v*.72 for v in s.kulit))
        dt=mt('MINIMUM',mt('ABSOLUTE',sb(z,ad(tp,.0))),mt('ABSOLUTE',sb(z,bt)));bb=ml(ml(q('ShaderNodeMapRange',{0:dt,1:.0,2:.055,3:.62,4:0.}),mt('LESS_THAN',mt('ABSOLUTE',u),1.12)),dep);c=q.campur(bb,c,(s.kulit[0]*.80,s.kulit[1]*.36,s.kulit[2]*.36))
        nh=None
        for g_ in(1,-1):d_=mt('SQRT',ad(mt('POWER',mt('DIVIDE',sb(x,g_*F['hid']*.52),.036),2.),mt('POWER',mt('DIVIDE',sb(z,F['hz']-F['hid']*.80),.020),2.)));n_=q('ShaderNodeMapRange',{0:d_,1:.6,2:1.3,3:.75,4:0.});nh=n_ if nh is None else mt('MAXIMUM',nh,n_)
        c=q.campur(ml(nh,dep),c,tuple(v*.28 for v in s.kulit));c=q.campur(ml(lip,dep),c,tuple(v*.62 for v in s.kulit));c=q.campur(ml(las,dep),c,(.016,.009,.007));s.warnaakhir=c;q.warna(c)
        B.inputs['Roughness'].default_value=.48;B.inputs['Subsurface Weight'].default_value=.20;B.inputs['Subsurface Radius'].default_value=(1,.35,.2);B.inputs['Subsurface Scale'].default_value=.012;B.inputs['Specular IOR Level'].default_value=.35;B.inputs['Sheen Weight'].default_value=.10
    def mata(s,iris):
        h=s.h;matabocil(h,iris);P=s.P0;F=s.F;d=np.minimum(*[np.hypot(P[:,0]-g*F['mx'],P[:,2]-F['mz']) for g in(1,-1)])/F['Re'];k=(d<1.12)&(P[:,1]<0);ix=np.where(k)[0];mp=-np.ones(len(P),int);mp[ix]=np.arange(len(ix));Q=P[ix].copy();Q[:,1]+=.030   # putih mata di celah antara bola mata & kelopak
        h.headobj('putihm',s.dunia_(Q),[tuple(int(mp[i]) for i in f.vertices) for f in s.o.data.polygons if all(k[i] for i in f.vertices)],mat('putihmt',(.74,.72,.70),.4),0)
    def mulutdalam(s):
        h=s.h;F=s.F;p,_n=s.muka(0,F['mul']);p=np.array(p);R=s.R;s.pm=p;A=F['ml']*R
        P=s.P0;v=(P[:,2]-(F['mul']-.13))/.34;u=P[:,0]/.52;s.ri=(u*u+v*v<1)&(P[:,1]<-.2);ix=np.where(s.ri)[0];mp=-np.ones(len(P),int);mp[ix]=np.arange(len(ix));s.rx=ix;s.rd=.045+.42*np.clip(1-u[ix]**2-v[ix]**2,0,1)**.6;fs=[tuple(int(mp[i]) for i in f.vertices) for f in s.o.data.polygons if all(s.ri[i] for i in f.vertices)]
        s.rg=h.headobj('rongga',s.dunia_(P[ix]+np.stack([0*s.rd,s.rd,0*s.rd],1)),fs,mat('rongga',(.13,.010,.016),.7),0)
        vs=[];fs=[];n=20   # gigi atas: lengkung mulus
        for i in range(n+1):
            a=-1.15+2.3*i/n
            for k,(dy,dz) in enumerate(((0,.05),(0,-.085),(.05,-.085),(.05,.05))):vs.append((p[0]+.24*R*sn(a),p[1]+(.19+dy)*R-.09*R*cs(a),dz*R))
            if i:b=4*i;fs+=[(b-4+k,b-4+(k+1)%4,b+(k+1)%4,b+k) for k in range(4)]
        s.gg=h.headobj('gigik',vs,fs,mat('gigik',(.90,.88,.82),.22,coat=.4),1);s.gg0=np.array(vs)
        vs,fs=ell((p[0],p[1]+.20*R,0),(.17*R,.17*R,.075*R),20,12);s.ld=h.headobj('lidahk',vs,fs,mat('lidahk',(.72,.13,.13),.4,coat=.3),0);s.ld0=np.array([tuple(v) for v in vs])
    def kuping(s):
        F=s.F;R=s.R;k=F['kup'];vs=[];fs=[];nu,nv=28,18
        for g in(1,-1):
            b=len(vs);r0=float(s.bentuk(np.array([[g*1.,.04,-.02]])/np.linalg.norm([1,.04,.02]))[0][0])
            for j in range(nv+1):
                t=pi*j/nv
                for i in range(nu):
                    f=2*pi*i/nu;x,y,z=sn(t)*cs(f),sn(t)*sn(f),cs(t);d=math.hypot(y/.62,(z-.05)/.70);dn=max(0,1-d*d)**1.2 if x*g>0 else 0;X=.26*x*(1-1.15*dn);w=.78+.22*z
                    vs.append(tuple(np.array([r0+g*(k*.42)+k*(X+g*.42*y*.9),.10+k*(y*w*.80+.10),-.03+k*z])*R+s.c))
                if j:fs+=[(b+(j-1)*nu+i,b+(j-1)*nu+(i+1)%nu,b+j*nu+(i+1)%nu,b+j*nu+i) for i in range(nu)]
        m=mat(s.h.name+'_kup',tuple(np.array(s.kulit)*np.array([1.02,.90,.88])),.5,.2);s.h.headobj('kuping',vs,fs,m,0)
    def alis(s,col,tb=1.,pj=1.,dz=0.,busur=1.,miring=0.):
        h=s.h
        for o in h.br:bpy.data.objects.remove(o)
        h.br=[];n=14;F=s.F;Re=F['Re'];s.al=[];m=mat(h.name+'_alisk',col,.65)
        def bentuk(sg,nk=0,cm=0,mr=0,pu=0):
            vs=[]
            for i in range(n):
                u=i/(n-1);x=sg*(F['mx']+Re*pj*(-.80+1.75*u));z=F['mz']+Re*(1.42+dz+.26*busur*sn(u*2.7)-.05*u+miring*(u-.5)+.42*nk+cm*(.50*(1-u)-.22*u)+mr*(-.60*(1-u)+.18*u));w=s.R*Re*.17*tb*(sn(pi*min(1,.20+u*.78))**.55)*(1-.40*u);p,nn=s.muka(x,z)
                for k in range(8):a=2*pi*k/8;vs.append(p+V((0,0,1))*w*cs(a)+nn*(s.R*(.022*sn(a)+.012)))
            return vs
        fs=[(8*(i-1)+k,8*(i-1)+(k+1)%8,8*i+(k+1)%8,8*i+k) for i in range(1,n) for k in range(8)]+[tuple(range(8)),tuple(range(8*n-1,8*n-9,-1))]
        for sg in(1,-1):
            o=h.headobj('alisk'+('L' if sg>0 else 'R'),bentuk(sg),fs,m,1);o.shape_key_add(name='B')
            for nm,a in(('naik',(1,0,0)),('cemas',(0,1,0)),('marah',(0,0,1))):
                kb=o.shape_key_add(name=nm);kb.slider_min=-2;kb.slider_max=2
                for q,v in zip(kb.data,bentuk(sg,*a)):q.co=v
            s.al.append(o)
    def pasang(s,p):
        """merem 0..1 (merem.L/R), senang 0..1 (mata lengkung ^^), sipit, belo; senyum -1..1, buka 0..1, lebar 1, o 0..1; naik cemas marah (.L/.R); gembung"""
        F=s.F;g=lambda k,d=0.:p.get(k,d);V_=s.V;sy=g('senyum');bk=g('buka');o_=g('o');gm=g('gembung')
        for n,sg in(('L',1),('R',-1)):
            me=min(1,max(g('merem'),g('merem.'+n)));sg_=min(1,g('senang'));sp=min(1,g('sipit')+.45*max(0,sy-.6)*(1-me));bl=g('belo');cm=g('cemas');mr=g('marah')
            lk=g('look',(0,0))[1]
            top=F['lt']*(1+.20*bl)-.16*mr-.05*cm+.12*min(0,lk)*1.;bot=F['lb']*(1+.10*bl)-1.0*sp;c=0.;d=0.;tp=1-max(me,sg_)
            # tertutup: garis lengkung ke bawah (merem) / ke atas (senang)
            V_['a'+n].default_value=top*tp+(-.30*(me)*(1-sg_)+.42*sg_)*(1-tp);V_['b'+n].default_value=bot*tp+(.30*me*(1-sg_)-.42*sg_)*(1-tp);V_['c'+n].default_value=(-.22*(1-sg_)-.12*sg_)*(1-tp);V_['d'+n].default_value=(-.22*(1-sg_)-.12*sg_)*(1-tp)
            V_['m'+n].default_value=(-.22*cm+.30*mr)*tp;V_['n'+n].default_value=0.;V_['lip'+n].default_value=1-.6*max(me,sg_)
        w=F['ml']*(g('lebar',1.)+.42*max(0,sy)*(1-.4*o_)+.12*max(0,-sy)-.45*o_+.12*bk*max(0,sy));tk=.011+bk*(.055+.05*max(0,-sy)+.05*o_);bw=.011+bk*(.27+.05*max(0,sy)-.02*o_)
        kv=.115*sy*(1+.25*bk);V_['mw'].default_value=w;V_['mk'].default_value=kv;V_['mz'].default_value=F['mul']-.045*max(0,sy)*(1-bk*.6)+.02*max(0,-sy)+.015*bk;V_['mt'].default_value=tk;V_['mb'].default_value=bw;V_['mp'].default_value=2.2+1.2*max(0,sy)*bk;V_['mcx'].default_value=g('mcx')
        W=s.w_;P=s.P0.copy();j=bk*.16;P[:,2]-=W['rahang']*j;P[:,1]+=W['rahang']*j*.25;ck=max(0,sy);sx=np.sign(P[:,0])
        P[:,1]-=W['pipi']*(.060*ck+.02*bk*ck);P[:,2]+=W['pipi']*.075*ck;P[:,0]+=sx*W['pipi']*.045*ck;P[:,1]+=W['sudut']*.035*ck;P[:,1]-=W['bibir']*(.06*o_+.03*max(0,-sy));P[:,1]-=W['gem']*.14*gm;P[:,0]+=sx*W['gem']*.17*gm
        s.o.data.vertices.foreach_set('co',s.dunia_(P).astype(np.float32).ravel());s.o.data.update();Q=P[s.rx].copy();Q[:,1]+=s.rd;s.rg.data.vertices.foreach_set('co',s.dunia_(Q).astype(np.float32).ravel());s.rg.data.update()
        z0=s.pm[2]+(V_['mz'].default_value-F['mul'])*s.R;G=s.gg0.copy();G[:,2]+=z0+(tk-.020)*s.R+(.10*(1-min(1,bk*3))+.06*o_)*s.R;s.gg.data.vertices.foreach_set('co',G.astype(np.float32).ravel());s.gg.data.update()
        G=s.ld0.copy();G[:,2]+=z0-(bw+.0+j*.6-.03)*s.R;s.ld.data.vertices.foreach_set('co',G.astype(np.float32).ravel());s.ld.data.update()
        for o,n in zip(s.al,('L','R')):
            for k in('naik','cemas','marah'):o.data.shape_keys.key_blocks[k].value=g(k)+g(k+'.'+n)
