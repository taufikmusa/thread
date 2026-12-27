#!/usr/bin/env python3
"""Dua docx (skrip siri bersambung + prompt imej) -> data/<siri>.js untuk tab Series (tiada dependency).

Guna:  python3 -I tools/series_ke_data.py "Skrip.docx" "Prompt.docx" --siri Series-01 --mula 22001 --fail data/Series-01.js
Skrip: `Babak N: ...` (jadi tema), `Episod NN: Tajuk`, perenggan `Anggaran: .. | Ilmu: ..\\nVisual/Audio: ..`, `Skrip:\\n<hook>` (label pilihan), perenggan.
Berhenti di `Nota Pengeluaran`. Prompt disimpan utuh dalam `prompt` (butang Image); nota visual/audio dalam `nota`.
"""
import argparse, importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dk', os.path.join(here, 'docx_ke_data.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)
lurus = lambda t: re.sub('[“”]', '"', re.sub('[‘’]', "'", t))


def episod(path):
    out, babak, kini = {}, '', None
    for t in (t.strip() for t, _ in dk.baca(path, garis_baru=True)):
        if t.startswith('Nota Pengeluaran'):
            break
        m = re.match(r'^(?i:Babak) \d+: (.+?)(?: \(Episod .*\))?$', t)
        if m:
            babak, kini = m.group(1).title() if m.group(1).isupper() else m.group(1), None
            continue
        m = re.match(r'^(?i:Episod) (\d+): (.+)$', t)
        if m:                                       # isi kandungan ditindih oleh tajuk sebenar (muncul kemudian)
            kini = []; out[int(m.group(1))] = (m.group(2), babak, kini)
        elif t.strip('─') and kini is not None:
            kini.append(t)
    assert sorted(out) == list(range(1, len(out) + 1)), sorted(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('skrip'); ap.add_argument('prompt'); ap.add_argument('--siri', required=True)
    ap.add_argument('--mula', type=int, required=True); ap.add_argument('--fail', required=True)
    a = ap.parse_args()
    S, R = episod(a.skrip), episod(a.prompt)
    assert sorted(S) == sorted(R), (len(S), len(R))
    items = []; ada = set()   # nama imej setakat episod ini (prompt boleh rujuk episod terdahulu)
    for n in sorted(S):
        tajuk, babak, isi = S[n]; tp, _, pr = R[n]
        bersih = lambda x: re.sub(r' \(\d{4}\)', '', lurus(x))   # tajuk prompt kadang ada tahun tambahan
        if tajuk.isupper() and tp.upper().startswith(tajuk): tajuk = tp   # skrip tajuk huruf besar: guna ejaan prompt
        assert bersih(tajuk) == bersih(tp), f'{n}: {tajuk!r} != {tp!r}'
        m = re.match(r'^Anggaran(?: masa)?: (.+?)\s*\|\s*((?:Ilmu|Nada): .+)\nVisual(?:/Audio)?: (.+)$', isi[0])
        assert m and babak, f'{n}: {isi[:2]}'
        P = [re.sub(r'^Skrip:\s*', '', isi[1])] + [x for x in isi[2:] if not re.fullmatch(r'Sambung di Episod .+', x)]   # disebut dalam video, bukan skrip
        nama = [x.group(1) for x in (re.match(r'^((?:[a-z0-9]+-)?[a-z]+\d\d-\d\d-[a-z0-9-]+): \S', y) for y in pr) if x]
        assert len(pr) == 21 and [re.match(r'(?:[a-z0-9]+-)?[a-z]+(\d\d-\d\d)', x).group(1) for x in nama] == [f'{n:02d}-{k:02d}' for k in range(1, 19)], f'{n}: prompt {len(pr)} {nama}'
        assert pr[0].startswith('Generate 18') and pr[1].startswith('STYLE') and pr[2].startswith('RULES'), n
        ada |= set(nama)
        for r in re.findall(r'Use image ((?:[a-z0-9]+-)?[a-z]+\d\d-\d\d[a-z0-9-]*)', ' '.join(pr)):
            assert r in ada, f'{n}: rujukan {r}'
            if r not in nama:
                print(f'nota: Episod {n} guna imej episod lain: {r}', file=sys.stderr)
        items.append(dict(id=a.mula + n - 1, siri=a.siri, no=n, tajuk=tajuk, tema=babak, subtema=f'{m.group(1)} · {m.group(2)}',
                          nota=m.group(3), hook=P[0], body=P[1:], prompt='\n\n'.join(pr)))
    blok = ',\n'.join(json.dumps(it, ensure_ascii=False) for it in items)
    open(a.fail, 'w', encoding='utf8').write(f'(window.STORIES=window.STORIES||[]).push(\n{blok}\n);\n')
    print(len(items), 'episod', file=sys.stderr)


if __name__ == '__main__':
    main()
