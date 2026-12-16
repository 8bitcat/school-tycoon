"""Mäter mixen: miljöslingan mot ljudeffekterna med spelets egna nivåer (js/sound.js).

Bygger en minut: slingan × gain + typiska effekter (klick, kassa, mynt, bygg, skolklocka …) × sfxBus 0,36 × v.
Mäter K-vägd momentan loudness (BS.1770, 400 ms, steg 100 ms) och korta toppar (50 ms) och skriver hur många dB
effekterna ligger över slingan. Skriver också ut/miljo-mix-<slinga>.wav att lyssna på.

  python tools/miljo-mix.py <slinga.m4a> [gain ...]
"""
import os, subprocess, sys
import numpy as np
from scipy.signal import lfilter

SR = 48000
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SFX_BUS = 0.36
# effekt → (fil, v) som i SFX i js/sound.js
SFX = {
    'click': ('klick', 0.45), 'tap': ('tick', 0.4), 'open': ('oppna', 0.45), 'build': ('bygg', 0.55),
    'place': ('stall', 0.5), 'hire': ('anstall', 0.5), 'cash': ('kassa', 0.5), 'coin': ('mynt', 0.45),
    'bell': ('skolklocka', 0.45), 'cure': ('botad', 0.5), 'sick': ('krampa', 0.45), 'star': ('stjarna', 0.55),
}
# en minut typiskt spel: (sekund, effekt)
PLAN = [(2, 'click'), (4, 'open'), (6, 'click'), (8, 'build'), (12, 'hire'), (15, 'bell'), (19, 'coin'), (22, 'cash'),
        (25, 'click'), (27, 'tap'), (30, 'place'), (33, 'sick'), (37, 'click'), (40, 'cure'), (44, 'coin'),
        (47, 'bell'), (50, 'cash'), (53, 'star'), (56, 'click'), (58, 'open')]


def read(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def kw(x):  # K-vägning för 48 kHz (BS.1770-4)
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def mom(x, win=0.4, hop=0.1):
    y = kw(x) ** 2
    w, h = int(win * SR), int(hop * SR)
    c = np.concatenate([[0], np.cumsum(y.sum(axis=1))])
    idx = np.arange(0, len(y) - w, h)
    ms = (c[idx + w] - c[idx]) / w
    return -0.691 + 10 * np.log10(np.maximum(ms, 1e-12))


def main():
    loop_path = sys.argv[1]
    gains = [float(g) for g in sys.argv[2:]] or [0.3, 0.2, 0.15, 0.12, 0.1]
    amb = read(loop_path)
    n = 60 * SR
    amb = np.tile(amb, (n // len(amb) + 1, 1))[:n]
    fx = np.zeros((n, 2))
    per = []
    for t, name in PLAN:
        f, v = SFX[name]
        s = read(os.path.join(HERE, 'audio', 'sfx', f + '.m4a')) * SFX_BUS * v
        a = int(t * SR); e = min(n, a + len(s)); fx[a:e] += s[:e - a]
        one = np.zeros((len(s) + SR, 2)); one[:len(s)] = s
        per.append((name, mom(one).max(), mom(one, 0.05, 0.01).max()))
    m_amb, m_amb50 = mom(amb), mom(amb, 0.05, 0.01)
    name = os.path.splitext(os.path.basename(loop_path))[0]
    print(f'{name}: slingan ensam {mom(amb).max():.1f} max / {np.median(m_amb):.1f} median LUFS (gain 1)')
    os.makedirs(os.path.join(HERE, 'ut'), exist_ok=True)
    for g in gains:
        dg = 20 * np.log10(g)
        med, p90, med50 = np.median(m_amb) + dg, np.percentile(m_amb, 90) + dg, np.median(m_amb50) + dg
        diffs = [m - med for _, m, _ in per]
        diffs50 = [p - med50 for _, _, p in per]
        print(f'  gain {g:.2f} ({dg:+.1f} dB): slingan median {med:.1f}, p90 {p90:.1f} LUFS · effekterna över slingan '
              f'(400 ms): median {np.median(diffs):.1f} dB, min {min(diffs):.1f} ({per[int(np.argmin(diffs))][0]}) · '
              f'toppar 50 ms: median {np.median(diffs50):.1f}, min {min(diffs50):.1f} dB')
        mix = amb * g + fx
        out = os.path.join(HERE, 'ut', f'miljo-mix-{name}-{g:.2f}.wav')
        pk = np.abs(mix).max()
        (np.clip(mix / max(1, pk), -1, 1) * 32767).astype('<i2').tofile(out + '.raw')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', out + '.raw', out], check=True)
        os.remove(out + '.raw')
    print('  per effekt (400 ms / 50 ms, LUFS):', ', '.join(f'{a} {b:.1f}/{c:.1f}' for a, b, c in per))


if __name__ == '__main__':
    main()
