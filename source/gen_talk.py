"""Render each Talk scene to one continuous audio track (so it keeps playing with the screen locked)
plus a timeline for the on-screen transcript. Writes app/talk/<id>.m4a and app/talk.json."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import gen_audio as G
from talk_scenes import S

V = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
VOICE = dict(F=1, F2=4, M=8, ME=7, NARR=2); VOICE.update(V)
# who speaks 'o' / 'o2' in each scene: F=main female, F2=older female, M=male
GEN = dict(t01=('F',), t02=('F2',), t03=('F',), t04=('F',), t05=('M',), t06=('F',), t07=('F2', 'M'), t08=('M',),
           t09=('F',), t10=('F2',), t11=('F',), t12=('M', 'F2'), t13=('F',), t14=('F2',), t15=('F',), t16=('F',))
SR = 44100
os.makedirs(G.APP + '/talk', exist_ok=True)
only = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else None

def sil(t): return np.zeros(int(SR * t), dtype=np.float32)
out = []
for sc in S:
    if only and sc['id'] not in only:
        continue
    g = GEN[sc['id']]; segs = []; parts = []
    pos = [0.0]
    def put(x, kind=None, i=None):
        t0 = pos[0]; parts.append(x); pos[0] += len(x) / SR
        if kind: segs.append([round(t0, 2), round(pos[0], 2), kind, i])
    x, _ = G.synth(sc['setup'], VOICE['NARR'], 'en'); put(sil(.4)); put(x, 'setup', -1); put(sil(1.0))
    for i, ln in enumerate(sc['lines']):
        if ln[0] in ('o', 'o2'):
            who = g[0] if ln[0] == 'o' else g[1]
            x, _ = G.synth(ln[1], VOICE[who]); put(x, 'o', i); put(sil(.8))
        else:
            cue, ko = ln[1], ln[2]
            c, _ = G.synth(cue, VOICE['NARR'], 'en', speed=1.05)
            a, _ = G.synth(ko, VOICE['ME'])
            dur = len(a) / SR
            put(c, 'cue', i)
            put(sil(max(3.5, dur * 1.6 + 2.0)), 'think', i)   # your turn: answer out loud
            put(a, 'ans', i)
            put(sil(dur + 1.2), 'rep', i)                     # say it again after the model
    x = np.concatenate(parts)
    G.encode(x, SR, f"{G.APP}/talk/{sc['id']}.m4a", br='48k')
    d = dict(sc); d['dur'] = round(pos[0], 1); d['seg'] = segs; out.append(d)
    print(sc['id'], d['dur'], 's', flush=True)

p = G.APP + '/talk.json'
old = {x['id']: x for x in json.load(open(p))} if os.path.exists(p) else {}
for d in out: old[d['id']] = d
json.dump(sorted(old.values(), key=lambda x: x['id']), open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
