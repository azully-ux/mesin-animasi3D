"""Gerak bocil: ukuran selalu relatif terhadap badan tokoh"""
import wave as _wv
WKT=json.load(open(RT+'waktu.json'));_VO=json.load(open(RT+'suara_pakai.json')) if os.path.exists(RT+'suara_pakai.json') else {}
W=lambda k:WKT[k]
def mulut(k,t0=None):   # bukaan mulut dari suara asli (atau gelombang sementara)
    t0=WKT[k] if t0 is None else t0;d=WKT['D_'+k]
    if k in _VO:
        f,a,b=_VO[k];w=_wv.open(RT+f if f[0]!='/' else f);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;x=x[int(a*sr):int(b*sr)];h=sr//60;e=np.sqrt(np.array([(x[i:i+2*h]**2).mean() for i in range(0,len(x)-h,h)]));e=np.convolve(e,[.2,.6,.2],'same');e=e/np.percentile(e,90)
        return lambda t:float(min(1.1,e[int((t-t0)*60)]))**.8 if 0<=(t-t0)*60<len(e)-1 else 0.
    return lambda t:abs(sn((t-t0)*13))*.9*(0<t-t0<d)
def kedip(s,t):q=(t+s*1.37)%(2.4+.9*((s*.618)%1));return max(0,1-abs(q-.10)/.075)
hal=lambda s,t,k=.6:nz.noise(V((t*k+s*13.7,s*5.1,s*2.3)))*1.6
def uk(h):   # ukuran penting
    if not hasattr(h,'uk'):
        s=h.H['upperarm01.L'];L=(h.H['lowerarm01.L']-s).length+(h.H['wrist.L']-h.H['lowerarm01.L']).length;hz=h.H['upperleg01.L'].z;fz=h.H['foot.L'].z;h.uk=dict(s=s,L=L,hz=hz,fz=fz,T=hz-fz,hx=h.H['upperleg01.L'].x,k=h.K.c,R=h.K.R)
    return h.uk
def tgn(h,q,x,y,z,pole=None,arah=None,tlp=None):   # tangan relatif bahu, satuan panjang lengan; x ke luar
    u=uk(h);g=1 if q=='.L' else -1;p=(g*(u['s'].x+x*u['L']),u['s'].y+y*u['L'],u['s'].z+z*u['L']);r=[p,pole or (g*.7,.8,-.3)];m=lambda v:(v[0]*g,v[1],v[2])
    if pole:r[1]=m(pole)
    if arah:r+=[m(arah),m(tlp)]
    return tuple(r)
SAN=lambda h,t,s=0:{'hand.L':tgn(h,'.L',.28,-.10+.03*hal(s,t),-.88),'hand.R':tgn(h,'.R',.28,-.10+.03*hal(s+1,t),-.88),'curl.L':.4,'curl.R':.4}
def pos(h,**k):   # berdiri bernapas
    u=uk(h);p={'foot.L':((u['hx']+.02,-.005,u['fz']),(.2,-1,0),(0,0,.2)),'foot.R':((-u['hx']-.02,.005,u['fz']),(-.2,-1,0),(0,0,-.2))};p.update(SAN(h,0));p.update(k);h.pose(p)
def lari(h,w,laju=1.,**k):   # lari kartun: lutut naik, badan memantul, tangan memompa
    u=uk(h);q=u['T']/.80;s=sn(w);p=dict(root=((0,0,-.05*q+.085*q*abs(sn(w+.55))),(.20,0,.09*s)),spine=(.10,0,-.24*s),neck=(-.10,0,.08*s),head=(-.12,.05*s,.05*s))
    def kaki(f):
        a=(f/(2*pi))%1
        if a<.36:v=a/.36;return -.36+.80*v,.05*max(0,v-.7)/.3,(.75*max(0,(v-.55)/.45),0,0)
        v=(a-.36)/.64;y=.44+.16*sn(pi*min(1,v*1.6))*(v<.62)-.80*ez(v);return y,.05+.52*sn(pi*min(1,v*1.12))**1.2*(1-.45*v),(1.15*(1-v)**.6*cs(v*1.3)-.12*v,0,0)
    for b,g,f in(('.L',1,w+pi/2),('.R',-1,w+pi/2+pi)):
        y,z,r=kaki(f);p['foot'+b]=((g*u['hx']*.8,y*laju*q,u['fz']+z*q),(g*.08,-1,.15),r)
        a=-g*s;p['hand'+b]=tgn(h,b,.16-.10*max(0,a),-.42*a-.18,-.52+.34*max(0,a)+.05*max(0,-a),(.6,1,-.5),(-.25,-.55-.3*a,.6+.3*a),(-1,-.1,0));p['curl'+b]=(.5,.8,.86,.9,.95)
    p.update(k);h.pose(p)
def jalan(h,w,am=.26,**k):
    u=uk(h);q=u['T'];s=sn(w);p=dict(root=((.012*s,0,-.02*q+.02*q*abs(cs(w))),(.02,0,.05*s)),spine=(.03,0,-.07*s),**{'hand.L':tgn(h,'.L',.24,-.10+.26*s,-.86),'hand.R':tgn(h,'.R',.24,-.10-.26*s,-.86),'curl.L':.45,'curl.R':.45})
    def kk(f):a=(f/(2*pi))%1;return (-am+2*am*(a/.55),0,0) if a<.55 else (am-2*am*((a-.55)/.45),.16*sn((a-.55)/.45*pi),.5*(1-(a-.55)/.45)*sn((a-.55)/.45*pi))
    for b,g,f in(('.L',1,w+pi/2),('.R',-1,w-pi/2)):y,z,r=kk(f);p['foot'+b]=((g*u['hx']*.9,y*q,u['fz']+z*q),(g*.08,-1,0),(r,0,0))
    p.update(k);h.pose(p)
def duduk(h,lutut=.62,bk_=.0,**k):   # duduk di tanah, lutut ditekuk
    u=uk(h);T=u['T'];p=dict(root=((0,0,-(u['hz']-.105)),(-.06,0,0)),spine=(.32,0,0),**{b+q:None for b,q in()});
    for b,g in(('.L',1),('.R',-1)):p['foot'+b]=((g*(u['hx']+.015+bk_*T*.4),-lutut*T,u['fz']),(g*(.12+bk_),-.35,1),(0,0,g*.15))
    p.update({'hand.L':tgn(h,'.L',.1,-.5,-.55),'hand.R':tgn(h,'.R',.1,-.5,-.55)});p.update(k);h.pose(p)
def bagian(h,tl,p):return h.o.matrix_world@h.pm[tl]@h.rest[tl].inverted()@V(p)
def kempit(h,B,q='.R',dy=-.02):   # bola dijepit lengan di samping pinggang; panggil sesudah pose, kembalikan posisi tangan
    u=uk(h);g=1 if q=='.L' else -1;r=B.dimensions.x/2/h.f;c=V((g*(u['s'].x*.86+r),u['s'].y+dy-.04,u['s'].z-u['L']*.70));up();B.location=bagian(h,'spine03',c);return c,r
def tgnkempit(h,q='.R',rb=.105):
    u=uk(h);g=1 if q=='.L' else -1;r=rb/h.f;c=V((g*(u['s'].x*.86+r),u['s'].y-.06,u['s'].z-u['L']*.70));return {'hand'+q:((c.x+g*r*.62,c.y-r*.62,c.z-r*.72),(g*1,.7,-.2),(-g*.45,-.55,-.62),(-g*.6,.3,.75)),'curl'+q:.35}
def pegangbola(h,B,p,lebar=1.,**k):   # dua tangan memegang bola di titik lokal p
    r=B.dimensions.x/2/h.f;p=V(p);d={}
    for q,g in(('.L',1),('.R',-1)):d['hand'+q]=((p.x+g*(r+.012)*lebar,p.y+r*.25,p.z-r*.25),(g*.9,.4,-.6),(-g*.12,-1,.15),(-g*1,-.05,.1));d['curl'+q]=.35
    return d
def putar(B,arah,jarak,r=.105):from mathutils import Quaternion as Q_;B.rotation_quaternion=Q_(V((0,0,1)).cross(V(arah)).normalized(),jarak/r)
def hadap(h,x,y,rz,z=None):h.o.location=(x,y,tanahz(x,y) if z is None else z);h.o.rotation_euler=(0,0,rz)
def muka(p,t,e,s=1.4,c=(1,.74,.52)):return light('AREA',p,t,e,s,c)
def mata(h):up();return bagian(h,'head',(h.eyeC[0]+h.eyeC[1])*.5)
def debu(n,p0,sd,s0=.05,c=(.55,.30,.17)):
    r=np.random.default_rng(sd);m=mat('dbu',c,1);q=Simpul(m);w=q('ShaderNodeLayerWeight',{0:.5},out=1);q.hub(q('ShaderNodeMapRange',{0:w,1:0.,2:.6,3:.30,4:0.}),bsdf(m).inputs['Alpha']);L=[(sph('db',(0,0,-5),s0,m,noise=.08,seed=i),V((r.normal()*.5,r.normal()*.4,r.random()*.45)),r.uniform(.6,1.5)) for i in range(n)]
    def f(t,p=None):
        for o,v,s in L:
            if t<=0 or t>1.1:o.location=(0,0,-5);continue
            g=s*(.5+2.*(1-math.exp(-3*t)))*(1-t/1.1)**.6;o.location=V(p or p0)+v*(1-math.exp(-4*t))*.55;o.scale=(g,)*3
    return f
def butir(h,sisi=1):   # air mata menyusuri pipi
    m=mat('airm',(.80,.90,1),.03,coat=1,emit=.15);bsdf(m).inputs['Alpha'].default_value=.55;R_=h.K.R;o=sph('air',(0,0,-5),R_*.060,m,(.8,.6,1.25));jl_=[sph('air2',(0,0,-5),R_*.030,m,(.7,.5,1)) for _ in range(0)]
    def f(u):
        if u<=0:[setattr(q,'location',(0,0,-5)) for q in [o]+jl_];return
        F=h.K.F
        def p(v):z=F['mz']-F['Re']*.80-.62*v;x=sisi*(F['mx']+.05+.10*sn(v*2.2));a,n=h.K.muka(x,z);return a+n*R_*.02
        up();o.location=bagian(h,'head',p(min(1,u)))
        for i,q in enumerate(jl_):v=min(1,u)*(i/5);q.location=bagian(h,'head',p(v)) if u>.1 else (0,0,-5)
    return f
