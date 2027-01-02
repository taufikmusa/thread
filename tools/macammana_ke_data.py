#!/usr/bin/env python3
"""Docx skrip explainer warisan ("Macam Mana ...?") -> data/MacamMana-NN.js untuk tab Macam Mana (tiada dependency).

Guna:  python3 -I tools/macammana_ke_data.py "Skrip.docx" --siri MacamMana-01 --mula 70001 --fail data/MacamMana-01.js
Docx: jadual indeks (Bil, Tajuk, Kaum, Lokasi), `Bahagian N: Nama` (jadi tema), `N. Macam Mana ...?`, perenggan, `Rujukan Utama`.
Isi kandungan, jadual dan rujukan tidak masuk teks skrip; kaum jadi `subtema`, lokasi jadi `lokasi`.
Nombor kad (`no`) sentiasa bermula 1 dalam setiap set.

Format permainan (MacamMana-02): jadual (Bil, Nama Permainan, Kategori / Alat Utama), kemudian `N. Nama`. Perlu --tema tema.json
({"Lari & Kejar": [1, 2], ...}, kunci = nombor docx); kategori jadi `subtema`, dan `caption` dijana (tajuk sahaja bukan soalan).

Format makanan (MacamMana-03): jadual (Bil, Nama, Asal / Komuniti, Rahsia Utama), kemudian `N. Macam Mana ...?`. Perlu --tema;
asal jadi `subtema`, `nama` tak disimpan kerana tajuk sudah berbentuk soalan.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)


def permainan(T, fail_tema):
    tema = {n: k for k, l in json.load(open(fail_tema, encoding='utf8')).items() for n in l}
    j, meta = T.index('Kategori / Alat Utama') + 1, {}
    while T[j].isdigit():
        meta[int(T[j])] = (T[j + 1], T[j + 2]); j += 3
    kepala, C = {f'{n}. {m[0]}': n for n, m in meta.items()}, []
    for t in T[j:]:
        if t in kepala:
            C.append((kepala[t], []))
        else:
            C[-1][1].append(t)
    assert [n for n, _ in C] == sorted(meta) == sorted(tema) and all(len(P) >= 4 for _, P in C), ([n for n, _ in C], sorted(tema))
    return [dict(tajuk=meta[n][0], subtema=meta[n][1], tema=tema[n], hook=P[0], body=P[1:],
                 caption='Macam mana budak 80-an & 90-an main ' + re.sub(r'^Main ', '', meta[n][0]) + '?') for n, P in C]


def makanan(T, fail_tema):
    tema = {n: k for k, l in json.load(open(fail_tema, encoding='utf8')).items() for n in l}
    j, asal, C = T.index('Rahsia Utama') + 1, {}, []
    while T[j].isdigit():
        asal[int(T[j])] = T[j + 2]; j += 4
    for t in T[j:]:
        m = re.match(r'^(\d+)\. (Macam Mana .+\?)$', t)
        if m:
            C.append((int(m.group(1)), m.group(2), []))
        else:
            C[-1][2].append(t)
    assert [c[0] for c in C] == sorted(asal) == sorted(tema) and all(len(c[2]) >= 4 for c in C), ([(c[0], len(c[2])) for c in C], sorted(tema))
    return [dict(tajuk=tj, subtema=asal[n], tema=tema[n], hook=P[0], body=P[1:]) for n, tj, P in C]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail', required=True)
    ap.add_argument('--tema')
    a = ap.parse_args()
    T = [t.strip() for t, _ in dk.baca(a.docx, garis_baru=True) if t.strip()]
    if 'Nama Permainan' in T:
        return tulis(a, permainan(T, a.tema))
    if 'Rahsia Utama' in T:
        return tulis(a, makanan(T, a.tema))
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
    tulis(a, [dict(tajuk=tj, lokasi=meta[n][1], subtema=meta[n][0], tema=tm, hook=P[0], body=P[1:]) for n, tj, tm, P in C])


def tulis(a, isi):
    items = [dict(id=a.mula + i, siri=a.siri, no=i + 1, **x) for i, x in enumerate(isi)]
    open(a.fail, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + '\n);\n')
    print(len(items), 'skrip', file=sys.stderr)


if __name__ == '__main__':
    main()
