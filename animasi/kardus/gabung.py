"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py FOLDER x.png t1,t2 (cek)  |  python3 gabung.py FOLDER suara
Alat potong suara & waktu kata disalin dari hachiko/gabung.py"""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf,functools
from multiprocessing import Pool
TL='_tanpa' if os.environ.get('TANPA') else ''
HERE='/home/user/animasi/kardus/';FR=sys.argv[1];OUT=sys.argv[2] if len(sys.argv)>2 else '';W,H,FPS,SR=1080,1920,60,48000
exec(compile(open(HERE+'urutan.py').read().split("if __name__")[0],'urutan','exec'))
BISU={k for k in TX if k not in VO};S0={s[0]:s[1] for s in SH}
_au={}
def klip(k):
    f,a,b=VO[k]
    if f not in _au:_au[f]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=_au[f];i=int((a-.05)*SR);x=np.concatenate([np.zeros(max(0,-i)),x[max(0,i):int((b+.12)*SR)]]).copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);n=int(.09*SR);x[-n:]*=np.linspace(1,0,n);return x
def kata(k):   # [(kata,gaya,awal)] per potong teks, awal dihitung dari energi suara asli
    cs=[[(w.lstrip('*!'),1 if w[0]=='*' else 2 if w[0]=='!' else 0,suku(w)) for w in q.split()] for q in TX[k].split(' / ')];ws=[w for q in cs for w in q];d=D(k)
    if k in BISU:on=np.ones(int((d+.2)*100))
    else:x=klip(k);n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);on=(e>max(.004,e.max()*.045)).astype(float)
    on[:5]=0;on[int((d+.06)*100):]=0;ck=np.cumsum(on);ck/=ck[-1];tot=sum(w[2] for w in ws);c=0;T=[]
    for w in ws:T.append(max(0,int(np.searchsorted(ck,c/tot+1e-6))/100-.05));c+=w[2]
    if k not in BISU:   # kunci kata sesudah tanda baca ke jeda asli
        v=[i for i in range(len(on)) if on[i]];J=[(i,j) for i,j in zip(v,v[1:]) if j-i>13];pt=[i for i in range(1,len(ws)) if ws[i-1][0][-1] in ',.?!']
        if len(J)>len(pt):J=sorted(sorted(J,key=lambda q:q[0]-q[1])[:len(pt)])
        if len(J)==len(pt) and pt:
            B=[(0,0.)]+[(p,j/100-.05) for p,(i,j) in zip(pt,J)]+[(len(ws),d)]
            for (k0,x0),(k1,x1) in zip(B,B[1:]):
                i0,i1=int((x0+.05)*100),int(min(d+.05,x1+.05)*100);s=np.cumsum(on[i0:i1]);s=s/max(1,s[-1]);wt=[w[2] for w in ws[k0:k1]];c=0
                for q in range(k0,k1):T[q]=x0 if q==k0 else (i0+int(np.searchsorted(s,c/sum(wt)+1e-6)))/100-.05;c+=ws[q][2]
        else:print('jeda beda',k,len(J),len(pt))
    if os.environ.get('SEL')!='1' and k in KJ and len(KJ[k])==len(ws):T=KJ[k]
    o=[];i=0
    for q in cs:o.append([(w[0],w[1],T[i+j]) for j,w in enumerate(q)]);i+=len(q)
    return o
KJ=json.load(open(HERE+'kata.json')) if os.path.exists(HERE+'kata.json') else {}
KT={k:kata(k) for k in TX}
CUES=[];LT=.06;LB=.05
for k,s in sorted(KL,key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.30])
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
def FC(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def ambil(f,a=0,d=None,lo=40,hi=15000):   # potong rekaman asli, rata-puncak 1
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.008*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
exec(compile(open(HERE+'bunyi.py').read(),'bunyi','exec'))
exec(compile(open(HERE+'tampil.py').read(),'tampil','exec'))
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    if len(sys.argv)>3:
        import PIL.Image as I;L=[I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((360,640)) for q in sys.argv[3].split(',')];o=I.new('RGB',(360*len(L),640));[o.paste(m,(360*i,0)) for i,m in enumerate(L)];o.save(OUT);sys.exit()
    if OUT=='suara':audio();sys.exit()
    # python3 gabung.py FOLDER KELUAR(tanpa .mp4) : KELUAR_full/_part1/_part2.mp4; gambar dienkode per potong lalu disambung tanpa enkode ulang
    LK=2 if os.environ.get('KILAT') else 1   # KILAT=1: gerak kamera 30 per detik (berkas tetap 60 fps), dua kali lebih cepat
    PT=os.environ.get('POTONG','full,part1,part2').split(',');os.environ.get('SUARAJADI') or audio();n1=round(S0['X1']*FPS);n2=round(TP2*FPS);nt=round(TOT*FPS)
    def enk(nm,a,b,kartu):
        global KARTU
        KARTU=kartu;ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r',str(60//LK),'-i','-','-r','60','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset',os.environ.get('PRESET','veryfast'),'-crf',os.environ.get('CRF','18'),'-pix_fmt','yuv420p','-video_track_timescale','15360',f'{FR}/_v_{nm}.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for q in p.imap(raw,range(a,b,LK),12):ff.stdin.write(q)
        ff.stdin.close();assert ff.wait()==0,nm;print(nm,b-a,flush=True)
    n1-=n1%2;n2-=n2%2;nt-=nt%2;SG=dict(a=(0,n1,''),b=(n1,n2,'LANJUT KE'),c=(n1,n2,''),d=(n2,nt,''));nm_=round(S0['J1']*FPS/2)*2;SG.update(p=(n2,nm_,''),q=(nm_,nt,''));RS=[(nm,L) for nm,L in(('part1','ab'),('full','acd'),('part2','d')) if nm in PT]+([('part2','pq')] if 'cepat2' in PT else [])
    if os.environ.get('CUMA'):[enk(q,*SG[q]) for q in os.environ['CUMA']];sys.exit()   # enkode satu potong saja
    for q in sorted({q for _,L in RS for q in L}):os.path.exists(f'{FR}/_v_{q}.mp4') and os.environ.get('PAKAI','').find(q)>=0 or enk(q,*SG[q])
    for nm,L in RS:
        open(f'{FR}/_{nm}.txt','w').write(''.join(f"file '{FR}/_v_{q}.mp4'\n" for q in L));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{FR}/_{nm}.txt','-i',f'{FR}/mix_{nm}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',f'{OUT}_{nm}.mp4'],check=True);print(OUT,nm,flush=True)
