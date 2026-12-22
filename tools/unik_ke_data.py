#!/usr/bin/env python3
"""docx 'Refleksi' (tab Unik) -> data/<siri>.js (tiada dependency).

Guna:  python3 -I tools/unik_ke_data.py "Set.docx" --siri Unik-01 --mula 19001 --fail data/Unik-01.js --tema alam|lokal|teknologi
Struktur: senarai tajuk (30 baris, huruf biasa), kemudian `CERITA N` + TAJUK HURUF BESAR + perenggan.
Tajuk diambil dari senarai tajuk. Perenggan pertama = hook. Penutup 'Moga perkongsian ni bermanfaat.\\nTaufik Musa' dikekalkan.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)

TEMA = {
    'alam': [
        ('Tumbuhan & Pokok', r'pokok|akar|kaktus|bunga|teratai|durian|bakau|kelapa|daun'),
    ],
    'lokal': [
        ('Makanan & Dapur', r'nasi|teh|kopi|gula|santan|keropok|roti|telur|kari|periuk|durian|asam jawa|madu|air asam|bau durian'),
        ('Buah & Tumbuhan Tempatan', r'pokok|buah|daun|sayur|kangkung|pisang|manggis|betik|ubi|pandan|serai|limau|kunyit|buluh|petai|jering|nenas|mangga|cendawan|sawit|padi|bawang|cili|kayu manis|sireh|bunga|lidah buaya|tembikai|semalu'),
        ('Haiwan & Serangga', r'ikan|cicak|burung|katak|kucing|lalat|cengkerik|kelip|kerengga|haruan'),
    ],
    'teknologi': [
        ('Keselamatan & Privasi', r'password|incognito|otp|robot|qr|block'),
        ('Telefon & Bateri', r'telefon|bateri|charger|pengecas|skrin|bluetooth|kabel'),
        ('Komputer & Internet', r'komputer|restart|loading|pendrive|desktop|emel|wi-fi|whatsapp|gps|waze|laman web'),
    ],
}
LALAI = {'alam': 'Haiwan & Alam', 'lokal': 'Alam & Cuaca Harian', 'teknologi': 'Gajet & Kehidupan Harian'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail')
    ap.add_argument('--tema', choices=['alam', 'lokal', 'teknologi'], required=True)
    ap.add_argument('--langkau', default='')
    a = ap.parse_args()
    skip = {int(x) for x in a.langkau.split(',') if x.strip()}
    paras = [t for t, _ in dk.baca(a.docx, garis_baru=True)]
    hs = [i for i, t in enumerate(paras) if re.match(r'^CERITA \d+(: .+)?$', t.strip())]
    assert len(hs) == 30, f'cerita {len(hs)}'
    toc = [t.strip() for t in paras[3:hs[0]] if t.strip()][-30:]    # 30 baris terakhir sebelum cerita 1
    assert len(toc) == 30, f'toc {len(toc)}'
    hs.append(len(paras))
    items = []
    for n in range(30):
        nomor = int(re.search(r'\d+', paras[hs[n]]).group())
        assert nomor == n + 1, nomor
        if nomor in skip:
            continue
        title = toc[n]
        m = re.match(r'^CERITA \d+: (.+)$', paras[hs[n]].strip())
        if m:                                              # tajuk dalam baris sama (CERITA N: TAJUK)
            assert m.group(1).strip().lower() == title.lower(), f'tajuk {nomor} tak padan'
            mula = hs[n] + 1
        else:                                              # tajuk di baris seterusnya
            assert paras[hs[n] + 1].strip().lower() == title.lower(), f'tajuk {nomor} tak padan'
            mula = hs[n] + 2
        P = [t for t in paras[mula:hs[n + 1]] if t.strip()]
        assert 6 <= len(P) <= 14, f'Cerita {nomor}: {len(P)} perenggan'
        tema = LALAI[a.tema]
        for nm, r in TEMA[a.tema]:
            if re.search(r, title, re.I):
                tema = nm; break
        items.append(dict(id=a.mula + len(items), siri=a.siri, no=len(items) + 1, tajuk=title,
                          tema=tema, hook=P[0], body=P[1:]))
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    if a.fail:
        open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    else:
        print(blok)
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
