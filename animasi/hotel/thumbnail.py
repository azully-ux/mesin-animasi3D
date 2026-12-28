import sys;sys.path.insert(0,'/home/user/animasi/tidur')
import numpy as np;from PIL import Image;from thumbteks import buat
a=np.asarray(Image.open('tn/mentah.png').convert('RGB')).astype(float)   # hapus papan nama biar nggak tabrakan sama judul
A,B=140,315;t=np.linspace(0,1,B-A)[:,None,None];a[A:B]=a[A-14:A].mean(0)*(1-t)+a[B:B+14].mean(0)*t
Image.fromarray(a.astype('uint8')).save('tn/dasar.png')
buat('tn/dasar.png','thumbnail.png','KAMAR LAIN','JANGAN DIBUKA!',z=1.28,ox=-190,oy=-60)
