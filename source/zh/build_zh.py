"""Build the Mandarin course audio + data.
Female Mandarin: matcha-icefall-zh-baker. Male: same voice through Praat 'Change gender'.
English narrator: Supertonic 3. Output: app/zh/L01.m4a ..., app/zh/p/<hash>.m4a (phrases), app/zh.json
Usage: python3 build_zh.py [lesson ids comma-separated | phrases]"""
import sys, os, json, re, random, unicodedata, numpy as np
sys.path.insert(0, '/home/claude/src'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_audio as G
import lessons as C
import sherpa_onnx as s, parselmouth
from parselmouth.praat import call
from scipy.signal import resample_poly

APP = '/home/claude/app'; OUT = APP + '/zh'; os.makedirs(OUT + '/p', exist_ok=True)
SR = 24000; NARR = 9
D = '/tmp/zh/'; m = D + 'matcha-icefall-zh-baker/'
ZH = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(matcha=s.OfflineTtsMatchaModelConfig(
    acoustic_model=m + 'model-steps-3.onnx', vocoder=D + 'voc.onnx', lexicon=m + 'lexicon.txt', tokens=m + 'tokens.txt', dict_dir=m + 'dict'), num_threads=2),
    rule_fsts=m + 'phone.fst,' + m + 'date.fst,' + m + 'number.fst'))

def trim(x, sr):
    nz = np.where(np.abs(x) > 0.01)[0]
    return x[max(0, nz[0] - int(.05 * sr)): nz[-1] + int(.1 * sr)] if len(nz) else x

_cache = {}
def zh(text, voice='F', speed=1.0):
    k = (text, voice, speed)
    if k in _cache: return _cache[k]
    a = ZH.generate(text, sid=0, speed=speed); x = np.array(a.samples, dtype=np.float64); sr = a.sample_rate
    if voice == 'M':
        x = call(parselmouth.Sound(x, sr), "Change gender", 75, 600, 0.82, 120, 1.0, 1.0).values[0]
    x = trim(x.astype(np.float32), sr); x = resample_poly(x, SR, sr).astype(np.float32) * 0.95
    _cache[k] = x; return x

def en(text):
    k = (text, 'EN')
    if k in _cache: return _cache[k]
    x, sr = G.synth(text, NARR, 'en'); x = resample_poly(x, SR, sr).astype(np.float32) * 0.85
    _cache[k] = x; return x

def sil(t): return np.zeros(int(SR * t), dtype=np.float32)

# ---------- pinyin → tones (with sandhi for the coach)
TM = {'ā': 1, 'á': 2, 'ǎ': 3, 'à': 4, 'ē': 1, 'é': 2, 'ě': 3, 'è': 4, 'ī': 1, 'í': 2, 'ǐ': 3, 'ì': 4, 'ō': 1, 'ó': 2, 'ǒ': 3, 'ò': 4,
      'ū': 1, 'ú': 2, 'ǔ': 3, 'ù': 4, 'ǖ': 1, 'ǘ': 2, 'ǚ': 3, 'ǜ': 4}
def syll_tones(py):
    """Tone per Chinese character, read from the pinyin (one syllable per hanzi)."""
    words = re.findall(r"[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+", py)
    tones = []
    for w in words:
        # split a word into syllables: each syllable has at most one tone mark; count vowels groups crudely by tone marks + known neutral endings
        sy = re.findall(r"(?:zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?[aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+(?:ng|n(?![aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])|r(?![aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]))?", w.lower())
        for x in sy:
            t = 0
            for ch in x:
                if ch in TM: t = TM[ch]
            tones.append(t)
    return tones
def spoken_tones(tones):
    return [2 if t == 3 and i + 1 < len(tones) and tones[i + 1] == 3 else t for i, t in enumerate(tones)]

def contour(x):
    p = parselmouth.Sound(x.astype(np.float64), SR).to_pitch(time_step=0.01, pitch_floor=70, pitch_ceiling=500)
    f = p.selected_array['frequency']; v = f[f > 0]
    if len(v) < 3: return None
    ref = float(np.median(v)); st = [round(12 * np.log2(z / ref), 1) if z > 0 else None for z in f]
    # trim leading/trailing unvoiced
    while st and st[0] is None: st.pop(0)
    while st and st[-1] is None: st.pop()
    return st

def phrase_clip(hz):
    """Phrase clips for tap-to-play and the tone coach (female voice, natural speed)."""
    h = G.cyrb53(hz); fn = f'{OUT}/p/{h}.m4a'
    x = zh(hz)
    if not os.path.exists(fn): G.encode(x, SR, fn, br='40k')
    return h, x

# ---------- lesson sequencing
class Track:
    def __init__(s_): s_.parts = []; s_.t = 0.0; s_.seg = []; s_.ph = []; s_.phi = {}
    def P(s_, hz, py, en_):
        if hz not in s_.phi: s_.phi[hz] = len(s_.ph); s_.ph.append([hz, py, en_ or ''])
        elif en_ and not s_.ph[s_.phi[hz]][2]: s_.ph[s_.phi[hz]][2] = en_
        return s_.phi[hz]
    def add(s_, x, kind=None, p=None, txt=None):
        t0 = s_.t; s_.parts.append(x); s_.t += len(x) / SR
        if kind: s_.seg.append([round(t0, 2), round(s_.t, 2), kind, p, txt] if txt else [round(t0, 2), round(s_.t, 2), kind, p])
    def narr(s_, text): s_.add(en(text), 'n', None, text); s_.add(sil(.45))
    def say(s_, hz, py, en_=None, voice='F', speed=1.0, rep=True):
        p = s_.P(hz, py, en_); x = zh(hz, voice, speed); s_.add(x, 'z', p)
        if rep: s_.add(sil(len(x) / SR * 1.3 + 1.0), 'rep', p)
        else: s_.add(sil(.6))
    def ask(s_, prompt, hz, py, en_, voice='M'):
        p = s_.P(hz, py, en_); s_.add(en(prompt), 'q', p, prompt)
        a = zh(hz, voice); s_.add(sil(max(3.0, len(a) / SR * 1.6 + 1.5)), 'think', p)
        s_.add(a, 'ans', p); s_.add(sil(len(a) / SR * 1.3 + 0.9), 'rep', p)

def build_lesson(idx, les):
    T = Track(); rnd = random.Random(idx)
    T.add(sil(.4)); T.narr(f"Lesson {idx + 1}. {les['title']}."); T.narr(les['goal'])
    # spaced review from earlier lessons
    if idx > 0:
        old = [it for l in C.L[:idx] for it in l['items']]
        pick = rnd.sample(old, min(4, len(old)))
        T.narr("First, a quick review from earlier lessons. Answer out loud.")
        for it in pick: T.ask(f"How do you say: {it[2]}?", it[0], it[1], it[2])
    for st in les['pre']:
        if st[0] == 'n': T.narr(st[1])
        elif st[0] == 'say': T.say(st[1], st[2], st[3])
    T.narr("Now listen to a short conversation. Don’t worry if you don’t understand it yet.")
    for sp, hz, py, e in les['dialog']: T.say(hz, py, e, 'F' if sp == 'A' else 'M', rep=False)
    T.add(sil(.6))
    items = les['items']
    for i, (hz, py, e, chunks, note) in enumerate(items):
        T.narr(f"Here’s how to say: {e}." if i == 0 else rnd.choice([f"Now, {e}.", f"Here’s how to say: {e}.", f"Next: {e}."]))
        T.say(hz, py, e, speed=0.8); T.say(hz, py, e)
        if chunks and len(chunks) > 1:
            T.narr(rnd.choice(["Let’s build it up from the end.", "Piece by piece, from the end.", "Let’s break it down."]))
            first = True
            for chz, cpy, cen in chunks:
                if chz == hz: continue
                if first and cen and cen != e: T.narr(f"{cen[0].upper() + cen[1:]}:")
                first = False
                T.say(chz, cpy, cen)
            T.say(hz, py, e)
        if note: T.narr(note)
        T.say(hz, py, e)
        if i >= 1: p = items[i - 1]; T.ask(f"How do you say: {p[2]}?", p[0], p[1], p[2])
        if i >= 3: p = rnd.choice(items[:i - 1]); T.ask(rnd.choice(["Do you remember how to say: ", "How would you say: ", "Say: "]) + p[2] + "?", p[0], p[1], p[2])
    T.narr("Let’s review everything from this lesson.")
    for it in rnd.sample(items, len(items)): T.ask(f"How do you say: {it[2]}?", it[0], it[1], it[2])
    T.narr("Now listen to the conversation again. This time you’ll understand much more.")
    for sp, hz, py, e in les['dialog']: T.say(hz, py, e, 'F' if sp == 'A' else 'M', rep=False)
    T.add(sil(.6))
    T.narr("Now it’s your turn to play your part. She’ll speak, and you answer.")
    for sp, hz, py, e in les['dialog']:
        if sp == 'A': T.say(hz, py, e, 'F', rep=False)
        else: T.ask(f"Say: {e}", hz, py, e)
    for st in les['post']:
        if st[0] == 'ask': T.ask(st[1], st[2], st[3], st[4])
    T.narr(f"That’s the end of lesson {idx + 1}. Nice work. Come back to it tomorrow, or move on when the answers come easily.")
    T.add(sil(.8))
    x = np.concatenate(T.parts); fn = f"{OUT}/{les['id']}.m4a"; G.encode(x, SR, fn, br='48k')
    return dict(id=les['id'], title=les['title'], zh=les['zh'], py=les['py'], goal=les['goal'], dur=round(T.t, 1), ph=T.ph, seg=T.seg,
                items=[[it[0], it[1], it[2]] for it in les['items']], dialog=les['dialog'])

def build_coach():
    out = {}
    for group, lst in (('single', C.SINGLE), ('pairs', C.PAIRS)):
        arr = []
        for hz, py, e in lst:
            h, x = phrase_clip(hz); tn = syll_tones(py)
            arr.append(dict(hz=hz, py=py, en=e, a=h, t=spoken_tones(tn), c=contour(x)))
        out[group] = arr
    return out

def build_phrases():
    res = []
    for les in C.L:
        for hz, py, e, ch, note in les['items']:
            h, x = phrase_clip(hz); tn = syll_tones(py)
            res.append(dict(l=les['id'], hz=hz, py=py, en=e, a=h, t=spoken_tones(tn), c=contour(x) if len(tn) <= 6 else None, note=note))
    return res

if __name__ == '__main__':
    p = APP + '/zh.json'
    data = json.load(open(p)) if os.path.exists(p) else {}
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'phrases'):
        data['coach'] = build_coach(); data['phrases'] = build_phrases(); print('phrases', len(data['phrases']), flush=True)
    if which != 'phrases':
        ids = None if which == 'all' else set(which.split(','))
        les = {x['id']: x for x in data.get('lessons', [])}
        for i, l in enumerate(C.L):
            if ids and l['id'] not in ids: continue
            les[l['id']] = build_lesson(i, l); print(l['id'], les[l['id']]['dur'], flush=True)
        data['lessons'] = sorted(les.values(), key=lambda x: x['id'])
    json.dump(data, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
