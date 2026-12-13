#!/usr/bin/env python3
"""Pembersihan data/*.js (idempotent; jalankan semula selepas jana set baharu):
  - buang simbol em dash (U+2014), diganti koma
  - tukar '999.9' kepada '999'

Em dash diganti dengan koma, dan tanda baca bersebelahan dibersihkan:
  'RM100)—supaya'  -> 'RM100), supaya'     'Abu Bakar RA — Detik Cemas' -> 'Abu Bakar RA, Detik Cemas'
En dash (U+2013) dikekalkan, kerana ia dipakai untuk julat (2007–2015).

Guna:  python3 -I tools/buang_emdash.py [--cuba]      (--cuba = hanya laporan, tiada tulis)
"""
import glob, json, os, re, sys

LANG = {'link'}          # medan yang tidak disentuh


def betul(s):
    s = re.sub(r'(?<![\d.,])999\.9(?!\d)', '999', s)      # keutamaan Taufik: emas '999', bukan '999.9'
    if '—' not in s:
        return s
    s = re.sub(r'\s*—+\s*', ', ', s)
    s = re.sub(r'([.!?:;])\s*,\s', r'\1 ', s)           # '. , ' -> '. '
    s = re.sub(r',\s*,', ',', s)
    s = re.sub(r',\s*([.!?])', r'\1', s)                # ', .' -> '.'
    s = re.sub(r'(?<=[(“"\[]),\s*', '', s)         # '(, ' -> '('
    s = re.sub(r',\s*(?=[)”"\]])', '', s)          # ', )' -> ')'
    s = re.sub(r'^,\s*', '', s)
    return re.sub(r',\s*$', '', s)


def proses(v, kunci=''):
    if isinstance(v, str):
        return v if kunci in LANG else betul(v)
    if isinstance(v, list):
        return [proses(i, kunci) for i in v]
    return v


def main():
    cuba = '--cuba' in sys.argv
    akar = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
    jumlah = fail_ubah = 0
    for fp in sorted(glob.glob(os.path.join(akar, '*.js'))):
        if fp.endswith(('index.js', 'adegan.js')):
            continue
        t = open(fp, encoding='utf8').read()
        its = json.loads('[' + t[t.index('push(') + 5:t.rindex(');')] + ']')
        n = 0
        for it in its:
            for k in list(it):
                baru = proses(it[k], k)
                if baru != it[k]:
                    n += 1
                    it[k] = baru
        if n and not cuba:
            open(fp, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in its) + '\n);\n')
        if n:
            fail_ubah += 1; jumlah += n
    print(f'{jumlah} medan dibersihkan dalam {fail_ubah} fail' + (' (cuba, tiada tulis)' if cuba else ''))


if __name__ == '__main__':
    main()
