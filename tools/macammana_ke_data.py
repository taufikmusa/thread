#!/usr/bin/env python3
"""Docx skrip explainer warisan ("Macam Mana ...?") -> data/MacamMana-NN.js untuk tab Macam Mana (tiada dependency).

Guna:  python3 -I tools/macammana_ke_data.py "Skrip.docx" --siri MacamMana-01 --mula 70001 --fail data/MacamMana-01.js
Docx: jadual indeks (Bil, Tajuk, Kaum, Lokasi), `Bahagian N: Nama` (jadi tema), `N. Macam Mana ...?`, perenggan, `Rujukan Utama`.
Isi kandungan, jadual dan rujukan tidak masuk teks skrip; kaum jadi `subtema`, lokasi jadi `lokasi`.
Nombor kad (`no`) sentiasa bermula 1 dalam setiap set.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail', required=True)
    a = ap.parse_args()
    T = [t.strip() for t, _ in dk.baca(a.docx, garis_baru=True) if t.strip()]
    j = T.index('Negeri / Lokasi') + 1
    meta = {}
    while T[j].isdigit():
        meta[int(T[j])] = (T[j + 2], T[j + 3]); j += 4
    C, tema = [], None
    for t in T[j:T.index('Rujukan Utama')]:
        b, m = re.match(r'^Bahagian \d+: (.+)$', t), re.match(r'^(\d+)\. (Macam Mana .+\?)$', t)
        if b:
            tema = b.group(1)
        elif m:
            C.append((int(m.group(1)), m.group(2), tema, []))
        else:
            C[-1][3].append(t)
    no = [c[0] for c in C]
    assert no == list(range(no[0], no[0] + len(no))) and no == sorted(meta) and all(c[2] and len(c[3]) >= 4 for c in C), (no, sorted(meta))
    items = [dict(id=a.mula + i, siri=a.siri, no=i + 1, tajuk=tj, lokasi=meta[n][1], subtema=meta[n][0], tema=tm, hook=P[0], body=P[1:])
             for i, (n, tj, tm, P) in enumerate(C)]
    open(a.fail, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + '\n);\n')
    print(len(items), 'skrip', file=sys.stderr)


if __name__ == '__main__':
    main()
