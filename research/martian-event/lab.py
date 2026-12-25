import sys,struct,zlib,os,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from libretro_core import LibretroCore
CORE=os.environ.get('SNES9X_CORE','');ROM=os.environ.get('HANJUKU_ROM','')
if not CORE or not ROM: sys.exit('環境変数 SNES9X_CORE と HANJUKU_ROM を設定してください')
def core_data(p):
    b=open(p,'rb').read()
    if b[:6]==b'#RZIPv':
        q=20;o=b''
        while q<len(b):
            k=struct.unpack('<I',b[q:q+4])[0];q+=4;o+=zlib.decompress(b[q:q+k]);q+=k
        b=o
    if b[:7]==b'RASTATE':
        q=8
        while q<len(b):
            t=b[q:q+4];n=struct.unpack('<I',b[q+4:q+8])[0]
            if t==b'MEM ': return b[q+8:q+8+n]
            q+=8+((n+7)&~7)
    return b
def boot():
    sd=os.path.join(os.path.dirname(os.path.abspath(__file__)),'save');os.makedirs(sd,exist_ok=True)
    c=LibretroCore(CORE,save_dir=sd);c.load_game(ROM);c.run();return c
import ctypes
def wram(c):
    p=c._lib.retro_get_memory_data(2);return ctypes.string_at(p,0x20000)
def png(c,path):
    f=c.frame;w,h=f.width,f.height
    raw=b''.join(b'\0'+f.rgb[y*w*3:(y+1)*w*3] for y in range(h))
    ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
def grab(c):
    f=c.frame;return f.width,f.height,f.rgb
def sheet(fr,path,cols=6):
    w,h=256,224;rows=-(-len(fr)//cols);buf=bytearray(w*cols*3*h*rows)
    for i,(fw,fh,rgb) in enumerate(fr):
        x,y=i%cols*w,i//cols*h
        for r in range(min(h,fh)):
            o=((y+r)*w*cols+x)*3;s=rgb[r*fw*3:r*fw*3+min(w,fw)*3];buf[o:o+len(s)]=s
    W,H=w*cols,h*rows;raw=b''.join(b'\0'+bytes(buf[y*W*3:(y+1)*W*3]) for y in range(H))
    ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,1))+ch(b'IEND',b''))
