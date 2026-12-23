#!/usr/bin/env python3
"""docx 'Koleksi Perkongsian Santai & Refleksi Teknologi' (tab Tahu Tak) -> data/<siri>.js (tiada dependency).

Guna:  python3 -I tools/tahu_ke_data.py "set_01.docx" --siri TahuTak-01 --mula 20001 --fail data/TahuTak-01.js
Struktur: isi kandungan (30 baris `NN. TAJUK HURUF BESAR`), kemudian `CERITA NN / 30` + tajuk huruf besar + perenggan,
perenggan terakhir `Taufik Musa` (dikekalkan dalam body). Perenggan pertama = hook.
Tajuk huruf besar dalam docx ditukar ke huruf biasa (huruf besar pada nama/singkatan dipulihkan dari isi docx).
"""
import argparse, collections, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)

TEMA = [
    ('Wang, Bank & Pembayaran', r'\batm\b|paywave|akaun|transfer|bank|duit|rm\d|\bkad\b|resit'),
    ('Telefon, Bateri & Gajet', r'telefon|bateri|skrin|airplane mode|notifikasi|charger|pengecas|shutter|kamera|do not disturb'),
    ('Jalan, Kenderaan & Pengangkutan', r'lampu isyarat|kereta|kapal|pesawat|airplanes|jalan|stesen|lif|kunci pusing'),
    ('Komputer & Internet', r'komputer|keyboard|password|browser|google|emel|cache|pendrive|ctrl|internet|halaman|wifi|wi-fi|loading|save|search|verified|blue tick|emoji|update|kemas kini|aplikasi|whatsapp|media sosial|review|netflix|log out|incognito|download|tab'),
]

NAMA = {'malaysia': 'Malaysia', 'netflix': 'Netflix', 'google': 'Google', 'ctrl': 'Ctrl', 'aa': 'AA', 'aaa': 'AAA',
        'bic': 'BIC', 'i': 'I', 'pin': 'PIN', 'atm': 'ATM', 'rm250': 'RM250', 'fomo': 'FOMO', 'cc': 'CC', 'bcc': 'BCC'}


def kes_tajuk(t, peta, isi):
    def f(m):
        w = m.group(0); k = w.lower()
        return NAMA.get(k) or peta.get(k, k)
    kata = r"[A-Za-zÀ-ÿ]+(?:[-'’][A-Za-z]+)*"
    def tanda(m):                                           # frasa dalam ‘...’ guna bentuk dalam isi docx kalau ada
        h = re.search(re.escape(m.group(0)), isi, re.I)
        return h.group(0) if h else re.sub(kata, f, m.group(0))
    bahagian = re.split(r"(‘[^’]+’)", t.strip())
    s = ''.join(tanda(re.match(r'.*', b, re.S)) if b.startswith('‘') else re.sub(kata, f, b) for b in bahagian)
    s = s.replace('Ctrl + z', 'Ctrl + Z')
    return s[0].upper() + s[1:]


def bina_peta(paras):
    """peta huruf kecil -> bentuk singkatan / CamelCase dari isi cerita (WhatsApp, PayWave, ATM ...)."""
    c = collections.defaultdict(collections.Counter)
    for t in paras:
        if t == t.upper():
            continue
        for m in re.finditer(r"[A-Za-zÀ-ÿ]+(?:[-'’][A-Za-z]+)*", t):
            w = m.group(0)
            if len(w) < 2 or w[1:] == w[1:].lower():
                continue
            c[w.lower()][w] += 1
    return {k: v.most_common(1)[0][0] for k, v in c.items()}


def tema_dari(t):
    for n, r in TEMA:
        if re.search(r, t, re.I):
            return n
    return 'Kehidupan & Minda'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail')
    ap.add_argument('--langkau', default='')
    a = ap.parse_args()
    skip = {int(x) for x in a.langkau.split(',') if x.strip()}
    paras = [t for t, _ in dk.baca(a.docx, garis_baru=True)]
    hs = [i for i, t in enumerate(paras) if re.match(r'^CERITA \d+ / 30$', t.strip())]
    assert len(hs) == 30, f'cerita {len(hs)}'
    peta = bina_peta(paras)
    isi = '\n'.join(t for t in paras if t != t.upper())
    hs.append(len(paras))
    items = []
    for n in range(30):
        nomor = int(re.search(r'\d+', paras[hs[n]]).group())
        assert nomor == n + 1
        if nomor in skip:
            continue
        judul = paras[hs[n] + 1].strip()
        P = [t for t in paras[hs[n] + 2:hs[n + 1]] if t.strip()]
        assert P[-1].strip() == 'Taufik Musa', f'cerita {nomor} tiada tandatangan'
        assert 4 <= len(P) <= 22, f'Cerita {nomor}: {len(P)} perenggan'
        title = kes_tajuk(judul, peta, isi)
        items.append(dict(id=a.mula + len(items), siri=a.siri, no=len(items) + 1, tajuk=title,
                          tema=tema_dari(judul), hook=P[0], body=P[1:]))
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    if a.fail:
        open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    else:
        print(blok)
    print(len(items), 'cerita', file=sys.stderr)


if __name__ == '__main__':
    main()
