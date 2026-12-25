"""usage: sample.py state seed 秒 pokes... 乱数の待ち+カーソル移動で月末を迎え、最初のイベントを数える。pokes は addr=val"""
import random
from ev import *
c=boot();c.unserialize(core_data(sys.argv[1]));R=random.Random(int(sys.argv[2]));T=time.time()+float(sys.argv[3]);P=[tuple(int(x,16) for x in a.split('=')) for a in sys.argv[4:]]
for i in range(400): c.set_buttons(['b'] if i<200 and i%30<4 else []);c.run()
poke(c,0x1604,7)
for a,v in P: poke(c,a,v)
raw=c.serialize()
while time.time()<T:
    c.unserialize(raw);k=R.randrange(2,60);b=R.choice(['up','down','left','right']);n0=R.randrange(0,k)
    v=0x5400-20-2*k;poke(c,0x1602,v&255);poke(c,0x1603,v>>8)
    p=rd(c,0x998)[0];m=rd(c,0x1606,2);on=None;s=None;e='--'
    for i in range(k+500):
        c.set_buttons([b] if i<n0 else []);c.run();n=rd(c,0x998)[0]
        if on is None and n<p: on=i;s=rd(c,0x987).hex()
        if on is not None and n>0: e='%02x'%rd(c,0x8d0)[0];break
        if on is not None and rd(c,0x1606,2)!=m: break
    print(k,b,n0,s,e,flush=True)
