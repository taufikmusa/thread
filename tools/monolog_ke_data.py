#!/usr/bin/env python3
"""docx 'Audio Monolog' (benda bercakap sendiri, 'Aku ...') -> data/<siri>.js (tiada dependency).

Guna:  python3 -I tools/mentor_ke_data.py "Set.docx" --siri Monolog-01 --mula 12001 --fail data/Monolog-01.js
Struktur: `Tab N` -> baris pertama (ayat pembuka, juga dijadikan tajuk) -> perenggan; perenggan terakhir berakhir `?`.
'G A P', 'H R', 'A T M' dikekalkan (untuk TTS). Tema ditetapkan oleh kata kunci pada ayat pembuka (benda yang bercakap).
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)

TEMA = [
    ('Hutang & Pinjaman', r'pinjaman|pajak|hutang|kad kredit|ansuran'),
    ('Emas & Simpanan Fizikal', r'emas|jongkong|dinar|peti besi'),
    ('Kenderaan', r'kereta|tayar|motosikal|topi keledar|bahan api|minyak'),
    ('Wang & Dompet', r'wang kertas|dompet|syiling|\bkad\b|resit|akaun|buku rekod|penyata|mesin pengeluaran|tabung|sampul duit|gaji'),
]


def tema_dari(t):
    for n, r in TEMA:
        if re.search(r, t, re.I):
            return n
    return 'Barang Harian & Gaya Hidup'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail')
    ap.add_argument('--bil', type=int, default=30)
    ap.add_argument('--langkau', default='', help='nombor Tab dilangkau (koma), cerita lain dinomborkan semula')
    a = ap.parse_args()
    paras = [t for t, _ in dk.baca(a.docx)]
    hs = [i for i, t in enumerate(paras) if re.fullmatch(r'Tab \d+', t)]
    assert len(hs) == a.bil, f'tab {len(hs)}'
    skip = {int(x) for x in a.langkau.split(',') if x.strip()}
    items = []
    for n, i in enumerate(hs):
        end = hs[n + 1] if n + 1 < len(hs) else len(paras)
        assert int(paras[i].split()[1]) == n + 1, paras[i]
        if n + 1 in skip:
            continue
        P = [t for t in paras[i + 1:end] if t.strip()]
        assert 5 <= len(P) <= 10, f'Tab {n+1}: {len(P)} perenggan'
        assert P[-1].rstrip().endswith('?'), f'Tab {n+1}: penutup {P[-1][-50:]!r}'
        hook, body = P[0], P[1:]
        items.append(dict(id=a.mula + len(items), siri=a.siri, no=len(items) + 1, tajuk=hook, tema=tema_dari(hook), hook=hook, body=body))
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    if a.fail:
        open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    else:
        print(blok)
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
