#!/usr/bin/env python3
"""Buang tandatangan 'Taufik Musa' / 'Taufik | Dealer Public Gold', link pg2u.my dan #HappyLoop daripada skrip (untuk versi audio) dalam data/*.js.

Guna:  python3 -I tools/buang_tandatangan.py [--tulis]     (tanpa --tulis = kering, hanya laporan)
Peraturan: perenggan 'Taufik Musa' / 'Taufik | Dealer Public Gold' dibuang; baris '\\nTaufik Musa(\\nDealer Public Gold)' di hujung
perenggan dibuang, ayat sebelumnya ('Moga perkongsian ... bermanfaat.') dikekalkan. Perenggan yang hanya link pg2u.my atau
'#HappyLoop' dan ayat 'Klik ikon WhatsApp di website tersebut ...' dibuang; ':' di hujung ayat sebelum link jadi '.' supaya tak tergantung.
"""
import glob, json, os, re, sys

TULIS = '--tulis' in sys.argv
SIG = re.compile(r'(\n|^)Taufik Musa(\nDealer Public Gold)?\s*$')
SAMA = {'Taufik Musa', 'Taufik | Dealer Public Gold', '#HappyLoop',
        'Klik ikon WhatsApp di website tersebut jika nak saya bantu terangkan dan guide secara personal.'}
LINK = re.compile(r'(https?://)?(www\.)?pg2u\.my\S*')


def bersih(ps):
    out, n = [], 0
    for p in ps:
        if LINK.fullmatch(p.strip()):
            if out:
                out[-1] = re.sub(r':\s*$', '.', out[-1])
            n += 1; continue
        if p.strip() in SAMA or re.fullmatch(r'Taufik \| Public Gold Dealer \| PG\d+', p.strip()):
            n += 1; continue
        q = SIG.sub('', p)
        if q != p:
            n += 1; p = q
        out.append(p)
    return out, n


tot = fail = 0
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), '..', 'data', '*.js'))):
    if f.endswith(('index.js', 'adegan.js')):
        continue
    s = open(f, encoding='utf8').read()
    a = s.index('push(\n') + 6
    b = s.rindex('\n);')
    items = json.loads('[' + s[a:b] + ']')
    assert ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) == s[a:b], f'format {f}'
    n = 0
    for it in items:
        ps, k = bersih(it['body'])
        if k:
            assert ps, it['id']
            it['body'] = ps; n += k
    if n:
        tot += n; fail += 1
        if TULIS:
            open(f, 'w', encoding='utf8').write(s[:a] + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + s[b:])
print(('ditulis' if TULIS else 'kering'), tot, 'perenggan (tandatangan/link/tagar/WhatsApp) dibuang dalam', fail, 'fail')
