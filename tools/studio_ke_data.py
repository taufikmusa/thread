#!/usr/bin/env python3
"""docx 'Set N: 30 Skrip Video Google AI Studio (60-80 Saat)' -> data/Studio-0N.js (tiada dependency).

Guna:  python3 -I tools/studio_ke_data.py "setN.docx" --siri Studio-01 --mula 8001 --fail data/Studio-01.js
Struktur: senarai isi kandungan (30 baris `N. TAJUK<halaman>`), kemudian setiap cerita: `N. TAJUK`,
baris `Anggaran masa: ~70 saat | Fokus: ...` (Fokus -> subtema), perenggan pertama = hook. Tema ditetapkan oleh kata kunci tajuk.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)
dk.ACRONIM |= {'MRT', 'LRT', 'AVAS', 'EAS', 'LED', 'USB', 'ATM', 'GAP', 'GPS', 'UV', 'TV', 'RM', 'CCTV', 'AC', 'SMS', 'OK', 'AI', 'EV', 'KLIA'}

TEMA = [
    ('Penerbangan & Pengangkutan', r'kapal terbang|pesawat|penerbangan|bas\b|stesen|\bmrt\b|\blrt\b|platform|troli|kapal'),
    ('Jalan Raya & Kenderaan', r'lebuh|jalan|kereta|lampu isyarat|lampu signal|lintasan|tayar|minyak|brek|pemandu|memandu|lopak|menara'),
    ('Teknologi & Bunyi', r'bunyi|telefon|bateri|kamera|skrin|\bwifi\b|bluetooth|kabel|pengecas|suara|gelung'),
    ('Sains & Alam', r'awan|hujan|ribut|laut|pokok|musim|suhu|beku|angin|petir|api\b|tanah|air\b|ombak|bintang'),
]


def tema_dari(t):
    for n, r in TEMA:
        if re.search(r, t, re.I):
            return n
    return 'Reka Bentuk & Barang Harian'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail')
    ap.add_argument('--bil', type=int, default=30); ap.add_argument('--langkau', default='')
    a = ap.parse_args()
    paras = [(t, l) for t, l in dk.baca(a.docx, garis_baru=True)]
    toc = {}
    for i, (t, _) in enumerate(paras):
        m = re.match(r'^(\d{1,2})\.\s+(.+?)(\d{1,3})$', t)
        if m and 'Anggaran' not in t and i < 60:
            toc[int(m.group(1))] = (i, m.group(2).strip())
    assert len(toc) == a.bil, f'isi kandungan {len(toc)}'
    fin = max(i for i, _ in toc.values())
    hs = []
    for i in range(fin + 1, len(paras)):
        m = re.match(r'^(\d{1,2})\.\s+(.+)$', paras[i][0])
        if m and int(m.group(1)) == len(hs) + 1 and i + 1 < len(paras) and paras[i + 1][0].startswith('Anggaran masa'):
            hs.append(i)
    assert len(hs) == a.bil, f'tajuk cerita {len(hs)}'
    skip = {x.strip() for x in a.langkau.split(',')}
    items = []
    for n, i in enumerate(hs):
        end = hs[n + 1] if n + 1 < len(hs) else len(paras)
        title = re.match(r'^\d{1,2}\.\s+(.+)$', paras[i][0]).group(1).strip()
        assert title == toc[n + 1][1], f'Cerita {n+1}: tajuk tidak padan ({title!r} vs {toc[n+1][1]!r})'
        meta = paras[i + 1][0]
        fokus = meta.split('Fokus:')[1].strip() if 'Fokus:' in meta else ''
        body = [t for t, _ in paras[i + 2:end] if t.strip()]
        assert len(body) >= 6, f'Cerita {n+1}: teks terlalu pendek ({len(body)})'
        hook = body.pop(0)
        if str(n + 1) in skip:
            continue
        it = dict(id=a.mula + n, siri=a.siri, no=n + 1, tajuk=title, tema=tema_dari(title), subtema=fokus, hook=hook, body=body)
        items.append({k: v for k, v in it.items() if v != ''})
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    if a.fail:
        open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    else:
        print(blok)
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
