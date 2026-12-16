#!/usr/bin/env python3
"""docx '30 Cerita Emas Audio (Format Ringkas REN)' -> data/<siri>.js (tiada dependency).

Guna:  python3 -I tools/retention_ke_data.py "Set.docx" --siri REN-01 --mula 14001 --langkau 17 --fail data/REN-01.js
Struktur: isi kandungan (30 baris `N. TAJUK<nombor halaman>`), kemudian 30 `N. TAJUK` + perenggan (perenggan pertama = hook,
perenggan terakhir berakhir `?`). `no` dalam data dinomborkan semula selepas langkau.
`--langkau` = nombor Cerita (dalam docx) yang dibuang; selebihnya dinomborkan semula. Tema ditetapkan oleh kata kunci tajuk.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)

TEMA = [
    ('Krisis Wang & Inflasi', r'nixon|weimar|zimbabwe|ringgit|gordon brown|bolivia|bank ireland|sweden|aluminium|bitcoin|korea|argentina|cyprus|lubnan|silicon valley|pengo|demonetisasi|venezuela|kuwait|merampas|gadai'),
    ('Sejarah Emas & Empayar', r'mansa|croesus|archimedes|dinar|nobel|welcome stranger|saddle|hoard|atahualpa|pisang|california|klondike|tutankhamun|atocha|guatavita|el dorado|garam|batu wang|pulau run|panik kewangan|kapal emas'),
]


def tema_dari(t):
    for n, r in TEMA:
        if re.search(r, t, re.I):
            return n
    return 'Emas Dunia & Fakta Menarik'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail')
    ap.add_argument('--bil', type=int, default=30)
    ap.add_argument('--langkau', default='')
    a = ap.parse_args()
    skip = {int(x) for x in a.langkau.split(',') if x.strip()}
    paras = [t for t, _ in dk.baca(a.docx)]
    hs = [i for i, t in enumerate(paras) if re.match(r'^\d+\. \S', t)]
    assert len(hs) == 2 * a.bil, f'tajuk cerita {len(hs)}'
    hs = hs[a.bil:]                                          # buang isi kandungan
    items = []
    for n, i in enumerate(hs):
        end = hs[n + 1] if n + 1 < len(hs) else len(paras)
        m = re.match(r'^(\d+)\. (.+)$', paras[i])
        nomor, title = int(m.group(1)), m.group(2).strip()
        if nomor in skip:
            continue
        P = [t for t in paras[i + 1:end] if t.strip()]
        assert 4 <= len(P) <= 10, f'Cerita {nomor}: {len(P)} perenggan'
        assert P[-1].rstrip().endswith('?'), f'Cerita {nomor}: penutup'
        hook, body = P[0], P[1:]
        items.append(dict(id=a.mula + len(items), siri=a.siri, no=len(items) + 1, tajuk=title,
                          tema=tema_dari(title), hook=hook, body=body))
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    if a.fail:
        open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    else:
        print(blok)
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
