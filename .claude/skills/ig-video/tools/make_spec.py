#!/usr/bin/env python3
"""Construye remotion/public/edit.json a partir del video del vocero, el guion hablado y las tarjetas.

Uso:
  python3 make_spec.py --video vocero.mp4 --script guion.txt --cards tarjetas.txt \
      --program "Curso de preparación · Validación del bachillerato" --program-from 26 \
      --whatsapp "(+57) 304 623 7996" [--words words.json] [--closing 3]

guion.txt   : el texto hablado exacto, una frase por línea.
tarjetas.txt: una tarjeta por línea, campos separados por "|":
              inicio_s | duración_s | tipo(stat/chip/list) | título | subtítulo | lado(left/right/bottom) | color | acento(0/1) | ítem1;ítem2...
words.json  : (opcional) tiempos por palabra de Whisper: [{"w":"hola","t0":0.1,"t1":0.4}, ...].
              Sin él, los tiempos se reparten por la voz detectada (menos preciso).
"""
import argparse, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, '..', 'remotion', 'public')


def probe(path):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                   'stream=width,height,r_frame_rate:format=duration', '-of', 'json', path])
    d = json.loads(out)
    s = d['streams'][0]
    n, m = s['r_frame_rate'].split('/')
    return int(s['width']), int(s['height']), round(int(n) / int(m)), float(d['format']['duration'])


def speech_range(path, dur):
    r = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=noise=-35dB:d=0.3', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    t0, t1 = 0.0, dur
    if ends and (not starts or starts[0] <= 0.05):
        t0 = ends[0]
    if starts and (not ends or starts[-1] > (ends[-1] if ends else 0)):
        t1 = starts[-1]
    return t0, t1


def distribute(text_lines, t0, t1):
    words = []
    for line in text_lines:
        toks = line.split()
        for i, w in enumerate(toks):
            pause = 0.0
            if i == len(toks) - 1:
                pause = 0.6 if re.search(r'[.?!]$', w) else 0.3
            words.append((w, len(re.sub(r'\W', '', w)) + 2, pause))
    weight = sum(l for _, l, _ in words) + sum(p * 10 for _, _, p in words)
    t, out = t0, []
    unit = (t1 - t0) / weight
    for w, l, p in words:
        d = l * unit
        out.append({'t0': round(t, 3), 't1': round(t + d, 3), 'w': w})
        t += d + p * 10 * unit
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--video')
    ap.add_argument('--audio', help='modo stock: voz en off (mp3/wav) en lugar del video del vocero')
    ap.add_argument('--clips', help='modo stock: archivo con lineas inicio_s|clip.mp4|recorte_inicial_s')
    ap.add_argument('--size', default='1080x1920', help='modo stock: ancho x alto (4:5 = 1080x1350)')
    ap.add_argument('--script', required=True)
    ap.add_argument('--cards', required=True)
    ap.add_argument('--program')
    ap.add_argument('--program-from', type=float, default=0)
    ap.add_argument('--whatsapp')
    ap.add_argument('--words')
    ap.add_argument('--closing', type=float, default=3.0)
    ap.add_argument('--no-slogan', action='store_true')
    a = ap.parse_args()

    os.makedirs(PUB, exist_ok=True)
    stock = bool(a.audio)
    if stock:
        if not a.clips:
            sys.exit('modo stock: falta --clips')
        w, h = map(int, a.size.split('x'))
        fps = 30
        dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.audio]).decode())
        ext = os.path.splitext(a.audio)[1]
        shutil.copy(a.audio, os.path.join(PUB, 'voz' + ext))
        a.video = a.audio  # para detectar el rango de voz
    else:
        if not a.video:
            sys.exit('falta --video (vocero) o --audio y --clips (stock)')
        w, h, fps, dur = probe(a.video)
        shutil.copy(a.video, os.path.join(PUB, 'vocero.mp4'))

    lines = [l.strip() for l in open(a.script, encoding='utf-8') if l.strip()]
    if a.words:
        words = [{'t0': x['t0'], 't1': x['t1'], 'w': x['w'].strip()} for x in json.load(open(a.words, encoding='utf-8'))]
        src = 'whisper'
    else:
        t0, t1 = speech_range(a.video, dur)
        words = distribute(lines, t0, t1)
        src = f'repartido por la voz detectada ({t0:.1f}s a {t1:.1f}s)'

    cards = []
    for raw in open(a.cards, encoding='utf-8'):
        if not raw.strip() or raw.startswith('#'):
            continue
        p = [x.strip() for x in raw.rstrip('\n').split('|')]
        p += [''] * (9 - len(p))
        c = {'at': float(p[0]), 'dur': float(p[1]), 'kind': p[2] or 'chip', 'title': p[3], 'side': p[5] or 'left',
             'color': p[6] or 'aguamarina', 'accent': p[7] == '1'}
        if p[4]:
            c['sub'] = p[4]
        if p[8]:
            c['items'] = [x.strip() for x in p[8].split(';')]
        cards.append(c)

    # Punch de zoom suave en las tarjetas con dato clave (toma continua: push-in motivado, no mecanico).
    clips = []
    if stock:
        os.makedirs(os.path.join(PUB, 'clips'), exist_ok=True)
        rows = []
        for raw in open(a.clips, encoding='utf-8'):
            if not raw.strip() or raw.startswith('#'):
                continue
            p = [x.strip() for x in raw.split('|')]
            rows.append((float(p[0]), p[1], float(p[2]) if len(p) > 2 and p[2] else 0.0))
        for i, (at, f, fr) in enumerate(rows):
            end = rows[i + 1][0] if i + 1 < len(rows) else dur
            name = 'clips/' + os.path.basename(f)
            shutil.copy(f, os.path.join(PUB, name))
            clips.append({'at': at, 'dur': round(end - at + 0.15, 3), 'src': name, 'from': fr})
    zooms = [] if stock else [{'at': c['at'], 'dur': min(c['dur'] + 0.6, 3.0), 'scale': 1.07} for c in cards if c['accent']]

    spec = {'video': None if stock else 'vocero.mp4', 'mode': 'stock' if stock else 'vocero', 'clips': clips,
            'audio': ('voz' + os.path.splitext(a.audio)[1]) if stock else None,
            'layout': {'subTop': 40, 'subSize': 1.25, 'cardTop': 58} if stock else None, 'fps': fps, 'width': w, 'height': h, 'duration': round(dur, 3),
            'program': a.program, 'programFrom': a.program_from, 'words': words, 'cards': cards, 'zooms': zooms,
            'closing': {'dur': a.closing, 'whatsapp': a.whatsapp, 'slogan': not a.no_slogan}}
    out = os.path.join(PUB, 'edit.json')
    json.dump(spec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'edit.json listo: {w}x{h} a {fps} fps, {dur:.1f}s + cierre {a.closing}s, {len(words)} palabras ({src}), {len(cards)} tarjetas')


if __name__ == '__main__':
    sys.exit(main())
