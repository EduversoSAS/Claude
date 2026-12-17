#!/usr/bin/env python3
"""Tiempos por palabra con Whisper. Uso: words.py vocero.mp4 guion.txt salida.json
Si el número de palabras de Whisper coincide con el del guion, se usa el texto del guion
(ortografía correcta) con los tiempos de Whisper; si no, se usa el texto de Whisper y se avisa."""
import sys, json, re, whisper
v, g, out = sys.argv[1:4]
m = whisper.load_model('small')
r = m.transcribe(v, language='es', word_timestamps=True, initial_prompt=open(g, encoding='utf-8').read()[:400])
ws = [w for s in r['segments'] for w in s['words']]
script = open(g, encoding='utf-8').read().split()
if len(ws) == len(script):
    res = [{'w': t, 't0': w['start'], 't1': w['end']} for t, w in zip(script, ws)]
    print('OK: palabras alineadas con el guion')
else:
    res = [{'w': w['word'].strip(), 't0': w['start'], 't1': w['end']} for w in ws]
    print(f'AVISO: Whisper {len(ws)} palabras vs guion {len(script)}; se usa el texto de Whisper, revise ortografía')
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
