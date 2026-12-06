#!/usr/bin/env python3
"""docx 'Cerita Misteri Harian & Fakta Menarik' (tajuk KENAPA ...) -> data/<siri>.js (tiada dependency).

Guna:  python3 -I tools/kenapa_ke_data.py "set1.docx" --siri Kenapa-01 --mula 5001 --tema tema.json --fail data/Kenapa-01.js
Struktur: senarai isi kandungan (30 baris `N. TAJUK<nombor halaman>`) -> 30 cerita, setiap satu bermula `N. TAJUK`
(tanpa nombor halaman) diikuti perenggan; perenggan pertama ialah soalan pembuka (hook). Tiada sumber/pautan.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)
dk.ACRONIM |= {'MRT', 'LRT', 'USB', 'LED', 'QR', 'ATM', 'UV', 'TV', 'WC', 'PC', 'SMS', 'CCTV', 'LCD', 'BMI', 'IC', 'AC', 'GPS',
               'DNA', 'RM', 'WIFI', 'KLIA', 'KTM', 'OK', 'AI', 'SPF', 'PIN', 'CPU', 'GST', 'SST', 'SIM', 'UHT', 'ATM', 'EV', 'F1'}


NYATA = {'cincin', 'tonton', 'marmar', 'ternganga'}                 # perkataan sebenar yang nampak seperti ulangan
KHAS = {'belibelah': 'beli-belah'}
SUFIKS = {'kan', 'nya', 'gan', 'lah', 'kah', 'tah', 'ing', 'ung', 'ang'}


def betul_ulang(t, ubah):
    """Docx set GAP hilang tanda sempang pada kata ganda (tibatiba, kanakkanak, bertahuntahun). Pulihkan."""
    def fx(m):
        w = m.group(0); lw = w.lower()
        if lw in NYATA or re.search(r'(.)\1{3,}', lw):           # perkataan sebenar atau bunyi (biiip, shhh)
            return w
        if lw in KHAS:
            r = KHAS[lw]
        else:
            r = None
            for k in range(3, len(lw) - 2):
                a, b = lw[:k], lw[k:]
                if len(b) >= 3 and b not in SUFIKS and (a == b or a.endswith(b) or (len(a) >= 4 and (b.startswith(a) or b.endswith(a)))):
                    r = a + '-' + b
                    break
            if r is None:
                return w
        r = r.upper() if w.isupper() else (r[0].upper() + r[1:] if w[0].isupper() else r)
        ubah[lw] = r
        return r
    return re.sub(r"(?<![\w-])[A-Za-z]{6,22}(?![\w-])", fx, t)


def huruf_besar(t):
    return t.rstrip('?!.').upper() == t.rstrip('?!.')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--tema'); ap.add_argument('--fail')
    ap.add_argument('--bil', type=int, default=30); ap.add_argument('--jadual', action='store_true')
    ap.add_argument('--buang', action='append', default=[], help='awalan teks yang dibuang dari permulaan perenggan (boleh berulang), contoh "Pengajaran Simpanan Emas:"')
    ap.add_argument('--betulkan-ulang', action='store_true', help='pulihkan tanda sempang kata ganda yang hilang (set GAP)')
    ap.add_argument('--langkau', default='', help='nombor cerita (dalam docx) yang dilangkau, dipisah koma')
    a = ap.parse_args()
    tema = json.load(open(a.tema, encoding='utf8')) if a.tema else {}
    paras = dk.baca(a.docx, garis_baru=True)
    for awalan in a.buang:
        paras = [(re.sub('^' + re.escape(awalan) + r'\s*', '', t), l) for t, l in paras]
    ubah = {}
    if a.betulkan_ulang:
        paras = [(betul_ulang(t, ubah), l) for t, l in paras]
    toc = {}
    for i, (t, _) in enumerate(paras):
        m = re.match(r'^(\d{1,2})\.\s+(.+?[?!.]?)(\d{1,3})$', t)       # baris isi kandungan: tajuk + nombor halaman
        if m and huruf_besar(m.group(2)):
            toc[int(m.group(1))] = (i, m.group(2).strip())
    assert len(toc) == a.bil, f'isi kandungan {len(toc)}'
    fin = max(i for i, _ in toc.values())
    hs = []
    for i in range(fin + 1, len(paras)):
        m = re.match(r'^(\d{1,2})\.\s+(.+)$', paras[i][0])
        if m and int(m.group(1)) == len(hs) + 1 and huruf_besar(m.group(2)):
            hs.append(i)
    assert len(hs) == a.bil, f'tajuk cerita {len(hs)}'
    items = []
    for n, i in enumerate(hs):
        end = hs[n + 1] if n + 1 < len(hs) else len(paras)
        body = [t for t, _ in paras[i + 1:end] if t.strip()]
        title = re.match(r'^\d{1,2}\.\s+(.+)$', paras[i][0]).group(1).strip()
        assert title == toc[n + 1][1], f'Cerita {n+1}: tajuk tidak padan dengan isi kandungan'
        assert len(body) >= 12, f'Cerita {n+1}: teks terlalu pendek ({len(body)})'
        hook = body.pop(0)
        judul = re.sub(r'\bRm(\d)', r'RM\1', dk.tc(title)).replace('\u201cOk\u201d', '\u201cOK\u201d')
        it = dict(id=a.mula + n, siri=a.siri, no=n + 1, tajuk=judul, tema=tema.get(str(n + 1), ''), hook=hook, body=body)
        if str(n + 1) in {x.strip() for x in a.langkau.split(',')}:
            continue
        items.append({k: v for k, v in it.items() if v != ''})
    if a.jadual:
        for it in items:
            print(it['no'], '|', it['tajuk'][:100], '|', len(it['body']), file=sys.stderr)
    if ubah:
        print('kata ganda dipulihkan:', dict(sorted(ubah.items())), file=sys.stderr)
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    if a.fail:
        open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    else:
        print(blok)


if __name__ == '__main__':
    main()
