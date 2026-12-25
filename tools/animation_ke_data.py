#!/usr/bin/env python3
"""Dua docx (skrip + prompt imej) -> data/<siri>.js untuk tab Animation (tiada dependency).

Guna:  python3 -I tools/animation_ke_data.py "Set.docx" "Set_Prompt.docx" --siri Animation-01 --mula 21001 --fail data/Animation-01.js
Struktur kedua-dua docx: `Skrip N: Tajuk` + perenggan. Tajuk mesti sepadan antara dua fail.
Prompt disimpan utuh dalam medan `prompt` (disalin oleh butang Image): arahan, STYLE, RULES, 18 baris imej.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)

IMEJ = re.compile(r'^(\d\d-\d\d-[a-z0-9-]+): \S')
TEMA = [
    ('Mitos & Salah Faham', r'mitos|skim|falsafah|menyesal jual'),
    ('Sejarah & Dunia', r'rom |mansa|bank pusat|harta karun|universal|mainan budak|dulu ada emas|dunia tengah kecoh|kesultanan|gold rush|midas|syiling logam'),
    ('Gaji, Belanja & Tabiat', r'gaji|tabiat|bonus|diskaun|belanja|duit raya|nampak kaya|kolej|kad kredit|impulsif|konsisten|simpanan kecil|bandingkan|satu gram sebulan|duit sendiri'),
    ('Inflasi & Nilai Duit', r'inflasi|harga kopi|harga rumah|duit kertas|mata wang|nilai mengecil|mengalih nilai|tunai|kos kahwin'),
]
LALAI = 'Kelebihan Emas'


def cerita(path):
    P = [t.strip() for t, _ in dk.baca(path, garis_baru=True)]
    out = {}
    for i, t in enumerate(P):                       # tajuk isi kandungan ditindih oleh tajuk sebenar (muncul kemudian)
        m = re.match(r'^Skrip (\d+): (.+)$', t)
        if m:
            isi = []
            for x in P[i + 1:]:
                if re.match(r'^Skrip \d+: ', x):
                    break
                if x:
                    isi.append(x)
            out[int(m.group(1))] = (m.group(2).strip(), isi)
    k = sorted(out)                                 # Set 1 = 1-30, Set 2 = 31-60 (nombor asal dikekalkan, sama dengan nama fail imej)
    assert len(k) == 30 and k == list(range(k[0], k[0] + 30)), k
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('skrip'); ap.add_argument('prompt'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail', required=True)
    a = ap.parse_args()
    S, R = cerita(a.skrip), cerita(a.prompt)
    lurus = lambda t: re.sub('[“”]', '"', re.sub('[‘’]', "'", t))
    assert sorted(S) == sorted(R), 'nombor skrip dan prompt tak sama'
    items = []
    for i, n in enumerate(sorted(S)):
        tajuk, isi = S[n]; tp, pr = R[n]
        assert lurus(tajuk) == lurus(tp), f'{n}: {tajuk!r} != {tp!r}'
        assert len(isi) == 5, f'{n}: {len(isi)} perenggan'
        nama = [m.group(1) for m in map(IMEJ.match, pr) if m]
        assert len(pr) == 21 and [x[:5] for x in nama] == [f'{n:02d}-{k:02d}' for k in range(1, 19)], f'{n}: prompt {len(pr)} {nama}'
        assert pr[0].startswith('Generate 18') and pr[1].startswith('STYLE') and pr[2].startswith('RULES'), n
        for x in pr[3:]:                            # rujukan imej mesti wujud
            for r in re.findall(r'Use image (\d\d-\d\d[a-z0-9-]*)', x):
                assert r in nama, f'{n}: rujukan {r}'
        tema = next((t for t, r in TEMA if re.search(r, tajuk, re.I)), LALAI)
        items.append(dict(id=a.mula + i, siri=a.siri, no=n, tajuk=tajuk, tema=tema,
                          hook=isi[0], body=isi[1:], prompt='\n\n'.join(pr)))
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
