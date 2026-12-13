"""Original background track for the reels: warm chords and a soft plucked arpeggio, light kick on beats 1 and 3, no hi-hat.
python3 music.py <seconds> <out.wav>   (120 bpm, Am - F - C - G, fades out over the last 1.2 s)"""
import sys, wave, numpy as np
SR=44100; LEN=float(sys.argv[1]); out=sys.argv[2]; BPM=118; B=60/BPM
n=int(SR*LEN); t=np.arange(n)/SR; mix=np.zeros(n)
f=lambda m: 440*2**((m-69)/12)
CH=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]          # Am F C G
def env(dur,a=.01,r=.3):
    k=np.arange(int(dur*SR))/SR; e=np.minimum(1,k/a)*np.exp(-k/r); return e
def tone(freq,dur,shape='tri'):
    k=np.arange(int(dur*SR))/SR; ph=2*np.pi*freq*k
    return (2/np.pi)*np.arcsin(np.sin(ph)) if shape=='tri' else np.sin(ph)
def add(sig,start):
    i=int(start*SR); j=min(n,i+len(sig)); 
    if i<n: mix[i:j]+=sig[:j-i]
bar=4*B; bars=int(np.ceil(LEN/bar))
for b in range(bars):
    ch=CH[b%4]; s=b*bar
    for m in ch:                                              # pad: soft, slow attack, whole bar
        for det in (0,.07): add(.05*tone(f(m)*(1+det/100),bar)*np.minimum(1,np.arange(int(bar*SR))/SR/.25)*np.exp(-np.arange(int(bar*SR))/SR/3),s)
    add(.16*tone(f(ch[0]-12),bar,'sin')*env(bar,.02,1.2),s)   # bass note
    arp=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12]*2               # 8th-note pluck
    for k,m in enumerate(arp): add(.07*tone(f(m),B/2*1.6)*env(B/2*1.6,.004,.18),s+k*B/2)
    for k in (0,2):                                           # gentle kick
        d=.35; kk=np.arange(int(d*SR))/SR; add(.35*np.sin(2*np.pi*(48*kk+40*(1-np.exp(-kk*18))/18))*np.exp(-kk*9),s+k*B)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
fade=np.clip((LEN-t)/1.2,0,1); mix*=fade*np.clip(t/.05,0,1)
pcm=(mix/np.max(np.abs(mix))*.8*32767).astype(np.int16)
w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
