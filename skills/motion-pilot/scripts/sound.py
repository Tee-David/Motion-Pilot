#!/usr/bin/env python3
"""Synthesize a sound bed + SFX from the animation's cue list, optionally duck under a voiceover and master to a LUFS target.
  sound.py --cues PROJECT/cues.json --dur 30 --palette clean-tech --out mix.wav [--timemap map.json] [--voice vo.wav] [--music bed.mp3] [--lufs -14]
Palettes: clean-tech bright-pop warm-lofi bold-poster dreamy-glass minimal-ui cinematic none   (see references/craft/sound.md)
Cue types (declare with M.cue(t,type) in project.js): type tick click swap pop whoosh riser reverse build impact ding hit success notify swipe
Cue options: gain, pan, panTo (travels with the object), dur (whoosh, swipe, riser, reverse, build: the length of the move),
  align 'start' | 'peak' | 'end' (which part of the sound sits on t; reverse and build end on t), pitch (semitones), lp / hp (Hz), n (build: clicks)
Real sounds: --kit DIR plays recordings instead of the built-in effects. Name files by cue (click.wav, click-2.wav, whoosh.wav) or put takes in a
  folder of that name; a cue can name its own with sound: 'seat-belt'. The cue's type still sets its job and level. Each recording is placed by the moment
  it arrives, not by the start of the file. Cues without a file use the built-in effect, or stay quiet with --kit-only. credits.csv in the kit: file,source,licence
  --room FILE lays a very quiet real room under a film with no music (--room-level, default -54 dBFS): total digital silence sounds broken
Shape: --silence 12.4-13.1 (everything but the voice stops) | --ring 28.2 (the bed ends here and only its last note echoes on)
  --hold-lows 9 (a supplied track keeps its low end back until then) | --key D (tuned effects moved to the track's key)
Check: --stems DIR writes bed.wav and sfx.wav; play or measure sfx.wav alone. The report counts the four jobs and names any build-up with no landing.
All synthesis is royalty-free (numpy/scipy). --music replaces the synthesized bed with YOUR licensed track (it is looped/trimmed and ducked)."""
import argparse, csv, glob, json, os, re, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000
rng = np.random.default_rng(7)
hz = lambda n: 440*2**((n-69)/12)
def filt(x, kind, f, o=2):
    f = np.array(f)/(SR/2) if kind == 'bp' else f/(SR/2)
    return sosfilt(butter(o, f, kind, output='sos'), x)
def env(n, a, d):
    t = np.arange(n)/SR; return np.minimum(1, t/max(a, 1e-4))*np.exp(-np.maximum(0, t-a)/d)

# ---------- voices ----------
def kick(g=1., sub=45):
    n = int(.45*SR); t = np.arange(n)/SR; f = sub+110*np.exp(-t/.035)
    s = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.16)+filt(rng.normal(0, 1, n), 'hp', 3000)*np.exp(-t/.004)*.25
    return np.tanh(s*1.6)*g
def hat(open_=False, br=1.):
    n = int((.18 if open_ else .06)*SR); return filt(rng.normal(0, 1, n), 'hp', 7500*br, 4)*env(n, .001, .07 if open_ else .018)
def clap():
    n = int(.3*SR); s = filt(rng.normal(0, 1, n), 'bp', (900, 2600)); e = np.zeros(n)
    for o in (0, .011, .022):
        i = int(o*SR); e[i:] += env(n-i, .001, .012 if o < .02 else .09)
    return s*e
def snap():
    n = int(.12*SR); return filt(rng.normal(0, 1, n), 'bp', (1800, 5500))*env(n, .0005, .03)
def click(br=1.):
    n = int(.03*SR); t = np.arange(n)/SR
    return filt(rng.normal(0, 1, n), 'bp', (2500*br, 6000*br))*env(n, .0005, .006)+np.sin(2*np.pi*1800*br*t)*env(n, .0005, .004)*.4
def tick(br=1.):
    n = int(.02*SR); t = np.arange(n)/SR; return np.sin(2*np.pi*2400*br*t)*env(n, .0003, .004)*.7
def whoosh(d, f0, f1, rev=False):
    n = int(d*SR); x = rng.normal(0, 1, n); out = np.zeros(n)
    for i in range(0, n, 1024):
        f = f0*(f1/f0)**(i/n); out[i:i+1024] = filt(x[i:i+1024], 'bp', (max(80, f*.6), min(20000, f*1.6)), 1)
    t = np.linspace(0, 1, n); return out*((np.sin(np.pi*t)**2) if not rev else t**3*(1-t)**.3)
def riser(d):
    n = int(d*SR); t = np.arange(n)/SR; f = 200*(8**(t/d))
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*.3+whoosh(d, 400, 9000)*.9)*(t/d)**2
def impact(low=38, d=2.2):
    n = int(d*SR); t = np.arange(n)/SR
    return np.tanh((np.sin(2*np.pi*(low+40*np.exp(-t/.08))*t)*np.exp(-t/.6)+filt(rng.normal(0, 1, n), 'lp', 1800)*np.exp(-t/.25)*.6)*1.4)
def ding(f=1318.5, d=1.6):
    n = int(d*SR); t = np.arange(n)/SR
    return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t/(.6/m)) for m, a in ((1, 1), (2.01, .4), (3.02, .18), (4.1, .08)))*env(n, .002, .8)
def pop(br=1.):
    n = int(.12*SR); t = np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(500*br+900*br*np.exp(-t/.02))/SR)*env(n, .001, .03)
def pluck(f, d=.5):
    n = int(d*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t)*np.exp(-t/.08))*env(n, .002, d*.35)
def pad(notes, d, cut=1500, a=.3, wave='saw'):
    n = int(d*SR); t = np.arange(n)/SR; s = np.zeros(n)
    for m in notes:
        for det in (-.08, 0, .08):
            f = hz(m+det); s += ((2*((f*t) % 1)-1) if wave == 'saw' else np.sin(2*np.pi*f*t))*.12
    return filt(s, 'lp', cut)*np.clip(np.minimum(1, t/a)*np.minimum(1, (d-t)/.25), 0, 1)
def bass(m, d, drive=1.5):
    n = int(d*SR); t = np.arange(n)/SR; f = hz(m)
    return np.tanh(drive*(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t)))*env(n, .005, d*.6)

# ---------- palettes ----------
CH_MIN = [[53,57,60,64,67],[50,53,57,60,64],[46,50,53,57,62],[45,52,55,60,64]]
CH_MAJ = [[48,52,55,59,64],[55,59,62,66,69],[45,52,57,60,64],[53,57,60,64,67]]
PAL = {
 'clean-tech':  dict(bpm=120, chords=CH_MIN, pad=dict(cut=1800, wave='saw'), drums='four',  bass=True,  arp=None,    rev=.9, bed=.55, br=1.0, sfx=1.0),
 'bright-pop':  dict(bpm=112, chords=CH_MAJ, pad=dict(cut=2600, wave='saw'), drums='half',  bass=True,  arp=.25,     rev=.6, bed=.5,  br=1.25, sfx=1.1),
 'warm-lofi':   dict(bpm=82,  chords=CH_MIN, pad=dict(cut=900,  wave='sine'),drums='lofi',  bass=True,  arp=None,    rev=.7, bed=.5,  br=.7,  sfx=.8),
 'bold-poster': dict(bpm=128, chords=CH_MIN, pad=dict(cut=1400, wave='saw'), drums='four',  bass=True,  arp=None,    rev=.4, bed=.6,  br=1.1, sfx=1.3, sub=38),
 'dreamy-glass':dict(bpm=80,  chords=CH_MAJ, pad=dict(cut=3200, wave='sine'),drums=None,    bass=False, arp=.5,      rev=1.6,bed=.55, br=1.3, sfx=.8),
 'minimal-ui':  dict(bpm=100, chords=None,   pad=None,                       drums=None,    bass=False, arp=None,    rev=.3, bed=0,   br=1.1, sfx=.9),
 'cinematic':   dict(bpm=90,  chords=CH_MIN, pad=dict(cut=900,  wave='saw'), drums=None,    bass=True,  arp=None,    rev=1.8,bed=.6,  br=.8,  sfx=1.4, sub=30),
 'none':        dict(bpm=100, chords=None,   pad=None,                       drums=None,    bass=False, arp=None,    rev=.0, bed=0,   br=1.0, sfx=1.0)}

def repitch(x, semis):
    """Play faster or slower: up is shorter and lighter, down is longer and heavier."""
    if not semis: return x
    r = 2**(semis/12); return np.interp(np.arange(0, len(x)-1, r), np.arange(len(x)), x)
def reverse_hit(d, low=38):
    """An impact played backwards and cut dead on its last sample: a build made from the hit itself."""
    x = impact(low, d)[::-1].copy(); return x*np.linspace(0, 1, len(x))**1.5
def build(d, n=8, br=1.):
    """Even clicks, each a semitone above the last, ending just before d."""
    out = np.zeros(int(d*SR))
    for i in range(n):
        c = repitch(click(br), i)*(.45+.55*i/max(1, n-1)); j = int(i*d/n*SR); m = min(len(c), len(out)-j); out[j:j+m] += c[:m]
    return out
NOTE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def key_shift(k):
    """Semitones from C major (or A minor) to the given key, the short way round."""
    k = k.strip().lower().replace(' ', ''); minor = k.endswith('m') or 'min' in k; s = NOTE[k[0]]
    s += k[1:2] == '#'; s -= k[1:2] == 'b'
    if minor: s += 3
    s %= 12; return s-12 if s > 6 else s
JOBS = {'moves': ('whoosh', 'swipe', 'swap'), 'waits': ('riser', 'reverse', 'build'), 'matters': ('impact', 'hit', 'ding', 'success', 'notify'), 'counts': ('click', 'tick', 'type', 'pop')}
VARY = {'type', 'tick', 'click', 'pop', 'swap', 'whoosh', 'swipe'}

def load_audio(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)

# ---------- real recordings ----------
def load_take(path):
    """One recording, mono, without the quiet before and after it. A stereo file whose sides cancel in mono is read from its louder side, or a phone would lose it."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    x = np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    if not len(x): return None
    m = x.mean(1); side = x[:, np.argmax((x**2).sum(0))]
    if (m**2).sum() < .1*(side**2).sum(): m = side
    e = envelope(m); on = np.flatnonzero(e > e.max()*.01)      # 40 dB under the loudest
    if not len(on): return None
    m = m[max(0, on[0]*HOP-240):min(len(m), (on[-1]+2)*HOP)].copy(); f = min(len(m)//4, 240)
    m[:f] *= np.linspace(0, 1, f); m[-f:] *= np.linspace(1, 0, f); return m
HOP = 240
def envelope(x):
    n = max(1, len(x)//HOP); return np.sqrt((np.pad(x, (0, max(0, n*HOP-len(x))))[:n*HOP].reshape(n, HOP)**2).mean(1)+1e-14)
def arrival(x, build=False):
    """Seconds from the start of the recording to the moment the ear takes as 'now': where it gets loud, or its peak when it grows slowly (a riser, a long pass)."""
    e = envelope(x); pk = int(np.argmax(e)); db = 20*np.log10(e/e.max())
    if build: return pk*HOP/SR
    a = int(np.flatnonzero(db[:pk+1] >= -6)[0]); lo = np.flatnonzero(db[:a+1] <= -20); rise = (a-(lo[-1] if len(lo) else 0))*HOP/SR
    return (pk if rise > .45 else a)*HOP/SR
class Kit:
    def __init__(self, d):
        self.d = d; self.last = {}; self.used = []; self.cache = {}; self.files = {}
        for p in sorted(glob.glob(os.path.join(d, '**', '*'), recursive=True)):
            if p.lower().endswith(('.wav', '.mp3', '.ogg', '.flac', '.m4a', '.aif', '.aiff')):
                rel = os.path.relpath(p, d); top = rel.split(os.sep)[0] if os.sep in rel else re.sub(r'[-_ ]?\d+$', '', os.path.splitext(rel)[0])
                self.files.setdefault(top.lower().replace('_', '-').replace(' ', '-'), []).append(p)
        c = os.path.join(d, 'credits.csv'); self.credit = {r[0].strip() for r in csv.reader(open(c, encoding='utf-8')) if r} if os.path.exists(c) else set()
    def take(self, name):
        """The next take of a sound: they go in turn, so the same recording never plays twice in a row while there is another."""
        fs = self.files.get(name.lower().replace('_', '-').replace(' ', '-'))
        if not fs: return None
        i = (self.last.get(name, -1)+1) % len(fs); self.last[name] = i; p = fs[i]
        if p not in self.cache: self.cache[p] = load_take(p)
        if self.cache[p] is not None: self.used.append(os.path.relpath(p, self.d))
        return None if self.cache[p] is None else (self.cache[p], len(fs))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--cues', required=True); ap.add_argument('--dur', type=float, required=True)
    ap.add_argument('--palette', default='clean-tech', choices=list(PAL)); ap.add_argument('--out', default='mix.wav')
    ap.add_argument('--timemap'); ap.add_argument('--voice'); ap.add_argument('--voice-delay', type=float, default=0)
    ap.add_argument('--music'); ap.add_argument('--bpm', type=float); ap.add_argument('--drop', type=float, help='time drums/bass enter (default: first impact cue or 25%%)')
    ap.add_argument('--duck', type=float, default=.5, help='0..1 how much bed+sfx dip under voice'); ap.add_argument('--lufs', type=float, default=-14)
    ap.add_argument('--sfx-gain', type=float, default=1.0); ap.add_argument('--no-bed', action='store_true')
    ap.add_argument('--silence', action='append', default=[], metavar='A-B', help='bed and effects stop between these seconds (repeatable)')
    ap.add_argument('--ring', type=float, help='the bed ends here; its last note echoes on by itself'); ap.add_argument('--hold-lows', type=float, help='with --music: no low end before this second')
    ap.add_argument('--key', help='key of the supplied track (D, F#, Bbm): tuned effects move to it'); ap.add_argument('--no-vary', action='store_true', help='repeat effects exactly')
    ap.add_argument('--no-fit', action='store_true', help='keep every effect at its fixed level instead of lifting it over the bed where the bed would hide it')
    ap.add_argument('--kit', metavar='DIR', help='recordings to use for the effects (see above)'); ap.add_argument('--kit-only', action='store_true', help='with --kit: a cue without a recording stays quiet')
    ap.add_argument('--room', metavar='FILE', help='a steady real room recording under the whole film, for films without music'); ap.add_argument('--room-level', type=float, default=-54)
    ap.add_argument('--stems', metavar='DIR', help='also write bed.wav and sfx.wav'); a = ap.parse_args()
    quiet = [tuple(float(x) for x in s.split('-')) for s in a.silence]; shift = key_shift(a.key) if a.key else 0
    P = PAL[a.palette]; N = int(a.dur*SR); bed_LR = [np.zeros(N), np.zeros(N)]; sfx_LR = [np.zeros(N), np.zeros(N)]; L, R = bed_LR
    out_t = (lambda s: s)
    if a.timemap:
        k = json.load(open(a.timemap)); k = k['knots'] if isinstance(k, dict) else k
        TM_O = np.array([x for x, _ in k], float); TM_S = np.array([y for _, y in k], float); out_t = lambda s: float(np.interp(s, TM_S, TM_O))
    cues = sorted(json.load(open(a.cues)), key=lambda c: c['t'])
    def put(sig, t, g=1., pan=0., pan_to=None):
        i = int(round(t*SR))
        if i >= N or i <= -len(sig): return
        p = np.clip(pan if pan_to is None else np.linspace(pan, pan_to, len(sig))[max(0, -i):N-i], -1, 1)
        s = sig[max(0, -i):N-i]*g; i = max(0, i)
        L[i:i+len(s)] += s*np.sqrt((1-p)/2)*1.414; R[i:i+len(s)] += s*np.sqrt((1+p)/2)*1.414
    bpm = a.bpm or P['bpm']; beat = 60/bpm; br = P['br']; sg = P['sfx']*a.sfx_gain
    drop = a.drop if a.drop is not None else next((out_t(c['t']) for c in cues if c['type'] in ('impact', 'hit')), a.dur*.25)
    # ---- bed ----
    bed_on = P['bed'] > 0 and not a.no_bed and not a.music
    if bed_on:
        bar = beat*4; ch = P['chords']; i = 0; t = 0.
        pads = np.zeros(N)
        while t < a.dur:
            c = ch[i % len(ch)]; d = bar*(1 if bpm >= 100 else 2)
            p = pad(c, d+.3, a=.3 if t else .6, **P['pad']); j = int(t*SR); pads[j:j+len(p)] += p[:N-j]
            if P['bass'] and t >= drop - bar:
                for b in range(int(d/beat)):
                    bt = t+b*beat
                    if bt >= drop-1e-6 and bt < a.dur: put(bass(c[0]-12 if c[0] > 40 else c[0], beat*.9), bt, .3)
            if P['arp']:
                st = beat*P['arp']; k = 0; at = t
                while at < t+d and at < a.dur:
                    put(pluck(hz(c[(k*2) % len(c)]+12), .5), at, .16, (-.5, .5)[k % 2]); at += st; k += 1
            t += d; i += 1
        pads[-int(1.5*SR):] *= np.linspace(1, 0, int(1.5*SR))
        L += pads*P['bed']; R += pads*P['bed']
        if P['drums']:
            K = kick(1., P.get('sub', 45)); H = hat(False, br); HO = hat(True, br); C = clap(); SN = snap(); t = drop; k = 0
            while t < a.dur-beat:
                pat = P['drums']
                if pat == 'four':
                    put(K, t, .85); put(HO if k % 4 == 3 else H, t+beat/2, .18, .3)
                    if k % 2 == 1: put(C, t, .3)
                elif pat == 'half':
                    if k % 2 == 0: put(K, t, .75)
                    if k % 2 == 1: put(SN, t, .45)
                    put(H, t+beat/2, .12, .3)
                elif pat == 'lofi':
                    if k % 4 in (0, 2): put(K, t+(beat*.12 if k % 4 == 2 else 0), .6)
                    if k % 4 == 3: put(SN, t, .35)
                    put(H, t+beat/2+beat*.08, .1, .3)
                t += beat; k += 1
    elif a.music:
        m = load_audio(a.music); m = np.tile(m, int(np.ceil(N/len(m)))+1)[:N]; m *= np.minimum(1, np.minimum(np.arange(N)/SR/.5, (N-np.arange(N))/SR/1.5))
        if a.hold_lows:
            x = np.clip((np.arange(N)/SR-a.hold_lows)/.08+1, 0, 1); m = filt(m, 'hp', 180, 4)*(1-x)+m*x
        L += m*.6; R += m*.6
    if a.ring is not None and 0 < a.ring < a.dur:      # echo on the tail only: the beats before it stay dry
        j = int(a.ring*SR); f = int(.02*SR); w = int(.35*SR); n = int(2.2*SR); tail_ir = filt(rng.normal(0, 1, n)*np.exp(-np.arange(n)/SR/.6), 'lp', 3500); tail_ir /= np.sqrt((tail_ir**2).sum())
        for ch_ in (L, R):
            last = ch_[max(0, j-w):j].copy(); last *= np.linspace(0, 1, len(last))
            ch_[j-min(f, j):j] *= np.linspace(1, 0, min(f, j)); ch_[j:] = 0
            wet = fftconvolve(last, tail_ir)*.9; s0 = max(0, j-w); e0 = min(N, s0+len(wet)); ch_[s0:e0] += wet[:e0-s0]
    # ---- reverb (bed and effects apart, so either can be exported alone) ----
    if P['rev'] > 0:
        n = int(P['rev']*SR); ir = rng.normal(0, 1, n)*np.exp(-np.arange(n)/SR/(P['rev']*.3)); ir = filt(ir, 'lp', 5000); ir /= np.abs(ir).sum()**.5*30
        wet = lambda x: np.stack([x[0]+fftconvolve(x[0], ir)[:N]*.9, x[1]+fftconvolve(x[1], ir[::-1].copy())[:N]*.9], 1)
    else: wet = lambda x: np.stack(x, 1)
    # ---- sfx from cues ----
    L, R = sfx_LR
    tune = 2**(shift/12); sub = P.get('sub', 38)
    S_ = dict(type=lambda c: click(br), tick=lambda c: tick(br), click=lambda c: click(br), swap=lambda c: whoosh(c.get('dur', .22), 800*br, 4000*br)*.8, pop=lambda c: pop(br),
              whoosh=lambda c: whoosh(c.get('dur', .45), 300, 6000*br), riser=lambda c: riser(c.get('dur', .9)), reverse=lambda c: reverse_hit(c.get('dur', .9), sub),
              build=lambda c: build(c.get('dur', .8), int(c.get('n', 8)), br), impact=lambda c: impact(sub), hit=lambda c: impact(sub, .8),
              ding=lambda c: ding(1318.5*tune*(1.189 if br > 1.2 else 1)), success=lambda c: ding(1568*tune)+ding(2093*tune)*.6, notify=lambda c: ding(1760*tune, .9), swipe=lambda c: whoosh(c.get('dur', .18), 1500, 6000))
    base = dict(reverse=.5, build=.4, type=.3, tick=.3, click=.35, swap=.3, pop=.14, whoosh=.45, riser=.45, impact=.9, hit=.7, ding=.3, success=.3, notify=.25, swipe=.25)
    seen = {}; placed = []; job = {k: j for j, ks in JOBS.items() for k in ks}; over = {'matters': 5, 'moves': 2, 'waits': 1, 'counts': 1}      # dB over the bed, above 300 Hz
    hop = 960; level = lambda x: np.sqrt(np.convolve(filt(x, 'hp', 300)**2, np.ones(hop)/hop, 'same')+1e-12)
    wb = wet(bed_LR); bed_level = level(wb.mean(1)); lifted = 0
    kit = Kit(a.kit) if a.kit else None; no_file = {}
    for c in cues:
        k = c['type']; f = S_.get(k)
        if not f: print(f'  unknown cue type {k!r} at {c["t"]:.2f}s: skipped', file=sys.stderr); continue
        s = f(c); i = seen.get(k, 0); seen[k] = i+1; real = None
        if kit:
            real = (c.get('sound') and kit.take(c['sound'])) or (None if c.get('sound') and a.kit_only else kit.take(k))
            if not real or c.get('sound') and not kit.files.get(c['sound'].lower().replace('_', '-').replace(' ', '-')): no_file[c.get('sound', k)] = no_file.get(c.get('sound', k), 0)+1
            if not real and a.kit_only: continue
        if real:                                             # as loud to the ear as the effect it replaces, so equal cues stay equal
            x, takes = real; ref = level(s).max(); s = x.copy()
            if c.get('dur') and k in ('whoosh', 'swipe', 'riser', 'reverse', 'build'): r = float(np.clip(len(s)/SR/c['dur'], .7, 1.4)); s = np.interp(np.arange(0, len(s)-1, r), np.arange(len(s)), s)
            s *= min(ref/max(level(s).max(), 1e-6), 1.4/max(np.abs(s).max(), 1e-6))
        s = repitch(s, c.get('pitch', 0 if a.no_vary or k not in VARY or real and real[1] > 2 else (0, 1, -1, .5)[i % 4]))   # the same sound never repeats exactly
        if c.get('lp'): s = filt(s, 'lp', float(c['lp']))
        if c.get('hp'): s = filt(s, 'hp', float(c['hp']))
        at = out_t(c['t'])+c.get('offset', 0); al = c.get('align', 'end' if k in ('reverse', 'build') else 'arrive' if real else 'start')
        t0 = at-(arrival(s, job[k] == 'waits') if real and al in ('arrive', 'end', 'peak') else len(s)/SR if al == 'end' else np.argmax(np.convolve(np.abs(s), np.ones(480)/480, 'same'))/SR if al == 'peak' else 0)
        g = base[k]*sg
        if not a.no_fit:
            i0 = int(max(0, at-.1)*SR); near = bed_level[i0:i0+int(.3*SR)]
            if len(near) and near.mean() > 1e-4:
                need = over[job[k]]-20*np.log10(level(s).max()*g/np.sqrt((near**2).mean()))
                if need > 0: g *= 10**(min(need, 16)/20); lifted += 1
        put(s, t0, g*c.get('gain', 1.), c.get('pan', 0.), c.get('panTo')); placed.append((k, t0, t0+len(s)/SR, at))
    sb, sf = wb, wet(sfx_LR); gate = np.ones(N)
    for q0, q1 in quiet:      # true silence: tails stop too, or it is only a dip
        x = np.arange(N)/SR; gate *= 1-np.clip((x-q0)/.03+1, 0, 1)*np.clip((q1-x)/.008+1, 0, 1)
    sb *= gate[:, None]; sf *= gate[:, None]; st = sb+sf; pk = np.abs(st).max()+1e-9; st /= pk
    if a.stems:
        os.makedirs(a.stems, exist_ok=True)
        for nm, x in (('bed', sb), ('sfx', sf)): wavfile.write(os.path.join(a.stems, nm+'.wav'), SR, (np.clip(x/pk, -1, 1)*.89*32767).astype(np.int16))
    if a.voice:
        v = load_audio(a.voice); v = np.concatenate([np.zeros(int(a.voice_delay*SR)), v])[:N]; v = np.pad(v, (0, N-len(v)))
        ve = fftconvolve((np.abs(v) > .015).astype(float), np.ones(int(.3*SR))/(.3*SR), 'same')
        st = st*(1-a.duck*np.clip(ve*2.5, 0, 1))[:, None]*.55+np.stack([v, v], 1)/(np.abs(v).max()+1e-9)*.8
    st = np.tanh(st*1.5)/np.tanh(1.5); fo = int(.25*SR); st[-fo:] *= np.linspace(1, 0, fo)[:, None]
    tmp = a.out+'.raw.wav'; wavfile.write(tmp, SR, (st*.89*32767).astype(np.int16))
    if a.lufs is not None: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'loudnorm=I={a.lufs}:TP=-2:LRA=11,aresample={SR*4},alimiter=limit=.79:attack=1:release=60:level=disabled', '-ar', str(SR), a.out], check=True); os.remove(tmp)
    else: os.replace(tmp, a.out)
    if a.room:
        rm = load_audio(a.room); xf = int(.5*SR)
        if len(rm) > 4*xf:
            w = np.sqrt(np.linspace(0, 1, xf)); loop = rm[:-xf].copy(); loop[:xf] = loop[:xf]*w+rm[-xf:]*w[::-1]; rm = np.tile(loop, N//len(loop)+1)[:N]      # joined to itself without a seam
            e = envelope(rm); rm *= 10**(a.room_level/20)/np.median(e); fi = int(.4*SR); rm[:fi] *= np.linspace(0, 1, fi); rm[-fi:] *= np.linspace(1, 0, fi)
            _, y = wavfile.read(a.out); y = y.astype(np.float64)/32768; n = min(len(y), N); y[:n] += rm[:n, None]; wavfile.write(a.out, SR, (np.clip(y, -1, 1)*32767).astype(np.int16))
        else: print('  CHECK the room recording is shorter than 2 s: not used')
    print(f'{a.out}  palette={a.palette} bpm={bpm:.0f} drop={drop:.2f}s cues={len(cues)} voice={"yes" if a.voice else "no"}')
    n = {j: sum(k in ks for k, *_ in placed) for j, ks in JOBS.items()}
    if lifted: print(f'  {lifted} of {len(placed)} effects lifted over the bed (use --no-fit for fixed levels)')
    print('  jobs: '+', '.join(f'{j} {v}' for j, v in n.items())+(f'   effects-only file: {os.path.join(a.stems, "sfx.wav")}' if a.stems else ''))
    if kit:
        u = sorted(set(kit.used)); print(f'  kit: {len(kit.used)} of {len(cues)} cues play {len(u)} recordings')
        if no_file: print(f'  CHECK no recording for: '+', '.join(f'{x} ({y})' for x, y in no_file.items())+(' (quiet)' if a.kit_only else ' (built-in effect used)'))
        miss = [x for x in u if x not in kit.credit and x.replace(os.sep, '/') not in kit.credit]
        if miss: print(f'  CHECK {len(miss)} recordings have no line in credits.csv: '+', '.join(miss[:6])+(' ...' if len(miss) > 6 else ''))
    lands = [t for k, _, _, t in placed if k in JOBS['matters']]+[q0 for q0, _ in quiet]
    for k, _, e, _ in placed:
        if k in JOBS['waits'] and not any(-.12 <= t-e <= .25 for t in lands): print(f'  CHECK {k} ends at {e:.2f}s with nothing to land on: add an impact, a hit or a silence there, or remove it')
    big = [t for k, _, _, t in placed if k == 'impact']
    if len(big) > 2: print(f'  CHECK {len(big)} impacts ({", ".join(f"{t:.1f}s" for t in big)}): one, at most two, or none of them matters')
if __name__ == '__main__': main()
