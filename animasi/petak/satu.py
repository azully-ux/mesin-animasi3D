"""python3 satu.py FOLDER KELUAR: sambung potongan adegan (seg/) + suara -> PetakUmpet_FULL.mp4, _PART1.mp4, _PART2.mp4. Tiap berkas disamakan ke -14 LUFS"""
import sys,os,subprocess,re
from multiprocessing.pool import ThreadPool
F,K=[os.path.abspath(q) for q in sys.argv[1:3]];HERE='/home/user/animasi/petak/'
exec(compile(open(HERE+'urutan.py').read().split("if __name__")[0],'urutan','exec'))
fr=lambda q:round(q*60);TG=fr(TP2)/60;AK=fr(TOT)/60
def buat(q):
    nm,ks,a,b=q;L=f'{F}/l_{nm}.txt';open(L,'w').write(''.join(f"file '{F}/seg/{k}.mp4'\n" for k in ks));P=f'atrim={a:.5f}:{b:.5f},asetpts=PTS-STARTPTS'
    e=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',F+'/mix.wav','-af',P+',ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);g=-14-I
    for _ in range(3):   # ulangi sampai pas sesudah pembatas puncak
        t=f'{F}/a_{nm}.wav';subprocess.run(['ffmpeg','-v','error','-y','-nostdin','-i',F+'/mix.wav','-af',f'{P},volume={g:.2f}dB,aresample=192000,alimiter=limit=0.785:attack=4:release=60:level=false,aresample=48000','-c:a','pcm_s16le',t],check=True)
        e=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',t,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);pk=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1]
        if abs(I+14)<.3:break
        g+=-14-I
    o=f'{K}/PetakUmpet_{nm}.mp4';subprocess.run(['ffmpeg','-v','error','-y','-nostdin','-f','concat','-safe','0','-i',L,'-i',t,'-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',o],check=True);return nm,round(b-a,2),I,pk,round(os.path.getsize(o)/1e6,1)
S=[s[0] for s in SH];i=S.index('G1');J=[('PART1',S[:i],0,TG),('PART2',S[i:],TG,AK),('FULL',S,0,AK)]
for r in ThreadPool(3).imap(buat,[j for j in J if all(os.path.exists(f'{F}/seg/{k}.mp4') for k in j[1])]):print(*r,flush=True)
