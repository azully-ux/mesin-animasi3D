"""Potong suara per kalimat -> suara/potong/K.wav + suara_pakai.json. faktor nada: suara yang kerendahan dinaikkan sedikit supaya terdengar bocil"""
import soundfile as sf,numpy as np,subprocess,json,os
H='/home/user/animasi/terakhir/';P=dict(N1=('narator',.10,3.39),N2=('narator',4.10,5.55),N3=('narator',6.17,9.05),N4=('narator',9.46,13.72),N5=('narator',14.37,17.65),N6=('narator',18.45,20.42),N7=('narator',21.16,23.78),N8=('narator',25.28,27.97),N9=('narator',28.48,31.01),N10=('narator',31.63,32.93),N11=('narator',33.40,35.48),
 R1=('riki',.12,1.82),R2=('riki',2.28,4.04),R3=('riki',4.35,5.20),R4=('riki',5.66,7.01),R5=('riki',7.68,9.55,1.38),R6=('riki',10.24,10.74,1.55),
 T1=('tio',.08,2.27),T2=('tio',2.50,4.13),T3=('tio',4.22,5.33),T4=('tio',5.50,7.17),T5=('tio',7.32,8.70),
 D1=('dika',1.14,3.18,1.24),D2=('dika',3.66,4.64,1.24),D3=('dika',5.37,7.37,1.24),D4=('dika',7.88,8.60,1.24),U1=('ucup',.80,1.60),U2=('ucup',2.0,2.68),U3=('ucup',3.24,4.36,1.32),U4=('ucup',4.72,5.32),E1=('emak',.11,3.13))
O={};W={}
for k,(n,a,b,*f) in P.items():
    if n not in W:W[n]=sf.read(H+f'suara/{n}.wav')[0]
    x=W[n];y=x[max(0,int((a-.06)*48000)):int((b+.12)*48000)].copy();y=np.concatenate([np.zeros(max(0,int((.06-a)*48000))),y,np.zeros(2400)]);m=int(.02*48000);y[:m]*=np.linspace(0,1,m);p=H+f'suara/potong/{k}.wav';sf.write(p,y,48000,subtype='PCM_16')
    if f:q=p+'.t.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-af',f'asetrate={int(48000*f[0])},aresample=48000,atempo={1/f[0]:.4f}','-c:a','pcm_s16le',q],check=True);os.replace(q,p)
    O[k]=[p,.06,round(.06+b-a,3)]
json.dump(O,open(H+'suara_pakai.json','w'),indent=0);print(len(O),round(sum(v[2]-v[1] for v in O.values()),1))
