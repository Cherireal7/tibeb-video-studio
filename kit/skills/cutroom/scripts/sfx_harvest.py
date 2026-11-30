#!/usr/bin/env python3
"""Harvest the sound design from a reference video.

    python sfx_harvest.py ref.mp4 [more.mp4 ...] --out <library>/user-sfx/harvested --tag <project>

For each video: the audio is split with demucs (voice | drums | bass | other), the voice is dropped, the
rest is scanned for sound events (sharp onsets), each event is cut from its onset until it dies away,
faded, peak-normalised to -3 dBFS and classified (tick, click, tap, thump, boom, swoosh, riser, shimmer,
texture) from its length, brightness and envelope. Near-duplicates are dropped. Beside every sound a
still of the frame it sat on is saved, and `index.json` + `index.md` say which video, when, what kind,
and what the picture did (a cut or not). Also writes `<ref>-music.wav` (bass + other, the music bed) and
`<ref>-voice.wav` so the pacing of voice against effects can be studied.

Local and free: demucs (htdemucs) + numpy + scipy + ffmpeg. Run it with the studio venv python.
"""
import argparse, json, os, subprocess, sys, tempfile, wave
from pathlib import Path
import numpy as np
from scipy.signal import stft, find_peaks

SR = 44100


def sh(*a):
    return subprocess.run(a, check=True, capture_output=True, text=True).stdout


def read_wav(p):
    with wave.open(str(p)) as w:
        n, ch, sr = w.getnframes(), w.getnchannels(), w.getframerate()
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    x = x.reshape(-1, ch).mean(1) if ch > 1 else x
    return x, sr


def write_wav(p, x, sr=SR):
    y = np.clip(x, -1, 1)
    with wave.open(str(p), 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((y * 32767).astype(np.int16).tobytes())


def cuts_of(video):
    out = subprocess.run(['ffmpeg', '-i', str(video), '-vf', "select='gt(scene,0.22)',metadata=print:file=-",
                          '-an', '-f', 'null', '-'], capture_output=True, text=True).stdout
    return [float(l.split('pts_time:')[1].split()[0]) for l in out.splitlines() if 'pts_time:' in l]


def classify(seg, sr):
    n = len(seg); dur = n / sr
    seg = np.pad(seg, (0, max(0, 2048 - n)))
    f, t, Z = stft(seg, sr, nperseg=1024, noverlap=768)
    M = np.abs(Z) + 1e-9
    cen = (f[:, None] * M).sum(0) / M.sum(0)
    env = M.sum(0)
    c = float((cen * env).sum() / env.sum())
    pk = int(np.argmax(env)); attack = t[pk]
    lo = M[f < 200].sum() / M.sum()
    rising = len(cen) > 6 and np.polyfit(np.arange(len(cen)), cen, 1)[0] > 15
    flat = (np.exp(np.log(M).mean(0)) / M.mean(0)).mean()  # spectral flatness (noisy = high)
    if dur > 0.9 and attack > 0.45 * dur: kind = 'riser'
    elif dur > 0.25 and flat > 0.25 and attack > 0.06: kind = 'swoosh'
    elif lo > 0.45 and dur > 0.35: kind = 'boom'
    elif lo > 0.3: kind = 'thump'
    elif dur < 0.09 and c > 4000: kind = 'tick'
    elif dur < 0.2: kind = 'click' if c > 2500 else 'tap'
    elif flat < 0.08: kind = 'tone'            # pitched: pluck, chime, bell, ding
    elif c > 5000 and flat < 0.2 and dur > 0.5: kind = 'shimmer'
    elif attack >= 0.09 and flat > 0.18: kind = 'swish'   # short air move
    elif attack < 0.03 and flat > 0.2 and c > 4000: kind = 'snap'  # bright noisy hit: paper, hat, flick
    elif attack < 0.03: kind = 'hit'
    else: kind = 'texture'
    return kind, dict(dur=round(dur, 3), centroid=int(c), low=round(float(lo), 2), flat=round(float(flat), 2),
                      attack=round(float(attack), 3))


def signature(seg, sr):
    seg = np.pad(seg[: int(0.4 * sr)], (0, max(0, 2048 - min(len(seg), int(0.4 * sr)))))
    f, t, Z = stft(seg, sr, nperseg=1024, noverlap=512)
    bands = np.geomspace(60, 16000, 25)
    S = np.abs(Z).mean(1)
    v = np.array([S[(f >= a) & (f < b)].mean() if ((f >= a) & (f < b)).any() else 0 for a, b in zip(bands, bands[1:])])
    v = np.log1p(v * 100); return v / (np.linalg.norm(v) + 1e-9)


def harvest(video, out, tag, py):
    video = Path(video); name = video.stem
    work = Path(tempfile.mkdtemp(prefix='harvest-'))
    wav = work / f'{name}.wav'
    sh('ffmpeg', '-v', 'error', '-y', '-i', str(video), '-vn', '-ac', '2', '-ar', str(SR), str(wav))
    subprocess.run([py, '-m', 'demucs', '-n', 'htdemucs', '-d', 'mps', '-o', str(work / 'sep'), str(wav)],
                   check=True, capture_output=True)
    sd = work / 'sep' / 'htdemucs' / name
    st = {s: read_wav(sd / f'{s}.wav')[0] for s in ('vocals', 'drums', 'bass', 'other')}
    fx = st['drums'] + st['bass'] + st['other']
    dest = out / f'{tag}-{name}'; dest.mkdir(parents=True, exist_ok=True)
    write_wav(dest / f'{name}-voice.wav', st['vocals']); write_wav(dest / f'{name}-music.wav', st['bass'] + st['other'])
    write_wav(dest / f'{name}-no-voice.wav', fx)

    f, t, Z = stft(fx, SR, nperseg=1024, noverlap=768)
    M = np.abs(Z); hop = 256
    flux = np.maximum(0, np.diff(np.log1p(M * 50), axis=1)).sum(0); flux /= flux.max() + 1e-9
    peaks, _ = find_peaks(flux, height=0.22, distance=int(0.07 * SR / hop))
    frame_db = 20 * np.log10(np.sqrt(np.convolve(fx ** 2, np.ones(512) / 512, 'same')) + 1e-9)
    cuts = cuts_of(video)
    events, sigs = [], []
    starts = [int(t[p + 1] * SR) for p in peaks]
    for i, s0 in enumerate(starts):
        s0 = max(0, s0 - int(0.008 * SR))
        nxt = starts[i + 1] if i + 1 < len(starts) else len(fx)
        win = fx[s0: min(len(fx), s0 + int(2.5 * SR))]
        if len(win) < 400: continue
        pk_db = frame_db[s0: s0 + len(win)].max()
        if pk_db < -42: continue
        db = frame_db[s0: s0 + len(win)]
        ipk = int(np.argmax(db))
        below = np.where(db[ipk:] < pk_db - 30)[0]
        end = ipk + (below[0] if len(below) else len(db) - ipk)
        end = max(end, int(0.04 * SR))
        if nxt - s0 > int(0.05 * SR): end = min(end, nxt - s0 + int(0.12 * SR))  # hand over to the next hit
        seg = fx[s0: s0 + end].copy()
        fo = min(len(seg) // 4, int(0.03 * SR)); seg[-fo:] *= np.linspace(1, 0, fo)
        seg[:32] *= np.linspace(0, 1, 32)
        seg *= 10 ** (-3 / 20) / (np.abs(seg).max() + 1e-9)
        sig = signature(seg, SR)
        if any(float(sig @ o) > 0.985 for o in sigs): continue
        kind, feat = classify(seg, SR)
        tt = s0 / SR
        near = min(cuts, key=lambda c: abs(c - tt)) if cuts else None
        on_cut = near is not None and abs(near - tt) < 0.1
        fn = f'{name}-{len(events) + 1:02d}-{kind}'
        write_wav(dest / f'{fn}.wav', seg)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{tt + 0.05:.3f}', '-i', str(video), '-frames:v', '1',
                        '-vf', 'scale=360:-2', str(dest / f'{fn}.jpg')])
        sigs.append(sig)
        events.append(dict(file=f'{fn}.wav', still=f'{fn}.jpg', time=round(tt, 3), kind=kind, on_cut=on_cut,
                           peak_db=round(float(pk_db), 1), **feat))
    idx = dict(source=str(video), stems={'voice_db': rms_db(st['vocals']), 'drums_db': rms_db(st['drums']),
               'bass_db': rms_db(st['bass']), 'other_db': rms_db(st['other'])},
               cuts=[round(c, 3) for c in cuts], events=events)
    (dest / 'index.json').write_text(json.dumps(idx, indent=1))
    kinds = {}
    for e in events: kinds[e['kind']] = kinds.get(e['kind'], 0) + 1
    md = [f'# {name} ({tag})', '', f'Source: `{video}`', f'Stems (mean dB): {idx["stems"]}',
          f'Cuts: {len(cuts)}; sounds kept: {len(events)} ({", ".join(f"{k} {v}" for k, v in sorted(kinds.items()))})', '',
          '| time | sound | kind | length | brightness | on a cut |', '|---|---|---|---|---|---|']
    md += [f'| {e["time"]:.2f} | `{e["file"]}` | {e["kind"]} | {e["dur"]:.2f}s | {e["centroid"]} Hz | {"yes" if e["on_cut"] else ""} |'
           for e in events]
    (dest / 'index.md').write_text('\n'.join(md) + '\n')
    return dest, idx


def rms_db(x):
    return round(float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)), 1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('videos', nargs='+')
    ap.add_argument('--out', default=os.path.expanduser('~/Documents/resolve-assist/library/user-sfx/harvested'))
    ap.add_argument('--tag', default='ref')
    a = ap.parse_args()
    for v in a.videos:
        d, idx = harvest(v, Path(a.out), a.tag, sys.executable)
        print(f'{v}: {len(idx["events"])} sounds -> {d}')
