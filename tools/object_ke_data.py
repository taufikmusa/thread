#!/usr/bin/env python3
"""Docx skrip barang bercakap (animasi 3D) -> data/Object-NN.js untuk tab Object (tiada prompt imej, tiada dependency).

Guna:  python3 -I tools/object_ke_data.py "Skrip.docx" --siri Object-01 --mula 40001 --fail data/Object-01.js
Docx: `Babak N: ...` (jadi tema), `EPNN: Tajuk`, `Anggaran masa: .. | Watak: .. | Ilmu Emas Teras: ..`, `Visual / Audio cue: ..`, perenggan skrip,
`(Cliffhanger: .. Bersambung ke EPNN.)` (arahan visual: masuk `nota`, bukan skrip; 'Bersambung ke EPNN.' dibuang). Berhenti di `Nota Pengeluaran`.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('docx'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail', required=True)
    a = ap.parse_args()
    eps, babak, kini = [], '', None
    for t in (t.strip() for t, _ in dk.baca(a.docx, garis_baru=True)):
        if t.startswith('Nota Pengeluaran'):
            break
        m = re.match(r'^Babak \d+: (.+)$', t)
        if m:
            babak, kini = m.group(1), None; continue
        m = re.match(r'^EP(\d+): (.+)$', t)
        if m:
            kini = []; eps.append((int(m.group(1)), m.group(2), babak, kini))
        elif t and kini is not None:
            kini.append(t)
    assert eps and [e[0] for e in eps] == list(range(1, len(eps) + 1)), [e[0] for e in eps]
    items = []
    for n, tajuk, tema, isi in eps:
        m = re.match(r'^Anggaran masa: (.+?) \| Watak: (.+?) \| Ilmu Emas Teras: (.+)$', isi[0])
        v = re.match(r'^Visual / Audio cue: (.+)$', isi[1])
        assert m and v and tema, (n, isi[:2])
        P, nota = [], ['Watak: ' + m.group(2), 'Visual / Audio: ' + v.group(1)]
        for x in isi[2:]:
            c = re.match(r'^\(Cliffhanger: (.+?)\s*(?:Bersambung ke EP\d+\.?)?\)$', x)
            if c:
                nota.append('Cliffhanger: ' + c.group(1))
            else:
                assert 'Bersambung ke' not in x and not x.startswith('('), (n, x)
                P.append(x)
        if len(nota) != 3:
            print(f'nota: Episod {n} ada {len(nota) - 2} cliffhanger', file=sys.stderr)
        items.append(dict(id=a.mula + n - 1, siri=a.siri, no=n, tajuk=tajuk, tema=tema, subtema=f'{m.group(1)} · Ilmu: {m.group(3).rstrip(".")}',
                          nota='\n'.join(nota), hook=P[0], body=P[1:]))
    open(a.fail, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in items) + '\n);\n')
    print(len(items), 'episod', file=sys.stderr)


if __name__ == '__main__':
    main()
