# Muzikë tensioni për videot e lajmeve (sintetizuar nga zero, pa të drejta autori)
# Përdorimi: python3 muzika_tension.py kohezgjatja dalja.wav goditjet(0.2,5.2,...) fundi(27.8)
import sys, numpy as np, scipy.io.wavfile as w
from scipy.signal import lfilter, butter
SR = 44100
KZ = float(sys.argv[1]); OUT = sys.argv[2]
HITS = [float(x) for x in sys.argv[3].split(',')]; FUNDI = float(sys.argv[4])
N = int(KZ * SR); t = np.arange(N) / SR
rng = np.random.default_rng(7)
def f(n): return 440 * 2 ** ((n - 69) / 12)
def lp(x, fc): b, a = butter(2, fc / (SR / 2)); return lfilter(b, a, x)
def hp(x, fc): b, a = butter(2, fc / (SR / 2), 'high'); return lfilter(b, a, x)
def saw(fr, d=0.0): return 2 * ((t * fr * (1 + d)) % 1) - 1
def env_seg(s, e, a=0.5, r=0.8):
    m = np.zeros(N); S, E = int(s * SR), min(N, int(e * SR))
    m[S:E] = 1; A = int(a * SR); R = int(r * SR)
    m[S:S + A] *= np.linspace(0, 1, A)[:max(0, min(A, E - S))] if E - S > 0 else 1
    if E - R > S: m[E - R:E] *= np.linspace(1, 0, R)
    return m

tension = env_seg(0, FUNDI + 0.4, 0.8, 0.6)
calm = env_seg(FUNDI, KZ, 0.6, 2.2)

# 1. Drone i errët në Re (D), me filtër që «merr frymë»
drone = (saw(f(38), -.003) + saw(f(38), .003) + 0.6 * saw(f(45), .002)) / 2.6
lfo = 0.5 + 0.5 * np.sin(2 * np.pi * t * 0.18)
drone = lp(drone, 260) * (0.7 + 0.3 * lfo) + 0.5 * np.sin(2 * np.pi * f(26) * t)
# 2. Disonancë e lartë (sekondë e vogël), hyn pas skenës së parë
dis = (np.sin(2 * np.pi * f(74) * t) + np.sin(2 * np.pi * f(75) * t)) * (0.5 + 0.5 * np.sin(2 * np.pi * t * 5.5)) * 0.18
dis *= env_seg(HITS[1] if len(HITS) > 1 else 4, FUNDI, 3.0, 1.0)
# 3. Rrahje zemre (lub-dub), rreth 72 në minutë
zemra = np.zeros(N); beat = 60 / 72
k = 0
while k * beat + 0.2 < FUNDI:
    for off, amp in ((0, 1.0), (0.26, 0.7)):
        s = int((k * beat + 0.2 + off) * SR); L = min(int(0.22 * SR), N - s)
        if L <= 0: continue
        tt = np.arange(L) / SR; fr = 45 + 40 * np.exp(-tt * 30)
        zemra[s:s + L] += np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 16) * amp
    k += 1
# 4. Tik-tak ore gjatë hapave (nga goditja e katërt deri te fundi)
ora = np.zeros(N)
if len(HITS) >= 4:
    s0 = HITS[-2] if len(HITS) >= 5 else HITS[3]
    q = 60 / 144
    j = 0
    while s0 + j * q < FUNDI:
        s = int((s0 + j * q) * SR); L = min(int(0.03 * SR), N - s)
        nz = rng.standard_normal(L); ora[s:s + L] += nz * np.exp(-np.arange(L) / SR * 180) * (0.5 if j % 2 else 0.3)
        j += 1
    ora = hp(ora, 4000)
# 5. Goditje të mëdha + ngritje (riser) para tyre
godit = np.zeros(N); riser = np.zeros(N)
for i, h in enumerate(HITS):
    s = int(h * SR); L = min(int(2.2 * SR), N - s)
    if L <= 0: continue
    tt = np.arange(L) / SR
    boom = np.sin(2 * np.pi * np.cumsum(38 + 90 * np.exp(-tt * 12)) / SR) * np.exp(-tt * 2.6)
    nz = lp(rng.standard_normal(L), 1800) * np.exp(-tt * 7) * 0.5
    godit[s:s + L] += boom + nz
    if i > 0:  # riser 1.2 s para goditjes
        R = int(1.2 * SR); rs = max(0, s - R); Lr = s - rs
        rn = hp(rng.standard_normal(Lr), 900) * np.linspace(0, 1, Lr) ** 2.2 * 0.35
        sw = np.sin(2 * np.pi * np.cumsum(np.linspace(200, 900, Lr)) / SR) * np.linspace(0, 1, Lr) ** 3 * 0.12
        riser[rs:s] += rn + sw
# 6. Fundi: akord i ngrohtë në Re maxhor (zgjidhja = jeni të mbrojtur)
akord = sum(np.sin(2 * np.pi * f(n) * t) + 0.3 * np.sin(2 * np.pi * 2 * f(n) * t) for n in (50, 54, 57, 62, 66)) / 6
akord = lp(akord, 2200)

mix = (drone * 0.55 + dis + zemra * 0.75 + ora * 0.5 + riser) * tension + godit * 0.9 + akord * calm * 0.55
fi = int(0.05 * SR); mix[:fi] *= np.linspace(0, 1, fi)
fo = int(1.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
# stereo i thjeshtë: disonanca dhe ora pak anash
L = mix + 0.15 * dis * tension - 0.1 * ora * tension; Rr = mix - 0.15 * dis * tension + 0.1 * ora * tension
st = np.stack([L, Rr], 1); st /= np.max(np.abs(st)) * 1.08
w.write(OUT, SR, (st * 32767).astype(np.int16))
print('gati', OUT)
