"""抽選表を書き換えた一時 ROM で、指定したイベントだけを起こす。usage: force_event.py 0c states/repro-base.state"""
import lab,os,tempfile
from ev import *
X=int(sys.argv[1],16)
r=bytearray(open(lab.ROM,'rb').read())
o=lambda a:((a>>16)&0x7f)*0x8000+(a&0x7fff)
b=o(0x04FC01);r[b:b+4]=bytes([100,1,100,X])
for a in (0x04FC09,0x04FC11,0x04FC15,0x04FC21,0x04FC25,0x04FC29,0x04FC2D,0x04FC31): 
    if a!=0x04FC01: r[o(a)]=0
t=tempfile.NamedTemporaryFile(suffix='.sfc');t.write(r);t.flush();lab.ROM=t.name
c=boot();c.unserialize(core_data(sys.argv[2]))
for i in range(400): c.set_buttons(['b'] if i<200 and i%30<4 else []);c.run()
poke(c,0x1602,0xe0);poke(c,0x1603,0x53);poke(c,0x1604,7)
m=rd(c,0x1606,2);c0=wram(c);ev=[];last=99;fr=[];on=False
for i in range(9000):
    c.set_buttons(['a'] if on and i%12<4 else ['b'] if on and 6<=i%12<10 else []);c.run()
    n=rd(c,0x998)[0]
    if n<10: on=True
    if on and n!=last: last=n;ev.append('%02x'%rd(c,0x8d0)[0]);j=i
    if on and i%40==0 and len(fr)<40: fr.append(grab(c))
    if rd(c,0x1606,2)!=m:break
c1=wram(c)
print('%02x'%X,i,ev,[(hex(q),c0[q],c1[q]) for q in list(range(0x1608,0x160b))+list(range(0x1640,0x1690)) if c0[q]!=c1[q]],flush=True)
if fr: sheet(fr,'event-%02x.png'%X,8)
