W_=WK;CEPAT.update(A0=[(24,40)],A2=[(0,999)],C2=[(18,48)],D4=[(0,12)],F1=[(16,22)],G4=[(0,999)],H1=[(0,999)],H2=[(0,999)],H3=[(0,999)],H4=[(0,999)],J2=[(0,999)],J3=[(0,999)],J4=[(0,999)],J5=[(10,24)])
RP=lambda t,a,b:min(1,max(0,(t-a)/(b-a)));G_1=lambda t,a,b:math.exp(-((t-a)/b)**2)
def ML(k):   # gerak mulut: ikut suara asli, atau perkiraan kalau suara belum ada
    t0=W_[k];d=W_['d'+k]
    if k in _VO:return mulut((k,t0))
    return lambda t:(.30+.60*abs(sn((t-t0)*12.5))*(.6+.4*sn((t-t0)*5+1))) if 0<t-t0<d-.08 else 0
def dr(h,s,t,**k):   # diri + napas, kedip, gerak kecil
    li=k.get('lid',0);kd=kedip(s,t);k['lid']=li+(1-li)*kd if k.pop('kdp',1) else li
    for n,a in(('neck',.02),('head',.03)):v=k.get(n,(0,0,0));k[n]=(v[0]+a*hal(s+a*99,t),v[1]+a*hal(s+5,t),v[2]+a*hal(s+7,t))
    diri(h,**k)
def arahk(h,x,y):h.o.rotation_euler=(0,0,math.atan2(x-h.o.location.x,-(y-h.o.location.y)))   # hadapkan badan ke titik
FLs=[None]
def km_(p,q,l,f=4,roll=0,isi=1.):   # kamera + lampu isi lembut dari arah kamera
    p,q=V(p),V(q);D=(q-p).length
    if not FLs[0]:FLs[0]=light('AREA',(0,0,0),(0,1,0),1,.9,(1,.95,.88));FLs[0].visible_camera=False
    [w_.goyang(_T[0]) for w_ in WRG];o=FLs[0];o.location=p+V((0,0,.35));o.rotation_euler=(q-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=isi*(2.2 if shot[0] in'AHZ' or shot in('B0','J2','J3','J4') else 7 if shot=='J5' else 3.5 if shot[0] in'EF' or shot in('G1','G3','I1') else 8)*min(3.2,max(.8,D))**2
    cam(p,q,l,(q-p).length,f);S.camera.rotation_euler.rotate_axis('Z',roll*.5)
def lp(a,b,u):return V(a).lerp(V(b),u)
def genggam(h,o,q='.R',tr=.06,balik=1):   # benda batang tepat di kepalan
    up();g=lambda n:(h.o.matrix_world@h.pm[n+q]).translation;ax=(g('finger2-1')-g('finger5-1')).normalized()*balik;c=(g('finger3-1')+g('finger4-1')+g('finger3-3')+g('finger4-3'))/4;o.location=c-ax*tr;o.rotation_euler=ax.to_track_quat('Z','Y').to_euler()
def suapi(h,b,s_,rendah=(-.05,-.30,.93)):   # tangan kanan menyuap: ujung jari berhenti pas di bibir
    up();m=h.o.matrix_world.inverted()@kpl(h,(0,float(h.headP[:,1].min())-.004,h.eyeC[0].z-.072));dj=V((.4,-.6,-.6)).lerp(V((.55,.35,.75)),s_).normalized();q=(m+V((-.012,-.02,-.01)))-V((.55,.35,.75)).normalized()*.150;b['hand.R']=(tuple(V(rendah).lerp(q,s_)),(-1,.35,-.5),tuple(dj),(.3,.9,-.1));b['curl.R']=(.5,.55,.6,.65,.7);diri(h,**b)
def telapak(h,o,q='.L',n=.03):   # benda di atas telapak
    up();g=lambda n_:(h.o.matrix_world@h.pm[n_+q]).translation;o.location=(g('finger3-1')*.6+g('wrist'+'')*.1+g('finger3-3')*.3)+V((0,0,n))
def duduki(h,x,y,r,yk=-.40,rok=None,zd=.0):
    h.o.location=(x,y,0);h.o.rotation_euler=(0,0,r);h.dd=duduk(h,yk);inst(kursih(),(x,y,0),r)
    if rok:rokduduk(h,rok,.462,-.42)
def ds(h,s,t,**k):   # duduk + tambahan
    b=dict(h.dd);g=k.pop('g',(0,0,0));r=b['root'];b['root']=((r[0][0]+g[0],r[0][1]+g[1],r[0][2]+g[2]),k.pop('ge',(0,0,0)));b.update(k);dr(h,s,t,**b)
MICP=lambda h,x=-.03,y=-.19,z=-.075:{'hand.R':((x-.05,y-.05,h.H['neck01'].z+z-.06),(-1,.3,-.7),(.85,-.25,.25),(.2,1,0)),'curl.R':(.55,.85,.9,.95,.95)}
KURSI=[(x,y,pi) for y in(-3.85,-2.8,-1.75,-.7,.35,1.4,2.45) for x in(-2.55,-1.72,-.9,.8,1.62,2.44)]
def rame(skip=(),poses=('duduk',),kosong=()):   # kursi + tamu; skip = titik yang dipakai tokoh/kamera (x,y,radius)
    P_=[p for p in KURSI if not any(math.hypot(p[0]-a,p[1]-b)<c for a,b,c in skip)];kursikan([p for p in P_ if not any(math.hypot(p[0]-a,p[1]-b)<c for a,b,c in kosong)]);return penonton([p for p in P_ if not any(math.hypot(p[0]-a,p[1]-b)<c for a,b,c in kosong)],poses)
def kibar(h,t,k):   # hijab berkibar
    for o in h.o.children:
        if 'hijab' in o.name.lower() or 'hj' in o.name.lower():
            me=o.data
            if 'z0_' not in h.__dict__:h.z0_={}
            if o.name not in h.z0_:h.z0_[o.name]=np.array([v.co[:] for v in me.vertices])
            Q=h.z0_[o.name].copy();zt=h.H['jaw'].z-.02;w=np.clip((zt-Q[:,2])/.22,0,1);f=.5+.5*np.sin(t*46+Q[:,0]*22+Q[:,2]*16);Q[:,1]-=k*w*(.10+.09*f);Q[:,2]+=k*w*(.17+.05*f);me.vertices.foreach_set('co',Q.ravel());me.update()
def helmm(h,c):   # helm batok
    e=h.eyeC[0];cy=float(h.headP[:,1].mean())+.006;rx=float(abs(h.headP[:,0]).max())+.020;ry=float(h.headP[:,1].max()-h.headP[:,1].min())/2+.022;z0=e.z+.022;rz=h.top-z0+.030;vs=[];fs=[];N=44;K=9
    for j in range(K+1):
        a=j/K*pi/2
        for i in range(N):b=2*pi*i/N;d=-.055*max(0,sn(b))*(1-j/K);vs.append(V((rx*cs(a)*cs(b),cy+ry*cs(a)*sn(b),z0+d+rz*sn(a))))
        if j:fs+=[((j-1)*N+i,(j-1)*N+(i+1)%N,j*N+(i+1)%N,j*N+i) for i in range(N)]
    m=mat('hlm%s'%(c,),c,.18,coat=1);o=h.headobj('helm',vs,fs,m,0);q=o.modifiers.new('T','SOLIDIFY');q.thickness=.008;q.offset=1;vs=[];fs=[]
    for i in range(17):
        b=-pi/2+(i/16-.5)*2.0
        for r,dz in((1.0,.0),(1.34,-.018)):vs.append(V((rx*r*cs(b),cy+ry*r*sn(b),z0+.008+dz)))
        if i:fs.append((2*i-2,2*i,2*i+1,2*i-1))
    o=h.headobj('pet',vs,fs,HTM(),0);q=o.modifiers.new('T','SOLIDIFY');q.thickness=.006
    for x in(-1,1):h.headobj('tali',[V((x*rx*.93,cy-.02,z0)),V((x*rx*.93,cy+.0,z0)),V((x*.02,cy-.045,h.H['jaw'].z-.052)),V((x*.02,cy-.025,h.H['jaw'].z-.052))],[(0,1,3,2)],HTM(),0)
    for o in h.o.children:
        if 'ramb' in o.name or 'peci' in o.name:o.hide_render=True
BRG=dict(piring=(lambda i:piringp((.35,.8)[i%2],i%3),(0,-.44,.985),(0,0,0),1.),ompreng=(lambda i:ompreng(),(0,-.44,.975),(.2,0,0),1.05),galon=(lambda i:galon(),(0,-.43,.72),(0,0,0),1.),kardus=(lambda i:kardusair(),(0,-.48,.93),(0,0,0),.95),kursi=(lambda i:kursih(),(0,-.62,.30),(-.12,0,pi),1.),sapu=(lambda i:sapum(),(-.17,-.40,.40),(.12,-.14,0),1.),kipas=(lambda i:None,(.26,-.42,.40),(0,-.10,0),1.),piring2=(lambda i:piringp(.8,i%3),(.17,-.42,.985),(0,0,0),1.))
class Pelari:   # tamu latar yang lari bawa barang
    def __init__(s,i,x,y0,brg_=None,v=3.0,mulai_=0,nm=None):
        s.x,s.y,s.v,s.m=x,y0,v,mulai_;s.b=brg_;s.p='bawa' if brg_ else 'lari';s.L=Latar(nm or SMW[(i*4+i//11)%11],x,y0,0,tuple(f'{s.p}{k}' for k in range(8)));s.ph=i*2.3;s.f=2.55+.25*sn(i*3.);s.it=None
        if brg_:
            f,l,r,k=BRG[brg_]
            if brg_=='kipas':s.it=kipas();s.it.o.scale=(1.,)*3;s.it.o.parent=s.L.o
            else:s.it=Bnd(inst(f(i),(0,0,0),0,k,s.L.o))
            s.l,s.r=V(l),r
    def di(s,t,arah=0):
        w=(t*s.f*2*pi+s.ph);k=int(round((w%(2*pi))/(2*pi)*8))%8;s.L.pose(f'{s.p}{k}');u=max(0,t-s.m);s.L.o.location=(s.x+.05*sn(t*2+s.ph),s.y-s.v*u,.03*abs(sn(w)));s.L.o.rotation_euler=(0,.05*sn(w),arah+.06*sn(w))
        if s.it:
            s.it.location=s.l+V((0,.01*sn(2*w),.022*abs(sn(w+.6))));s.it.rotation_euler=(s.r[0]+.06*sn(w*2),s.r[1]+.07*sn(w),s.r[2])
            if s.b=='kipas':s.it.q.rotation_euler=(0,t*21,0)
def tumpuk(n,sd=0):   # tumpukan piring kotor
    e=emp();L=[inst(piringk((i+sd)%4),(.006*sn(i*2.3),.006*cs(i*1.7),.021*i),(.03*sn(i*3.1),.03*cs(i*2.2),i*1.1),1.,e) for i in range(n)];return e,L
if shot in('A0','A1','A2'):   # di luar tenda
    G=gang();K=kamu();K.o.location=(-.62,-17.6,0);tg=emp((.10,-17.5,0));cyl('tong',(0,0,.44),.24,.88,mat('tongb',(.05,.22,.50),.45,noise=.15,scale=6,coat=.2),par=tg,N=48);[cyl('tr',(0,0,z),.248,.02,mat('tongb',(.05,.22,.50),.45),par=tg,N=48,bev=.006) for z in(.28,.60)];cyl('tt',(0,0,.885),.245,.012,mat('tongg',(.10,.10,.11),.7),par=tg,N=48);AY,AK,AS=ayam();EZ=K.eyeC[0].z;kr=keringat(K)
    LT_=[Latar(n,x,y,r,('diri','piring')) for n,x,y,r in(('tw1',.75,-8.0,-1.0),('lat1',-1.0,-8.3,1.0),('tw3',-1.75,-7.6,.4),('lat0',1.65,-7.4,-.7))];[q.pose('piring') for q in LT_[1:3]]
    def aym(t,lompat=0,nengok=0,buka=0):
        AY.location=(.10,-17.5,1.055+lompat);AY.rotation_euler=(-.35*min(1,lompat*6),0,.25+.0*t);AK.rotation_euler=(.10*sn(t*5)-.3*buka,0,nengok);[setattr(o,'rotation_euler',(0,(-1)**i*(-1.0*min(1,lompat*7))*(.6+.4*sn(t*60)),0)) for i,o in enumerate(AS)]
if shot=='A0':   # perut bunyi, ayam kaget
    ml=lambda t:0
    def upd(t):
        [q.goyang(t) for q in LT_];g=RP(t,.10,.18)*(1-RP(t,.95,1.08));j=.007*sn(t*92)*g;q=ez((t-.92)/.16);lo=.30*4*RP(t,1.10,1.52)*(1-RP(t,1.10,1.52));aym(t,lo,-1.0*ez((t-1.55)/.12)+.0,0);n=ez((t-1.62)/.16)
        dr(K,.3,t,root=((j,0,.006*abs(sn(t*61))*g),(0,0,j*2)),spine=(.16*g+.05,0,j*3),neck=(.10*(1-q),0,0),head=(.22*(1-q)+.02,-.04*n,.55*n*0+.50*n),look=(.16*n,-.05),naik=1.3*q,cemas=1.2,lid=-.55*q,jaw=.10+.18*q*(1-n),senyum=-.5,**{'hand.L':((.10,-.135+j,EZ-.52),(1,.35,-.4),(-1,-.05,.05),(0,1,.1)),'hand.R':((-.10,-.135+j,EZ-.56),(-1,.35,-.4),(1,-.05,.05),(0,1,.1)),'curl.L':.25,'curl.R':.25})
        p=lp((-.55,-18.55,1.02),(-.33,-19.05,1.28),q);a=lp((-.62,-17.6,EZ-.50),(-.30,-17.5,EZ-.10),q);km_(p,a,lerp_(34,27,q),4,.10*g*sn(t*30)*.3+.05*q)
elif shot=='A1':   # duit dua ribu lecek
    im=gambar2_('uangk',RD+'uang2000.png');UW=ob('uang',[V((-.135+.27*i/12,.006*sn(i*1.7),(-.062 if j==0 else .062))) for j in(0,1) for i in range(13)],[(i,i+1,14+i,13+i) for i in range(12)],im);u_=UW.data.uv_layers.new().data
    for f_ in UW.data.polygons:
        for li in f_.loop_indices:v_=UW.data.loops[li].vertex_index;u_[li].uv=((v_%13)/12,v_//13)
    def upd(t):
        [q.goyang(t) for q in LT_];aym(t,0,-1.1,0);q=ez(t/.25);s_=ez((t-.75)/.3);dr(K,.3,t,spine=(.05,0,0),neck=(.04,0,0),head=(.10,.10*s_,.0),look=(.0,-.10),naik=.9+.4*s_,cemas=1.4,lid=-.25,senyum=-.9*s_-.2,jaw=.05+.10*s_,**{'hand.L':((.185,-.34,EZ-.225-.10*(1-q)),(1,.3,-.6),(-.55,-.3,.75),(-.7,.6,0)),'hand.R':((-.185,-.34,EZ-.225-.10*(1-q)),(-1,.3,-.6),(.55,-.3,.75),(.7,.6,0)),'curl.L':(.45,.62,.8,.9,.95),'curl.R':(.45,.62,.8,.9,.95)})
        up();g=lambda n,q_:(K.o.matrix_world@K.pm[n+q_]).translation;a_=(g('finger1-3','.R')+g('finger2-3','.R'))/2;b_=(g('finger1-3','.L')+g('finger2-3','.L'))/2;UW.location=(a_+b_)/2+V((0,-.012,.018+.004*sn(t*14)));UW.rotation_euler=(-.12+.03*sn(t*13),0,0);p=lp((-.58,-18.95,EZ-.02),(-.60,-18.72,EZ-.03),ez(t/2));km_(p,(-.62,-17.8,EZ-.10),36,5,-.04)
elif shot=='A2':   # nyium bau rendang, hidung nuntun
    bm_=mat('bau',(.70,.26,.04),1.,emit=.35);bsdf(bm_).inputs['Alpha'].default_value=.38;NB=70;BAU=ob('bau',[V((0,0,0))]*(2*NB),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(NB-1)],bm_);BAU.visible_shadow=False;t2=W_['A2l'];tk=.55;kc=[None]
    def upd(t):
        [q.goyang(t) for q in LT_];aym(t,0,-.9+.9*ez((t-t2)/.2),0);hd=ez((t-.15)/.25);p=ez((t-1.05)/.30);l=max(0,t-t2);n_=ez(t/.7);x0,y0=-.62,-17.6
        P0=V((x0-.02,y0-.16,EZ-.02));P1=V((.05,-6.8,1.9))
        for i in range(NB):
            v=i/(NB-1);c=P1.lerp(P0,min(1,v*n_*1.02));w_=1-v*n_;c+=V((.34*sn(v*11-t*5)*w_**.6*(v*n_<.985),0,.20*sn(v*9-t*4+1)*w_**.6+.55*sn(pi*v*n_)));r_=.018+.045*w_;BAU.data.vertices[2*i].co=c+V((0,0,r_));BAU.data.vertices[2*i+1].co=c-V((0,0,r_))
        BAU.data.update();BAU.hide_render=t>t2+.15
        if t<t2:
            sn_=.05*abs(sn(t*17))*(t<1.1);K.o.rotation_euler=(0,0,pi*.86*p);K.o.location=(x0,y0,0);dr(K,.3,t,kdp=0,spine=(-.06*hd-.10*p,0,0),neck=(-.12*hd,0,0),head=(-.24*hd-sn_,0,.25*(1-p)*hd),lid=.80*hd*(1-p)-.6*p,naik=1.2*hd,cemas=.4,senyum=1.4*hd,jaw=.05+.45*p*(t<t2),look=(0,.1*p))
        else:K.o.rotation_euler=(0,0,pi);K.o.location=(x0+.10*l,y0+1.0*l+7.5*l*l,0);lari2(K,t*27,.9,jaw=.6,senyum=1.3,naik=1.4,lid=-.5)
        km_(lp((-.18,-19.0,1.42),(-.05,-18.85,1.38),t/3),lp((-.50,-17.6,EZ-.06),(-.30,-14,1.35),ez((t-t2+.1)/.4)),29,6,-.06*p)
elif shot=='B0':   # masuk pakai batik bapak kegedean
    G=gang();K=kamub();EZ=K.eyeC[0].z;LT_=[Latar(n,x,y,r,('diri','piring')) for n,x,y,r in(('tw1',-1.75,-8.7,1.3),('lat1',1.55,-8.3,-1.4),('tw3',1.65,-9.6,-1.1),('tm3',-1.9,-10.3,1.0))];LT_[1].pose('piring')
    def upd(t):
        [q.goyang(t) for q in LT_];w=t*2*pi*1.15;arahk(K,.0,-30);K.o.location=(.0+.05*sn(w/2),-6.95-2.3*(1-t/2.3),0);K.o.rotation_euler=(0,0,pi);s_=sn(w);lk=ez((t-1.1)/.25)
        jalan_(K,w,spine=(-.12,.05*s_,-.22*s_),neck=(.0,0,.15*s_),head=(-.10,.10*s_,.18*s_+.0),naik=.9+.7*sn(t*9)*lk,cemas=-.9,senyum=1.5,lid=.22,look=(.22*sn(t*5)*lk,0))
        km_(lp((.42,-5.0,.95),(.25,-4.95,1.12),t/2.3),K.o.location+V((0,0,EZ*.86)),27,6,.07)
if shot[0] in'BPCDEFGIJS' and shot in('B1','P1','P2','P3','P4','C1','C2','D1','D2','D3','D4','E1','E2','E3','F1','F2','G1','G2','G3','G4','I1','J1'):
    G=tenda();MTR=motor((-3.1,-4.85,0),-.75) if shot!='J1' else None
if shot in('B1','P1','P2','P3','P4'):
    mejatamu(1.05,-4.62,-pi/2);inst(sepiker(),(3.3,-4.6,0),pi*.5);PT=penerima();PT.o.location=(1.72,-4.62,0);PT.o.rotation_euler=(0,0,-pi/2);K=kamub();K.o.location=(.42,-4.62,0);K.o.rotation_euler=(0,0,pi/2);EK,EP=K.eyeC[0].z,PT.eyeC[0].z;kr=keringat(K);LT_=rame(((1.62,-3.85,.3),(.8,-3.85,.3)));LT_+=[Latar('lat2',-1.15,-4.75,2.6,('piring',)),Latar('tw4',-2.0,-4.62,-2.4,('piring',)),Latar('tm2',3.02,-1.2,pi/2,('piring',)),Latar('tw2',3.02,.3,pi/2,('piring',))]
    m1,m2,m3,m4=[ML(k) if shot==s_ and k in W_ else (lambda t:0) for k,s_ in(('P1','P1'),('K1','P2'),('P2','P3'),('K2','P4'))];gt=lambda h,k_:{'hand.L':((.07,-.17,h.H['neck01'].z-.36),(1,.4,-.5),(-1,-.1,.1),(0,1,0)),'hand.R':((-.06,-.20,h.H['neck01'].z-.37),(-1,.4,-.5),(1,-.1,.1),(0,1,0)),'curl.L':.35,'curl.R':.35}
    def upd(t):
        [q.goyang(t) for q in LT_]
        if shot=='B1':
            dr(PT,2.,t,senyum=1.1,naik=.4,**gt(PT,0));w=t*7;K.o.rotation_euler=(0,0,pi);K.o.location=(-.02,-4.75+.55*t,0);jalan_(K,w,head=(-.05,0,.7*sn(t*2.2)),naik=1.3,lid=-.5,senyum=1.2,jaw=.35);km_(lp((-.20,-5.85,1.80),(-.12,-5.35,2.05),ez(t/1.9)),lp((.2,-2.5,1.2),(.1,1.5,1.15),ez(t/1.9)),18,16,.0,.35)
        elif shot in('P1','P3'):
            m=m1 if shot=='P1' else m3;c=shot=='P3';dr(K,.3,t,naik=1.2,lid=-.3,senyum=.5);j=ez(t/.2) if c else 0;dr(PT,2.,t,root=((0,-.05*j,0),(.10*j,0,0)),spine=(.10+.05*j,0,0),neck=(.06,0,0),head=(-.02-.05*m(t),.16*(1-c)+.20*j,.06),jaw=.05+.55*m(t),naik=.7+.6*j,cemas=.2-1.0*j,lid=.02+.25*j,senyum=.8-1.2*c,**gt(PT,0))
            if c:km_(lp((.98,-4.86,EP-.06),(1.07,-4.80,EP-.05),t/1.5),(1.66,-4.62,EP-.05),25,4,.10)
            else:km_(lp((.55,-5.05,EP+.07),(.68,-5.00,EP+.05),t/1.7),(1.70,-4.60,EP-.08),32,4,-.04)
        else:
            m=m2 if shot=='P2' else m4;c=shot=='P4';ey=.26*(1 if int(t*3.2)%2 else -1);kr(t,1. if c else .7);tk=W_['K2'] if c else W_['K1'];q=ez((t-tk)/.2);e_=ez((t-tk-W_['dK2'] if c else t-9)/.18)
            dr(PT,2.,t,**gt(PT,0));dr(K,.3,t,kdp=0,spine=(.05-.08*(1-q),0,0),neck=(.02,0,0),head=(.03-.05*m(t),.12*q-.24*q*c,.0),look=(ey*(1-e_),0),naik=1.4,cemas=1.3-.3*e_,lid=-.6+.35*e_*c,senyum=.5+1.1*e_,jaw=.06+.55*m(t)+.12*e_,**{'hand.R':((-.13,-.16,EK+.04-.0),(-1,.2,-.2),(.35,.35,.9),(.4,1,0)) if not c else ((-.10,-.26,EK-.26),(-1,.3,-.6),(.1,-.6,.9),(.6,-.6,0)),'curl.R':(.4,.35,.4,.45,.5) if not c else (.7,.05,.8,.9,.9)})
            if c:km_(lp((1.02,-4.72,EK+.02),(.93,-4.70,EK+.01),t/2.),(.42,-4.60,EK-.03),24,4,-.12)
            else:km_(lp((1.42,-5.06,EK+.06),(1.34,-5.02,EK+.05),t/2.2),(.40,-4.56,EK-.08),28,5,.05)
elif shot=='C1':   # makan ngebut, piring numpuk
    K=kamub();duduki(K,.8,-.7,pi);LT_=rame(((.8,-.7,.3),(.8,.35,.3),(1.62,.35,.3),(.8,1.4,.3),(1.62,1.4,.3)),('duduk','dudukR','dudukL','dudukM'));inst(kursih(),(.13,-.72,0),pi);TP,TL=tumpuk(13);TP.location=(.13,-.70,.462);PG=inst(piringp(.25,1),(0,0,0));a1,b1=W_['C1a'],W_['C1b'];EK=1.18;m=lambda t:0;NG=inst(sekali(lambda k:satu([sph('sp',(0,0,0),.026,NAS(),(1.2,1,.8),noise=.2,seed=2),sph('sp2',(.008,-.01,.012),.014,RDG(),noise=.4,seed=1)],'suap'))(0));remah=terbang(16,(.8,-.45,1.12),5,(.7,.8),(.4,1.5),lambda i:sph('rm',(0,0,0),.0026+.0018*(i%3),NAS() if i%3 else RDG(),(1,1,.7)),3.0)
    def upd(t):
        f=0 if t<a1 else 1 if t<b1 else 2;n=(1,3,13)[f];u=t-(0,a1,b1)[f]
        for i,o in enumerate(TL):o.location.z=.021*i+(.25*max(0,1-u/.10)*(i>=(0,1,3)[f]) if i<n else -9)
        TP.rotation_euler=(.02*sn(t*8)*f,.05*sn(t*6.3)*f,0)
        for i,q in enumerate(LT_):q.pose('duduk' if f==0 else ('dudukR' if q.b[0]<.8 else 'dudukL') if f==2 else ('dudukM' if i%2 else 'duduk'));q.goyang(t)
        w=t*2*pi*(2.6+.9*f);s_=.5+.5*sn(w);X=(0,.03,-.02)[f];g=.008*sn(w)
        b=dict(K.dd);r_=b['root'][0];b['root']=((r_[0]+X,r_[1],r_[2]+.012*abs(sn(w))),(0,0,0));b.update(spine=(.16+.03*s_,0,.02*sn(w/2)),neck=(.06,0,0),head=(.06-.08*s_,.05*sn(w/2),.0),look=(0,-.05),naik=.5+.9*s_+.3*f,cemas=-.3,lid=-.35,jaw=.12+.65*s_,senyum=.3,**{'hand.L':((.10,-.27,.82),(1,.35,-.5),(-.7,-.75,.05),(0,0,1)),'curl.L':.25});diri(K,**b);suapi(K,b,s_)
        telapak(K,PG,'.L',.028);PG.location+=V((-.02,.05,0));PG.rotation_euler=(.06*sn(w),0,t);up();NG.location=((K.o.matrix_world@K.pm['finger2-3.R']).translation+(K.o.matrix_world@K.pm['finger1-3.R']).translation)/2+V((0,.01,.01));NG.scale=(1,)*3 if cs(w)>0 else (.001,)*3;remah(t-.1,.02)
        km_(lp((.52,.78,1.26),(.55,.52,1.16),ez(t/3.4)),(.60,-.7,.94),(25,24,23)[f],5,(.05,-.06,.08)[f])
elif shot=='C2':   # sendawa: hijab ibu depan berkibar
    K=kamub();duduki(K,1.08,-.62,pi);I_=ibu2(3);duduki(I_,.8,.35,pi,rok=(.02,.13,.11));LT_=rame(((.8,-.7,.3),(1.62,-.7,.3),(.8,.35,.3),(.8,1.4,.7)),('duduk','dudukR','dudukL'));T0=W_['C2'];ap=mat('uapk',(.85,.88,.80),1);bsdf(ap).inputs['Alpha'].default_value=.045;UP_=[];[setattr(o,'visible_shadow',False) for o in UP_]
    def upd(t):
        a_=RP(t,.10,T0-.06);k=RP(t,T0,T0+.06)*(1-RP(t,T0+.80,T0+1.15));ks=ez((t-T0-.10)/.12)
        for i,q in enumerate(LT_):q.pose('duduk' if t<T0+.2+.03*(i%7) else 'dudukR' if q.b[0]<1.08 else 'dudukL');q.goyang(t)
        ds(K,.3,t,kdp=0,g=(.004*sn(t*90)*k,-.05*k,.02*a_),spine=(-.10*a_*(1-k)+.22*k,0,0),neck=(-.06*a_+.18*k,0,0),head=(-.20*a_*(1-k)-.10*k,.0,-.04),jaw=.02+1.05*k,lid=.55*a_*(1-k)+.9*k*(t<T0+.7)-.1,naik=.4+1.2*k,cemas=.9*a_*(1-k)-.8*k,senyum=-.6*a_*(1-k)+.9*(t>T0+1.1),**{'hand.R':((-.08,-.17,.82),(-1,.3,-.4),(1,-.1,.1),(0,1,0)),'hand.L':((.08,-.17,.78),(1,.3,-.4),(-1,-.1,.1),(0,1,0)),'curl.L':.2,'curl.R':.2})
        ds(I_,1.1,t,kdp=0,g=(0,-.05*ks*k,0),spine=(.02+.14*k,0,0),neck=(.05+.05*k,0,0),head=(.02-.12*ks,.05*ks,0),lid=-.0-1.*ks,naik=.3+1.5*ks,cemas=1.1*ks,jaw=.02+.30*ks,senyum=.4-1.1*ks,look=(.16*ks*(t>T0+1.05),0),**{'hand.L':((.11,-.33,.66),(1,.35,-.5),(-.5,-1,0),(0,0,-1)),'hand.R':((-.11,-.33,.66),(-1,.35,-.5),(.5,-1,0),(0,0,-1))});kibar(I_,t,k)
        for i,o in enumerate(UP_):
            v=t-T0-.03*i;o.location=(1.04-.10*v*(1+.5*sn(i))+.05*sn(i*5),-.44+1.5*(1-math.exp(-2.2*v)),1.10+.06*sn(i*2.1)+.10*v) if 0<v<1.3 else (0,0,-5);s_=(.35+1.5*v)*max(0,1-v/1.3)**.6 if v>0 else 1;o.scale=(s_,)*3
        km_(lp((.58,1.62,1.32),(.64,1.44,1.28),ez(t/2.4)),(.92,-.1,1.10),29,9,.05-.10*k)
elif shot in('D1','D2','D3','D4'):   # Ibu Heboh
    if shot!='D3':
        K=kamub();duduki(K,.8,-.7,pi);kr=keringat(K);TP,TL=tumpuk(13);TP.location=(.13,-.70,.462);inst(kursih(),(.13,-.72,0),pi)
    if shot!='D2':I_=heboh_()
    if shot=='D3':I_.o.location=(1.60,-.55,0);I_.o.rotation_euler=(0,0,pi+.10);inst(kursih(),(1.62,-.88,0),pi)
    elif shot!='D2':duduki(I_,1.62,-.7,pi+.7,rok=(.02,.12,.12))
    LT_=rame(((.8,-.7,.3),(1.62,-.7,.3))+(((.8,.35,.3),(1.62,.35,.3),(.8,1.4,.3),(1.62,1.4,.3)) if shot!='D4' else ((.8,.35,.3),(1.62,.35,.3),(.8,1.4,.3),(.8,2.45,.3),(1.62,1.4,.3),(1.62,2.45,.3))),('duduk','dudukR','dudukL','dudukM'));mi=ML(dict(D1='I1',D2='K3',D3='I2').get(shot,'I1')) if shot!='D4' else None
    def upd(t):
        for i,q in enumerate(LT_):q.pose(('dudukM' if i%3 else 'duduk') if shot in('D1','D2') else ('dudukR' if q.b[0]<.8 else 'dudukL'));q.goyang(t)
        if shot=='D1':
            q=ez(t/.3);ds(K,.3,t,spine=(.2,0,0),head=(.1,0,-.3),jaw=.1+.1*abs(sn(t*14)),naik=1.);ds(I_,2.7,t,ge=(.0,0,0),spine=(.16*q,.0,0),neck=(.05,0,0),head=(.02-.05*mi(t),.18*sn(t*3.4),.10),jaw=.05+.60*mi(t),naik=1.0+.5*sn(t*6),cemas=-.2,lid=-.15,senyum=1.2,look=(0,-.02),**{'hand.R':((-.10,-.30+.03*sn(t*9),1.02+.04*sn(t*8)),(-1,.3,-.6),(.2,-.5,.9),(.7,-.4,.2)),'curl.R':.15,'hand.L':((.11,-.33,.66),(1,.35,-.5),(-.5,-1,0),(0,0,-1))});km_(lp((1.02,.10,1.26),(1.08,.02,1.24),t/2.3),(1.55,-.68,1.13),27,4,.09)
        elif shot=='D2':
            tk=W_['K3'];q=ez((t-tk+.12)/.15);ch=.10*abs(sn(t*15))*(1-q);kr(t,.8);ds(K,.3,t,g=(0,-.02,0),spine=(.10,0,0),neck=(.05,0,-.14),head=(.06-.05*mi(t),.10*sn(t*4)*q,-.34),look=(-.06,0),lid=-.6+.35*q,naik=1.4,cemas=1.2-1.4*q,jaw=.05+ch+.55*mi(t),senyum=.2+1.0*q,**{'hand.R':(tuple(V((-.10,-.33,.90)).lerp(V((-.045,-.16,.90)),q)),(-1,.35,-.5),(1,-.1,.25),(.0,1,0)),'curl.R':.12,'hand.L':((.10,-.33,.80),(1,.35,-.5),(-.7,-.75,.05),(0,0,1)),'curl.L':.3});TP.rotation_euler=(0,.03*sn(t*5),0);km_(lp((1.02,-.02,1.17),(.96,-.10,1.16),t/3),(.78,-.70,1.10),27,4,-.08)
        elif shot=='D3':
            j=.05*abs(sn(t*12));up_=ez((t-.05)/.14);dr(I_,2.7,t,kdp=0,root=((.006*sn(t*70),0,j),(0,0,0)),spine=(-.10,0,.12*sn(t*9)),neck=(-.06,0,0),head=(-.16-.06*mi(t),.10*sn(t*11),.15*sn(t*7)),jaw=.20+.85*mi(t),lid=-.75,naik=1.8,cemas=.5,senyum=.7,**{'hand.L':((.24+.03*sn(t*20),-.16,1.05+.62*up_),(1,.3,-.2),(.15,-.2,1),(-.2,-1,0)),'hand.R':((-.24-.03*sn(t*21),-.22,1.05+.58*up_),(-1,.3,-.2),(-.1,-.3,1),(.2,-1,0)),'curl.L':.08,'curl.R':.08});km_(lp((1.34,.68,.98),(1.38,.54,1.06),ez(t/2.4)),(1.58,-.55,1.50),21,5,.10*sn(t*2.2))
        else:
            q=ez((t-.05)/.12)
            for i,p in enumerate(LT_):p.o.rotation_euler.z=p.b[2]+q*max(-1.5,min(1.5,((math.atan2(.8-p.b[0],.7+p.b[1])-p.b[2]+pi)%(2*pi)-pi)*.75))
            ds(I_,2.7,t,spine=(0,0,.2),head=(0,0,.35),senyum=1.4,naik=1.2,jaw=.4);ds(K,.3,t,kdp=0,spine=(.05,0,0),head=(-.02,0,0),lid=-1.,naik=1.8,cemas=1.4,jaw=.16,senyum=-.6,look=(.20*sn(t*17),0),**{'hand.R':((-.05,-.20,1.02),(-1,.35,-.5),(.5,.2,.85),(.3,.9,-.1)),'curl.R':.5,'hand.L':((.10,-.30,.80),(1,.35,-.5),(-.7,-.75,.05),(0,0,1)),'curl.L':.3});kr(t,1.);km_(lp((.25,3.3,2.0),(.62,1.05,1.36),ez(t/.55)),lp((.4,-.7,1.0),(.78,-.7,1.06),ez(t/.5)),25,8,.05)
elif shot in('E1','E2','E3'):   # sambutan
    MK=inst(mikm());inst(sepiker(),(-2.35,4.0,.0),.3);inst(sepiker(),(2.35,4.0,.0),-.3);SZ=.291
    if shot=='E1':
        Q_=mc();Q_.o.location=(-.55,4.55,SZ);ml=ML('M1');tb=W_['E1b'];EM=Q_.eyeC[0].z
        def upd(t):
            q=ez((t-tb)/.16);b=MICP(Q_);h0=b['hand.R'];b['hand.R']=(tuple(V(h0[0]).lerp(V((-.06,-.50,EM-.16)),q)),h0[1],tuple(V(h0[2]).lerp(V((.7,-.75,.1)),q)),tuple(V(h0[3]).lerp(V((.7,.7,0)),q)))
            dr(Q_,1.7,t,spine=(.04+.10*q,0,.06*sn(t*3)),neck=(0,0,0),head=(.02-.05*ml(t),.10*sn(t*3.7),-.05),jaw=.04+.5*ml(t),senyum=1.4,naik=.8+.6*sn(t*5),cemas=-.2,lid=-.05,**b,**{'hand.L':((.28,-.36+.02*sn(t*5),EM-.42),(1,.3,-.6),(.4,-.9,.25),(.1,.2,1)),'curl.L':.12});genggam(Q_,MK,'.R',.055);km_(lp((-.38,3.25,SZ+EM-.12),(-.46,3.50,SZ+EM-.06),ez(t/3)),(-.55,4.55,SZ+EM-.12),25,6,.05-.12*q)
    elif shot=='E2':
        K=kamub();K.o.location=(0,4.28,SZ);PC,PW=pengantinp(),pengantinw()
        for h,x in((PC,-.40),(PW,.40)):h.o.location=(x,5.28,SZ);h.dd=duduk(h,-.42)
        rokduduk(PW,(.84,.80,.72),.462,-.44);ml=ML('K4');kr=keringat(K);EK=K.eyeC[0].z
        def upd(t):
            hf=(.13,-.50,.462);ey=.24*(1 if int(t*2.2)%2 else -1);kr(t,1.);j=.0022*sn(t*85);dr(K,.3,t,kdp=0,root=((j,0,0),(0,0,0)),spine=(.06,0,j*2),neck=(.03,0,0),head=(.02-.05*ml(t),.10*sn(t*1.7),0),look=(ey if t<W_['K4']+W_['dK4'] else 0,0),lid=-.55,naik=1.3,cemas=1.35,jaw=.08+.42*ml(t),senyum=.9*(t>W_['K4']+W_['dK4']),**MICP(K),**{'hand.L':((.055,-.16,K.H['neck01'].z-.20),(1,.4,-.6),(-1,-.1,.35),(0,1,0)),'curl.L':(.4,.7,.75,.8,.8)});genggam(K,MK,'.R',.055)
            l_=ez((t-1.5)/.4);ds(PC,1.2,t,g=(0,.0,.01),spine=(.04,0,-.12*l_),head=(.02,.28*l_,-.10),naik=.4+.9*l_,cemas=-1.1*l_,lid=.18*l_,senyum=.9-1.5*l_,**{'hand.L':((.11,-.36,.68),(1,.35,-.5),(-.4,-1,0),(0,0,-1)),'hand.R':((-.11,-.36,.68),(-1,.35,-.5),(.4,-1,0),(0,0,-1))});ds(PW,2.6,t,head=(.0,-.25*l_,.12),naik=.9*l_,lid=-.25*l_,senyum=.8-.9*l_,**{'hand.L':((.10,-.34,.70),(1,.35,-.5),(-.5,-1,0),(0,0,-1)),'hand.R':((-.08,-.35,.71),(-1,.35,-.5),(.5,-1,0),(0,0,-1))});km_(lp((.12,2.95,SZ+EK+.02),(.05,3.35,SZ+EK-.01),ez(t/4)),(0,4.35,SZ+EK-.10),28,9,-.03)
    else:
        MK.location=(0,0,-9);Q_=bapaknangis();duduki(Q_,-.9,1.4,pi);LT_=rame(((-.9,1.4,.3),(-.9,2.45,.3),(-1.72,2.45,.3)),('dudukN','duduk'));ml=ML('B1');EB=1.17;air_=mat('airmt',(.62,.78,.92),.02,coat=1);bsdf(air_).inputs['Alpha'].default_value=.6;AM=[sph('am',(0,0,-9),.0042,air_,(1,.7,1.6)) for _ in range(8)]
        def upd(t):
            for i,q in enumerate(LT_):q.pose('dudukN' if (i*5)%7<5 else 'duduk');q.goyang(t,2.)
            sd=.012*abs(sn(t*10));te=W_['B1']+W_['dB1'];q=ez((t-te-.05)/.15);ds(Q_,1.4,t,kdp=0,g=(0,0,sd),spine=(.12+.05*sn(t*10)*.4,0,0),neck=(.05,0,0),head=(-.08-.05*ml(t)+.22*q,.12,.03*sn(t*9)),lid=.62,naik=.9,cemas=1.6,senyum=-1.5,jaw=.18+.50*ml(t)+.05*sn(t*20),**{'hand.R':((-.045,-.17+.03*(1-q),1.05+.03*q),(-1,.3,-.6),(.55,.1,.8),(.3,1,-.1)),'curl.R':.45,'hand.L':((.04,-.17,.92),(1,.35,-.5),(-1,-.1,.3),(0,1,0)),'curl.L':.2})
            for i,o in enumerate(AM):v=(t*1.1+i*.27)%1;s_=1 if i%2 else -1;z=Q_.eyeC[0].z-.018-.085*v;x=s_*(.034+.008*v);r=Q_.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0];o.location=kpl(Q_,r if r else (x,-.12,z))
            km_(lp((-.72,2.46,1.22),(-.76,2.32,1.20),t/2.7),(-.90,1.38,1.07),33,5,.07)
elif shot in('F1','F2','G1','I1'):   # pelaminan
    SZ=.291;PC=pengantinp();PW=pengantinw();EP=PC.eyeC[0].z;EW=PW.eyeC[0].z;PC.o.location=(-.74,4.62,SZ) if shot=='F1' else (-.46,4.62,SZ);PW.o.location=(.76,4.62,SZ) if shot=='F1' else (.48,4.62,SZ)
    if shot in('F1','F2'):K=kamub();K.o.location=(0,4.50,SZ);EK=K.eyeC[0].z;kr=keringat(K);ml=ML('C1' if shot=='F1' else 'K5')
    JR=lambda sg:{'hand.L':((.17,-.30,1.16),(1,.3,-.5),(-.15,-.35,.95),(-.6,-.7,0)),'curl.L':(-.1,.85,.95,.95,.95)}
    if shot=='F1':
        def upd(t):
            k1,k2=W_['F1k'],W_['F1t'];q=ez((t-k2)/.55);lk=ez((t-k2-.75)/.14);s_=1-ez((t-k1-.15)/.3)*.0
            dr(K,.3,t,kdp=0,senyum=1.6-.6*lk,naik=1.0+.4*lk,lid=-.1-.5*lk,cemas=.9*lk,jaw=.22-.12*lk,spine=(-.03,0,0),head=(-.02,.12*(1-lk),-.0),look=(-.24*lk*(t>k2+.9),0),**JR(1));kr(t,lk)
            dr(PC,1.2,t,kdp=0,spine=(.02,-.05*q,.14*q),neck=(.0,0,.30*q),head=(-.02-.05*ml(t),.10*q,.62*q),senyum=1.2*(1-q)-.6*q,naik=.4+.8*q,cemas=.1-1.1*q,lid=.0+.12*q,look=(.10*q,0),jaw=.05+.45*ml(t),**{'hand.L':((.10,-.14,PC.H['upperleg01.L'].z+.06),(1,.4,-.2),(-1,-.1,-.2),(0,1,0)),'hand.R':((-.10,-.15,PC.H['upperleg01.L'].z+.05),(-1,.4,-.2),(1,-.1,-.2),(0,1,0))})
            r_=ez((t-k2-.35)/.4);dr(PW,2.6,t,kdp=1,senyum=1.0*(1-r_),head=(0,-.05,-.50*r_),neck=(0,0,-.25*r_),naik=.3+1.0*r_,lid=-.35*r_,jaw=.02+.08*r_);z=ez((t-k2)/1.2);km_(lp((.0,1.95,SZ+EK-.12),(-.22,2.55,SZ+EK-.06),z),lp((0,4.6,SZ+EK-.32),(-.34,4.55,SZ+EK-.10),z),lerp_(25,29,z),7,.0)
    elif shot=='F2':
        PC.o.location=(-.72,4.42,SZ);PC.o.rotation_euler=(0,0,1.05);PW.o.location=(.80,4.70,SZ)
        def upd(t):
            tk=W_['K5'];te=tk+W_['dK5'];q=ez((t-te)/.2);kr(t,1.);ey=-.26 if (t<tk or t>te) else .16*sn(t*5);j=.002*sn(t*84);dr(K,.3,t,kdp=0,root=((j,0,0),(0,0,0)),spine=(.0,0,0),head=(-.03-.05*ml(t),.14*sn(t*2.4),.0),look=(ey,0),lid=-.5+.25*q,naik=1.5,cemas=1.4,senyum=1.5,jaw=.12+.40*ml(t),**{'hand.L':((.11,-.13,EK+.07),(1,.15,-.1),(-.45,.45,.8),(-.4,1,.2)),'curl.L':(.3,.4,.45,.5,.5)})
            dr(PC,1.2,t,kdp=0,head=(.0,.0,-.05),neck=(.06,0,0),naik=-.25,cemas=-1.5,lid=.12,senyum=-1.0,jaw=.02);dr(PW,2.6,t,head=(0,0,-.55),neck=(0,0,-.3),naik=1.2,lid=-.4,jaw=.12);km_(lp((-.16,2.80,SZ+EK+.02),(-.20,2.98,SZ+EK+.0),t/3),(-.30,4.5,SZ+EK-.14),27,6,-.07)
    elif shot=='G1':
        ml=ML('C2')
        def upd(t):
            q=ez(t/.12);PC.o.location=(-.30,4.25,SZ);sw=sn(t*3.2);dr(PC,1.2,t,kdp=0,root=((.004*sn(t*77),0,0),(.0,0,.25*sw)),spine=(-.06,0,.12*sw),neck=(-.05,0,0),head=(-.10-.08*ml(t),.08*sn(t*8),.1*sw),naik=.5+.5*ml(t),cemas=-1.6,lid=-.45,senyum=-.7,jaw=.20+.80*ml(t),**{'hand.L':((.17,.02,PC.H['upperleg01.L'].z+.12),(1,.6,.1),(-.8,.3,-.4),(-.5,.0,-.5)),'curl.L':.4,'hand.R':((-.18+.20*sw,-.50,EP-.30),(-1,.3,-.5),(.0,-1,.05),(.2,0,-1)),'curl.R':(.7,.0,.9,.95,.95)});PW.o.location=(.62,4.75,SZ);dr(PW,2.6,t,kdp=0,head=(0,0,-.35),naik=1.4,lid=-.7,cemas=.9,jaw=.25,senyum=-.3);km_(lp((.04,3.05,1.22),(.0,3.16,1.26),t/2.2),(-.10,4.3,SZ+EP-.16),20,6,.10)
    else:
        ml=ML('C3');PG=inst(piringk(1));SPR=[inst(piringk(i%4),(x,y,.012+(.291 if y>4 else 0)),i) for i,(x,y) in enumerate(((-1.2,2.6),(.9,2.9),(-.4,3.3),(1.6,2.2)))];JT=[inst(kursih(),(x,y,z),r) for x,y,z,r in((-1.6,2.9,.22,(pi/2,0,.4)),(1.55,3.1,.22,(pi/2,0,-.8)),(-.75,2.3,.22,(pi/2,0,2.4)))];MTR.location=(-9,0,0)
        def upd(t):
            w=t*21;a_=.35*math.exp(-t*.5);PG.location=(.30,3.05,.03+.05*a_);PG.rotation_euler=(a_*sn(w),a_*cs(w),t*3);sw=sn(t*5);dr(PC,1.2,t,kdp=0,root=((0,0,.05*abs(sn(t*9))),(.0,0,.35)),spine=(.06,0,.05*sw),neck=(-.03,0,0),head=(-.08-.06*ml(t),0,.1),naik=1.2,cemas=1.1,lid=-.7,senyum=-.5,jaw=.18+.85*ml(t),**{'hand.R':((-.20+.05*sw,-.50,EP+.03+.05*sn(t*11)),(-1,.3,-.5),(.1,-1,.15),(.2,0,-1)),'curl.R':(.7,.0,.9,.95,.95),'hand.L':((.30,-.12,EP+.10+.05*sn(t*12)),(1,.3,-.2),(.2,-.2,1),(-.3,-1,0)),'curl.L':.12})
            j=.004*sn(t*80);dr(PW,2.6,t,kdp=0,root=((j,0,0),(0,0,0)),spine=(-.05,0,0),neck=(-.04,0,0),head=(-.10,.05*sn(t*6),.0),lid=-1.,naik=1.8,cemas=1.5,senyum=-.8,jaw=.92+.08*sn(t*40),**{'hand.L':((.090,-.115,EW-.075),(1,.25,-.7),(-.12,.0,1),(-1,.25,0)),'hand.R':((-.090,-.115,EW-.075),(-1,.25,-.7),(.12,.0,1),(1,.25,0)),'curl.L':.05,'curl.R':.05});km_(lp((.06,2.35,1.12),(.04,2.95,1.42),ez(t/3)),lp((0,4.7,1.30),(.03,4.6,SZ+EP-.16),ez(t/3)),24,8,-.05)
elif shot=='G2':   # satu tangan naik... lalu satu tenda
    LT_=rame((),('duduk','dudukA'));LT_+=[Latar('lat2',-1.1,-4.3,2.9,('diri','angkat')),Latar('tw4',1.9,-4.2,-2.9,('diri','angkat')),Latar('tm2',3.0,-1.2,2.6,('diri','angkat')),Latar('tw2',3.0,.5,2.5,('diri','angkat'))];rg_=np.random.default_rng(6);TA=[W_['G2b']+.05+1.0*rg_.random() for _ in LT_];i0=min(range(len(LT_)),key=lambda i:abs(LT_[i].b[0]-.8)+abs(LT_[i].b[1]-.35));TA[i0]=W_['G2a']
    def upd(t):
        for i,q in enumerate(LT_):
            n=t>TA[i];d='diri' in q.M;q.pose(('angkat' if n else 'diri') if d else ('dudukA' if n else 'duduk'));q.goyang(t,1+2*n);q.o.location.z=.05*math.exp(-7*(t-TA[i]))*abs(sn((t-TA[i])*16)) if n else 0
        z=ez((t-W_['G2b']+.15)/.35)
        for q in LT_:q.o.hide_render=z<.3 and abs(q.b[0]-.8)<.1 and q.b[1]>1.2
        km_(lp((.40,1.62,1.56),(.05,4.15,2.05),z),lp((.8,.35,1.12),(.0,-1.6,.85),z),lerp_(34,20,z),10,.0)
elif shot=='G3':   # MC ikut ngaku
    Q_=mc();Q_.o.location=(-1.15,4.35,.291);MK=inst(mikm());ml=ML('M2');EM=Q_.eyeC[0].z;inst(sepiker(),(-2.35,4.0,.0),.3)
    def upd(t):
        te=W_['M2']+W_['dM2'];q=ez(t/.2);z=ez((t-te+.35)/.15);dr(Q_,1.7,t,kdp=1,spine=(.03,0,0),head=(.04-.05*ml(t),-.12,.10),look=(.12*sn(t*2.5),0),jaw=.04+.45*ml(t),senyum=1.0+.5*z,naik=1.2,cemas=1.2,lid=-.2,**MICP(Q_),**{'hand.L':((.25,-.10,EM-.45+.62*q),(1,.3,-.4),(.05,-.1,1),(-.1,-1,0)),'curl.L':.06});genggam(Q_,MK,'.R',.055);km_(lp((-.95,3.15,.291+EM+.0),(-1.02,3.32,.291+EM-.02),t/4.7),(-1.12,4.35,.291+EM-.06),26,6,-.06)
elif shot=='G4':   # KABUUUR
    I_=heboh_();I_.o.location=(1.0,.35,0);I_.o.rotation_euler=(0,0,pi);EI=I_.eyeC[0].z;ml=ML('I3');LT_=[Pelari(i,x,y,None,0) for i,(x,y) in enumerate(((.3,-1.4),(1.7,-1.0),(-.5,-.6),(-1.4,-1.7),(2.0,-2.3),(.7,-2.6),(-2.1,-.3),(-.7,-2.9),(1.45,-3.3),(-1.7,-3.4)))];inst(kursih(),(1.75,-.1,.22),(pi/2,0,.5));inst(kursih(),(.1,-.4,.22),(pi/2,0,2.))
    def upd(t):
        g=W_['G4'];q=ez((t-g)/.10);r_=ez((t-1.05)/.25)
        for i,p in enumerate(LT_):p.di(t,(pi if t<g+.1 else (i*2.4+t*3)%6.28 if t<.9 else 0));p.L.o.location.x+=.5*sn(t*3+i)*(t>g+.1);p.L.o.location.y-=2.6*max(0,t-.9)
        I_.o.location=(1.0,.35-3.5*max(0,t-1.15),.05*abs(sn(t*15))*(1-r_));I_.o.rotation_euler=(0,0,pi+pi*r_)
        if t>1.05:lariw(I_,t*17)
        else:rokikut_awal(I_) if hasattr(I_,'rk0') else None;dr(I_,2.7,t,kdp=0,root=((.008*sn(t*75),0,0),(0,0,0)),spine=(.05*q,0,.0),neck=(.06*q,0,0),head=(-.10*q,.12*sn(t*13),0),jaw=.02+1.0*max(q*(t<1.0),ml(t)),lid=-1.*q,naik=1.8*q,cemas=.9*q,**{'hand.L':((.16,-.20,EI-.02),(1,.3,-.5),(-.2,.1,1),(-.9,.3,0)),'hand.R':((-.16,-.20,EI-.02),(-1,.3,-.5),(.2,.1,1),(.9,.3,0)),'curl.L':.1,'curl.R':.1})
        km_(lp((.86,1.62,1.36),(.92,1.14,1.40),q),lp((.98,.3,1.36),(.5,-1.5,1.15),r_),22,6,.13*q)
if shot in('H1','H2','H3','H4'):   # lari massal
    G=gang();DK_=[inst(piringk(i%4),(R.uniform(-2.6,1.4),-9.5-R.random()*18,.012),i) for i in range(9)];JT=[inst(kursih(),(x,y,.22),(pi/2,0,r_)) for x,y,r_ in((-2.9,-10.6,.5),(1.35,-13.2,2.),(-2.6,-17.4,1.1))];PG_=lambda L:[Pelari(i,*p) for i,p in enumerate(L)]
if shot=='H1':   # keluar dari gerbang
    LS=PG_([(-0.62, -5.6, 'piring', 3.4), (0.62, -4.78, 'galon', 3.4), (0.0, -3.96, 'piring', 3.4), (-0.62, -3.14, 'kursi', 3.4), (0.62, -2.32, 'ompreng', 3.4), (0.0, -1.5, 'kipas', 3.4), (-0.62, -0.68, 'piring', 3.4), (0.62, 0.14, 'kardus', 3.4), (0.0, 0.96, 'piring', 3.4), (-0.62, 1.78, 'sapu', 3.4), (0.62, 2.6, 'piring', 3.4), (0.0, 3.42, 'piring2', 3.4), (-0.62, 4.24, 'kursi', 3.4), (0.62, 5.06, 'piring', 3.4), (0.0, 5.88, 'piring', 3.4), (-0.62, 6.7, 'galon', 3.4), (0.62, 7.52, 'piring2', 3.4), (0.0, 8.34, 'kursi', 3.4)]);X0=[p.x for p in LS]
    def upd(t):
        for i,p in enumerate(LS):p.di(t+1.15);y=p.L.o.location.y;p.L.o.location.x=X0[i]+(X0[i]*1.7+.25*sn(i*2.1)-.35)*ez((-6.8-y)/4);x_=p.L.o.location.x;cx=-.55+.1*t/2.6;d_=y-(-13.4-2.9*min(1,t/2.6));p.L.o.location.x=x_+((min(x_,cx-1.1) if i%2==0 else max(x_,cx+1.1))-x_)*ez((3.-d_)/1.9) if abs(x_-cx)<1.1 else x_   # nyamping, jangan nembus kamera
        km_(lp((-.55,-13.4,1.55),(-.45,-16.3,1.45),t/2.6),(-.25,-7.6,1.10),25,18,.05*sn(t*3))
elif shot=='H2':   # ibu ompreng: kuahnya!
    Q_=ibuompreng();OM=inst(ompreng(),s=1.08);ml=ML('O1');EI=Q_.eyeC[0].z;LS=PG_([(-1.35,-7.9,'piring',3.),(1.05,-7.5,'galon',3.),(-.75,-6.9,'kursi',3.),(.45,-6.6,'piring2',3.),(-1.9,-6.6,'kardus',3.),(1.5,-6.2,'piring',3.),(-.1,-5.7,'piring',3.)]);kh=terbang(18,(0,0,0),7,(.5,.4),(.5,1.5),lambda i:sph('kh',(0,0,-9),.007+.004*(i%3),mat('kuahr',(.55,.22,.04),.1,coat=1)),2.0)
    def upd(t):
        [p.di(t) for p in LS];w=t*2*pi*2.7;y=-9.3-3.*t;Q_.o.location=(-.18+.10*sn(t*4),y,.04*abs(sn(w)));Q_.o.rotation_euler=(0,.05*sn(w),.10*sn(t*5));z=.95;lariw(Q_,w,head=(-.02,.10*sn(w),.25*sn(t*6)),jaw=.12+.75*ml(t),lid=-.8,naik=1.7,cemas=1.3,**{'hand.L':((.175,-.40,z),(1,.3,-.6),(-.2,-1,.05),(-.3,0,1)),'hand.R':((-.175,-.40,z),(-1,.3,-.6),(.2,-1,.05),(.3,0,1)),'curl.L':.35,'curl.R':.35});OM.location=Q_.o.location+V((.05*sn(w*.5),-.45,z+.018+.018*abs(sn(w))));OM.rotation_euler=(.30+.12*sn(w),.16*sn(w*.5+1),.1*sn(t*5));kh(t-.1,-9)
        for o in list(bpy.data.objects):
            if o.name.startswith('kh') and o.location.z>-1:o.location=o.location+OM.location
        km_((-.05+.1*sn(t*3),y-1.72,1.66),(-.14,y,EI-.22),24,7,.09*sn(t*4.5))
elif shot=='H3':   # parade dari samping
    LS=PG_([(-1.0,-8.0,'kipas',3.),(-1.25,-9.35,'piring',3.),(-.9,-10.5,'galon',3.),(-1.5,-6.7,'kursi',3.),(-1.0,-11.8,'piring',3.),(-.7,-5.5,'kardus',3.),(-1.9,-8.8,'sapu',3.),(-2.1,-10.2,'piring2',3.),(-2.0,-7.3,'ompreng',3.),(-2.2,-11.6,'piring',3.),(-1.2,-4.3,'piring',3.),(-2.2,-5.7,'piring',3.),(-1.2,-12.9,'kursi',3.),(-1.8,-13.6,'piring2',3.)])
    AY,AK,AS=ayam();AY.scale=(1.1,)*3
    def upd(t):
        [p.di(t) for p in LS];y=-9.0-3.*t+1.1*t;w=t*30;AY.location=(-.20,y-.60-.25*t,.17+.07*abs(sn(w*.6)));AY.rotation_euler=(-.15,.12*sn(w*.6),0);AK.rotation_euler=(.25*sn(w*.6),0,-.5);[setattr(o,'rotation_euler',(0,(-1)**i*-(.8+.5*sn(w)),0)) for i,o in enumerate(AS)];km_((1.62,y-.9,1.12),(-1.1,y+.05,1.02),25,20,-.05+.03*sn(t*5))
elif shot=='H4':   # MC sambil lari tetep jadi MC
    Q_=mc();MK=inst(mikm());ml=ML('M3');EM=Q_.eyeC[0].z;K=kamub();EK=K.eyeC[0].z;TP,TL=tumpuk(12,1);kr=keringat(K);LS=PG_([(-1.7,-9.2,'piring',3.),(1.3,-8.6,'galon',3.),(-1.0,-7.5,'kursi',3.),(.15,-7.1,'piring',3.),(-2.2,-7.4,'kardus',3.),(1.2,-7.0,'piring',3.),(-.5,-6.2,'sapu',3.),(.6,-5.7,'piring2',3.)])
    def upd(t):
        [p.di(t) for p in LS];w=t*2*pi*2.6;y=-10.2-3.*t;Q_.o.location=(-.52,y,.04*abs(sn(w)));Q_.o.rotation_euler=(0,.04*sn(w),.06*sn(w));lari2(Q_,w,1.,head=(-.05,.10*sn(w),.12*sn(t*4)),jaw=.06+.50*ml(t),senyum=1.4,naik=.9,cemas=-.2,lid=-.05,**MICP(Q_,-.02,-.17));genggam(Q_,MK,'.R',.055)
        w2=w+2;y2=y+.62;K.o.location=(.42+.10*sn(t*5),y2,.04*abs(sn(w2)));K.o.rotation_euler=(0,.05*sn(w2),.10*sn(t*5));z=.98;lari2(K,w2,1.,head=(-.12,.10*sn(w2),0),jaw=.75,lid=-.8,naik=1.7,cemas=1.4,**{'hand.L':((.12,-.36,z),(1,.3,-.6),(-.5,-1,.0),(-.1,0,1)),'hand.R':((-.12,-.36,z),(-1,.3,-.6),(.5,-1,.0),(.1,0,1)),'curl.L':.25,'curl.R':.25});kr(t,1.);TP.location=K.o.location+V((0,-.40,z+.03));q=.10*sn(t*5.5);TP.rotation_euler=(.04*sn(w2),q,0)
        for i,o in enumerate(TL):o.location=(.006*sn(i*2.3)+.0045*i*i*.12*sn(t*5.5),.006*cs(i*1.7),.021*i+.004*abs(sn(w2+i*.3))*i*.4)
        km_((-.10,y-1.85,1.30),(-.08,y+.25,EM-.20),23,9,-.07+.05*sn(t*4))
if shot in('J1','J2','J3','J4'):   # motor pengantin dibawa kabur
    PV=emp();MT=motor((0,-.62,0),0,False);MT.parent=PV;SP,BC=supirm(),bonceng();helmm(SP,(.75,.04,.03));helmm(BC,(.05,.25,.70));ES,EB_=SP.eyeC[0].z,BC.eyeC[0].z;PRN=inst(piringp(1.,1),(0,0,0))
    for h in(SP,BC):h.o.parent=MT
    def naikm(t,s1,s2,pr=1):   # duduk boncengan; pembonceng megang piring rendang
        dudukmotor(SP,**s1);hz=BC.H['upperleg01.L'].z;fz=BC.H['foot.L'].z;b=dict(root=((0,.60,.93-hz),(.04,0,0)),spine=(.10,0,0));b.update({'foot.L':((.17,.30,.34+fz),(.6,-1,.2)),'foot.R':((-.17,.30,.34+fz),(-.6,-1,.2)),'hand.L':((.15,.02,1.02),(1,.4,-.4),(-.75,-.6,.0),(0,1,0)),'curl.L':.5,'hand.R':((-.34,.22,1.20),(-1,.4,-.7),(-.4,-.7,.1),(0,0,1)),'curl.R':.2});b.update(s2);diri(BC,**b)
        if pr:up();q=BC.o.matrix_world;PRN.location=q@(BC.pm['finger3-1.R'].translation*.7+BC.pm['wrist.R'].translation*.3)+(q.to_3x3()@V((0,0,.030)));PRN.rotation_euler=q.to_euler()
if shot=='J1':   # helm dulu, baru kabur
    PV.location=(-.05,-3.1,0);LT_=[Pelari(i,x,y,b,2.6) for i,(x,y,b) in enumerate(((-1.7,-1.6,'piring'),(1.5,-1.2,'kursi'),(-2.3,.6,None),(2.1,.8,'piring'),(1.2,1.9,None),(-1.2,2.4,'sapu')))];[inst(kursih(),(x,y,.22),(pi/2,0,r_)) for x,y,r_ in((-1.5,-2.2,.6),(1.5,-2.0,1.9),(1.9,-1.2,3.),(-2.2,-1.0,2.))]
    def upd(t):
        [p.di(t) for p in LT_];tg_=W_['J1'];v=RP(t,.8,.95)*.006;k=ez((t-tg_)/.1);PV.location=(-.05+v*sn(t*95),-3.1-2.2*max(0,t-tg_),v*abs(sn(t*83)));PV.rotation_euler=(-.25*k,0,0);n=1-ez((t-.52)/.18);nd=.22*G_1(t,1.05,.12)
        naikm(t,dict(spine=(.04+.08*k,0,0),neck=(-.02,0,0),head=(-.04+nd,.0,.0),naik=.5+.7*k,cemas=-1.2,senyum=.9,lid=.12-.6*k,jaw=.03+.5*k,**({'hand.L':((.085,-.02,ES-.12-.02),(1,.2,-.5),(-.4,-.1,1),(-1,.2,0)),'hand.R':((-.085,-.02,ES-.12-.02),(-1,.2,-.5),(.4,-.1,1),(1,.2,0)),'curl.L':.4,'curl.R':.4} if t<.55 else {})),dict(head=(.0,-.30,.0+.0),neck=(0,-.25,0),spine=(.05,-.18,0),naik=1.6,cemas=1.4,lid=-.75,jaw=.10,senyum=-.8));km_(lp((-.86,-5.75,1.40),(-.80,-5.62,1.42),t/1.7),(-.16,-3.3,1.20),26,8,.09)
elif shot=='J2':   # wheelie keluar gerbang
    G=gang();LS=[Pelari(i,x,y,b,v) for i,(x,y,b,v) in enumerate(((-2.9,-10.5,'piring',2.8),(1.5,-10.4,'kursi',2.8),(-2.7,-12.0,'galon',2.8),(1.45,-13.,'piring',2.8)))]
    def upd(t):
        [p.di(t,.5*(1 if p.x>0 else -1)*ez(t/.3)*0) for p in LS];w=ez(t/.45);y=-5.2-4.6*t-1.2*t*t;x=-.15+.25*sn(t*4)*w;PV.location=(x,y,0);th=.80*w+.10*sn(t*7);PV.rotation_euler=(-th,.10*sn(t*4+1),.12*sn(t*4+.5))
        naikm(t,dict(spine=(.20,0,0),neck=(.20,0,0),head=(.25,0,.05*sn(t*20)),jaw=.95,lid=-.6,naik=1.6,cemas=-.5,senyum=1.2),dict(spine=(.25,-.0,0),neck=(.10,-.22,0),head=(.20,-.32,0),jaw=.12,lid=-1.,naik=1.8,cemas=1.5,senyum=-1.));km_(lp((-2.35,-9.6,.75),(-2.45,-12.9,.85),ez(t/1.5)),(x,y+.45,1.10),24,14,-.10)
elif shot=='J3':   # ayam di tengah jalan
    G=gang();AY,AK,AS=ayam();T3=W_['J3'];MB_=[]
    def upd(t):
        y=-9.5-5.5*t;PV.location=(-.35+.3*sn(t*6),y,0);PV.rotation_euler=(-.55-.15*sn(t*8),.10*sn(t*7),.10*sn(t*6));naikm(t,dict(spine=(.2,0,0),neck=(.15,0,0),head=(.2,0,0),jaw=1.,lid=-1.,naik=1.8,cemas=1.4),dict(neck=(.10,-.22,0),head=(.15,-.32,0),jaw=.12,lid=-1.,naik=1.8,cemas=1.5,senyum=-1.));q=ez((t-T3+.14)/.12);k=ez((t-T3)/.06);AY.location=(-.62,-17.4,.17+.10*k*abs(sn(t*20)));AY.rotation_euler=(-.35*k,0,pi*(1-q)+.12*q);AK.rotation_euler=(-.35*k+.05*sn(t*40)*k,0,.0);AK.scale=(1+.25*k,)*3;[setattr(o,'rotation_euler',(0,(-1)**i*-(1.3+.4*sn(t*55))*k,0)) for i,o in enumerate(AS)]
        km_(lp((-.40,-18.45,.36),(-.55,-18.02,.33),ez((t-T3+.1)/.15)),lp((-.45,-15.5,.75),(-.55,-16.6,.52),ez((t-T3+.1)/.2)),24,9,.10)
elif shot=='J4':   # oleng, gubrak, plung
    G=gang();AY,AK,AS=ayam();T4,TP_=W_['J4'],W_['J4p'];CPR=mat('cprt',(.17,.18,.15),.06,coat=1);c1=terbang(110,(2.5,-17.0,-.2),3,(2.1,2.3),(1.2,5.2),lambda i:sph('cp',(0,0,-9),(.009,.013,.018,.032)[i%4],CPR,(.8,.8,1.5+.5*(i%3)),noise=.05,seed=i),.16);c2=terbang(90,(2.55,-18.0,-.2),8,(2.0,2.1),(1.2,4.6),lambda i:sph('cp',(0,0,-9),(.009,.013,.018,.034)[i%4],CPR,(.8,.8,1.5+.5*(i%3)),noise=.05,seed=i),.16);bk=terbang(12,(1.3,-16.2,.2),2,(1.3,1.2),(.8,2.2),lambda i:sph('nk',(0,0,-9),.012,NAS() if i%2 else RDG(),(1,1,.7)),.15)
    Z0={};ut=lambda t:min(1,t/T4)
    def upd(t):
        u=ut(t);x=-.6+2.05*u**1.8+.35*sn(t*9)*(1-u);y=-11.5-4.9*u;s_=max(0,t-T4);sl=1-math.exp(-3*s_);roll=.45*sn(t*10)*(1-.3*u) if t<T4 else 1.42*ez(s_/.16);PV.location=(x+.15*sl,y-.55*sl,.09*ez(s_/.16)+.10*abs(sn(s_*14))*math.exp(-7*s_));PV.rotation_euler=(-.35*(1-u),roll,.55*u+.9*sl)
        MK_=dict(jaw=1.,lid=-1.,naik=1.8,cemas=1.5)
        if t<T4:
            for h in(SP,BC):h.o.parent=MT;h.o.location=(0,0,0);h.o.rotation_euler=(0,0,0)
            naikm(t,dict(spine=(.1,0,0),head=(.1,.3*sn(t*10),0),**MK_),dict(neck=(0,-.2,0),head=(.1,-.3,0),**{**MK_,'jaw':.15}))
        else:
            for h,q0,q1,dl,sg in((SP,(x-.0,y-.3,.55),(2.55,-17.75,-1.05),.0,1),(BC,(x-.2,y+.3,.75),(2.5,-16.85,-1.05),.12,-1)):
                D_=TP_-T4+dl;v=min(1.25,s_/D_);p=V(q0).lerp(V(q1),v);p.z=q0[2]+(q1[2]-q0[2])*v+4.4*D_*D_*v*(1-v)*.95;h.o.parent=None;h.o.location=p;h.o.rotation_euler=(-2.3*min(1,v)*sg*.8,.5*sn(v*3)*sg,.8+3.6*v*sg);a_=sn(t*26+dl*30);diri(h,spine=(-.2,0,0),head=(-.1,0,0),**MK_,**{'hand.L':((.42,-.10+.2*a_,1.55),(1,.3,0),(.4,0,1),(0,-1,0)),'hand.R':((-.42,-.10-.2*a_,1.55),(-1,.3,0),(-.4,0,1),(0,-1,0)),'foot.L':((.20,-.25*a_-.1,.35),(.2,-1,.1)),'foot.R':((-.20,.25*a_-.1,.30),(-.2,-1,.1))});h.o.hide_render=False
                for o in h.o.children:
                    if v>=1.15 and o.name not in Z0:pass
            PRN.location=(x-.1,y,.7+2.6*s_-4.9*s_*s_*.6) if s_<.9 else (0,0,-9);PRN.rotation_euler=(s_*5,s_*3,0)
        c1(t-TP_-.10,-.2);c2(t-TP_,-.2);bk(t-T4,.02);AY.location=(-1.15,-17.6,.17+.12*abs(sn(t*13))*(t<1.8));AY.rotation_euler=(0,0,1.9);AK.rotation_euler=(-.1*(t<1.7)+.05*sn(t*30),0,.0);[setattr(o,'rotation_euler',(0,(-1)**i*-(1.1+.5*sn(t*48))*(t<1.8),0)) for i,o in enumerate(AS)]
        km_(lp((-1.55,-19.6,1.05),(-.95,-19.5,.98),ez(t/1.4)),lp((-.2,-14.5,.75),(1.75,-17.0,.25),ez((t-.45)/.55)),lerp_(21,30,(t-.9)/.6),12,.10-.16*ez((t-T4)/.2))
        for h in(SP,BC):   # sudah tenggelam: jangan tembus dasar got
            if t>=T4 and h.o.location.z<-1.0:h.o.location.z=-3
elif shot=='J5':   # nongol di got: ...Rendangnya aman?
    G=gang();SP,BC=supirm(),bonceng();helmm(SP,(.75,.04,.03));helmm(BC,(.05,.25,.70));AY,AK,AS=ayam();T5,T6=W_['J5'],W_['J5a'];ml=ML('S1');lm=mat('lumpur',(.13,.13,.125),.22,noise=.3,scale=25,bump=.5,bscale=60,coat=.6);ES,EB_=SP.eyeC[0].z,BC.eyeC[0].z;PRN=inst(piringp(1.,1),(0,0,0));RG=[bub('rg',[(1,.0),(1.05,.012),(1.12,.0)],bpy.data.materials['airgt'],None,40) for _ in range(6)];up()
    MS_=[box('mtr',(0,0,-9),(.1,.1,.1),lm)];MTJ=motor((1.55,-13.9,.12),.6,False);MTJ.rotation_euler=(0,1.42,.5)
    for h,sd in((SP,1),(BC,2)):   # lumpur di muka & helm
        rg_=np.random.default_rng(sd);vs=[];fs=[]
        for i in range(18):
            x=rg_.uniform(-.075,.075);z=h.eyeC[0].z+rg_.uniform(-.11,.06)
            if abs(abs(x)-abs(h.eyeC[0].x))<.024 and abs(z-h.eyeC[0].z)<.022 or (abs(x)<.03 and -.085<z-h.eyeC[0].z<-.05):continue
            r=h.bv.ray_cast(V((x,-.6,z)),V((0,1,0)))[0]
            if r:a_,f_=ell(tuple(r),(rg_.uniform(.004,.012),.0022,rg_.uniform(.004,.013)),10,6);b_=len(vs);vs+=a_;fs+=[tuple(b_+k for k in q) for q in f_]
        for i in range(6):a_=rg_.uniform(0,6.28);b_=rg_.uniform(.3,1.4);e=h.eyeC[0];p=(.098*cs(a_)*cs(b_),float(h.headP[:,1].mean())+.12*sn(a_)*cs(b_),e.z+.035+(h.top-e.z)*sn(b_));A_,f_=ell(p,(.028,.028,.016),10,6);c_=len(vs);vs+=A_;fs+=[tuple(c_+k for k in q) for q in f_]
        h.headobj('lmp',vs,fs,lm,0)
    def upd(t):
        X1,Y1,X2,Y2=2.42,-17.55,2.60,-16.80
        for h,x,y,e_,t0,s in((SP,X1,Y1,ES,T5,1.),(BC,X2,Y2,EB_,T5+.17,2.)):
            q=ez((t-t0)/.16);o_=.05*math.exp(-3*max(0,t-t0))*sn((t-t0)*14);h.o.location=(x,y,-.24-e_+.275-.60*(1-q)+o_+.008*sn(t*2+s));h.o.rotation_euler=(0,0,-1.05 if h is SP else -.95)
        te=W_['S1']+W_['dS1'];lk=ez((t-W_['S1']+.45)/.2);k6=ez((t-T6-.28)/.08);dr(SP,.9,t,kdp=1,head=(-.10-.04*ml(t)+.06*k6,.08,.42*lk*(1-k6)),neck=(0,0,.15*lk),naik=.8+.5*k6,cemas=1.2,lid=.05-.5*k6,jaw=.03+.42*ml(t),senyum=-.5,look=(.12*lk*(1-k6),.14*k6))
        u6=ez((t-1.05)/.35);dr(BC,2.2,t,kdp=1,head=(-.12,0,.06),naik=1.8,cemas=1.5,lid=-.85,jaw=.08,senyum=-1.2,look=(-.05,0),**{'hand.R':((-.30,-.10,EB_-.35+.42*u6),(-1,.3,-.5),(-.3,-.3,.9 if u6<.5 else .1),(0,0,1)),'curl.R':.15,'hand.L':((.1,-.2,1.),(1,.3,-.5),(0,-1,0),(0,0,-1))});q=BC.o.matrix_world;up();PRN.location=(BC.o.matrix_world@(BC.pm['finger3-1.R'].translation))+V((0,0,.03));PRN.rotation_euler=(.05*sn(t*3),.06*sn(t*2.3),0)
        v=RP(t,T6-.05,T6+.30);A0_=V((1.35,-16.35,.17));A1_=kpl(SP,(0,float(SP.headP[:,1].mean()),SP.top+.175));AY.location=lp(A0_,A1_,v)+V((0,0,.55*4*v*(1-v)*.6)) if v<1 else A1_;AY.rotation_euler=(0,0,lerp_(-1.2,-.75,v));AK.rotation_euler=(.12*sn(t*7),0,.4*sn(t*2.5)*(v>=1));[setattr(o,'rotation_euler',(0,(-1)**i*-(1.2+.4*sn(t*50))*(0<v<1),0)) for i,o in enumerate(AS)]
        for i,o in enumerate(RG):v_=(t*.55+i/6)%1;o.location=((X1,Y1,-.236) if i%2 else (X2,Y2,-.236));s_=.13+.26*v_;o.scale=(s_,s_,max(.01,.6*(1-v_)))
        km_(lp((1.32,-18.50,.66),(1.42,-18.36,.60),ez(t/3.5)),(2.42,-17.28,.10),25,8,-.05)
elif shot=='Z1':   # penutup: siapa yang pernah? semua angkat tangan
    G=gang();K=kamub();duduki(K,-.45,-17.6,0);EK=1.17;TP,TL=tumpuk(13);TP.location=(-1.02,-17.6,.462);inst(kursih(),(-1.02,-17.6,0),0);PG=inst(piringp(.25,1));LT_=[Latar(SMW[(i*4)%11],x,y,r_,('piring','angkat')) for i,(x,y,r_) in enumerate(((-2.0,-16.5,.15),(-1.15,-16.1,.05),(.35,-16.2,0),(1.2,-16.5,-.1),(-2.65,-15.4,.2),(-1.65,-14.9,.1),(-.5,-15.0,.0),(.75,-14.9,-.1),(1.7,-15.2,-.2),(-.1,-13.8,0)))];AY,AK,AS=ayam()
    def upd(t):
        k=W_['K1']
        for i,q in enumerate(LT_):n=t>k+.5+.09*((i*7)%10);q.pose('angkat' if n else 'piring');q.goyang(t,2);q.o.location.z=.06*abs(sn(t*8+i))*n
        q=ez((t-k-.25)/.2);w=t*2*pi*2.4;ds(K,.3,t,g=(0,0,.012*abs(sn(w))*q),spine=(.05,0,.04*sn(t*3)),neck=(.0,0,0),head=(-.02,.12*sn(t*3.1),0),naik=1.2,cemas=.5,lid=-.25,senyum=1.5,jaw=.10+.12*abs(sn(t*11)),**{'hand.R':(tuple(V((-.12,-.32,.80)).lerp(V((-.24+.03*sn(t*13),-.08,EK+.32)),q)),(-1,.2,-.3),(.02,-.1,1),(0,-1,0)),'curl.R':.06,'hand.L':((.12,-.27,.78),(1,.35,-.5),(-.7,-.75,.05),(0,0,1)),'curl.L':.25});telapak(K,PG,'.L',.028);PG.location+=V((-.02,-.04,0));AY.location=(.22,-17.95,.17);AY.rotation_euler=(0,0,.5);AK.rotation_euler=(.5*max(0,sn(t*6)),0,0);TP.rotation_euler=(0,.03*sn(t*5),0);km_(lp((-.35,-19.6,1.08),(-.40,-19.15,1.18),ez(t/4)),(-.42,-17.4,1.14),24,9,.03)
if shot in('T0','T1','T2','T3'):
    N1['full']=1;box('lt',(0,0,-.05),(8,8,.1),mat('lt',(.4,.3,.2),.9),0);box('bg',(0,2,1.5),(8,.1,5),mat('bg',(.45,.5,.55),.9),0);light('AREA',(-1.5,-3,3),(0,0,1.2),160,2,(1,.95,.88));dunia((.7,.75,.85),.6)
    L={'T0':(kamub,mc,pengantinp),'T1':(pengantinw,penerima,heboh_),'T2':(supirm,bonceng,bapaknangis),'T3':(kamub,)}[shot];Q=[f() for f in L]
    for i,h in enumerate(Q):h.o.location=((i-(len(Q)-1)/2)*.62,0,0)
    def upd(t):
        [diri(h,naik=.5*(t>0),jaw=.4*(t>0),senyum=.6) for h in Q];cam((0,-4.2,1.25),(0,0,.95),50 if len(Q)>1 else 80,None) if t<.5 else cam((0,-2.2,1.55),(0,0,1.42),50,None)
elif shot[:3]=='PG_':
    N1['full']=1;panggang(shot[3:]);sys.stdout.flush();os._exit(0)
elif shot=='FT':   # foto nikah untuk pigura
    N1['full']=1;box('bg',(0,1.0,1.5),(5,.1,4),mat('bgf',(.62,.42,.18),.95,noise=.3,scale=1.5),0);light('AREA',(-1.2,-2.5,2.6),(0,0,1.2),140,1.6,(1,.94,.86));light('AREA',(1.8,-2.2,1.6),(0,0,1.2),60,1.6,(.9,.95,1));dunia((.6,.62,.7),.4);pp_,c_=pengantinp(),pengantinw();pp_.o.location=(-.22,0,0);c_.o.location=(.24,-.02,0);pp_.o.rotation_euler=(0,0,.15);c_.o.rotation_euler=(0,0,-.2);b_=0
    def upd(t):diri(pp_,senyum=1.3,jaw=.12,naik=.5,head=(0,.12,0));diri(c_,senyum=1.1,naik=.5,head=(0,-.15,0));cam((0,-2.7,1.45),(0,0,1.32),62,None)
elif shot in('S1','S2','S3','S4'):
    if shot in('S1','S2'):
        G=tenda();kursikan([(x,y,pi) for y in(-3.4,-2.5,-1.6,-.7,.2,1.1,2.0) for x in(-2.6,-2.0,-1.4,-.8,.8,1.4)])
        def upd(t):cam(*(((.4,-5.6,1.7),(0,3,1.35),20) if shot=='S1' else ((-.6,1.8,1.6),(1.6,-1.8,1.0),22)),None)
    elif shot=='S3':
        G=gang()
        def upd(t):cam((-1.3,-13.2,1.5),(-.1,-6,1.75),24,None)
    else:
        N1['full']=1;box('lt',(0,0,-.05),(8,8,.1),mat('lt',(.5,.42,.32),.9),0);box('bg',(0,2,1.5),(8,.1,5),mat('bg',(.45,.5,.55),.9),0);light('AREA',(-1.5,-3,3),(0,0,.4),120,2,(1,.95,.88));dunia((.7,.75,.85),.6);K_=kipas((-.9,.3,0));inst(kursih(),(-.25,.4,0),2.6);inst(galon(),(.25,.3,0));inst(kardusair(),(.72,.35,0),.3);o=inst(sapum(),(1.15,.4,.25));o=inst(ompreng(),(-.35,-.55,.10),(.5,0,0));o=inst(piringp(1.,1),(.10,-.6,.05),0);inst(piringk(1),(.42,-.6,.05));inst(mikm(),(.62,-.6,.0));inst(sepiker(),(1.6,.9,0));inst(pemanas(0),(.95,-.35,0),.2)
        def upd(t):cam((0,-3.6,1.5),(.1,0,.50),44,None) if t<.5 else cam((0,-2.0,1.0),(.0,-.5,.10),50,None)
elif shot in('S5','S6'):
    if shot=='S5':
        G=tenda();PS=[(x,y,pi) for y in(-3.4,-2.5,-1.6,-.7,.2,1.1,2.0) for x in(-2.6,-2.0,-1.4,-.8,.8,1.4)];kursikan(PS);LT_=penonton(PS,('duduk','dudukA','dudukN','dudukM'))
        def upd(t):
            for i,q in enumerate(LT_):q.pose(('duduk','dudukA','dudukN','dudukM')[i%4 if t>.5 else 0]);q.goyang(t)
            cam((-.6,3.6,1.7),(.3,-1.8,1.0),22,None)
    else:
        G=gang();LT_=[Latar(SMW[i],-2.6+.52*i,-10+(i%3)*.7,0,('lari0','lari3','bawa1','bawa5')) for i in range(11)]
        def upd(t):
            for i,q in enumerate(LT_):q.pose(('lari0','lari3','bawa1','bawa5')[(i+(t>.5))%4])
            cam((-.2,-14.5,1.4),(0,-9,1.1),30,None)
elif shot=='BANGUN':
    N1['full']=1;simpanan('kota',kotaA) if 'A' in os.environ['BG'] else simpanan('kota2',kotaB);sys.stdout.flush();os._exit(0)
elif shot=='TH':   # gambar thumbnail: kepergok di pelaminan sambil meluk tumpukan piring
    SZ=.291;tenda(1,1);PC=pengantinp();PW=pengantinw();K=kamub();EK=K.eyeC[0].z;EP=PC.eyeC[0].z;EW=PW.eyeC[0].z;kr=keringat(K);TP,TL=tumpuk(13,1)
    def upd(t):
        K.o.location=(.0,3.0,SZ);PC.o.location=(-.47,3.72,SZ);PC.o.rotation_euler=(0,0,.55);PW.o.location=(.49,3.76,SZ);PW.o.rotation_euler=(0,0,-.40);z=.93
        dr(K,.3,.2,kdp=0,spine=(-.03,0,0),head=(-.04,.0,.10),look=(.30,0),jaw=.34,lid=-.75,naik=1.7,cemas=1.5,senyum=1.3,**{'hand.L':((.12,-.36,z),(1,.3,-.6),(-.5,-1,.0),(-.1,0,1)),'hand.R':((-.12,-.36,z),(-1,.3,-.6),(.5,-1,.0),(.1,0,1)),'curl.L':.25,'curl.R':.25});kr(.8,1.)
        TP.location=K.o.location+V((0,-.40,z+.03));TP.rotation_euler=(0,.05,0)
        for i,o in enumerate(TL):o.location=(.010*sn(i*1.3),.006*cs(i*1.7),.021*i)
        dr(PC,1.2,.2,kdp=0,spine=(.05,0,.05),neck=(.05,0,.05),head=(.04,-.06,.12),naik=-.2,cemas=-1.7,lid=.02,senyum=-1.1,jaw=.55,**{'hand.L':((.02,-.36,EP-.10),(1,.2,-.6),(.80,-.60,.10),(-.5,-.3,-.8)),'curl.L':(.8,.0,.95,.95,.95)})
        dr(PW,2.6,.2,kdp=0,head=(-.02,.05,-.15),naik=1.9,cemas=1.2,lid=-.9,jaw=.85,senyum=-.6,**{'hand.L':((.105,-.10,EW-.10),(1,.2,-.6),(-.15,-.1,1),(-1,.1,0)),'hand.R':((-.105,-.10,EW-.10),(-1,.2,-.6),(.15,-.1,1),(1,.1,0)),'curl.L':.15,'curl.R':.15})
        km_((.0,1.72,SZ+EK-.02),(.0,3.,SZ+EK-.10),30,11,.0,.4)
