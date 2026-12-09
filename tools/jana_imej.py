#!/usr/bin/env python3
"""Jana medan `images` untuk setiap skrip dalam data/*.js (statik, tiada panggilan AI).

  images = {bg:[{id,name,prompt}], props:[{id,name,prompt,star}]}

Peraturan (ikut arahan Taufik):
  - LATAR 12-16, ikut aliran cerita: hook -> situasi -> masalah -> "tapi ada satu perkara lebih menarik" -> emas/kewangan -> penutup.
  - Skrip yang sebut emas/GAP/Public Gold: penutup wajib ada latar emas (bilik kebal, kedai emas moden, rumah selesa).
  - OBJEK 4-8, bintang pada objek utama; objek yang 'bertukar' emas + jongkong emas untuk skrip emas.
  - DILARANG: orang/muka, teks/logo/jenama, watak berhak cipta, haiwan dalam LATAR, em dash.

Guna:  python3 -I tools/jana_imej.py [--cuba] [--fail data/Kenapa-01.js]   (idempotent; ganti `images` sedia ada)
"""
import glob, json, os, re, sys, zlib

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import leksikon_imej as LX                      # noqa: E402

EMAS_RE = re.compile(r'\bemas\b|\bgap\b|public gold|jongkong|\bdinar\b', re.I)
PIVOT_RE = re.compile(r'tapi ada satu|ada satu perkara|yang lebih menarik|lebih menarik lagi|menariknya', re.I)
BAR = 'A large shiny 1 kilogram gold bar standing upright, plain surface with only "999.9" stamped, no logo.'

LARANG = re.compile(r'\b(people|person|man|men|woman|women|boy|girl|child|children|baby|face|faces|human|crowd|worker|driver|customer|student|doctor|prophet|king)\b|—', re.I)
HAIWAN_LATAR = re.compile(r'\b(cat|cats|dog|dogs|bird|birds|crow|seal|camel|horse|fish|bee|frog|mouse)\b', re.I)
JENAMA = re.compile(r'\b(pyrex|ikea|netflix|google|apple inc|coca|pepsi|nike|adidas|tesla|toyota|honda|proton|perodua|petronas|shell|mcdonald|starbucks|facebook|instagram|whatsapp|tiktok|threads)\b', re.I)

LUAR = {
    0: ['soft early morning light', 'pale golden sunrise light'],
    1: ['clear bright daylight', 'hazy bright sky'],
    2: ['overcast flat grey light', 'late afternoon golden light', 'fresh wet surfaces just after rain'],
    3: ['dusk with a deep blue sky', 'night with warm street lights'],
    4: ['dawn with warm hopeful light'],
}
DALAM = {
    0: ['soft daylight from a window', 'bright natural window light'],
    1: ['warm lamp light', 'soft window light'],
    2: ['dim moody light', 'warm lamp light'],
    3: ['warm evening lamp light', 'soft calm light'],
    4: ['warm soft light'],
}
TETAP_F = {'hujan', 'payung', 'langit'}
SIRAH_OK = {'kurma', 'unta', 'gurun', 'makkah', 'madinah', 'al_quran', 'sedekah', 'perigi', 'lentera', 'khemah', 'pasar_lama', 'bukit_uhud', 'bendera', 'masjid', 'tanah', 'bulan', 'pokok', 'wang', 'lampu', 'langit', 'anjing', 'kuda', 'burung', 'ular', 'serangga', 'tikus', 'ikan'}
NOISY = {'lampu', 'mata', 'telinga', 'otak', 'pejabat', 'tanah', 'jalan', 'bateri', 'kedai', 'gigi', 'perut', 'plastik', 'kulit', 'doktor', 'meja', 'pintu'}
LIT_TETAP = re.compile(r'lamp|daylight|window light|morning light|overhead light|spotlight|\bdim\b|night|dusk|dawn|sunrise|sunset|golden hour|storm|lantern|stars|glow|lit ', re.I)
PROP_SIRAH = [('kurma', 'brown', 'date palm tree'), ('unta', 'brown', 'camel'), ('sejadah', 'green', 'rolled prayer mat'),
              ('pelita', 'glowing', 'oil lantern'), ('timba', 'wooden', 'water bucket with a rope'), ('bakul', 'brown', 'woven basket'), ('uncang', 'brown', 'small cloth pouch')]
TIDAK_TRANSFORM = {'wang', 'kebal', 'bank', 'jam'}
WARNA_KUCING = [('oren', 'orange tabby'), ('hitam', 'black'), ('putih', 'white'), ('belang', 'tabby'), ('kelabu', 'grey'), ('tiga warna', 'calico'), ('perang', 'brown'), ('krim', 'cream')]

TEMA_LATAR = {                                   # tema -> kolam latar tambahan (slug, ayat, jenis)
    'kewangan': [('dompet_kosong', 'A wooden table with an empty wallet and a few loose coins', 'i'), ('meja_bil', 'A dim desk with a pile of unopened envelopes and a small desk lamp', 'i')],
    'gaji': [('dompet_kosong', 'A wooden table with an empty wallet and a few loose coins', 'i'), ('meja_bil', 'A dim desk with a pile of unopened envelopes and a small desk lamp', 'i')],
    'badan': [('bilik_lampu', 'A bedroom with an unmade bed and a warm bedside lamp', 'i'), ('bilik_air', 'A clean tiled bathroom with a basin and a mirror', 'i')],
    'kucing': [('stesen_sunyi', 'A quiet small-town train station platform with a wooden bench and a lamp post', 'o'), ('rak_kedai', 'A supermarket aisle with full shelves, empty and brightly lit', 'i')],
    'sains': [('langit_luas', 'A wide open sky with soft clouds and sunlight above the city', 'f'), ('makmal_kosong', 'An empty science classroom with glass beakers on a clean bench', 'i')],
    'pejabat': [('pejabat_kosong', 'An empty open-plan office with rows of desks and a city view through glass windows', 'i')],
}


def seed(a):
    return zlib.crc32(('%s-%s' % (a['siri'], a['no'])).encode())


def an(w):
    return 'An' if w[:1].lower() in 'aeiou' else 'A'


def sebut_prop(color, noun):
    if noun.startswith('pair of '):
        return 'A pair of %s%s, seen from the front.' % ((color + ' ') if color else '', noun[8:])
    return 'A single %s%s, seen from the front.' % ((color + ' ') if color else '', noun)


def emas_prop(noun, haiwan):
    n = re.split(r' with | showing | of steaming ', noun)[0]
    if n.startswith('pair of '):
        return 'A pair of %s made entirely of shiny polished gold, luxurious, glowing reflections, seen from the front.' % n[8:]
    if haiwan:
        return 'A solid gold statue of a %s, shiny polished gold, luxurious, glowing reflections, seen from the front.' % n
    return '%s %s made entirely of shiny polished gold, luxurious, glowing reflections, seen from the front.' % (an(n), n)


def fasa(t):
    return 0 if t < 0.2 else 1 if t < 0.45 else 2 if t < 0.8 else 3


SEED = [0]


def hias(scene, jenis, slug, t, idx, mood):
    if slug in TETAP_F or LIT_TETAP.search(scene):
        jenis = 'f'
    if jenis == 'f':
        s = scene
    else:
        pool = (LUAR if jenis == 'o' else DALAM)[fasa(t)]
        s = '%s, %s' % (scene, pool[(idx + SEED[0]) % len(pool)])
    s = s.rstrip('.') + '.'
    if mood and 'mood' not in scene:
        s += ' ' + mood
    return s


def jana(a):
    paras = [a['hook']] + a['body']
    n = len(paras)
    teks = [p.lower() for p in paras]
    penuh = ' '.join(teks)
    tajuk = (a['tajuk'] + ' ' + a.get('lokasi', '') + ' ' + a.get('subtema', '')).lower()
    sirah = a['siri'].startswith('Sirah')
    sd = seed(a)
    SEED[0] = sd
    emas = bool(EMAS_RE.search(penuh))

    # ---- anggaran struktur ----
    piv = next((i for i, p in enumerate(teks) if i >= 3 and PIVOT_RE.search(p)), None)
    if piv is None:
        piv = max(3, int(n * 0.62))
    K = 12 + min(4, max(0, (n - 16) // 8))
    G = 0
    if emas:
        G = 3 if K <= 13 else 4 if K <= 15 else 5
    C = 0 if emas else (2 if K <= 13 else 3)
    H, P = 2, 1
    M = K - H - P - G - C

    entri = [e for e in LX.L if (not sirah or e[0] in SIRAH_OK)]

    def skor(txt, slugs=None):
        out = []
        for e in entri:
            if e[3] is None or e[0] in (slugs or ()):
                continue
            c = len(re.findall(e[1], txt))
            if c >= (3 if e[0] in NOISY else 1):
                out.append((c, e))
        out.sort(key=lambda x: -x[0])
        return out

    terpakai = set()
    bg = []                                      # (slug, scene, jenis, fasa_nama)

    def tambah(slug, scene, jenis, fas):
        base = slug; k = 2
        while slug in terpakai:
            slug = '%s_%d' % (base, k); k += 1
        terpakai.add(slug)
        bg.append((slug, scene, jenis, fas))

    def sandaran(fas, tema_pool=True):
        pool = []
        if sirah:
            pool += LX.SIRAH
        t = (a.get('tema') or '').lower()
        if tema_pool:
            for kunci, lst in TEMA_LATAR.items():
                if kunci in t or (kunci == 'kucing' and a['siri'].startswith('Kucing')):
                    pool += lst
        if not sirah:
            pool += LX.UMUM
        if pool:
            r0 = (sd + len(bg) * 7) % len(pool)
            pool = pool[r0:] + pool[:r0]
        for slug, scene, jenis in pool:
            if slug not in terpakai and not any(b[1] == scene for b in bg):
                tambah(slug, scene, jenis, fas)
                return
        tambah('latar_%d' % len(bg), 'A calm neutral interior with plain walls and soft light', 'i', fas)

    def pilih(txt, fas, minimum=1):
        for c, e in skor(txt):
            if c < minimum:
                break
            if e[0] not in terpakai and not any(b[1] == e[3] for b in bg):
                tambah(e[0], e[3], e[4], fas)
                return True
        return False

    # ---- 1. hook (2) ----
    hook_txt = tajuk + ' ' + tajuk + ' ' + ' '.join(teks[:2])
    if not pilih(hook_txt, 'hook'):
        sandaran('hook')
    if not pilih(' '.join(teks[:4]), 'hook', 2):
        sandaran('hook')

    # ---- 2. tengah (M) ikut tetingkap perenggan ----
    lo, hi = 2, max(3, piv)
    span = max(M, hi - lo)
    for w in range(M):
        a0 = lo + (hi - lo) * w // M
        a1 = max(a0 + 1, lo + (hi - lo) * (w + 1) // M)
        txt = ' '.join(teks[a0:a1])
        if not pilih(txt, 'mid', 2):
            sandaran('mid')

    # ---- 3. pivot ----
    reno = LX.SIRAH if sirah else LX.RENUNGAN
    def ambil(pool, mula):
        for k in range(len(pool)):
            c = pool[(mula + k) % len(pool)]
            if c[0] not in terpakai and not any(b[1] == c[1] for b in bg):
                return c
        return pool[mula % len(pool)]

    r = ambil(reno, sd)
    tambah(r[0], r[1], r[2], 'pivot')

    # ---- 4. penutup ----
    if emas:
        urut = {3: [1, 2, 3], 4: [0, 1, 2, 3], 5: [0, 1, 2, 3, 4]}[G]
        for i in urut:
            s, sc, j = LX.EMAS[i]
            tambah(s, sc, j, 'emas')
    else:
        pool = LX.SIRAH[:] if sirah else LX.PENUTUP[:]
        for i in range(C):
            s, sc, j = ambil(pool, sd + i)
            tambah(s, sc, j, 'tutup')

    # tepat K
    while len(bg) < K:
        idx = H + 1
        n0 = len(bg)
        sandaran('mid')
        item = bg.pop()
        bg.insert(min(len(bg), idx + (len(bg) - idx) // 2), item)
    bg = bg[:K]

    # ---- bina teks latar ----
    MOOD = {'hook': 'Curious everyday mood.', 'pivot': 'Calm reflective mood.', 'emas': 'Warm secure hopeful mood.', 'tutup': 'Peaceful hopeful mood.'}
    bgs = []
    for i, (slug, scene, jenis, fas) in enumerate(bg):
        t = i / max(1, len(bg) - 1)
        if fas == 'mid':
            mood = 'Curious everyday mood.' if t < 0.3 else ('Slightly tense mood.' if t < 0.55 else 'Quiet thoughtful mood.')
        else:
            mood = MOOD.get(fas, '')
        prompt = hias(scene, jenis, slug, t, i, '')      # gaya kartun 2D ditambah oleh index.html semasa paparan/salin
        bgs.append({'id': 'bg%02d' % (i + 1), 'name': slug, 'prompt': prompt, '_k': prompt})

    # ---- OBJEK ----
    kucing_n = len(re.findall(r'kucing', penuh)) + (9 if a['siri'].startswith('Kucing') or 'cat' in tajuk or 'kucing' in tajuk else 0)
    sk = {}
    for e in entri:
        if e[2] is None:
            continue
        c = len(re.findall(e[1], penuh)) + 4 * len(re.findall(e[1], tajuk)) + 2 * len(re.findall(e[1], teks[0]))
        if c >= (3 if e[0] in NOISY else 2):
            pos = min([m.start() for m in re.finditer(e[1], penuh)] or [0])
            sk[e[0]] = (c, pos, e)
    ranking = sorted(sk.values(), key=lambda x: -x[0])
    haiwan_set = LX.HAIWAN
    props = []

    def ada(slug):
        return any(p['name'] == slug for p in props)

    utama = []
    if kucing_n >= 4:
        warna = next((w for k_, w in WARNA_KUCING if re.search(k_, penuh)), 'orange tabby')
        utama.append(('kucing', 'A single %s domestic cat sitting upright, front view, whole body visible.' % warna, True, 'cat'))
    for c, pos, e in ranking:
        if len(utama) >= (4 if emas else 5):
            break
        col, noun = e[2].split('|')
        utama.append((e[0], sebut_prop(col, noun), e[0] in haiwan_set, noun))
    # susun ikut kemunculan pertama dalam cerita
    pos_map = {e[0]: p for c, p, e in ranking}
    utama.sort(key=lambda u: -1 if u[0] == 'kucing' else pos_map.get(u[0], 0))
    lihat = set()
    for i, (slug, sent, hw, noun) in enumerate(utama):
        if sent in lihat:
            continue
        lihat.add(sent)
        props.append({'id': 'p%02d' % (len(props) + 1), 'name': slug, 'prompt': sent, 'star': i < 2})
    # sandaran jika kurang
    j = 0
    sasaran = 4 if not emas else 3
    while len(props) < sasaran and j < 40:
        pu = PROP_SIRAH if sirah else LX.PROP_UMUM
        slug, col, noun = pu[(sd + j) % len(pu)]; j += 1
        if ada(slug) or any(p['prompt'] == sebut_prop(col, noun) for p in props):
            continue
        props.append({'id': 'p%02d' % (len(props) + 1), 'name': slug, 'prompt': sebut_prop(col, noun), 'star': False})
        utama.append((slug, '', False, noun))
    if emas:
        calon = next((u for u in utama if u[0] not in TIDAK_TRANSFORM and u[3]), None)
        if calon is None:
            calon = ('payung_biasa', '', False, 'open umbrella')
        props.append({'id': '', 'name': calon[0] + '_emas', 'prompt': emas_prop(calon[3], calon[2]), 'star': True})
        props.append({'id': '', 'name': 'jongkong_emas', 'prompt': BAR, 'star': True})
        if len(props) < 5:
            props.append({'id': '', 'name': 'syiling_emas', 'prompt': 'A single shiny gold coin standing upright, plain face with no markings.', 'star': False})
    props = props[:8]
    for i, p in enumerate(props):
        p['id'] = 'p%02d' % (i + 1)
    return {'bg': bgs, 'props': props}


def semak(a, im):
    for b in im['bg']:
        t = b['prompt']
        assert not LARANG.search(t), (a['id'], t)
        assert not HAIWAN_LATAR.search(t), (a['id'], t)
        assert not JENAMA.search(t), (a['id'], t)
        assert t.count('.') >= 1 and len(t) < 330, (a['id'], t)
    for p in im['props']:
        t = p['prompt']
        assert not re.search(r'\b(people|person|man|woman|boy|girl|child|face)\b|—', t, re.I), (a['id'], t)
        assert not JENAMA.search(t), (a['id'], t)
    assert 12 <= len(im['bg']) <= 16, (a['id'], len(im['bg']))
    assert 4 <= len(im['props']) <= 8, (a['id'], len(im['props']))
    if EMAS_RE.search(' '.join([a['hook']] + a['body']).lower()):
        names = ' '.join(b['name'] for b in im['bg'])
        assert 'bilik_kebal' in names and 'kedai_emas' in names and 'rumah_selesa' in names, a['id']
        assert any(p['name'] == 'jongkong_emas' for p in im['props'])
        assert any(p['name'].endswith('_emas') and p['name'] != 'jongkong_emas' for p in im['props'])


def dedup(items):
    """Dalam SATU set (satu fail siri): latar/objek yang sama tidak dijana dua kali.
    Kemunculan pertama simpan `prompt`; yang berulang diganti `dup` = nama fail asal (guna semula)."""
    seen = {}
    ulang = 0
    for it in sorted(items, key=lambda x: x['no']):
        pre = '%s-%02d-' % (it['siri'].split('-')[0], it['no'])
        im = it['images']
        for b in im['bg']:
            k = ('bg', b.pop('_k'))
            fnm = pre + b['id'] + '_' + b['name']
            if k in seen:
                b['dup'] = seen[k]; del b['prompt']; ulang += 1
            else:
                seen[k] = fnm
        for p in im['props']:
            k = ('prop', p['prompt'])
            fnm = pre + 'prop' + p['id'][1:] + '_' + p['name']
            if k in seen:
                p['dup'] = seen[k]; del p['prompt']; ulang += 1
            else:
                seen[k] = fnm
    return ulang


def main():
    cuba = '--cuba' in sys.argv
    fail_arg = sys.argv[sys.argv.index('--fail') + 1] if '--fail' in sys.argv else None
    akar = os.path.join(here, '..', 'data')
    fails = [fail_arg] if fail_arg else sorted(glob.glob(os.path.join(akar, '*.js')))
    jumlah = 0
    ulang_jumlah = [0]
    for fp in fails:
        if fp.endswith('index.js'):
            continue
        t = open(fp, encoding='utf8').read()
        its = json.loads('[' + t[t.index('push(') + 5:t.rindex(');')] + ']')
        for it in its:
            im = jana(it)
            semak(it, im)
            it.pop('images', None)
            it['images'] = im
            jumlah += 1
        ulang_jumlah[0] += dedup(its)
        if not cuba:
            open(fp, 'w', encoding='utf8').write('(window.STORIES=window.STORIES||[]).push(\n' + ',\n'.join(json.dumps(i, ensure_ascii=False) for i in its) + '\n);\n')
    print(f'{ulang_jumlah[0]} latar/objek berulang dalam set ditanda guna semula;', f'{jumlah} skrip diberi images' + (' (cuba, tiada tulis)' if cuba else ''))


if __name__ == '__main__':
    main()
