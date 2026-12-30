# Trilha instrumental simples, gerada aqui (sem direitos autorais)
import numpy as np, wave, sys
SR=44100; DUR=37.0; BPM=96; beat=60/BPM
t=np.arange(int(SR*DUR))/SR; out=np.zeros_like(t)
def note(f): return 440*2**((f-69)/12)
prog=[(60,64,67),(55,59,62),(57,60,64),(53,57,60)]   # C G Am F
bar=4*beat
for i in range(int(DUR/bar)+1):
    ch=prog[i%4]; s=i*bar; e=min(DUR,s+bar)
    idx=(t>=s)&(t<e); tt=t[idx]-s
    env=np.minimum(1,tt/0.4)*np.minimum(1,(bar-tt)/0.3)
    for n in ch:
        fr=note(n)
        out[idx]+=0.06*env*(np.sin(2*np.pi*fr*tt)+0.35*np.sin(2*np.pi*2*fr*tt)+0.15*np.sin(2*np.pi*fr*1.005*tt))
    bass=note(ch[0]-24)
    out[idx]+=0.10*env*np.sin(2*np.pi*bass*tt)
    # arpejo
    for k in range(8):
        ns=s+k*beat/2
        if ns>=DUR: break
        j=(t>=ns)&(t<ns+0.35); tt2=t[j]-ns
        fr=note(ch[k%3]+12)
        out[j]+=0.045*np.exp(-tt2*7)*np.sin(2*np.pi*fr*tt2)
# batida leve
for k in range(int(DUR/beat)):
    s=k*beat
    if s<2*bar: continue
    j=(t>=s)&(t<s+0.25); tt=t[j]-s
    out[j]+=0.22*np.exp(-tt*18)*np.sin(2*np.pi*(55+60*np.exp(-tt*30))*tt)
    hs=s+beat/2; j=(t>=hs)&(t<hs+0.05); tt=t[j]-hs
    out[j]+=0.03*np.exp(-tt*80)*np.random.uniform(-1,1,j.sum())
fade=np.minimum(1,np.minimum(t/1.5,(DUR-t)/3.0)); out*=fade
out=out/np.max(np.abs(out))*0.8
w=wave.open(sys.argv[1],"w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print("ok")
