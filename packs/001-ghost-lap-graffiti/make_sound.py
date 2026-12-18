import math,struct,wave
from pathlib import Path
RATE=44100
OUT=Path(__file__).parent/"audio"
def tone(path,notes,dur=.25,vol=.22):
 n=int(RATE*dur); data=[]
 for i in range(n):
  t=i/RATE; s=sum(a*math.sin(2*math.pi*f*t) for f,a in notes); e=min(1,i/500)*min(1,(n-i)/1800); data.append(struct.pack('<h',int(max(-1,min(1,s*vol*e))*32767)))
 with wave.open(str(path),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(RATE);w.writeframes(b''.join(data))
OUT.mkdir(exist_ok=True)
tone(OUT/"boost.wav",[(220,1),(440,.5)],.28,.28)
tone(OUT/"spray.wav",[(900,1),(1200,.4)],.12,.18)
tone(OUT/"win.wav",[(523,.8),(659,.7),(784,.7)],.5,.2)
