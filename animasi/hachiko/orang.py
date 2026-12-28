"""Orang-orang: Profesor Ueno (model baru) + penumpang & warga Tokyo 1920-an + orang Shibuya zaman sekarang"""
_qk=open('/home/user/animasi/kurir/set.py').read();exec(compile("def buang("+_qk.split("def buang(",1)[1].split("\ndef ",1)[0],'buang','exec'))
AY='/home/user/animasi/ayah/';HM=[]
def _texwarna(m,f):t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f,check_existing=True);return t
_ty=open(AY+'tokoh.py').read();exec(compile(_ty.split("def luka2")[0].split("# --- hijab")[0],'tokohA','exec'))
_th=open('/home/user/animasi/herlambang/tokoh.py').read();exec(compile("def kacamata("+_th.split("def kacamata(",1)[1].split("\ndef ",1)[0],'kcm','exec'))
def _kdt(h):
    from mathutils.kdtree import KDTree
    if not hasattr(h,'kdT'):
        aw=sum(h.W[b+q] for q in('.L','.R') for b in('lowerarm01','wrist'))+sum(h.W[b] for b in h.W if b.startswith('finger'))+.6*sum(h.W['upperarm01'+q] for q in('.L','.R'));bd=[i for i in sorted({i for f in base()['F']['body'] for i,_ in f}) if aw[i]<.35 and h.W['head'][i]<.5];kd=KDTree(len(bd));[kd.insert(V(h.P[i]),i) for i in bd];kd.balance();h.kdT=kd;h.bdT=np.array(bd)
    return h.kdT
def wol(nm,c,rough=.92,sheen=.35,motif=None):
    m=mat(nm,c,rough,noise=.10,scale=7,bump=.25,bscale=240,sheen=sheen)
    if motif:
        q=Simpul(m);B=bsdf(m);sc,c2,jn=motif;g=q('ShaderNodeTexCoord',out=3)
        if jn=='garis':w=q('ShaderNodeTexWave',{'Vector':g,'Scale':sc},out=1,bands_direction='X');f=q.mt('GREATER_THAN',w,.86)
        else:v=m.node_tree.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc;q.L.new(g,v.inputs['Vector']);f=q.mt('LESS_THAN',v.outputs[0],.30)
        q.warna(q.campur(f,c,c2))
    return m
def jubah(h,nm,m,bawah,buka=None,ofs=.018,mekar=.05,lengan='biasa',kerah=None,tebal=.007,rl=(.066,.050),sampai=.97):
    """baju luar dari irisan badan. buka=(atas,pinggang,bawah) setengah lebar bukaan depan (m) atau None (tertutup). kerah=bahan lipatan kerah"""
    kd=_kdt(h);P=h.P[h.bdT];nk=h.H['neck01'].z;hp=h.H['upperleg01.L'].z;sk=nk/1.35;zt=nk+.012*sk;zs=[zt,zt-.022*sk,zt-.05*sk,zt-.09*sk,zt-.14*sk,zt-.20*sk,zt-.27*sk,zt-.34*sk,hp+.06*sk,hp-.02*sk];zs=[z for z in zs if z>bawah+.02]+list(np.linspace(hp-.08*sk,bawah,7));R=[]
    for z in zs:
        q=P[np.abs(P[:,2]-max(z,hp-.02*sk))<.022*sk];x=np.abs(q[:,0]).max();y0,y1=q[:,1].min(),q[:,1].max();u=max(0,(hp-.02*sk-z)/(hp-bawah+1e-6));R.append((x+ofs+mekar*u,(y1-y0)/2+ofs*1.1+mekar*.8*u,(y0+y1)/2+.004))
    R=np.array(R);x1=h.H['upperarm01.L'].x;R[0,0]=.074*sk;R[0,1]=.074*sk;R[1,0]=.125*sk;R[1,1]=max(R[1,1],.085*sk);R[2,0]=x1+.012*sk;R[3:5,0]=np.minimum(R[3:5,0],x1+.036*sk);R[2:5,1]+=.008*sk
    for i in range(1,len(R)-1):R[i]=R[i]*.6+(R[i-1]+R[i+1])*.2
    N=56;vs=[];fs=[];W={b:[] for b in h.W};edge=[]
    def bob(p,z):
        N_=kd.find_n(V((p[0],p[1],max(z,hp))),10);g=1/(np.array([n[2] for n in N_])+.012);g/=g.sum();u=min(1,max(0,(hp+.02-z)/(.42*sk)))**.9*.62;r={}
        for b in h.W:
            x=float((h.W[b][[n[1] for n in N_]]*g).sum())
            if b.startswith(('upperleg','lowerleg','foot')):r['spine05']=r.get('spine05',0)+x
            elif x>0:r[b]=r.get(b,0)+x
        if u>0:
            for b in r:r[b]*=1-u
            s=.5+.5*math.tanh(p[0]/(.06*sk));kn=h.H['lowerleg01.L'].z;v=min(1,max(0,(kn+.03-z)/.10))*.55
            for q,w in(('.L',s),('.R',1-s)):r['upperleg01'+q]=u*w*(1-v);r['lowerleg01'+q]=u*w*v
        t=sum(r.values());return {b:x/t for b,x in r.items()}
    for j,z in enumerate(zs):
        rx,ry,cy=R[j];w=0
        if buka:v=(zt-z)/(zt-hp);w=np.interp(z,[bawah,hp,zt-.20*sk,zt],[buka[2],buka[1],buka[1],buka[0]]);w=math.asin(min(.95,w/rx))
        for i in range(N+1):
            a=-pi/2+w+(2*pi-2*w)*i/N;ff=1+.022*sn(a*7+1.3)*max(0,(hp-z)/(hp-bawah+1e-6));c,s_=cs(a),sn(a);e=.82;p=(rx*ff*abs(c)**e*(1 if c>0 else -1),cy+ry*ff*abs(s_)**e*(1 if s_>0 else -1),z-(.012*sk*(abs(c)**2) if j in(0,1,2) else 0)+(.010*max(0,s_) if j<2 else 0));vs.append(p);r=bob(p,z)
            for b in W:W[b].append(r.get(b,0))
        if j:fs+=[[((j-1)*(N+1)+i,-1),(j*(N+1)+i,-1),(j*(N+1)+i+1,-1),((j-1)*(N+1)+i+1,-1)] for i in range(N)]
    NT=len(vs)
    # lengan
    for q,sg in(('.L',1),('.R',-1)):
        if not lengan:break
        A,B_,C=[np.array(h.H[b+q]) for b in('upperarm01','lowerarm01','wrist')];A=A+np.array([-sg*.050*sk,0,.022*sk]);n=18;K=[(A,rl[0]*1.12,0),(A+(B_-A)*.18,rl[0]*1.16,.05),(A+(B_-A)*.5,rl[0],.5),(A+(B_-A)*.85,rl[0]*.92,.9),(B_+(C-B_)*.1,rl[0]*.90,1.1),(B_+(C-B_)*.5,rl[1]*1.05,1.5),(B_+(C-B_)*sampai,rl[1],2),(B_+(C-B_)*(sampai-.01),rl[1]*.88,2)];b0=len(vs);d=(C-A)/np.linalg.norm(C-A);u_=np.cross(d,[0,1,0]);u_/=np.linalg.norm(u_);w_=np.cross(d,u_);lb=lengan=='lebar'
        for j,(c,r,t) in enumerate(K):
            for i in range(n):
                a=2*pi*i/n;pp=c+(u_*cs(a)+w_*sn(a))*r*sk
                if lb and t>.3:dn=np.array([0,0,-1.]);g=max(0,(pp-c)@dn)/(r*sk+1e-6);pp=pp+(dn*.7-d*.0)*g*.17*sk*min(1,(t-.3)/1.0)
                vs.append(tuple(pp));e=min(1,max(0,(t-.85)/.4));cl=max(0,.5-t*3)*1.;rr={'upperarm01'+q:(1-e)*(1-cl),'lowerarm01'+q:e*(1 if t<2 or 1 else 0),'clavicle'+q:(1-e)*cl}
                for b in W:W[b].append(rr.get(b,0))
            if j:fs+=[[(b0+(j-1)*n+i,-1),(b0+(j-1)*n+(i+1)%n,-1),(b0+j*n+(i+1)%n,-1),(b0+j*n+i,-1)] for i in range(n)]
    if lengan:
        for q,sg in(('.L',1),('.R',-1)):   # bahu
            A=h.H['upperarm01'+q];r_=rl[0]/.066;gm=ofs/.032;x1_=abs(A.x);L_=[(.050*sk,.050,.020,nk-.004*sk),(.075*sk,.066,.030,nk-.020*sk),(x1_-.025*sk,.074,.040,A.z+.020*sk),(x1_+.015*sk,.073*r_,.046*r_,A.z+.006*sk),(x1_+.050*sk,.064*r_,.050*r_,A.z-.018*sk),(x1_+.066*sk,.030*r_,.026*r_,A.z-.036*sk)];v_=[];f_=[]
            for a_,(x_,ry_,rz_,z_) in enumerate(L_):
                for n_ in range(20):e_=2*pi*n_/20;v_.append((sg*x_,A.y+.004+ry_*sk*(.86+.14*gm)*cs(e_),z_+rz_*sk*(.80+.20*gm)*sn(e_)))
                if a_:f_+=[((a_-1)*20+n_,(a_-1)*20+(n_+1)%20,a_*20+(n_+1)%20,a_*20+n_) for n_ in range(20)]
            f_.append(tuple(100+n_ for n_ in range(20)));pasang(h,nm+'b'+q[1],(v_,f_),m,'clavicle'+q)
    W={b:np.array(w) for b,w in W.items() if max(w)>0};o=h.mesh(nm,np.array(vs),fs,m,W=W,sub=1,solid=tebal);h.jb=(vs,W,zs,N,R)
    if kerah:   # lipatan kerah di dua tepi bukaan
        cv=[];cf=[];cw={b:[] for b in W};jj=[j for j,z in enumerate(zs) if z>hp+.10*sk]
        for sd_ in(0,1):
            b0=len(cv)
            for k,j in enumerate(jj):
                e=np.array(vs[j*(N+1)+(0 if sd_==0 else N)]);nx=np.array(vs[j*(N+1)+(4 if sd_==0 else N-4)]);t=k/(len(jj)-1);L=(.062 if t<.55 else .062*(1-t)/.45)*sk*(1.25 if .3<t<.6 else 1);d=nx-e;d/=np.linalg.norm(d)+1e-9;up_=np.array([0,-1.,.25]);up_=up_*.013
                for q_ in(e+up_*.35,e+d*L*.5+up_*1.25,e+d*L+up_*.9):
                    cv.append(tuple(q_))
                    for b in cw:cw[b].append(W[b][j*(N+1)+(0 if sd_==0 else N)])
                if k:c=b0+3*k;cf+=[[(c-3,-1),(c-2,-1),(c+1,-1),(c,-1)],[(c-2,-1),(c-1,-1),(c+2,-1),(c+1,-1)]]
        h.mesh(nm+'k',np.array(cv),cf,kerah,W={b:np.array(w) for b,w in cw.items()},sub=1,solid=.006)
    return o
def topifedora(h,col=(.30,.27,.24),cocked=0):
    f='fedora_cocked' if cocked else 'fedora';import shutil
    m=mat(h.name+'_tp',(.1,.08,.06),.9,sheen=.4);t=_tex(m,MHA+'clothes/fedora01/materials/fedora_texture_grey.png');q=Simpul(m);q.warna(q.campur(1.,t.outputs[0],col,'MULTIPLY'));o,dl=pakai(h,'topi','clothes/fedora01/'+f,m,sub=1);z0=h.eyeC[0].z+.052*h.skl;cy=float(h.headP[:,1].mean())
    for r in h.o.children:
        if r.type=='MESH' and 'ramb' in r.name:
            for v in r.data.vertices:
                u=min(1,max(0,(v.co.z-z0+.02)/.03));k=1-.20*u;v.co.x*=k;v.co.y=cy+(v.co.y-cy)*k;v.co.z=v.co.z-u*max(0,v.co.z-z0)*.45
    return o
KLA=dict(prof=(.80,.60,.47))
def dasar_(h,skin,tint,alis=(1.0,.97,.93),no='eyebrow008'):
    kulit_(h,skin,tint);alisnya(h,no,helai_(h.name+'_als',f'eyebrows/{no}/{no}.png',alis,.8));pakai(h,'bulum','eyelashes/eyelashes01/eyelashes01',helai_('bulumt','eyelashes/eyelashes01/eyelashes01.png'),sub=0)
class Prof(Tokoh):lid0=.02;lidk=.7;nk0=.12
exec(compile(open(HK+'kepala.py').read(),'kepala','exec'))
def buangdalam(h,*nm):   # buang baju dalam di bahu, lengan atas, punggung yang tertutup baju luar
    import bmesh
    nk=h.H['neck01'];sk=nk.z/1.35;w=[h.H['wrist.L'],h.H['wrist.R']]
    for o in h.o.children:
        if o.type!='MESH' or not any(o.name.startswith(h.name+n) for n in nm):continue
        bm=bmesh.new();bm.from_mesh(o.data);bu=[v for v in bm.verts if min((v.co-q).length for q in w)>.11*sk and ((abs(v.co.x)>.085*sk and not(v.co.y<nk.y-.02 and v.co.z<nk.z-.09*sk and abs(v.co.x)<h.H['upperarm01.L'].x) and v.co.z>nk.z-.42*sk and v.co.z<nk.z+.03) or (v.co.y>nk.y+.01 and nk.z-.45*sk<v.co.z<nk.z-.005))];bmesh.ops.delete(bm,geom=bu,context='VERTS');bm.to_mesh(o.data);bm.free()
def profesor(jaket=1,topi=1):   # badan gempal bapak 53 tahun, kepala dipahat sendiri (kepala.py)
    X=[('macrodetails/asian-male-young',-.80),('macrodetails/asian-male-old',.80),('neck/neck-double-decr',.4)]
    Tokoh.cv=.90;Tokoh.lgn=1.05;h=Prof('prof',skin=(.5,.3,.2),shirt=(.3,.3,.3),pants=(.05,.05,.06),hair=None,long=True,extra=X,weight=.42,scale=.97);buang(h,'baju','celana','bulu');h.u=2
    kulit_(h,'middleage_lightskinned_male_diffuse2',(.92,.74,.60))
    b='clothes/male_elegantsuit01/male_elegantsuit01';o,dl=pakai(h,'jas',b,kain_('pr_jas',b,(.50,.50,.54),sat=.3),sub=1);h.shirt=o;nk=h.H['neck01'];buangtubuh(h,dl,lambda p:p.z>nk.z-.13 and abs(p.x)<.07 and p.y<nk.y)
    o,dl=pakai(h,'sepatu','clothes/shoes01/shoes01',kain_('pr_spt','clothes/shoes01/shoes01',(.5,.36,.28),rough=.35,sheen=0),sub=1);buangtubuh(h,dl)
    if jaket:w=wol('mantel',(.090,.082,.072),motif=(60,(.115,.105,.092),'garis'));jubah(h,'mantel',w,h.H['lowerleg01.L'].z-.10,buka=(.060,.055,.085) if jaket==1 else (.085,.155,.21),ofs=.032,mekar=.075,lengan='biasa',kerah=wol('mantelk',(.120,.108,.094)),rl=(.080,.062),sampai=.93);buangdalam(h,'jas','tubuh')
    pasangkepala(h,topi);HM.append(h);return h
KMN=[((.035,.045,.085),(20,(.10,.12,.18),'garis')),((.42,.06,.075),(16,(.75,.55,.42),'bulat')),((.10,.12,.10),None),((.22,.12,.30),(13,(.70,.55,.60),'bulat')),((.055,.050,.055),(26,(.14,.13,.13),'garis')),((.50,.30,.16),(15,(.80,.68,.50),'bulat')),((.06,.17,.20),(18,(.45,.55,.50),'bulat'))]
def warga(i,jenis,detail=0):
    """jenis: 'kimono' pria, 'putri' kimono wanita, 'jas' pria mantel+topi, 'murid' seragam bertopi, 'kini' / 'kinic' orang sekarang"""
    f=jenis in('putri','kinic');rg=random.Random(i*7+3);tua=rg.choice([0,.2,.5]);X=[(f'macrodetails/asian-{"female" if f else "male"}-young',-tua),(f'macrodetails/asian-{"female" if f else "male"}-old',tua),('neck/neck-double-decr',.6)]+D2('eyes/eye-scale-incr',.5);sk=(.80 if jenis=='murid' else rg.uniform(.94,1.0));Tokoh.cv=.90;Tokoh.lgn=1.05
    h=Tokoh(f'wg{i}',female=f,skin=(.5,.3,.2),shirt=(.2,.2,.2) if jenis[:4]!='kini' else [(.75,.73,.70),(.10,.13,.20),(.55,.30,.28),(.30,.36,.30)][i%4],pants=(.04,.04,.05) if jenis[:4]!='kini' else [(.05,.08,.16),(.09,.09,.10),(.32,.27,.20)][i%3],hair=None,long=True,extra=X,detail=detail,scale=sk,weight=rg.uniform(-.3,.4));buang(h,'bulu');h.u=0
    dasar_(h,('young_lightskinned_female_diffuse' if f else 'young_lightskinned_male_diffuse3' if tua<.4 else 'middleage_lightskinned_male_diffuse'),(.86,.70,.58),(.4,.35,.3))
    r='bob02' if f and jenis=='kinic' and i%2 else 'long01' if jenis=='kinic' else 'ponytail01' if f else ('short04','short03')[i%2];pakai(h,'ramb',f'hair/{r}/{r}',helai_(f'rb{r}',f'hair/{r}/{r}_diffuse.png',(.16,.13,.12),.45),sub=0)
    hm=h.H['foot.L'].z
    if jenis in('kimono','putri'):
        buang(h,'baju','celana');c,mt=KMN[i%7];m=wol(f'kmn{i%7}',c,motif=mt);jubah(h,'kmn',m,hm+.03,None,ofs=.016,mekar=.018,lengan='lebar',rl=(.072,.080),sampai=.88)
        # kerah V & obi
        z=h.H['neck01'].z;k=sk;vs,W,zs,N_,R=h.jb;wz=h.H['upperleg01.L'].z+.13*k;q=min(range(len(zs)),key=lambda j:abs(zs[j]-wz));rx,ry,cy=R[q];tg=.055 if jenis=='kimono' else .125;ov=[];of_=[]
        for a_,(zz,kk) in enumerate(((wz-tg/2,1.03),(wz-tg/2,1.10),(wz+tg/2,1.12),(wz+tg/2,1.03))):
            for n in range(32):a=2*pi*n/32;ov.append((rx*kk*abs(cs(a))**.82*(1 if cs(a)>0 else -1),cy+ry*kk*abs(sn(a))**.82*(1 if sn(a)>0 else -1),zz))
            if a_:of_+=[((a_-1)*32+n,(a_-1)*32+(n+1)%32,a_*32+(n+1)%32,a_*32+n) for n in range(32)]
        pasang(h,'obi',(ov,of_),mat(f'obi{i%4}',[(.45,.32,.12),(.75,.62,.42),(.08,.10,.14),(.62,.16,.12)][i%4],.7,sheen=.2),'spine03')
        if jenis=='putri':pasang(h,'obib',ell((0,cy+ry*1.07+.05,wz+.02),(.15,.055,.12),16,10),bpy.data.materials[f'obi{i%4}'],'spine03')
        elif i%2:jubah(h,'haori',wol(f'hao{i%3}',[(.05,.045,.05),(.09,.075,.06),(.05,.07,.08)][i%3]),h.H['lowerleg01.L'].z+.10,buka=(.05,.05,.06),ofs=.028,mekar=.04,lengan='lebar',rl=(.078,.088),sampai=.86);i%3==0 and topifedora(h,(.3,.26,.22))
    elif jenis=='jas':
        i%2 and buang(h,'baju');jubah(h,'mtl',wol(f'mt{i%4}',[(.06,.06,.065),(.14,.105,.07),(.05,.065,.09),(.18,.16,.13)][i%4]),h.H['lowerleg01.L'].z-.04,buka=None if i%2 else (.045,.02,.05),ofs=.038,mekar=.10 if i%2 else .06,rl=(.074,.058),sampai=.94);topifedora(h,[(.30,.26,.22),(.12,.11,.12),(.45,.38,.28)][i%3])
    elif jenis=='murid':
        buang(h,'baju');jubah(h,'srg',wol('srg',(.020,.024,.040)),h.H['upperleg01.L'].z-.02,None,ofs=.016,mekar=.0,rl=(.066,.052));z0=h.eyeC[0].z+.045;q=h.headP[(h.headP[:,2]>z0-.02)&(h.headP[:,2]<z0+.02)];cy=q[:,1].mean();r_=np.abs(q[:,0]).max()+.012;tm=mat('tpm',(.018,.020,.032),.8,sheen=.3);h.headobj('tpm',*(lambda A:(A[0],A[1]))(ell((0,cy+.004,z0+.034),(r_*1.12,r_*1.32,.045),24,12)),tm,1);h.headobj('tpp',*ell((0,cy-r_*1.25,z0+.012),(.062,.055,.006),20,8),mat('tpmp',(.01,.01,.012),.3,coat=.5),1)
    else:
        if 1:jubah(h,'jkt',wol(f'jk{i%5}',[(.10,.16,.28),(.42,.36,.28),(.30,.08,.07),(.06,.07,.08),(.16,.24,.18)][i%5]),h.H['upperleg01.L'].z-(.05 if not f else .30),buka=(.05,.05,.05),ofs=.034,mekar=.03,rl=(.080,.062))
    if jenis!='kini' and jenis!='kinic' or 1:o,dl=pakai(h,'sepatu','clothes/shoes01/shoes01',kain_(f'spw{i%2}','clothes/shoes01/shoes01',(.35,.28,.24),rough=.4,sheen=0),sub=0)
    buangdalam(h,'tubuh','baju');HM.append(h);return h
def langkah(h,f,p=(0,0,0),rz=0,L=.30,tangan=1,**k):   # jalan kaki; f putaran; p posisi dunia
    s=2*pi*f;fz=h.H['foot.L'].z;hx=h.H['upperleg01.L'].x;sk=h.H['neck01'].z/1.35;L*=sk;r=dict(root=((0,0,-.022*sk+.014*sk*cs(2*s)),(.03,0,.05*sn(s))),spine=(.02,0,-.09*sn(s)),neck=(-.02,0,.03*sn(s)))
    for q,sg,o in(('.L',1,0),('.R',-1,.5)):
        u=(f+o)%1
        if u<.6:v=u/.6;y=-L+2*L*v;z=0;a=(-.28*(1-v/.18) if v<.18 else .75*max(0,(v-.62)/.38)**1.4)
        else:v=(u-.6)/.4;e=ez(v);y=L-2*L*e;z=.085*sn(pi*v)**1.*sk;a=.75*(1-v)**1.2-.28*v**2
        z+=max(0,a)*.055*sk;r['foot'+q]=((sg*hx*.75,y,fz+z),(sg*.08,-1,0),(a,0,0))
        if tangan:
            B=h.H['upperarm01'+q];g=sn(s+(0 if q=='.L' else pi));wz=h.H['upperleg01.L'].z;r['hand'+q]=((sg*(B.x*sg+.060*sk),.18*sk*-g*-1*(1 if 1 else 0)-.03,wz+.02*sk+.035*abs(g)*sk),(sg*.35,1,-.1));r['curl'+q]=.45
    r.update(k);diri(h,**{**r}) if 0 else h.pose(r);h.o.location=p;h.o.rotation_euler=(0,0,rz)
def tegak(h,p=(0,0,0),rz=0,t=0,**k):
    fz=h.H['foot.L'].z;hx=h.H['upperleg01.L'].x;sk=h.H['neck01'].z/1.35;wz=h.H['upperleg01.L'].z;b=.004*sn(t*1.6);r=dict(root=((0,0,-.012+b*.3),(0,0,0)),spine=(b*2,0,0));[r.update({'foot'+q:((sg*hx*.9,0,fz),(sg*.1,-1,0),(0,0,sg*.12)),'hand'+q:((sg*(h.H['upperarm01.L'].x+.07*sk),-.035,wz+.0*sk),(sg*.4,1,-.1)),'curl'+q:.35}) for q,sg in(('.L',1),('.R',-1))];r.update(k);h.pose(r);h.o.location=p;h.o.rotation_euler=(0,0,rz)
