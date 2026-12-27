import glob,json,re,subprocess,numpy as np
U='/root/.claude/uploads/f9c0d0bf-d172-5b58-8a3a-8d2f2f090fcb/'
F=[glob.glob(U+p+'-*.mp3')[0] for p in '8458fccb 7984bb66 7ef2bbc7 2c61dcd5 4f288ed9 e85a5743 30b16512 29786157 40376bf6 fbdf5491 0d360633 2cd3c63c 29708a29 211e2b59 c3febd4d c8ba3a60 d214c718 0c85949e eeb94a3a 02217833 fd9e4e45'.split()]
K=[f'N{i}' for i in range(1,17)]+['K1','K2','M1','B1','T1'];assert len(F)==21,len(F)
V={}
for k,f in zip(K,F):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=480;e=np.sqrt(np.array([(x[i:i+n]**2).mean() for i in range(0,len(x)-n,n)]));m=e>max(.006,e.max()*.05);i=np.where(m)[0];a,b=i[0]/100,(i[-1]+1)/100
    g=[];s=None
    for j in range(i[0],i[-1]+1):
        if not m[j]:s=j if s is None else s
        elif s is not None:
            if j-s>22:g.append((round(s/100-a,2),round((j-s)/100,2)))
            s=None
    V[k]=[f,max(0,a-.02),b+.04];print(k,re.search(r'T(\d\d_\d\d_\d\d)_(\w{4})',f).groups(),'panjang %.2f'%(b-a),'jeda',g)
json.dump(V,open('/home/user/animasi/remote/suara.json','w'))
