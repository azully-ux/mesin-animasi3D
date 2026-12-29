"""Adegan utama, semuanya dari mata kamu. Kamera diam; goyangan napas dan dorongan dibuat di penyusunan."""
MLT=lambda *k:mulut(*[(q,WK[q]) for q in k if q in WK and q in _VO])
_nol=lambda t:0
def suara_(*k):
    k=[q for q in k if q in WK and q in _VO];return MLT(*k) if k else _nol
MV2=lambda o:(MV.append(o),o)[1]
def POV(z=1.30,y=-.92):   # badan kamu tepat di bawah kamera; kepala dibuang
    h=remaja();h.o.location=(0,y,z-h.eyeC[0].z)
    for o in list(h.o.children):
        if any(q in o.name for q in('ramb','alis','mata','bulum','gigi','lidah')):o.hide_render=True;HM and None
    h.hilang=1;return h
def tgn(h,q,p,pol,arah,tlp):return {'hand'+q:(tuple(h.o.matrix_basis.inverted()@V(p)),pol,arah,tlp)}
def mm(x=.0,y=.98,z=-.40):   # Mamah duduk di seberang meja
    m=mamahh();m.o.location=(x,y,z);return m
def senter(p,q,e=26,s=.05,col=(.86,.93,1),sudut=.62):
    l=light('SPOT',p,q,e,s,col);l.data.spot_size=sudut;l.data.spot_blend=.75;return l
_ky=open('/home/user/animasi/remote3/dunia3.py').read().split('exec(_kc)')[0];exec(_ky+'exec(_kc)');kucing=lambda:oyen(0)
if shot[0]=='A' or shot in('C1',):
    ruangmalam();EVS={'A6':.95,'C1':.95}.get(shot,1.25);light('AREA',(-.4,.9,2.9),(.1,2.5,1.4),9,.7,(1,.66,.34))
    if shot=='A1':   # kue & Mamah
        m=mm();kue(-.24,.10,.72,7,1.);album3(.13,-.10,.735,'F4',None);ML=suara_('M1','NK2')
        ML=suara_('M1')
        def upd(t):v=ML(t);n=sn(t*1.6);diri(m,spine=(.06,0,.02*n),neck=(.04,0,0),head=(.05-.04*v,.05*n,.03*sn(t*1.1)),jaw=.03+.6*v,senyum=1.3,naik=.6,lid=kedip(1.2,t),look=(0,.0),**{'hand.L':((.055+.05*abs(sn(t*5.2)),-.44,1.24),(1,.3,-.7),(-.1,-.6,.8),(-1,0,0)),'hand.R':((-.055-.05*abs(sn(t*5.2)),-.44,1.24),(-1,.3,-.7),(.1,-.6,.8),(1,0,0)),'curl.L':.1,'curl.R':.1});cam((0,-.92,1.38),(0,.9,.98),35,None)
    elif shot=='A2':   # foto botak
        h=POV(1.36,-.98);e,P=album3(-.147,-.42,.75,'F0',None,rx=.30)
        def upd(t):n=.004*sn(t*2);diri(h,**tgn(h,'.R',(-.175,-.60,.72+n),(-1,-.2,-.6),(.35,.95,.1),(.55,0,.8)),**tgn(h,'.L',(.205,-.56,.735+n),(1,-.2,-.6),(-.35,.95,.1),(-.55,0,.8)),**{'curl.L':.45,'curl.R':.45});cam((0,-.86,1.36),(0,-.445,.76),46,None)
    elif shot=='A3':   # Oyen mendesis
        K=kucing();K.location=(.10,.10,.907);K.rotation_euler=(-.0,0,pi/2-.25);h=POV(1.45,-1.10)
        def upd(t):
            a=ez((t-.2)/.8)-1.2*ez((t-WK.get('desis',1.7))/.12);d=max(0,min(1,(t-WK.get('desis',1.7))/.1));K.location=(.06,.06+.10*d,.907);K.rotation_euler=(0,-.03*d+.006*sn(t*40)*d,pi/2-.25);diri(h,**tgn(h,'.R',(-.10,-.62+.16*a,.98+.03*a),(-1,-.2,-.6),(.18,.95,-.1),(.1,0,-1)),**{'curl.R':.15+.3*d});cam((0,-1.10,1.45),(.02,.05,.92),40,None)
    elif shot in('A4','A5','A6'):   # Mamah ketawa (A4, A5); A6 cemas
        cm_=shot=='A6';m=mm(y=.85);ML=suara_({'A4':'M3','A5':'M4','A6':'M6'}[shot])
        def upd(t):
            v=ML(t);n=sn(t*1.9)
            if cm_:diri(m,spine=(.07,0,.01*n),neck=(.04,0,0),head=(.02-.03*v,.04,-.05),jaw=.04+.55*v,senyum=-.9,naik=1.1,cemas=1.6,lid=max(-.32,kedip(1.4,t)),look=(0,.10))
            else:diri(m,spine=(.02,0,.03*n),neck=(.02,0,0),head=(-.02-.05*v,.10*n,.08+.04*sn(t*1.1)),jaw=.05+.7*v,senyum=1.6,naik=.6,lid=max(-.10,kedip(1.4,t)),look=(0,.10))
            cam((0,-.70,1.36),(0,.85,1.07),(58 if cm_ else 50 if shot=='A4' else 46),None)
    elif shot=='C1':   # Mamah baca tulisan: senyum hilang
        m=mm(y=.80);ft=MV2(emp());box('fbk',(0,0,0),(.19,.25,.002),mat('fbp',(.78,.74,.64),.55),0,par=ft);lembar(.17,.225,tekst('ftF8k',FTO('F8k')),ft,(0,.0025,0),(0,0,0),nm='f8') if 0 else None;q_=lembar(.17,.228,tekst('ftF8k',FTO('F8k')),ft,(0,0,.0022),(0,0,0),nm='f8');ML=suara_('M7');T0=WK.get('luntur',2.6)
        def upd(t):
            v=ML(t);k=ez((t-T0)/.9);g=.004*k*sn(t*31);diri(m,spine=(.08,0,0),neck=(.08,0,0),head=(.16-.02*v,0,.02*sn(t*1.3)*(1-k)),jaw=.03+.6*v*(1-k)+.12*k,senyum=1.1*(1-k)-1.1*k,naik=.4+.9*k,cemas=1.6*k,lid=-.35*k+kedip(1.2,t)*(1-k),look=(.05*sn(t*2.2)*(1-k),-.20),**{'hand.L':((.112+g,-.40,1.19),(1,.3,-.7),(-.45,-.45,.75),(-.6,.8,.0)),'hand.R':((-.112+g,-.40,1.19),(-1,.3,-.7),(.45,-.45,.75),(.6,.8,.0)),'curl.L':.5,'curl.R':.5})
            ft.location=(g,.80-.44,.845);ft.rotation_euler=(.80,0,0);cam((0,-.66,1.40),(0,.80,1.02),50,None)
elif shot[0]=='B':   # album: satu halaman satu foto; dorongan ke foto dibuat di penyusunan
    ruangmalam(terang={'4':1.,'5':.85,'6':.65,'7':.5,'8':.5}[shot[1]]);EVS=1.1;h=POV(1.36,-.98);e,P=album3(-.147,-.42,.75,('F8k' if shot=='B8' else 'F'+shot[1]),None,rx=.30)
    def upd(t):
        g=(.0015 if shot[1]<'6' else .004)*sn(t*(2 if shot[1]<'6' else 27));diri(h,**tgn(h,'.R',(-.175+g,-.60,.72),(-1,-.2,-.6),(.35,.95,.1),(.55,0,.8)),**tgn(h,'.L',(.205+g,-.56,.735),(1,-.2,-.6),(-.35,.95,.1),(-.55,0,.8)),**{'curl.L':.45,'curl.R':.45});cam((0,-.86,1.36),(0,-.445,.76),46,None)
elif shot in('C2','C3'):
    ruangmalam(meja=0,terang=.42);EVS=.95
    if shot=='C2':   # Mamah mundur ke tembok
        m=mamahh();ML=suara_('M8');light('AREA',(-.5,-.4,2.3),(0,1.4,1.4),9,.25,(1,.72,.45))
        def upd(t):
            v=ML(t);k=ez(t/1.4);g=sn(t*37)*.006;m.o.location=(.15,1.15+.95*k,.018*abs(sn(t*6))*(1-k));diri(m,spine=(-.06,0,g),neck=(-.04,0,0),head=(-.02-.03*v,.02,g*2),bahu=.12,jaw=.10+.65*v,senyum=-1.3,naik=1.4,cemas=2.,lid=-.55,look=(0,0),**{'hand.L':((.16+g,.17,1.02),(1,.6,-.2),(-.7,.3,-.4),(0,1,0)),'hand.R':((-.06+g,-.20,1.14),(-1,.3,-.7),(.75,-.1,.6),(.3,1,0)),'curl.L':.5,'curl.R':.3});cam((0,-.45,1.52),(.12,2.0,1.33),52,None)
    else:   # Oyen di kaki Mamah
        K=kucing();m=mamahh();m.o.location=(.32,1.95,0);diri(m);light('AREA',(-.3,-.1,1.9),(0,1.3,.3),5,.2,(1,.72,.45))
        def upd(t):d=ez(t/.12);K.location=(-.08,1.35,.187);K.rotation_euler=(0,.006*sn(t*41),pi/2-.12);cam((0,-.15,.95),(-.04,1.4,.26),44,None)
elif shot[0]=='D':
    if shot=='D1':   # ketuk pintu Mamah
        yb=lorong();EVS=.75;h=POV(1.52,.72);senter((.05,.95,1.80),(0,2.2,1.25),85,sudut=.95)
        def upd(t):k=abs(sn(t*8.5)) if (t%2.2)<1.1 else 0;diri(h,**tgn(h,'.R',(-.13,1.26+.09*k,1.44),(-1,-.2,-.8),(.15,.55,.85),(.1,1,-.3)),**{'curl.R':(.2,.85,.9,.9,.9)});cam((0,.72,1.56),(.0,2.2,1.22),34,None)
    elif shot=='D2':   # foto tergeletak terbalik di tegel
        lorong();EVS=.75;lembar(.20,.267,tekst('blk',FTO('BALIK'),.8,0),None,(.02,1.05,.006),(0,0,.32),nm='balik');senter((.1,.45,1.5),(0,1.05,0),9,.04,sudut=.5)
        def upd(t):cam((0,.62,1.05),(.01,1.07,0),40,None)
    elif shot=='D3':   # tulisan di balik foto
        lorong();EVS=.75;h=POV(1.42,.0);ft=MV2(emp((0,.36,1.12)));ft.rotation_euler=(.95,0,0);lembar(.235,.313,tekst('blk',FTO('BALIK'),.8,0),ft,(0,.045,0),nm='balik',lk=.008);senter((.0,.10,1.80),(0,.38,1.12),9,.04,sudut=.75)
        def upd(t):g=.0035*sn(t*29);ft.location=(g,.36,1.12);diri(h,**tgn(h,'.R',(-.172+g,.225,.985),(-1,-.2,-.6),(.45,.75,.45),(.8,0,.3)),**tgn(h,'.L',(.172+g,.225,.985),(1,-.2,-.6),(-.45,.75,.45),(-.8,0,.3)),**{'curl.L':.5,'curl.R':.5});cam((0,-.02,1.46),(0,.36,1.115),40,None)
    else:   # D4 D5 D6: album dalam gelap (umur 8, 10, 13)
        k_={'4':'F8','5':'FA','6':'FB'}[shot[1]];lorong();EVS=.75;h=POV(1.36,-.98);e,P=album3(-.147,-.42,.75,k_,None,rx=.30);senter((.10,-1.0,1.55),(0,-.42,.76),7,.04,sudut=.60)
        def upd(t):g=.004*sn(t*27);diri(h,**tgn(h,'.R',(-.175+g,-.60,.72),(-1,-.2,-.6),(.35,.95,.1),(.55,0,.8)),**tgn(h,'.L',(.205+g,-.56,.735),(1,-.2,-.6),(-.35,.95,.1),(-.55,0,.8)),**{'curl.L':.45,'curl.R':.45});cam((0,-.86,1.36),(0,-.445,.76),46,None)
elif shot[0]=='E':   # cermin
    yb=kamarcermin();EVS=1.25;light('AREA',(-1.0,-.6,2.6),(0,1.1,1.7),16,.35,(.50,.64,1));H_=hantu();H_.o.rotation_euler=(0,0,pi);H_.o.location=(0,1.95,-.10);light('AREA',(-.75,1.35,2.6),(0,1.95,1.6),11,.25,(.72,.84,1));light('AREA',(.9,2.6,2.2),(0,1.95,1.5),7,.3,(.45,.58,1));light('AREA',(.4,-.9,2.2),(0,1.1,1.5),5,.4,(.60,.72,1))
    TP=WK.get('putar',.6);LP=WK.get('_d',{}).get('E2',5.) if '_d' in WK else 5.
    if shot=='E1':   # cermin kelihatan: punggung
        def upd(t):dirih(H_,0,t=t);cam((.10,-1.30,1.55),(0,1.1,1.46),34,None)
    elif shot in('E2','E3','E5'):   # kepala berputar patah-patah
        if shot=='E3':
            K=bocah(sedih=1,s=1.10,nm='bocah2');K.o.location=(-.42,2.10,-.10)
        c0=[None]
        def upd(t):
            if shot=='E2':
                q=0
                for i in range(6):q+=ez((t-TP-i*.62)/.13)/6   # enam sentakan
                g=.02*sn(t*47)*(0<q<1);dirih(H_,pi*q+g,t=t,senyum=2.0*q)
            elif shot=='E5':
                k=1-math.exp(-7*t);H_.o.location=(.012*sn(t*61)*math.exp(-3*t),1.95-.16*k,-.10);dirih(H_,pi+.03*sn(t*53)*math.exp(-2*t),t=t,senyum=2.0+.5*k,jaw=.10+.75*ez((t-.45)/.5))
            else:
                k=ez((t-.4)/1.);dirih(H_,pi,t=t,jaw=.12);K.o.location=(-.50+.14*k,2.18-.10*k,-.10);diri(K,head=(-.04,0,.05),senyum=.3,naik=.4,lid=.0,look=(0,0),jaw=.08*suara_('T2')(t),**{'hand.L':((.30,.02,1.32),(1,.5,-.3),(.6,.1,.5),(0,-.6,-.8)),'curl.L':.25})
            c=(0,-.20,1.62) if shot=='E2' else (-.10,-.32,1.55);cam(c,(0,1.95,1.60) if shot=='E2' else (-.12,1.95,1.46),40,None)
            if shot=='E2':cam((0,-.20,1.62),(0,1.95,1.61),62,None)
            if shot=='E5':cam((0,.55,1.72),(0,1.95,1.665),84,None);t<.01 and light('AREA',(.15,1.25,1.15),(0,1.8,1.7),3.2,.12,(.75,.88,1))
    elif shot=='E4':   # lihat tangan sendiri: abu-abu, jarinya kepanjangan
        for o in H_.o.children:
            if o.type=='MESH' and any(q in o.name for q in('mata','gigi','lidah')):o.hide_render=True
        H_.o.rotation_euler=(0,0,pi);H_.o.location=(0,-.95,-.10);zc=1.55
        def upd(t):
            g=.005*sn(t*33);k=ez(t/.5);L=H_.o.matrix_basis.inverted();f=lambda x,y,z:tuple(L@V((x,y,z)));diri(H_,spine=(0,0,0),**{'hand.R':(f(.16+g,-.32,1.18+.1*k),(-.6,.6,-.6),(.2,-.75,.6),(0,1,.5)),'hand.L':(f(-.16+g,-.32,1.18+.1*k),(.6,.6,-.6),(-.2,-.75,.6),(0,1,.5)),'curl.L':.12,'curl.R':.12});cam((0,-.80,1.62),(0,-.18,1.33),30,None)
elif shot[0]=='G':   # dari dalam foto: album terbuka di meja, menatap ke atas
    ruangmalam(meja=0,terang=1.1);EVS=.55;m=mamahh();K=bocah(sedih=0,s=1.0,nm='bocah2');m.o.location=(.15,1.13,0);m.o.rotation_euler=(0,0,-.30);K.o.location=(-.13,.86,0);K.o.rotation_euler=(0,0,pi-.45);ML=suara_('MB','MC') if shot=='G1' else suara_('MD');kv=MV2(emp((-.62,-.02,.90)));box('kvr',(.32,0,0),(.66,.02,1.1),mat('hlm2',(.020,.018,.016),.95,noise=.3,scale=30),.004,par=kv)
    if shot=='G2':K.o.location=(-.27,.95,0);K.o.rotation_euler=(0,0,.22);m.o.rotation_euler=(0,0,-.25);m.o.location=(.18,.92,0)
    def upd(t):
        v=ML(t);b=.02*sn(t*2.2)
        if shot=='G1':diri(m,root=((0,0,-.02),(0,0,b)),spine=(.34,0,0),neck=(.14,0,0),head=(.12-.03*v,.10,.10),jaw=.06+.6*v,senyum=.3,naik=1.1,cemas=1.7,lid=.42,**{'hand.L':((.14,-.40,1.10),(1,.3,-.6),(-.7,-.6,-.1),(-.6,.6,0)),'hand.R':((-.16,-.40,1.28),(-1,.3,-.6),(.75,-.6,.0),(.6,.6,0)),'curl.L':.25,'curl.R':.25});diri(K,spine=(.10,0,0),head=(-.12,0,-.10),jaw=.05,senyum=.4,naik=.7,cemas=.9,lid=.25,**{'hand.L':((.15,-.30,1.02),(1,.3,-.6),(-.5,-.8,.1),(-.6,.6,0)),'hand.R':((-.12,-.33,1.10),(-1,.3,-.6),(.5,-.8,.1),(.6,.6,0))});kv.rotation_euler=(0,0,-2.4)
        else:
            k=ez((t-WK.get('tutup',2.))/.9);diri(m,spine=(.18,0,0),neck=(.10,0,0),head=(.10-.03*v,0,0),jaw=.05+.6*v,senyum=.7,naik=.5,cemas=.5,lid=.12,look=(0,-.12),**{'hand.R':((-.34+.30*k,-.52,1.0),(-1,.3,-.6),(-.1,-.9,.2),(.8,.2,0)),'curl.R':.35});diri(K,head=(.02,0,0),senyum=.9,lid=.0,look=(0,-.05));kv.rotation_euler=(0,0,-2.4+2.4*k)
        cam((0,-.55,1.02),(0,1.0,1.26),30,None)

if shot in('A2','B4','B5','B6','B7','B8','D4','D5','D6') and os.environ.get('SUDUT'):   # posisi pojok foto di layar -> sudut_SHOT.json
    from bpy_extras.object_utils import world_to_camera_view as _w;import json as _j;upd(0);S.render.resolution_x,S.render.resolution_y=1080,1920;up();o_=[o for o in bpy.data.objects if o.name.startswith('foto_')][0];v_=o_.data.vertices;q_=[_w(S,S.camera,o_.matrix_world@v_[i].co) for i in(1,len(v_)-1,len(v_)-2,0)];_j.dump([[round(1080*c.x,2),round(1920*(1-c.y),2)] for c in q_],open(RD+f'uji/sudut_{shot}.json','w'));print('sudut',shot);os._exit(0)
