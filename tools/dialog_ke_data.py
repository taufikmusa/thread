#!/usr/bin/env python3
"""Docx dialog TTS (Google AI Studio) -> data/Dialog-NN.js untuk tab Dialog (tiada dependency).

Guna:  python3 -I tools/dialog_ke_data.py "Siri.docx" --siri Dialog-01 --mula 30001 --fail data/Dialog-01.js
Docx: senarai watak (`Speaker 1 (Zack): ... Cadangan suara AI Studio: Fenrir atau Puck.`), `Babak N: ...` (jadi tema), `Episod NN: Tajuk`,
`Anggaran masa: .. | [Suara Diperlukan: .. |] Ilmu: .. [| Visual/Audio: ..]`, jadual Speaker / Gaya / Teks Dialog. Berhenti di `Nota Pengeluaran`.
Setiap giliran disimpan dalam `dialog` sebagai [watak, gaya, teks]. Tandatangan lisan 'Saya Taufik, Public Gold Dealer, P G ...' dibuang.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)
TANDA = re.compile(r'\s*Saya Taufik, Public Gold Dealer, P G [a-z ]+\.$')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail', required=True)
    a = ap.parse_args()
    suara, eps, babak, kini = {}, [], '', None
    for t in (t.strip() for t, _ in dk.baca(a.docx, garis_baru=True)):
        if t.startswith('Nota Pengeluaran'):
            break
        m = re.match(r'^(.{2,30}?): .*Cadangan suara AI Studio: (.+?)\.?$', t)
        if m and not eps:
            suara[m.group(1)] = m.group(2); continue
        m = re.match(r'^Babak \d+: (.+)$', t)
        if m:
            babak, kini = m.group(1), None; continue
        m = re.match(r'^Episod (\d+): (.+)$', t)
        if m:
            kini = []; eps.append((int(m.group(1)), m.group(2), babak, kini))
        elif t and kini is not None:
            kini.append(t)
    assert suara and [e[0] for e in eps] == list(range(1, len(eps) + 1)), (suara, [e[0] for e in eps])
    items = []
    for n, tajuk, tema, isi in eps:
        info = dict(x.split(': ', 1) for x in isi[0].split(' | '))
        assert {'Anggaran masa', 'Ilmu'} <= set(info) <= {'Anggaran masa', 'Ilmu', 'Suara Diperlukan', 'Visual/Audio'}, (n, info)
        assert [x.split(' ')[0] for x in isi[1:4]] == ['Speaker', 'Gaya', 'Teks'] and len(isi[4:]) % 3 == 0 and tema, (n, isi[:5])
        dialog = [isi[i:i + 3] for i in range(4, len(isi), 3)]
        for g in dialog:
            g[0] = next((w for w in suara if w.endswith(f'({g[0]})')), g[0])   # jadual kadang guna nama pendek
            assert g[0] in suara and '<' not in g[1], (n, g)
            g[2], k = TANDA.subn('', g[2])
            if k:
                print(f'nota: tandatangan lisan dibuang, Episod {n}', file=sys.stderr)
        watak = [w for w in suara if any(g[0] == w for g in dialog)]
        nota = (['Visual/Audio: ' + info['Visual/Audio']] if 'Visual/Audio' in info else []) + \
               ['Cadangan suara AI Studio: ' + '; '.join(f'{w} = {suara[w]}' for w in watak)]
        sub = [info['Anggaran masa'], f'{len(watak)} watak', 'Ilmu: ' + info['Ilmu'].rstrip('.')]
        items.append(dict(id=a.mula + n - 1, siri=a.siri, no=n, tajuk=tajuk, tema=tema, subtema=' · '.join(sub),
                          nota='\n'.join(nota), hook='', body=[], dialog=dialog))
    open(a.fail, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + '\n);\n')
    print(len(items), 'episod,', sum(len(i['dialog']) for i in items), 'dialog', file=sys.stderr)


if __name__ == '__main__':
    main()
