#!/usr/bin/env python3
"""Docx skrip eksperimen minda ("Kalau ...") -> data/Kalau-NN.js untuk tab Kalau (tiada dependency).

Guna:  python3 -I tools/kalau_ke_data.py "Skrip.docx" --siri Kalau-01 --mula 60001 --tema tema.json --fail data/Kalau-01.js
Docx: `Skrip N: Tajuk`, perenggan (baris baharu dikekalkan). Teks sebelum Skrip 1 (tajuk set, 'Disediakan untuk ...') diabaikan.
tema.json: {"Kerja & Gaji": [9, 13], ...}; kunci = nombor docx, setiap skrip mesti ada satu tema.
Nombor kad (`no`) sentiasa 1-30 dalam setiap set, walaupun docx bersambung (31, 61, ...).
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
    C, kini = [], None
    for t in (t.strip() for t, _ in dk.baca(a.docx, garis_baru=True)):
        m = re.match(r'^Skrip (\d+): (.+)$', t)
        if m:
            kini = []; C.append((int(m.group(1)), m.group(2).strip(), kini))
        elif t and kini is not None:
            kini.append('\n'.join(b.strip() for b in t.split('\n')))
    no = [c[0] for c in C]
    assert no == list(range(no[0], no[0] + len(no))) and sorted(tema) == no, (no, sorted(tema))
    items = [dict(id=a.mula + i, siri=a.siri, no=i + 1, tajuk=tj, tema=tema[n], hook=P[0], body=P[1:]) for i, (n, tj, P) in enumerate(C)]
    assert all(len(i['body']) >= 3 for i in items), [i['no'] for i in items if len(i['body']) < 3]
    open(a.fail, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + '\n);\n')
    print(len(items), 'skrip', file=sys.stderr)


if __name__ == '__main__':
    main()
