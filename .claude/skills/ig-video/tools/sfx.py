#!/usr/bin/env python3
"""Sintetiza los efectos de sonido desde cero (numpy) y los mezcla sobre el audio del video editado.

Uso: python3 sfx.py --spec remotion/public/edit.json --in nombre_editado.mp4 --out nombre_editado_sfx.mp4
Cada efecto queda clavado al instante de su animacion. La voz es prioridad: niveles bajos.
"""
import argparse, json, os, subprocess, tempfile, wave
import numpy as np

SR = 48000


def env(n, a=0.005, r=0.1):
    t = np.arange(n) / SR
    e = np.minimum(t / a, 1) * np.exp(-t / r)
    return e


def lowpass_noise(n, f0, f1, rng):
    x = rng.standard_normal(n)
    out = np.zeros(n)
    y = 0.0
    for i in range(n):
        f = f0 + (f1 - f0) * i / n
        al = min(1.0, 2 * np.pi * f / SR)
        y += al * (x[i] - y)
        out[i] = y
    return out


def pop(f=700, d=0.12):
    n = int(SR * d)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t * (1 + 0.5 * np.exp(-t * 40))) * env(n, 0.002, 0.04) * 0.5


def blip():  # di-dit
    out = np.zeros(int(SR * 0.2))
    for off, f in ((0.0, 1100), (0.09, 1500)):
        x = pop(f, 0.07)
        i = int(off * SR)
        out[i:i + len(x)] += x
    return out


def whoosh(d=0.35, rng=np.random.default_rng(1)):
    n = int(SR * d)
    x = lowpass_noise(n, 400, 3500, rng)
    t = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return x / (np.abs(x).max() + 1e-9) * e * 0.35


def impact(d=0.6):
    n = int(SR * d)
    t = np.arange(n) / SR
    f = 60 * np.exp(-t * 6) + 38
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(n, 0.002, 0.18) * 0.8


def chime(d=1.4):
    n = int(SR * d)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(880, 1), (1318, 0.5), (1760, 0.25)])
    return x * env(n, 0.004, 0.45) * 0.28


def riser(d=0.9, rng=np.random.default_rng(2)):
    n = int(SR * d)
    x = lowpass_noise(n, 300, 6000, rng)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (50 + 40 * t / d) * t) * 0.3
    e = (t / d) ** 2
    return (x / (np.abs(x).max() + 1e-9) * 0.3 + sub) * e


def place(bed, x, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= len(bed):
        return
    x = x[: len(bed) - i]
    l, r = (1 - max(pan, 0)), (1 + min(pan, 0))
    bed[i:i + len(x), 0] += x * gain * l
    bed[i:i + len(x), 1] += x * gain * r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--spec', required=True)
    ap.add_argument('--in', dest='inp', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding='utf-8'))
    total = spec['duration'] + spec['closing']['dur']
    bed = np.zeros((int(total * SR), 2))
    for i, c in enumerate(spec['cards']):
        pan = -0.4 if c.get('side') == 'left' else 0.4 if c.get('side') == 'right' else 0
        if c.get('accent'):
            place(bed, impact(), c['at'], 0.8, pan)
        elif c.get('items'):
            place(bed, blip(), c['at'], 0.6, pan)
        else:
            place(bed, pop(700 + 60 * (i % 4)), c['at'], 0.7, pan)
        place(bed, whoosh(), c['at'] + c['dur'] - 0.15, 0.55, pan)  # whoosh solo en salidas
    start = spec['duration']
    place(bed, riser(), start - 0.9, 0.5)  # riser solo en la transicion al cierre
    place(bed, chime(), start, 0.8)
    peak = np.abs(bed).max()
    if peak > 0.9:
        bed *= 0.9 / peak
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, 'sfx.wav')
        with wave.open(wav, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((bed * 32767).astype('<i2').tobytes())
        subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', a.inp, '-i', wav, '-filter_complex',
                               '[0:a][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.97[a]', '-map', '0:v', '-map', '[a]',
                               '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', a.out])
    print('SFX mezclados:', a.out)


if __name__ == '__main__':
    main()
