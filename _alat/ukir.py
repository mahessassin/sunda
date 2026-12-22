# Membuat ukiran nama di gagang kujang (header) sebagai path SVG.
# Pemakaian:
#   T=$(node -e "process.stdout.write(require('./transliterasi.js').alihAksara('Mahésa Muhammad Élba'))")
#   F=~/Library/Fonts/SundaPasangan-Medium.ttf
#   hb-shape --output-format=json --no-glyph-names $F "$T" > DIR/shape.json
#   hb-view --output-format=svg --font-size=1000 --margin=0 $F "$T" -o DIR/v.svg
#   python3 _alat/ukir.py DIR 20 250 > ukir_d.txt   # 20 = ukuran huruf (satuan SVG kujang), 250 = celah antarkata (satuan font)
# Hasilnya ditempel ke <g class="ukiran"><path d="..."/> di index.html.
import json, re, math, sys
d = sys.argv[1]
svg = open(d + '/v.svg').read()
shape = json.load(open(d + '/shape.json'))
defs = {}
for m in re.finditer(r'<g id="(glyph-[\d-]+)">\s*(?:<path d="([^"]*)"/>)?', svg):
    defs[m.group(1)] = m.group(2) or ''
uses = [(m.group(1), float(m.group(2))) for m in re.finditer(r'<use xlink:href="#(glyph-[\d-]+)" x="([-\d.]+)" y="[-\d.]+"/>', svg)]
assert len(uses) == len(shape), (len(uses), len(shape))
# Samakan celah antarkata: ukur jarak tinta kata sebelum dan sesudah spasi, lalu geser kata berikutnya
# supaya celahnya CELAH satuan font (bawaan font tidak rata karena pamaéh dan swara punya sisi kosong)
CELAH = float(sys.argv[3]) if len(sys.argv) > 3 else None
def tinta(gid, x):
    xs = [float(a) for a in re.findall(r'(-?\d+(?:\.\d+)?) -?\d+(?:\.\d+)?', defs[gid])]
    return (x + min(xs), x + max(xs)) if xs else None
if CELAH is not None:
    geser = 0
    uses = list(uses)
    for i, g in enumerate(shape):
        uses[i] = (uses[i][0], uses[i][1] + geser)
        if not defs[uses[i][0]] and 0 < i < len(shape) - 1:
            kiri = max(t[1] for j in range(i) if (t := tinta(uses[j][0], uses[j][1])))
            kanan = min(t[0] for j in range(i + 1, len(shape)) if (t := tinta(uses[j][0], uses[j][1] + geser)))
            ubah = CELAH - (kanan - kiri)
            geser += ubah; g['ax'] += ubah
K = float(sys.argv[2]) / 1000  # ukuran huruf dalam satuan lokal
# Jalur ukiran (koordinat kelompok yang sudah dibalik)
def cub(p0, p1, p2, p3, t):
    a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; e = t ** 3
    return (a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1])
seg = [((-154, 826), (-154, 900), (-147, 955), (-127, 1000)), ((-127, 1000), (-111, 1036), (-87, 1052), (-53, 1052))]
pts = []
for s_ in seg:
    for i in range(2000):
        pts.append(cub(*s_, i / 2000))
pts.append(seg[-1][3])
L = [0]
for i in range(1, len(pts)):
    L.append(L[-1] + math.dist(pts[i - 1], pts[i]))
total = L[-1]
def at(s):
    import bisect
    s = max(0, min(total, s)); i = max(1, bisect.bisect_left(L, s))
    a, b = pts[i - 1], pts[i]; f = (s - L[i - 1]) / ((L[i] - L[i - 1]) or 1)
    p = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    n = math.dist(a, b) or 1; T = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
    return p, T
lebar = sum(g['ax'] for g in shape)
s0 = total / 2 - lebar * K / 2
# Kelompokkan per gugus (cluster) supaya tanda vokal dan pasangan tetap menempel pada hurufnya
gugus = {}
for g, (gid, x) in zip(shape, uses):
    gugus.setdefault(g['cl'], []).append((gid, x, g))
out = []
num = re.compile(r'-?\d+(?:\.\d+)?')
for cl, isi in gugus.items():
    x0 = min(x - g['dx'] for _, x, g in isi); x1 = max(x - g['dx'] + g['ax'] for _, x, g in isi)
    tengah = (x0 + x1) / 2
    P, T = at(s0 + tengah * K)
    N = (-T[1], T[0])
    for gid, x, g in isi:
        dd = defs[gid]
        if not dd: continue
        def ganti(m_, cmd):
            return m_
        toks = re.findall(r'[MLCQZ]|-?\d+(?:\.\d+)?', dd)
        res = []; buf = []
        for t in toks:
            if t in 'MLCQZ':
                res.append(t)
            else:
                buf.append(float(t))
                if len(buf) == 2:
                    u = (x + buf[0] - tengah) * K; v = buf[1] * K
                    X = P[0] + u * T[0] + v * N[0]; Y = P[1] + u * T[1] + v * N[1]
                    res.append(f'{X:.2f},{Y:.2f}'.replace('.00', ''))
                    buf = []
        out.append(''.join(r if r in 'MLCQZ' else r + ' ' for r in res).replace(' Z', 'Z').replace('Z M', 'ZM'))
d_akhir = re.sub(r'\s+([MLCQZ])', r'\1', ' '.join(out)).strip()
print(f'jalur={total:.1f} teks={lebar*K:.1f}', file=sys.stderr)
print(d_akhir)
