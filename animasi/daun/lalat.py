"""Lalat raksasa: kepala ke -Y, telapak kaki z=0. Semua ukuran dikali s"""
def _kl(nm,c1,c2,garis=0):   # kulit mengilap berubah warna menurut sudut pandang
    m=mat(nm,c1,.26,metal=.45,coat=.8);N,L=node(m);B=bsdf(m);w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.45;x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(w.outputs['Facing'],x.inputs[0]);x.inputs[6].default_value=(*c1,1);x.inputs[7].default_value=(*c2,1);s=x.outputs[2];tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.3;n.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],n.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.22;b.inputs['Distance'].default_value=.6;L.new(n.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B.inputs['Normal'])
    if garis:
        a=N.new('ShaderNodeAttribute');a.attribute_name='grs';y=N.new('ShaderNodeMix');y.data_type='RGBA';L.new(a.outputs['Fac'],y.inputs[0]);L.new(s,y.inputs[6]);y.inputs[7].default_value=(.035,.05,.07,1);s=y.outputs[2]
    L.new(s,B.inputs['Base Color']);return m
class Lalat:
    def __init__(s,sk=1.,par=None,bulu_=1,kota=0):
        s.e=emp();s.e.parent=par;s.e.scale=(sk,)*3;s.sk=sk;s.bd=emp();s.bd.parent=s.e;B=s.bd;s.ka=[];s.r=random.Random(7)
        hj=_kl('llh',(.02,.50,.36),(.42,.75,.10),1);pr=_kl('llp',(.03,.42,.50),(.62,.20,.60),1);ht=mat('llk',(.045,.045,.055),.42,coat=.3);kr=_kl('llw',(.10,.56,.40),(.70,.72,.20));s.ht=ht;s.kr=kr
        def badan(n,c,r,m,gf,f=lambda u,a:1):
            vs=[];fs=[];N_,J=56,34;g=[]
            for j in range(J+1):
                t=pi*j/J
                for i in range(N_):
                    a=2*pi*i/N_;k=f(j/J,a);p=V((r[0]*sn(t)*cs(a)*k,-r[1]*cs(t),r[2]*sn(t)*sn(a)*k));vs.append(p);g.append(gf(j/J,a,p))
                if j:fs+=[((j-1)*N_+i,(j-1)*N_+(i+1)%N_,j*N_+(i+1)%N_,j*N_+i) for i in range(N_)]
            o=ob(n,vs,fs,m,B);o.location=c;at=o.data.attributes.new('grs','FLOAT','POINT');[setattr(at.data[i],'value',q) for i,q in enumerate(g)];return o
        smt=lambda q,w:max(0,min(1,.5+q/w))
        s.dada=badan('dada',(0,0,22),(17,21,15),hj,lambda u,a,p:max(smt(1.5-abs(abs(p.x)-5.2),1.2),smt(1.1-abs(p.x)*1.2,1))*(p.z>0)*smt(16-abs(p.y),4)*.85)
        s.perut=badan('perut',(0,41,20),(19.5,33,15.5),pr,lambda u,a,p:max(smt(1.7-abs((p.y+33)%13.2-1.2),1.2),.0),lambda u,a:1+.035*abs(sn(u*5*pi))-.02)
        s.leher=emp((0,-17,20));s.leher.parent=B;K=s.leher;hd=ob('kpl',*ell((0,-10,0),(14.5,10.5,12.5),48,30),hj,K);at=hd.data.attributes.new('grs','FLOAT','POINT')
        # mata majemuk + "anak mata" gelap supaya bisa berekspresi
        s.mt=[];s.kel=[]
        for sg in(-1,1):
            m=mat('mtl%d'%sg,(.80,.03,.02),.16,coat=1.);N,L=node(m);tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=1.35;L.new(tc.outputs['Object'],v.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.35;b.invert=True;L.new(v.outputs['Distance'],b.inputs['Height']);L.new(b.outputs[0],bsdf(m).inputs['Normal'])
            nv=N.new('ShaderNodeVectorMath');nv.operation='NORMALIZE';L.new(tc.outputs['Object'],nv.inputs[0]);d=N.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L.new(nv.outputs[0],d.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.80;mr.inputs[2].default_value=.83;L.new(d.outputs['Value'],mr.inputs[0]);w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.35;x0=N.new('ShaderNodeMix');x0.data_type='RGBA';L.new(w.outputs['Facing'],x0.inputs[0]);x0.inputs[6].default_value=(.95,.07,.03,1);x0.inputs[7].default_value=(.42,.0,.10,1);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(mr.outputs[0],x.inputs[0]);L.new(x0.outputs[2],x.inputs[6]);x.inputs[7].default_value=(.012,.004,.006,1);L.new(x.outputs[2],bsdf(m).inputs['Base Color'])
            q=emp((sg*9.2,-14.5,3.6));q.parent=K;o=ob('mata_l',*ell((0,0,0),(8.4,7.6,9.6),48,32),m,q);kp=[ob('kil',*ell((0,0,0),(rr,rr,rr),16,10),mat('kilm',(1,1,1),.3,emit=2.2),q) for rr in(1.25,.62)];s.mt.append((o,d,mr,kp,sg))
            for at_ in(1,-1):   # kelopak atas & bawah
                vs=[];fs=[]
                for j in range(13):
                    t=pi/2*j/12
                    for i in range(33):a=pi*i/32;vs.append(V((8.95*cs(a),-8.15*sn(a)*sn(t) if 0 else -8.15*sn(a)*cs(t),at_*10.15*sn(a)*sn(t))))
                    if j:fs+=[((j-1)*33+i,(j-1)*33+i+1,j*33+i+1,j*33+i) for i in range(32)]
                k=ob('kelopak',vs,fs,kr,q);dd=k.modifiers.new('T','SOLIDIFY');dd.thickness=.5;dd.offset=1;s.kel.append((k,at_,sg))
        for sg in(-1,1):   # antena
            a=emp((sg*2.4,-20.2,4));a.parent=K;ob('ant',*ell((0,-.9,-1.6),(1.3,1.2,2.8),14,10),mat('llant',(.95,.55,.10),.4),a);c=cyl('ant2',(sg*1.2,-3.2,.4),.22,6,ht,.05,rot=(1.0,0,sg*.5),bev=0,N=8,par=a);s.ka.append((a,sg))
        # belalai
        s.bl=emp((0,-15.5,-9.5));s.bl.parent=K;a=Rakit();mb=mat('llbl',(.42,.20,.12),.4,coat=.4);a.putar((0,0,0),[(3.4,2),(3.0,-1),(2.2,-4),(1.9,-8),(1.7,-10)],mb,24);[a.putar((0,0,-2-2.2*i),[(2.75-.28*i,-.4),(3.0-.28*i,0),(2.75-.28*i,.4)],ht,22) for i in range(4)];a.jadi('blalai',s.bl);s.bu=emp((0,0,-10));s.bu.parent=s.bl;a=Rakit();a.putar((0,0,0),[(1.7,.4),(3.0,-.8),(3.7,-2.0),(3.4,-2.7),(1,-2.5)],mat('llbu',(.95,.42,.36),.5),26);a.jadi('bubur',s.bu)
        # bulu kasar
        if bulu_:
            a=Rakit();r=s.r
            for c,rr,n,g in(((0,0,22),(17,21,15),90,0),((0,41,20),(19.5,33,15.5),110,0)):
                for i in range(n):
                    d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.7)-.0)).normalized();p=V((c[0]+rr[0]*d.x,c[1]+rr[1]*d.y,c[2]+rr[2]*d.z))
                    if d.z>.45 and (kota or i%2):continue
                    nn=V((d.x/rr[0],d.y/rr[1],d.z/rr[2])).normalized();q=(nn+V((0,.55,0))).normalized();h=r.uniform(3,6.5);a.tabung(p+q*h*.45,.20,h,ht,.02,6,tuple(q.to_track_quat('Z','Y').to_euler()))
            a.jadi('bulul',B);a=Rakit()
            for i in range(46):
                t=r.uniform(-1.2,1.2);q=V((sn(t)*.7,-.25,cs(t))).normalized();p=V((sn(t)*6.5,-10+r.uniform(-4,5),12*cs(t*.55)));h=r.uniform(2.5,5);a.tabung(p+q*h*.4,.17,h,ht,.02,6,tuple(q.to_track_quat('Z','Y').to_euler()))
            a.jadi('bulul2',K)
        # sayap
        s.sy=[]
        ms=mat('sayap',(.80,.95,1.),.08,coat=1.);bsdf(ms).inputs['Alpha'].default_value=.34;N,L=node(ms);w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;r_=N.new('ShaderNodeValToRGB');e=r_.color_ramp.elements;e[0].color=(.60,.95,1,1);e[1].color=(1,.55,.95,1);q=e.new(.5);q.color=(1,.95,.55,1);L.new(w.outputs['Facing'],r_.inputs[0]);L.new(r_.outputs[0],bsdf(ms).inputs['Base Color']);s.ms=ms;mu=mat('urat',(.20,.13,.10),.5)
        lw=lambda u:(26*sn(pi*min(1,u*.96+.04)**.72)**.75*(1-.25*u))   # lebar sayap sepanjang u
        LS=78.;tep=lambda u:-lw(u)*.30-3*sn(u*pi);bel=lambda u:lw(u)*.70
        def ttk(u,v):y=tep(u)+(bel(u)-tep(u))*v;return V((LS*u,y,1.6*sn(u*3)*(v-.4)+.5*sn(v*9+u*6)))
        for sg in(-1,1):
            g=emp((sg*12.5,5,33));g.parent=B;vs=[];fs=[]
            for i in range(25):
                for j in range(11):p=ttk(i/24,j/10);vs.append(V((sg*p.x,p.y,p.z)))
                if i:fs+=[((i-1)*11+j,(i-1)*11+j+1,i*11+j+1,i*11+j) for j in range(10)]
            o=ob('sayap',vs,fs,ms,g);o.visible_shadow=False;a=Rakit()
            def urat(L_,r0,r1):
                for k,(p,q) in enumerate(zip(L_,L_[1:])):
                    p,q=V((sg*p.x,p.y,p.z)),V((sg*q.x,q.y,q.z));d=q-p;a.tabung((p+q)/2,r0+(r1-r0)*k/len(L_),d.length*1.05,mu,N=6,rot=tuple(d.to_track_quat('Z','Y').to_euler()))
            for v0,v1,r0 in((0,0,.95),(.10,.22,.55),(.18,.42,.5),(.28,.66,.5),(.36,.92,.45)):urat([ttk(i/16,v0+(v1-v0)*(i/16)**.8) for i in range(17)],r0,.16)
            for u in(.30,.52,.70):urat([ttk(u+.03*sn(k),.02+.80*k/6) for k in range(7)],.32,.25)
            urat([ttk(i/20,1) for i in range(21)],.25,.15);u_=a.jadi('urat',g);gh=[]
            for k in(1,2):   # bayangan kepakan
                h=emp();h.parent=g;q=bpy.data.objects.new('sayaph',o.data);S.collection.objects.link(q);q.parent=h;q.visible_shadow=False;gh.append(h);q.hide_render=True
            s.sy.append((g,sg,gh))
        # kaki: 3 pasang, tiap kaki 3 ruas
        s.kk=[]
        def ruas(r0,r1,m):
            a=Rakit();a.putar((0,0,0),[(r0*.75,0),(r0,.08),(r0*.95,.4),(r1,.94),(r1*.8,1)],m,14);[a.tabung((r0*1.0*cs(k*2.4),r0*1.0*sn(k*2.4),.12+.085*k),.09,.16,ht,.01,5,(sn(k*2.4)*-1.1,cs(k*2.4)*1.1,0)) for k in range(0)];o=a.jadi('kaki',B);return o
        for sg in(-1,1):
            for i,(y,fy,fx) in enumerate(((-10,-30,30),(2,4,38),(12,34,36))):
                bola=ob('pkl',*ell((0,0,0),(3.4,3.4,3.4),16,10),hj,B);bola.data.attributes.new('grs','FLOAT','POINT');P0=V((sg*11,y,12.5));bola.location=P0;s.kk.append(dict(sg=sg,i=i,p0=P0,f0=V((sg*fx,fy,0)),a=ruas(2.7,1.7,kr),b=ruas(1.6,1.0,ht),c=ruas(1.0,.8,ht),f=ob('tpk',*ell((0,0,0),(1.9,2.6,.9),14,8),mat('llant',(.95,.55,.10),.4),B)))
        s.t0=1;s.pose()
    def _seg(s,o,p,q,k=1.):d=q-p;o.location=p;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.scale=(k,k,d.length)
    def kaki(s,F=None,gantung=0,t=0):   # F: {(sg,i):V telapak lokal}
        for k in s.kk:
            sg,i,p=k['sg'],k['i'],k['p0'];f=V((F or {}).get((sg,i),k['f0']))
            if gantung:f=f.lerp(V((sg*(15+3*i),p.y+[-10,3,16][i]+2*sn(t*5+i+sg),-9+2*sn(t*6+i*2))),gantung)
            up_=V((sg*.55,[-.3,0,.3][i],1.25));tl=f+V((-sg*2.0,[-1,0,1][i]*-1.0,7.0 if not gantung else 7.));d=tl-p;L1,L2=22.,25.;dl=min(d.length,L1+L2-.2);dn=d.normalized();c=max(-1,min(1,(L1*L1+dl*dl-L2*L2)/(2*L1*dl)));sd=(up_-dn*up_.dot(dn)).normalized();kn=p+dn*L1*c+sd*L1*math.sqrt(1-c*c);tl=p+dn*dl;s._seg(k['a'],p,kn);s._seg(k['b'],kn,tl);s._seg(k['c'],tl,f);k['f'].location=f+V((0,-1,.5))
    def sayap(s,a,l=0,rz=(0,0),hantu=0):   # a: angkat (kiri,kanan) rad, l: sapuan ke belakang
        a=a if isinstance(a,(tuple,list)) else (a,a);l=l if isinstance(l,(tuple,list)) else (l,l)
        for (g,sg,gh),x,q in zip(s.sy,a,l):
            g.rotation_euler=(0,-sg*x,sg*q)
            for k,h in enumerate(gh):h.children[0].hide_render=not hantu;h.rotation_euler=(0,-sg*(-.42+.84*k)*hantu,0)
    def kepak(s,t,k=1.,f=11.):s.sayap(.15+.75*k*sn(t*2*pi*f*.5+.4),.12,hantu=1)
    def mata(s,look=(0,0),pupil=.8,kelopak=.05,bawah=.0,miring=0,juling=0):   # pupil: cos sudut (kecil=lebar); miring>0 sedih, <0 marah
        for o,d,mr,kp,sg in s.mt:
            v=V((look[0]-sg*(.18+juling),-1,look[1])).normalized();w=V((v.x/8.4,v.y/7.6,v.z/9.6)) if 0 else V((v.x*8.4,v.y*7.6,v.z*9.6)).normalized();d.inputs[1].default_value=w;mr.inputs[1].default_value=pupil;mr.inputs[2].default_value=min(.999,pupil+.02);c=V((v.x*8.4,v.y*7.6,v.z*9.6))
            for k,(dx,dz) in zip(kp,((-.24,.30),(.22,-.24))):a=1-pupil;q=V((v.x+dx*(.5+a*2),v.y,v.z+dz*(.5+a*2))).normalized();k.location=(q.x*8.3,q.y*7.5,q.z*9.5)
        for k,at_,sg in s.kel:q=kelopak if at_>0 else bawah;k.rotation_euler=(1.30*q-1.18 if at_>0 else 1.28-1.30*q,sg*miring*(1 if at_>0 else 0),0)
    def pose(s,t=0,kepala=(0,0,0),naik=0,badan=(0,0,0),belalai=.25,gemetar=0,**k):
        g=gemetar;s.bd.location=(g*sn(t*83),g*.7*cs(t*71),naik+g*.5*sn(t*97));s.bd.rotation_euler=badan;s.leher.rotation_euler=(kepala[0]+g*.05*sn(t*90),kepala[1]+g*.06*sn(t*77),kepala[2]);s.bl.scale=(1,1,.30+belalai);s.bu.scale=(1,1,1/(.30+belalai))
        for a,sg in s.ka:a.rotation_euler=(.15*sn(t*7+sg),0,.2*sn(t*5+sg*2)+g*.3*sn(t*80))
        F={}
        for q in s.kk:F[(q['sg'],q['i'])]=q['f0']-V((0,0,0))
        s.kaki({a:b-V((0,0,naik)) for a,b in F.items()} if not k.get('gantung') else None,k.get('gantung',0),t);s.mata(**k.get('mata',{}))
    def atas(s,x,y):   # titik & normal di punggung (lokal badan)
        r=None
        for c,rr in(((0,0,22),(17,21,15)),((0,41,20),(19.5,33,15.5))):
            q=1-(x/rr[0])**2-((y-c[1])/rr[1])**2
            if q>0:
                z=c[2]+rr[2]*math.sqrt(q)
                if not r or z>r[0].z:r=(V((x,y,z)),V((x/rr[0]**2,(y-c[1])/rr[1]**2,(z-c[2])/rr[2]**2)).normalized())
        return r
    def kota(s,ks=.42,sd=2,orang=30,skip=lambda x,y:False):   # kota kecil di punggung (dada + perut), bukan di sayap
        r=random.Random(sd);L=[];p_=mat('altr',(.96,.82,.60),.85);y=-13.
        while y<66:
            for x in[sg*(5.25+7.*j)*ks for sg in(-1,1) for j in range(5)]:
                q=s.atas(x,y)
                if q and q[1].z>.74 and not 17.5<y<20.5 and not skip(x,y):
                    o=rumah_(r.randrange(8),q[0]-V((0,0,.35)),0,ks*r.uniform(.85,1.1),s.bd);o.rotation_mode='QUATERNION';n=(q[1]+V((0,0,1.2))).normalized();o.rotation_quaternion=n.to_track_quat('Z','Y')@Euler((0,0,(-pi/2 if x>0 else pi/2)+r.uniform(-.1,.1))).to_quaternion();L.append((o,o.scale.x))
            y+=ks*7.2
        a=Rakit();yy=-15.
        while yy<68:
            q=s.atas(0,yy);w=s.atas(0,yy+1.1)
            if q and w:d=w[0]-q[0];a.kotak((q[0]+w[0])/2+V((0,0,.05)),(ks*4.4,d.length*1.05,.35),p_,rx=math.atan2(d.z,d.y))
            yy+=1.
        a.jadi('jalanl',s.bd)
        def tp(i,r):
            while 1:
                y=r.uniform(-14,64);x=r.uniform(-1.4,1.4)*ks/.42 if i%3 else r.uniform(-11,11);q=s.atas(x,y)
                if q and q[1].z>.8 and not skip(x,y):return q[0]+V((0,0,.1))
        s.org=warga_mini(orang,tp,sd,ks*1.25,s.bd);return L
