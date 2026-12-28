#!/usr/bin/env python3
"""Docx cerita sedih (teks TTS bertag <sigh>, <short pause>) -> data/Sedih-NN.js untuk tab Sedih (tiada dependency).

Guna:  python3 -I tools/sedih_ke_data.py "Skrip.docx" --siri Sedih-01 --mula 50001 --tema tema.json --fail data/Sedih-01.js
Docx: `Cadangan ruang Style (..):\\n<gaya>` (disimpan dalam `gaya`, butang Copy Style), `Cerita N: Tajuk`, perenggan (baris baharu dikekalkan).
tema.json: {"Kasih Ibu": [1, 10], ...}; setiap cerita mesti ada satu tema.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True); ap.add_argument('--tema', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail', required=True)
    a = ap.parse_args()
    tema = {n: k for k, l in json.load(open(a.tema, encoding='utf8')).items() for n in l}
    gaya, C, kini = '', [], None
    for t in (t.strip() for t, _ in dk.baca(a.docx, garis_baru=True)):
        m = re.match(r'^Cerita (\d+): (.+)$', t)
        if m:
            kini = []; C.append((int(m.group(1)), m.group(2), kini))
        elif t.startswith('Cadangan ruang Style'):
            gaya = t.split('\n', 1)[1].strip()
        elif t and kini is not None:
            kini.append('\n'.join(b.strip() for b in t.split('\n')))
    assert gaya and [c[0] for c in C] == list(range(1, len(C) + 1)) and sorted(tema) == [c[0] for c in C], (len(C), sorted(tema))
    items = [dict(id=a.mula + n - 1, siri=a.siri, no=n, tajuk=tj, tema=tema[n], hook=P[0], body=P[1:], gaya=gaya) for n, tj, P in C]
    pendek = [(i['no'], len(i['body'])) for i in items if len(i['body']) < 4]
    if pendek: print('perenggan sikit (semak docx):', pendek, file=sys.stderr)
    assert all(len(i['body']) >= 2 for i in items)
    open(a.fail, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + '\n);\n')
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
