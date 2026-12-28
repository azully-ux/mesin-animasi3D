"""potong suara asli per kalimat; jeda di dalam kalimat dipendekkan"""
import numpy as np,soundfile as sf,json
x,sr=sf.read('suara/semua.wav');J={}
z,_=sf.read('suara/dodo1.wav');OF=len(x)/sr;x=np.r_[x,z]   # Dodo di file kedua
P=dict(N1=[(.08,2.92)],N2=[(3.51,5.13)],N3=[(5.69,7.24),(7.59,8.92)],N4=[(9.40,10.47),(10.63,11.75)],N5=[(12.14,14.73)],N6=[(15.20,16.22)],N7=[(16.59,18.86),(19.23,19.99)],
 K1=[(20.39,22.69)],K2=[(22.85,24.38)],K3=[(24.77,25.65)],K4=[(26.08,27.19)],K5=[(27.55,27.77),(28.18,28.93)],K6=[(29.49,30.85)],K7=[(31.38,31.92),(32.45,32.74),(33.00,33.67)],M1=[(34.01,36.49)],M2=[(37.12,38.95)],
 R1=[(39.26,40.33)],R2=[(40.66,42.53)],R3=[(42.67,44.64)],R4=[(44.85,47.78)],R5=[(48.0,48.94),(49.18,50.14)],R6=[(50.39,51.88)],R7=[(52.04,53.88),(54.03,55.10),(55.23,56.65)],R8=[(56.74,57.81),(58.01,59.10)],
 T1=[(.15,1.76)],T2=[(1.83,2.87),(3.0,3.88)],T3=[(4.56,6.08)],T4=[(7.34,10.12)],T5=[(10.53,11.23),(11.57,12.84)])
P={k:[(p+OF*(k[0]=='T'),q+OF*(k[0]=='T')) for p,q in v] for k,v in P.items()};G=dict(K5=.34,K7=.24)
for k,v in P.items():
    o=[]
    for i,(a,b) in enumerate(v):
        y=x[max(0,int((a-.03)*sr)):int((b+.07)*sr)].copy();n=int(.012*sr);y[:n]*=np.linspace(0,1,n);n=int(.05*sr);y[-n:]*=np.linspace(1,0,n);o+=([np.zeros(int((G.get(k,.17)-.10)*sr))] if i else [])+[y]
    y=np.r_[np.zeros(int(.06*sr)),*o,np.zeros(int(.15*sr))];sf.write(f'suara/{k}.wav',y,sr,subtype='PCM_16');J[k]=[f'/home/user/animasi/anakkecil/suara/{k}.wav',.07,round(len(y)/sr-.20,3)]
json.dump(J,open('suara_pakai.json','w'),indent=0)
