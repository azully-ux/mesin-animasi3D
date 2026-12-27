"""12 suara narator baru X1..X12, diurutkan menurut jam pembuatan (cocok dengan jeda di teks)"""
import glob,json,re,subprocess,numpy as np,soundfile as sf
U='/root/.claude/uploads/f9c0d0bf-d172-5b58-8a3a-8d2f2f090fcb/';H='/home/user/animasi/remote/'
F=[glob.glob(U+p+'-*.mp3')[0] for p in '98ac448e d8c626d2 80d89b8a 90d1ee5b 942ed979 968e89fb f3028865 2d7d97a2 40226c66 269d4e25 b8edf817 1ba264ba'.split()];F.sort(key=lambda f:re.search(r'T(\d\d_\d\d_\d\d)',f).group(1))
V=json.load(open(H+'suara.json'));rms={}
for i,f in enumerate(F,1):
    k=f'X{i}';w=f'{H}suara/{k}.wav';subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-ar','48000',w],check=True);x,_=sf.read(w);n=480;e=np.sqrt(np.array([(x[j:j+n]**2).mean() for j in range(0,len(x)-n,n)]));m=e>max(.006,e.max()*.05);q=np.where(m)[0];a,b=q[0]/100,(q[-1]+1)/100;g=[];s=None
    for j in range(q[0],q[-1]+1):
        if not m[j]:s=j if s is None else s
        elif s is not None:
            if j-s>14:g.append((round(s/100-a+.02,2),round(j/100-a+.02,2)))
            s=None
    V[k]=[w,max(0,a-.02),b+.04];print(k,re.search(r'T(\d\d_\d\d_\d\d)',f).group(1),'D %.2f'%(b-a+.06),g)
json.dump(V,open(H+'suara.json','w'))
