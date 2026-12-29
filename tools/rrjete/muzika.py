# Muzikë elektronike ambientale, e sintetizuar nga zero (pa të drejta autori)
import sys, numpy as np, scipy.io.wavfile as w
SR=44100
def nota(n): return 440*2**((n-69)/12)
def lp(x,a):  # filtër i thjeshtë lowpass
    y=np.empty_like(x); s=0.0
    for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
    return y
def saw(f,t,det=0.0): return 2*((t*f*(1+det))%1)-1
def zarf(n,a,r):
    e=np.ones(n); A=min(int(a*SR),n); R=min(int(r*SR),n-A)
    e[:A]=np.linspace(0,1,A); 
    if R>0: e[-R:]=np.linspace(1,0,R)
    return e
def kenge(kohezgjatja, akordet, bpm, tension):
    N=int(kohezgjatja*SR); out=np.zeros((N,2)); t=np.arange(N)/SR
    bar=60/bpm*4; nb=int(np.ceil(kohezgjatja/bar))
    # pad
    pad=np.zeros(N)
    for b in range(nb):
        ak=akordet[b%len(akordet)]; s=int(b*bar*SR); e=min(N,int((b+1)*bar*SR)+int(.6*SR))
        if s>=N: break
        tt=t[s:e]-t[s]; seg=np.zeros(e-s)
        for n in ak:
            for d in (-0.004,0.004): seg+=saw(nota(n),tt,d)
        seg*=zarf(e-s,0.8,0.9)/ (len(ak)*2)
        pad[s:e]+=seg
    pad=lp(lp(pad,0.035),0.06)*0.9
    # arpexh
    arp=np.zeros(N); step=60/bpm/2
    for k in range(int(kohezgjatja/step)):
        b=int(k*step/bar); ak=akordet[b%len(akordet)]
        n=ak[[0,1,2,1][k%4]]+12
        s=int(k*step*SR); L=min(int(0.35*SR),N-s); tt=np.arange(L)/SR
        tone=np.sign(np.sin(2*np.pi*nota(n)*tt))*0.5+np.sin(2*np.pi*nota(n)*tt)
        arp[s:s+L]+=tone*np.exp(-tt*9)*0.18
    arp=lp(arp,0.18)
    # bas
    bas=np.zeros(N)
    for b in range(nb):
        n=akordet[b%len(akordet)][0]-12; 
        for q in range(4):
            s=int((b*bar+q*bar/4)*SR)
            if s>=N: break
            L=min(int(bar/4*SR*0.9),N-s); tt=np.arange(L)/SR
            bas[s:s+L]+=np.sin(2*np.pi*nota(n)*tt)*np.exp(-tt*2.5)*0.35
    # goditje (kick) dhe zile
    perk=np.zeros(N); beat=60/bpm
    for k in range(int(kohezgjatja/beat)):
        s=int(k*beat*SR); L=min(int(0.25*SR),N-s); tt=np.arange(L)/SR
        f=50+90*np.exp(-tt*35); perk[s:s+L]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*14)*0.55
        s2=int((k+0.5)*beat*SR)
        if s2<N:
            L2=min(int(0.06*SR),N-s2); nz=np.random.default_rng(k).standard_normal(L2)
            hp=nz-lp(nz,0.5); perk[s2:s2+L2]+=hp*np.exp(-np.arange(L2)/SR*60)*0.08*tension
    mix=pad*0.55+arp+bas+perk
    # hyrje dhe dalje graduale
    fi=int(1.2*SR); fo=int(2.0*SR); mix[:fi]*=np.linspace(0,1,fi); mix[-fo:]*=np.linspace(1,0,fo)
    # stereo: arpexhi pak majtas/djathtas
    pan=0.5+0.25*np.sin(2*np.pi*t*0.25)
    out[:,0]=mix-arp*(pan-0.5); out[:,1]=mix+arp*(pan-0.5)
    out/=np.max(np.abs(out))*1.12
    return out
lloji=sys.argv[1]; kz=float(sys.argv[2])
if lloji=='lajm':   # neutral, informues: C maj7 / Am / F / G
    ak=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]]; bpm=100; ten=0.7
else:               # tension i lehtë: Am / F / Dm / E
    ak=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]; bpm=104; ten=1.0
w.write(sys.argv[3],SR,(kenge(kz,ak,bpm,ten)*32767).astype(np.int16))
