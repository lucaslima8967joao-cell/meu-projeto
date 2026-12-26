import numpy as np, wave
SR=44100; BPM=92; beat=60/BPM; DUR=98.0
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def ks(freq,dur,bright=0.5,decay=0.996):
    n=int(SR*dur); p=int(SR/freq); buf=rng.uniform(-1,1,p)
    # suaviza o ruído inicial (som mais quente)
    for _ in range(2): buf=0.5*(buf+np.roll(buf,1))
    out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]
        j=i%p; buf[j]=decay*(bright*buf[j]+(1-bright)*buf[j-1])
    return out*np.exp(-np.arange(n)/(SR*1.6))
def add(sig,t,gain=1.0,pan=0.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    L[i:j]+=sig[:j-i]*gain*(1-pan)/1; R[i:j]+=sig[:j-i]*gain*(1+pan)/1
nf=lambda m:440*2**((m-69)/12)
# progressão G - D - Em - C (acordes de violão, MIDI)
chords=[[43,47,50,55,59,67],[38,45,50,57,62,66],[40,47,52,55,59,64],[48,52,55,60,64,67]]
cache={}
def note(m,d):
    k=(m,round(d,2))
    if k not in cache: cache[k]=ks(nf(m),d)
    return cache[k]
bar=4*beat; t=0.0; k=0
# padrão de dedilhado (índices das cordas) em colcheias
pat=[0,3,4,5,3,4,2,4]
while t<DUR:
    ch=chords[k%4]
    for s in range(8):
        tt=t+s*beat/2
        idx=pat[s]; m=ch[idx]
        add(note(m,2.2),tt,0.22 if s else 0.30,pan=-0.25+0.1*idx)
    # baixo
    add(note(ch[0]-12+12,2.5)*0.9,t,0.25,0); add(note(ch[0],2.0),t+2*beat,0.15,0)
    t+=bar; k+=1
# percussão a partir do compasso 3: bumbo leve + chocalho
def kick():
    n=int(SR*0.35); tt=np.arange(n)/SR; f=55+60*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
def shaker():
    n=int(SR*0.08); s=rng.uniform(-1,1,n); s=s-np.convolve(s,np.ones(6)/6,'same')
    return s*np.exp(-np.arange(n)/(SR*0.02))
K=kick(); S=shaker(); t=2*bar
while t<DUR-bar:
    for b in range(4):
        if b in (0,2): add(K,t+b*beat,0.35)
        add(S,t+b*beat+beat/2,0.10,0.3); add(S,t+b*beat,0.05,-0.3)
    t+=bar
mix=np.stack([L,R],1)
mix/=np.max(np.abs(mix))*1.05
env=np.ones(N); fi=int(SR*1.5); fo=int(SR*4)
env[:fi]=np.linspace(0,1,fi); env[N-fo:]=np.linspace(1,0,fo)
mix*=env[:,None]
with wave.open("musica.wav","wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype(np.int16).tobytes())
print("ok")
