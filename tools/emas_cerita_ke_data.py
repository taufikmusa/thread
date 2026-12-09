#!/usr/bin/env python3
"""docx '30 Skrip Storytelling Emas & Kewangan (Gaya TTS)' -> data/<siri>.js (tiada dependency).

Guna:  python3 -I tools/emas_cerita_ke_data.py "Set.docx" --siri Emas-01 --mula 2101 --fail data/Emas-01.js
Struktur: `Cerita N: TAJUK` -> maklumat Watak / Profesion / Fokus (tiga bentuk: jadual Parameter, jadual tanpa tajuk,
atau satu baris `Watak: X | Profesion: Y | Angle: Z`) -> perenggan (perenggan pertama = hook). 'G A P' dikekalkan (untuk TTS).
Tema ditetapkan oleh kata kunci tajuk + fokus.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)

TEMA = [
    ('Kahwin & Keluarga', r'kahwin|maskahwin|isteri|suami|keluarga|ibu |bapa|anak|duit raya|hadiah'),
    ('Persaraan & Hari Tua', r'persaraan|hari tua|usia senja|pencen|warga emas|tua\b|senja'),
    ('Haji, Zakat & Ibadah', r'haji|umrah|zakat|sedekah|korban|aqiqah|wakaf'),
    ('Kerjaya & Pendapatan', r'kerjaya|pendapatan|gaji|bonus|freelance|bekerja sendiri|majikan|e-hailing|usahawan|perniagaan|peniaga'),
    ('Hutang & Kecemasan', r'hutang|pinjaman|kecemasan|krisis|risiko|rizab|bencana|banjir'),
    ('Inflasi & Nilai Emas', r'inflasi|kuasa beli|nilai|harga|pelaburan|melabur'),
]


def tema_dari(t):
    for n, r in TEMA:
        if re.search(r, t, re.I):
            return n
    return 'Disiplin Menabung'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail')
    ap.add_argument('--bil', type=int, default=30)
    a = ap.parse_args()
    paras = [t for t, _ in dk.baca(a.docx, garis_baru=True)]
    hs = [i for i, t in enumerate(paras) if re.match(r'^Cerita \d+:', t)]
    assert len(hs) == a.bil, f'tajuk cerita {len(hs)}'
    items = []
    for n, i in enumerate(hs):
        end = hs[n + 1] if n + 1 < len(hs) else len(paras)
        m = re.match(r'^Cerita (\d+):\s*(.+)$', paras[i])
        assert int(m.group(1)) == n + 1, f'nombor cerita {m.group(1)} != {n+1}'
        title = m.group(2).strip()
        P = [t for t in paras[i + 1:end] if t.strip()]
        if P[0].startswith('Watak:'):
            meta = P[0]; k = 1
            if len(P[1]) <= 3:                                   # kata terpotong (cth. 'meningka' + 't')
                meta += P[1]; k = 2
            mm = re.match(r'Watak:\s*(.+?)\s*\|\s*Profesion:\s*(.+?)\s*\|\s*(?:Prinsip\s*&\s*)?Angle:\s*(.+)$', meta)
            assert mm, f'Cerita {n+1}: meta {meta!r}'
            watak, prof, fokus = mm.groups(); body = P[k:]
        elif P[0] == 'Parameter':
            assert P[1] == 'Maklumat' and P[2] == 'Watak' and P[4] == 'Profesion' and P[6].replace(' ', '').lower() == 'fokus/angle', f'Cerita {n+1}: jadual {P[:8]}'
            watak, prof, fokus = P[3], P[5], P[7]; body = P[8:]
        else:
            assert P[0] == 'Watak' and P[1] == 'Profesion' and P[2].replace(' ', '').lower() == 'fokus/angle', f'Cerita {n+1}: jadual {P[:4]}'
            watak, prof, fokus = P[3], P[4], P[5]; body = P[6:]
        assert 4 <= len(body) <= 12, f'Cerita {n+1}: {len(body)} perenggan'
        assert body[-1].rstrip().endswith('?'), f'Cerita {n+1}: penutup {body[-1][-60:]!r}'
        hook = body.pop(0)
        it = dict(id=a.mula + n, siri=a.siri, no=n + 1, tajuk=title, lokasi=f'{watak}, {prof}', subtema=fokus,
                  tema=tema_dari(title + ' ' + fokus), hook=hook, body=body)
        items.append(it)
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    if a.fail:
        open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    else:
        print(blok)
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
