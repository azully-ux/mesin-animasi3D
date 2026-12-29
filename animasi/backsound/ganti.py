"""Ganti backsound seri "Kalo Kamu ..." tanpa render ulang gambar.
python3 ganti.py PROYEK LAGU.mp3 HASIL.wav [lama]      -> susun ulang audio (narasi + efek + suara sekitar tetap, musiknya LAGU). 'lama' = musik asli, buat pembanding
Lagu jalan terus dari awal video, dan tetap diam di momen lucu yang sama kayak aslinya."""
import sys,os,subprocess,tempfile,shutil,numpy as np
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';P_,LAGU,HASIL=sys.argv[1:4];LAMA='lama' in sys.argv[4:]
H=A+P_+'/';T=tempfile.mkdtemp()+'/';src=open(H+'gabung.py').read();n0=src.count("P=os.path.join(HERE,'sfx/')");assert n0==1
src=src.replace("HERE=os.path.dirname(os.path.abspath(__file__))+'/'","HERE=%r"%H).replace("P=os.path.join(HERE,'sfx/')","P=%r"%T)
assert src.count("HERE+'sfx/'+f")>0;src=src.replace("HERE+'sfx/'+f","os.path.normpath(HERE+'sfx/'+f)")   # proyek tanpa folder sfx tetap jalan
if not LAMA:
    a=[l for l in src.split('\n') if l.strip().startswith('def lagu(')];assert len(a)==1
    src=src.replace(a[0],"    def lagu(f,s,e,*a,g=1.):i=int(s*SR);x=_potong(s,e);LG[i:i+len(x)]+=x[:len(LG)-i]")
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',LAGU,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
    x=x/np.sqrt((x**2).mean())*.075;k=48000;w=np.linspace(0,1,k)[:,None];y=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+x[:k]*np.sqrt(w),x[k:]])   # sambung halus kalau video lebih panjang
    def _potong(s,e):
        i,j=int(s*48000),int((e+.35)*48000);z=y[i:j].copy();a=min(len(z),480);b=min(len(z),int(.35*48000));z[:a]*=np.linspace(0,1,a)[:,None];z[-b:]*=np.linspace(1,0,b)[:,None]**1.5;return z
src=src.replace("    print('per adegan dB'","    np.save(FR+'/lg.npy',(LG*sm(dk)[:n,None]).astype('f4'));np.save(FR+'/v.npy',V[:n].astype('f4'))\n    print('per adegan dB'")
sys.argv=[H+'gabung.py',T.rstrip('/'),'suara'];G=dict(__name__='__main__',__file__=H+'gabung.py');G.update(_potong=None if LAMA else _potong)
os.chdir(H)
try:exec(compile(src,P_+'/gabung.py','exec'),G)
except SystemExit:pass
g=np.load(T+'lg.npy').mean(1);v=np.load(T+'v.npy').mean(1);d=lambda q:round(float(20*np.log10(np.sqrt((q**2).mean())+1e-9)),1);bic=np.convolve(abs(v),np.ones(4800)/4800,'same')>.01;on=abs(g)>1e-5
print(P_,'durasi',round(G['TOT'],2),'| musik saat ngomong',d(g[bic&on]),'narasi',d(v[bic]),'| musik saat jeda',d(g[~bic&on]),'| musik nyala %',round(100*on.mean()))
# samakan ke -14 LUFS, puncak aman
o=subprocess.run(['ffmpeg','-hide_banner','-i',T+'mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(o.split('Integrated loudness:')[1].split('I:')[1].split()[0])
subprocess.run(['ffmpeg','-y','-v','error','-i',T+'mix.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.79:level=false:attack=2:release=60','-ar','48000',os.path.abspath(HASIL)],check=True);shutil.rmtree(T)
