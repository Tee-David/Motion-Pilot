#!/usr/bin/env python3
"""Study a reference video: how it opens, what happens beat by beat, pacing, dominant palette, audio stats.
Usage: analyze_reference.py VIDEO [VIDEO...] [--out DIR] [--frames 12] [--max-beats 24] [--trim-end 3.2] [--crop W:H:X:Y]
--trim-end ignores the last N seconds (TikTok/IG outro cards) for cuts/palette/audio.
--crop looks only at the film when it sits inside a bigger frame (a breakdown with a timeline under it, a screen recording).
Writes DIR/<name>_opening.jpg (eight frames of the first 2 s: what makes a viewer stay), DIR/<name>_beats.jpg (one settled
frame after every change event: read it as the story), DIR/<name>_seams.jpg (one row per change event: before, during, after:
ask what survives it and what causes it), DIR/<name>_sheet.jpg (frames at even spacing), DIR/<name>_study.md
(the study card with the measured half filled in; the other half is yours, see references/process/references.md; an
existing card is never overwritten) and DIR/analysis.json. Audio tempo is a ROUGH estimate (octave errors);
loudness / onset density / brightness are reliable. `cuts` counts hard scene cuts only; `pacing` counts every change event
(cuts, morphs and big moves on one ground) and lists the holds, which is the better measure of rhythm."""
import argparse, glob, json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import stft
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motionlib

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def probe(f):
    o = run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height:format=duration','-of','json',f])
    j = json.loads(o.stdout); return int(j['streams'][0]['width']), int(j['streams'][0]['height']), float(j['format']['duration'])

def frames(f, dur, n, tmp):
    for p in glob.glob(f'{tmp}/*.jpg'): os.remove(p)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',f'fps={n/dur:.5f},scale=-2:360','-frames:v',str(n),f'{tmp}/%02d.jpg'])
    return [Image.open(p).convert('RGB') for p in sorted(glob.glob(f'{tmp}/*.jpg'))]

def sheet(ims, vertical, label):
    cw,ch,cols = (160,284,len(ims)) if vertical else (320,180,6)
    rows = 1 if vertical else (len(ims)+cols-1)//cols
    cv = Image.new('RGB',(cols*cw,rows*ch),(25,25,30))
    for k,im in enumerate(ims):
        im = im.copy(); im.thumbnail((cw,ch)); cv.paste(im,((k%cols)*cw,(k//cols)*ch))
    d = ImageDraw.Draw(cv); d.rectangle([0,0,150,16],fill=(0,0,0)); d.text((3,2),label,fill=(255,200,0))
    return cv

def labelled(f, times, vertical, cols):
    """Frames at the given times, each stamped with its own time, so a beat can be quoted as `t=4.2s`."""
    ims = []
    for x in times:
        im = motionlib.frame_at(f, x, 200 if vertical else 360)
        if im is None: continue
        d = ImageDraw.Draw(im); d.rectangle([0,0,46,14],fill=(0,0,0)); d.text((3,1),f'{x:.2f}s',fill=(255,200,0)); ims.append(im)
    if not ims: return None
    cw,ch = ims[0].size; cols = min(cols,len(ims)); rows = (len(ims)+cols-1)//cols; g = 4
    cv = Image.new('RGB',(cols*(cw+g)-g,rows*(ch+g)-g),(25,25,30))
    for k,im in enumerate(ims): cv.paste(im,((k%cols)*(cw+g),(k//cols)*(ch+g)))
    return cv

def beat_times(events, end, most=24, settle=0.35):
    """Frame 0, then one frame just after each change event (before the next one), then the last frame.
    With too many events the strongest are kept, in time order."""
    ev = sorted(sorted(events, key=lambda p: -p[1])[:most]); out = [0.0]
    for i,(t,_) in enumerate(ev):
        nxt = ev[i+1][0] if i+1 < len(ev) else end
        x = min(t+settle, t+(nxt-t)*.7, end-.05)
        if x-out[-1] >= .2: out.append(round(x,2))
    if end-.05-out[-1] >= .3: out.append(round(end-.05,2))
    return out

def seams(f, events, end, vertical, most=14):
    """One row per change event, five frames across it, so the hand-over can be read: what stays, where, and what causes it."""
    ev = sorted(sorted(events, key=lambda p: -p[1])[:most]); g = 4
    rows = [labelled(f,[max(0,min(end-.04,t+d)) for d in (-.3,-.1,0,.1,.3)],vertical,5) for t,_ in ev]
    rows = [r for r in rows if r]
    if not rows: return None
    cols = 3 if vertical else 1; cw = max(r.width for r in rows); ch = max(r.height for r in rows); n = (len(rows)+cols-1)//cols
    cv = Image.new('RGB',(cols*(cw+4*g)-4*g,n*(ch+2*g)-2*g),(90,90,100))
    for k,r in enumerate(rows): cv.paste(r,((k%cols)*(cw+4*g),(k//cols)*(ch+2*g)))
    return cv

CARD = """# Study: {name}
Fill every line. How to read each one: references/process/references.md. Measured lines come from the file; the rest is your judgement.

## Measured
- {w} x {h}, {dur:.1f} s. Change events {n} ({per10} per 10 s), longest hold {hold} s, hard cuts {cuts}.
- Motion in each tenth of the film, 0 to 9: {motion}{flat}
- Palette by share: {pal}
- Sound: {snd}
- Sound stops at: {quiet}
- Changes with a sound within 0.1 s: {land}

## Why it holds people
- In one breath (what a viewer would tell a friend):
- Shape they already know, and what breaks it:
- Question it opens, and when (`{name}_opening.jpg`):
- Where it is answered, and what makes that the biggest moment:
- Beats, joined by "but" or "therefore" (`{name}_beats.jpg`):
- Stage in each beat (what carries the picture: full frame, a phone, a desk, bare type) and how many beats each one gets:
- What it leaves out:

## How it moves
- How things arrive and leave:
- Seams (`{name}_seams.jpg`): for the three best, what causes it, what survives it and where the eye is:
- Showpiece moves (count them), and what is kept plain around them:
- Where it is loud, where it is quiet, and what the quiet is for:
- What the sound does at the turn, and which leads: music, voice or effects:

## Take and leave
- Three principles, each in one line that names nothing from this film:
  1.
  2.
  3.
- For this brand, each becomes:
- Stays theirs (images, lines, characters, layouts we will not use):
"""

def card(name, r):
    a = r['audio']; pc = r['pacing']
    return CARD.format(name=name, w=r['size'][0], h=r['size'][1], dur=r['duration'], n=pc['change_events'], per10=pc['changes_per_10s'],
        hold=pc['longest_hold_s'], cuts=r['cuts'], motion=r['pace_map']['motion'], flat=' (one pace throughout)' if r['pace_map']['one_pace'] else '',
        quiet=', '.join(f'{x} s for {l} s' for x,l in r['sound_map']['quiet_spans'][:8]) or 'never' if r['sound_map'] else 'no sound',
        land=f"{r['sound_map']['landed']} of {pc['change_events']}" if r['sound_map'] else 'no sound', pal=', '.join(f"{c['hex']} {int(round(c['share']*100))}%" for c in r['palette'][:5]),
        snd=f"{a['lufs']} LUFS, range {a['lra']} LU, {a['onsets_per_s']} onsets/s, brightness {a['centroid_hz']} Hz" if a else 'none, or too short to measure')

def palette(ims, k=6):
    tiles = [im.resize((48,48)) for im in ims]
    mos = Image.new('RGB',(48*len(tiles),48))
    for i,t in enumerate(tiles): mos.paste(t,(i*48,0))
    q = mos.quantize(colors=k, method=Image.Quantize.FASTOCTREE)
    pal = q.getpalette()[:k*3]; cnt = sorted(q.getcolors(), reverse=True)
    tot = sum(c for c,_ in cnt)
    return [{'hex':'#%02x%02x%02x'%tuple(pal[i*3:i*3+3]),'share':round(c/tot,2)} for c,i in cnt]

def cuts(f, end, thr=0.28):
    r = run(['ffmpeg','-nostats','-i',f,'-t',str(end),'-vf',f"select='gt(scene,{thr})',showinfo",'-f','null','-'])
    return [float(x) for x in re.findall(r'pts_time:([\d.]+)', r.stderr)]

def audio(f, end):
    r = subprocess.run(['ffmpeg','-v','error','-i',f,'-t',str(end),'-vn','-ac','1','-ar','22050','-f','f32le','-'],capture_output=True)
    a = np.frombuffer(r.stdout,dtype=np.float32)
    if len(a) < 22050*3: return None
    e = run(['ffmpeg','-nostats','-i',f,'-t',str(end),'-af','ebur128=peak=true','-f','null','-']).stderr
    I = re.findall(r'I:\s+(-?\d+\.\d+) LUFS',e); LRA = re.findall(r'LRA:\s+(-?\d+\.\d+) LU',e)
    fr,_,Z = stft(a,fs=22050,nperseg=1024,noverlap=512); S = np.abs(Z)
    cent = (S*fr[:,None]).sum(0)/(S.sum(0)+1e-9); low = S[fr<150].sum(0)/(S.sum(0)+1e-9)
    flux = np.maximum(0,np.diff(S,axis=1)).sum(0); flux /= flux.max()+1e-9
    thr = flux.mean()+1.2*flux.std()
    idx = [i for i in range(1,len(flux)-1) if flux[i]>thr and flux[i]>=flux[i-1] and flux[i]>flux[i+1]]
    x = flux-flux.mean(); ac = np.correlate(x,x,'full')[len(x)-1:]; hop = 512/22050
    best = max(((b, ac[int(round(60/b/hop))]+0.5*ac[min(len(ac)-1,2*int(round(60/b/hop)))]) for b in range(70,181)), key=lambda t:t[1])
    return {'lufs':float(I[-1]) if I else None,'lra':float(LRA[-1]) if LRA else None,'onsets_per_s':round(len(idx)/(len(a)/22050),1),
            'centroid_hz':int(np.median(cent)),'sub150_pct':int(low.mean()*100),'tempo_rough_bpm':best[0]}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('videos',nargs='+'); ap.add_argument('--out',default='analysis')
    ap.add_argument('--frames',type=int,default=12); ap.add_argument('--trim-end',type=float,default=0.0); ap.add_argument('--max-beats',type=int,default=24)
    ap.add_argument('--crop',metavar='W:H:X:Y',help='the film area inside a bigger frame, in pixels')
    a = ap.parse_args(); os.makedirs(a.out,exist_ok=True); res = {}
    box = tempfile.TemporaryDirectory() if a.crop else None
    for f in a.videos:
        if a.crop: f = motionlib.cropped(f,a.crop,box.name)
        w,h,dur = probe(f); end = max(2.0, dur-a.trim_end); name = os.path.splitext(os.path.basename(f))[0]
        with tempfile.TemporaryDirectory() as tmp:
            ims = frames(f,end,a.frames,tmp)
        sheet(ims, h>w*1.2, f'{name[:18]} {dur:.0f}s').save(f'{a.out}/{name}_sheet.jpg',quality=82)
        c = cuts(f,end); pace,(te,en,ev) = motionlib.pacing(f,end); vert = h>w*1.2; sm = motionlib.sound_map(f,end)
        if sm: sm = {'quiet_spans':sm['quiet_spans'],'landed':motionlib.landed(ev,sm['onsets'])}
        op = labelled(f,[i*.25 for i in range(8) if i*.25 < end],vert,8); bt = beat_times(ev,end,a.max_beats); be = labelled(f,bt,vert,9 if vert else 5)
        if op: op.save(f'{a.out}/{name}_opening.jpg',quality=85)
        if be: be.save(f'{a.out}/{name}_beats.jpg',quality=85)
        se = seams(f,ev,end,vert)
        if se: se.save(f'{a.out}/{name}_seams.jpg',quality=84)
        res[name] = {'size':[w,h],'duration':round(dur,1),'cuts':len(c),'avg_shot_s':round(end/(len(c)+1),2),
                     'cuts_per_10s':round(len(c)/end*10,1),'pacing':pace,'pace_map':motionlib.pace_map(te,en,ev),'sound_map':sm,'beats_s':bt,'palette':palette(ims),'audio':audio(f,end)}
        study = f'{a.out}/{name}_study.md'
        if not os.path.exists(study): open(study,'w',encoding='utf-8').write(card(name,res[name]))
        pc = res[name]['pacing']; print(name, 'cuts', len(c), '| change events', pc['change_events'], f"({pc['changes_per_10s']}/10s)", '| longest hold', pc['longest_hold_s'], 's | motion', res[name]['pace_map']['motion'], flush=True)
    json.dump(res,open(f'{a.out}/analysis.json','w'),indent=1)
if __name__=='__main__': main()
