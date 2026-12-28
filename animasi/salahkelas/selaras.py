"""selaras.py: cari waktu mulai tiap kata di rekaman asli (DTW dengan kata yang dibacakan mesin) -> kata.json"""
import sys,json,re,subprocess,io,contextlib,numpy as np,sherpa_onnx as S
sys.argv=['gabung.py','waktu_','suara'];src=open('gabung.py').read().split('# ---------- suara')[0].replace('__file__',"'/home/user/animasi/salahkelas/gabung.py'")
with contextlib.redirect_stdout(io.StringIO()):exec(src)
D_='/home/user/animasi/alat/tts/piper/';import onnxruntime as ort;oj=json.load(open(D_+'id_ID-news_tts-medium.onnx.json'));SR_=oj['audio']['sample_rate'];ID=oj['phoneme_id_map'];_ses=ort.InferenceSession(D_+'id_ID-news_tts-medium.onnx')
class A_:pass
SCH=set('kangkung mencet pantesan temen besok gosong kompor seneng teriak keluar megang berhenti belum sendal remote beneran sebuah seminggu kemudian penghapus nyoba disuruh sebut lengkap besok kerja dikelonin permen bersambung menurut ketinggalan cerita selalu empat gerah bukunya tukang kemarin kebelet temen lebet gempa sebelah berak ketahuan sendok kedengaran keran keluarin pelan-pelan persis ternyata nya'.split())
def ucap(w):
    w=w.lower();P={'kelas':'kəlˈas','keluar':'kəlˈuar','taro':'tˈaro','terus':'tˈərus','diabsen':'diˈabsən','dengerin':'dˈəŋərin','kelewat':'kəlˈewat','resmi':'rəsmˈi','dicariin':'ditʃarˈiin','kemudian':'kəmudˈian','seminggu':'səmˈiŋɡu','sadar':'sˈadar','mereka':'mərˈeka','helmnya':'hˈɛlmɲa','kalo':'kˈalo','pake':'pˈake','sampe':'sˈampe','ojol':'ˈodʒol','bakal':'bˈakal','nggak':'ŋɡˈaʔ','enak':'ˈenaʔ','beneran':'bənˈeran','pertama':'pərtˈama','pertamanya':'pərtamˈaɲa','lewat':'lˈewat','beli':'bəlˈi','tenang':'tənˈaŋ','seumur':'səˈumur','sesuai':'səsˈuai','bingung':'bˈiŋuŋ','remote':'rˈimot','besok':'bˈesoʔ','Besok':'bˈesoʔ','lengkap':'ləŋkˈap','mencet':'məntʃˈet','megang':'məɡˈaŋ','berhenti':'bərhˈənti','kering':'kərˈiŋ','sendal':'səndˈal','teriak':'təriˈaʔ','selamat':'səlˈamat','tengah':'təŋˈah','ke':'kə','S.Pd.':'ɛspedˈe','temen':'tˈəmən','kebelet':'kəbəlˈət','berak':'bˈeraʔ','ketahuan':'kətahˈuan','diledekin':'dilədˈekin','sebelah':'səbəlˈah','ternyata':'tərɲˈata','persis':'pərsˈis','sendok':'sˈendoʔ','kedengaran':'kədəŋˈaran','keran':'kərˈan','keluarin':'kəluˈarin','pelan-pelan':'pəlˈan pəlˈan','gempa':'ɡəmpˈa','lewat':'lˈewat','jendela':'dʒəndˈela','di':'di','ke':'kə','eh':'ˈeh','tragedi':'traɡˈedi','wese nya':'wesˈe ɲa','erte':'ertˈe','dua ribu delapan':'dˈua rˈibu dəlˈapan'}
    if w in P:return P[w]
    for a,b in(('ng','ŋ'),('ny','ɲ'),('j','dʒ'),('c','tʃ'),('y','j'),('g','ɡ')):w=w.replace(a,b)
    return w.replace('J','j')
class T_:
    def generate(s,q,sid=0,speed=1):
        p=ucap(q.rstrip('.'))+'.';ids=ID['^']+ID['_']
        for c in p:
            if c in ID:ids+=ID[c]+ID['_']
        ids+=ID['$'];y=_ses.run(None,{'input':np.array([ids],np.int64),'input_lengths':np.array([len(ids)],np.int64),'scales':np.array([.3,1/speed,.3],np.float32)})[0];o=A_();o.samples=y.ravel();o.sample_rate=SR_;return o
tts=T_()
R_=16000;HP=80
def rs(x,a):n=int(len(x)*R_/a);X=np.fft.rfft(x);return np.fft.irfft(X[:n//2+1] if n<len(x) else X,n)*n/len(x)
MF=np.zeros((32,257));f_=np.linspace(0,8000,257);m=lambda f:2595*np.log10(1+f/700);p_=700*(10**(np.linspace(m(90),m(7000),34)/2595)-1)
for i in range(32):MF[i]=np.clip(np.minimum((f_-p_[i])/(p_[i+1]-p_[i]),(p_[i+2]-f_)/(p_[i+2]-p_[i+1])),0,None)
DC=np.cos(np.pi*np.arange(1,14)[:,None]*(np.arange(32)+.5)/32)
def fitur(x):
    x=np.r_[np.zeros(200),x,np.zeros(400)];n=(len(x)-400)//HP;F=np.array([np.abs(np.fft.rfft(x[i*HP:i*HP+400]*np.hanning(400),512))**2 for i in range(n)]);L=np.log(F@MF.T+1e-7*F.max()*30);c=L@DC.T;e=L.mean(1,keepdims=True);return c,e[:,0]
def norm(c,on):
    c=(c-c[on].mean(0))/(c[on].std(0)+1e-6);d=np.zeros_like(c);d[2:-2]=c[4:]-c[:-4];return np.c_[c,d*.7]
O={}
for k in KT:
    x=rs(klip(k),SR);c,e=fitur(x);on=e>e.max()-6.5;W=[w[0] for q in KT[k] for w in q];ref=[];b=[]
    for w in W:
        q=re.sub('[^A-Za-z0-9 -]','',w).replace('WC-nya','wese nya').replace('SPd','es pe de');a=tts.generate(q+'.',sid=0,speed=1.15);y=rs(np.array(a.samples),a.sample_rate);z=np.sqrt(np.convolve(y**2,np.ones(160)/160,'same'));i=np.where(z>z.max()*.05)[0];y=y[i[0]:i[-1]];b.append(sum(map(len,ref)));ref.append(y/abs(y).max())
    r,re_=fitur(np.concatenate(ref));A=norm(c,on);B=norm(r,re_>re_.max()-6.5);I=np.where(on)[0];A=A[I]
    old=[w[2] for q in KT[k] for w in q];ks=[0]+[w for w in range(1,len(W)) if W[w-1][-1] in ',.?!' and k not in('zz',)]+[len(W)]   # tiap potong antar-jeda diselaraskan sendiri
    be=b+[len(np.concatenate(ref))];AF=norm(c,on);t=[]
    for k0,k1 in zip(ks,ks[1:]):
        lo=old[k0]+.05-.03 if k0 else 0;hi=old[k1]+.05-.03 if k1<len(W) else 99;I=np.array([u for u in np.where(on)[0] if lo<=u*HP/R_<hi]);A=AF[I];j0,j1=int(be[k0]/HP),min(len(B),int(be[k1]/HP));Bk=B[j0:j1]
        C=((A[:,None]-Bk[None])**2).mean(2);n,m_=C.shape;T=np.full((n+1,m_+1),1e9);T[0,0]=0;bk=np.zeros((n,m_),int)
        for i in range(n):
            for j in range(m_):
                o=(T[i,j]+C[i,j],T[i,j+1]+C[i,j]+.15,T[i+1,j]+C[i,j]+.15);q=int(np.argmin(o));T[i+1,j+1]=o[q];bk[i,j]=q
        i,j=n-1,m_-1;P=[]
        while i>=0 and j>=0:P.append((i,j));q=bk[i,j];i-=q in(0,1);j-=q in(0,2)
        P=np.array(P[::-1])
        for w in range(k0,k1):q=np.searchsorted(P[:,1],be[w]/HP-j0);t.append(old[w] if w==k0 else round(I[P[min(q,len(P)-1),0]]*HP/R_-.05,3))
    O[k]=t;print(k,' '.join(f'{w}:{a:.2f}({round((a-o)*1000):+d})' for w,a,o in zip(W,t,old)),flush=True)
json.dump(O,open('kata.json','w'))
