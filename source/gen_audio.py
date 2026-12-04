"""Pre-generate Korean audio clips with Supertonic 3 (sherpa-onnx).
Usage: python3 gen_audio.py clips <sid> <start> <end>   # card + story clips
       python3 gen_audio.py talk <sidmap-json>          # talk scenes
Clips land in app/audio/<cyrb53 hex>.m4a, named by a hash of the exact display text."""
import sys, os, json, re, time, wave, subprocess, numpy as np
APP = '/home/claude/app'; OUT = APP + '/audio'; os.makedirs(OUT, exist_ok=True)

def imul(a, b): return ((a & 0xffffffff) * (b & 0xffffffff)) & 0xffffffff
def cyrb53(s, seed=0):
    h1 = (0xdeadbeef ^ seed) & 0xffffffff; h2 = (0x41c6ce57 ^ seed) & 0xffffffff
    b = s.encode('utf-16-le')
    for ch in (int.from_bytes(b[i:i+2], 'little') for i in range(0, len(b), 2)):
        h1 = imul(h1 ^ ch, 2654435761); h2 = imul(h2 ^ ch, 1597334677)
    h1 = imul(h1 ^ (h1 >> 16), 2246822507) ^ imul(h2 ^ (h2 >> 13), 3266489909); h1 &= 0xffffffff
    h2 = imul(h2 ^ (h2 >> 16), 2246822507) ^ imul(h1 ^ (h1 >> 13), 3266489909); h2 &= 0xffffffff
    return format(4294967296 * (2097151 & h2) + h1, 'x')

def spoken(t):
    """What to actually pronounce for a display string (grammar patterns like -(으)니까)."""
    if t.startswith('-') or t.startswith('~'):
        t = t.lstrip('-~').replace('(으)', '으').replace('(이)', '이')
        t = re.sub(r'\s*/\s*-?', ', ', t)
    t = t.replace('…', ', ').replace('~', '')
    return t.strip()

_tts = None
def tts():
    global _tts
    if _tts is None:
        import sherpa_onnx as s
        d = '/tmp/st3/'
        m = s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(d+'duration_predictor.onnx', d+'text_encoder.onnx', d+'vector_estimator.onnx', d+'vocoder.onnx', d+'tts.json', d+'unicode_indexer.bin', d+'voice.bin'), num_threads=int(os.environ.get('NT', '2')))
        _tts = s.OfflineTts(s.OfflineTtsConfig(model=m))
    return _tts

def synth(text, sid, lang='ko', steps=8, speed=1.0):
    import sherpa_onnx as s
    g = s.GenerationConfig(); g.sid = sid; g.num_steps = steps; g.speed = speed; g.extra = {'lang': lang}
    a = tts().generate(text, g); x = np.array(a.samples, dtype=np.float32)
    # trim leading/trailing near-silence, keep 60 ms pad
    sr = a.sample_rate; nz = np.where(np.abs(x) > 0.01)[0]
    if len(nz): x = x[max(0, nz[0]-int(.06*sr)): nz[-1]+int(.12*sr)]
    return x, sr

def encode(x, sr, fn, br='40k'):
    pcm = (np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-', '-ar', '24000', '-c:a', 'aac', '-b:a', br, '-movflags', '+faststart', fn], input=pcm, check=True)

def all_texts():
    c = json.load(open(APP+'/cards.json')); st = json.load(open(APP+'/stories.json'))
    out = []
    for x in c:
        for k in ('ko', 'b', 'j'):
            if x.get(k): out.append(x[k])
    for s_ in st:
        for se in s_['s']: out.append(se['ko'])
    out.append('천천히 말씀해 주세요.')
    seen = set(); res = []
    for t in out:
        if t not in seen: seen.add(t); res.append(t)
    return res

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'count':
        print(len(all_texts()))
    elif mode == 'clips':
        sid, a, b = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        T = all_texts()[a:b]; t0 = time.time(); n = 0
        for t in T:
            fn = f'{OUT}/{cyrb53(t)}.m4a'
            if os.path.exists(fn): continue
            x, sr = synth(spoken(t), sid); encode(x, sr, fn); n += 1
        print(f'{a}-{b}: made {n} in {time.time()-t0:.0f}s')
