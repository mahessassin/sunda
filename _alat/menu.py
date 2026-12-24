#!/usr/bin/env python3
"""Pasang menu atas (versi bahasa Indonesia) di semua halaman.

Menu: Alih aksara · Dokumen · Font · Keyboard · Belajar ▾ (7 Pelajaran, Bacaan, Lembar kerja, Namaku) · Unduh font.
Di ponsel menjadi tombol ☰. Tombol "Unduh font" yang sudah ada di tiap halaman dipertahankan apa adanya.
Versi bahasa Sunda (su/) sengaja TIDAK disentuh.

Pakai: python3 _alat/menu.py   (dari akar repo)
"""
import re, sys, pathlib

AKAR = pathlib.Path(__file__).resolve().parent.parent
NAV = re.compile(r'(?P<ind>[ \t]*)<nav class="atas" aria-label="Utama">.*?</nav>', re.S)
UNDUH = re.compile(r'<li><a class="unduh.*?</a></li>', re.S)
MEREK = re.compile(r'<a class="merek".*?</a>', re.S)

BELAJAR = [  # (bagian, judul, keterangan)
    ('belajar', '7 Pelajaran', 'Belajar aksara Sunda dari nol'),
    ('bacaan', 'Bacaan', 'Kakawihan dalam aksara Sunda'),
    ('lembar-kerja', 'Lembar kerja', 'Soal latihan dan kunci jawaban'),
    ('namaku', 'Namaku', 'Kartu nama dan stiker untuk anak'),
]

PANAH = '<svg width="12" height="12" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
BURGER = ('<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
          '<path class="garis-buka" d="M4 7h16M4 12h16M4 17h16"/><path class="garis-tutup" d="M6 6l12 12M18 6 6 18"/></svg>')


def menu(ind, akar, merek, unduh, aktif=None, saat_ini=None, utama=False):
    """akar: awalan ke akar situs ('', '../', '../../'). aktif: bagian Belajar yang sedang dibuka.
    saat_ini: 'page' bila ini halaman indeks bagian itu, 'true' bila halaman di dalamnya."""
    h = '' if utama else akar
    i2, i3, i4 = ind + '  ', ind + '    ', ind + '      '
    isi = []
    for bag, judul, ket in BELAJAR:
        cur = f' aria-current="{saat_ini}"' if bag == aktif else ''
        isi.append(f'{i4}<li><a href="{akar}{bag}/"{cur}><b>{judul}</b><small>{ket}</small></a></li>')
    kls = ' aktif' if aktif else ''
    return '\n'.join([
        f'{ind}<nav class="atas" aria-label="Utama">',
        f'{i2}{merek}',
        f'{i2}<button type="button" class="burger" aria-expanded="false" aria-controls="menu-utama" aria-label="Buka menu">{BURGER}</button>',
        f'{i2}<ul id="menu-utama">',
        f'{i3}<li class="teks"><a href="{h}#alat">Alih aksara</a></li>',
        f'{i3}<li class="teks"><a href="{akar}dokumen/">Dokumen</a></li>',
        f'{i3}<li class="teks"><a href="{h}#font">Font</a></li>',
        f'{i3}<li class="teks"><a href="{h}#keyboard">Keyboard</a></li>',
        f'{i3}<li class="teks turun"><button type="button" class="buka-turun{kls}" aria-expanded="false" aria-controls="menu-belajar">Belajar{PANAH}</button>',
        f'{i4[:-2]}<ul class="turun-isi" id="menu-belajar">',
        *isi,
        f'{i4[:-2]}</ul></li>',
        f'{i3}{unduh}',
        f'{i2}</ul>',
        f'{ind}</nav>',
    ])


def ganti(teks, akar, aktif=None, saat_ini=None, utama=False):
    m = NAV.search(teks)
    if not m:
        sys.exit('nav.atas tidak ditemukan')
    blok = m.group(0)
    return teks[:m.start()] + menu(m.group('ind'), akar, MEREK.search(blok).group(0), UNDUH.search(blok).group(0),
                                   aktif, saat_ini, utama) + teks[m.end():]


def tulis(rel, **kw):
    p = AKAR / rel
    s = p.read_text()
    baru = ganti(s, **kw)
    if baru != s:
        p.write_text(baru)
    print('menu:', rel)


if __name__ == '__main__':
    tulis('index.html', akar='', utama=True)
    tulis('belajar/index.html', akar='../', aktif='belajar', saat_ini='page')
    for d in sorted((AKAR / 'belajar').iterdir()):
        if (d / 'index.html').exists():
            tulis(f'belajar/{d.name}/index.html', akar='../../', aktif='belajar', saat_ini='true')
    tulis('lembar-kerja/index.html', akar='../', aktif='lembar-kerja', saat_ini='page')
    tulis('namaku/index.html', akar='../', aktif='namaku', saat_ini='page')
    # Halaman bacaan dibuat oleh buat-bacaan.py: menu di templatnya ikut diganti
    p = AKAR / '_alat/buat-bacaan.py'
    s = p.read_text()
    navs = list(NAV.finditer(s))
    for m in reversed(navs):
        blok = m.group(0)
        sub = 'href="../../"' in MEREK.search(blok).group(0)
        baru = menu(m.group('ind'), '../../' if sub else '../', MEREK.search(blok).group(0), UNDUH.search(blok).group(0),
                    'bacaan', 'true' if sub else 'page')
        s = s[:m.start()] + baru + s[m.end():]
    p.write_text(s)
    print('menu: _alat/buat-bacaan.py (%d templat)' % len(navs))
