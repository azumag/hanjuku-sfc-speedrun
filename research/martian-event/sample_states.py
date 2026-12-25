"""usage: sample_states.py state 秒  状態ごとの 0C 率。k=2..180 を順に"""
from ev import *
from collections import Counter
c=boot();c.unserialize(core_data(sys.argv[1]));T=time.time()+float(sys.argv[2])
for i in range(400): c.set_buttons(['b'] if i<200 and i%30<4 else []);c.run()
a=int.from_bytes(rd(c,0x1602,2),'little')
for i in range(30): c.set_buttons([]);c.run()
if int.from_bytes(rd(c,0x1602,2),'little')-a<20: print(sys.argv[1][-12:-6],'時計停止');sys.exit()
raw=c.serialize();C=Counter();k=2;ks=[]
while time.time()<T and k<240:
    c.unserialize(raw);v=0x5400-20-2*k;poke(c,0x1602,v&255);poke(c,0x1603,v>>8)
    p=rd(c,0x998)[0];m=rd(c,0x1606,2);on=None;e='--'
    for i in range(k+400):
        c.set_buttons([]);c.run();n=rd(c,0x998)[0]
        if on is None and n<p: on=i
        if on is not None and n>0: e='%02x'%rd(c,0x8d0)[0];break
        if on is not None and rd(c,0x1606,2)!=m: e='none';break
    C[e]+=1;k+=1
    if e=='0c': ks.append(k-1)
print(sys.argv[1][-12:-6],'月',rd(c,0x1604)[0],'n',sum(C.values()),'0c',C['0c'],ks,C.most_common(6),flush=True)
