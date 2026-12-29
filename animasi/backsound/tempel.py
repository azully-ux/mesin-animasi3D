"""python3 tempel.py VIDEO_ASLI.mp4 HASIL.mp4 FOLDER_AUDIO : kenali video ini proyek yang mana (dicocokin ke PROYEK_lama.wav), lalu tempel PROYEK_baru.wav. Gambar disalin utuh."""
import sys,glob,os,subprocess,numpy as np
V,O,D=sys.argv[1:4];SR=4000
def baca(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
v=baca(V);H=[]
for f in sorted(glob.glob(D+'/*_lama.wav')):
    a=baca(f);n=2**int(np.ceil(np.log2(len(v)+len(a))));c=np.fft.irfft(np.fft.rfft(v,n)*np.conj(np.fft.rfft(a,n)),n);i=int(c.argmax());g=i if i<n//2 else i-n;H.append((c[i]/np.sqrt((v**2).sum()*(a**2).sum()),g/SR,(len(v)-len(a))/SR,os.path.basename(f)[:-9]))
H.sort(reverse=True);k,g,d,p=H[0];print(os.path.basename(V),'->',p,'kecocokan %.3f geser %.3f s beda durasi %.3f s'%(k,g,d),'| kedua',H[1][3],'%.3f'%H[1][0])
if k<.8 or abs(g)>.03 or abs(d)>.15:sys.exit('TIDAK COCOK, jangan ditempel (versinya beda)')
subprocess.run(['ffmpeg','-y','-v','error','-i',V,'-i',f'{D}/{p}_baru.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',O],check=True)
