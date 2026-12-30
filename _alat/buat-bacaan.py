#!/usr/bin/env python3
"""Membuat halaman bacaan/<slug>/index.html dan bacaan/index.html dari data BACAAN di bawah.

Menambah bacaan baru: tambahkan satu entri ke BACAAN, lalu jalankan
    python3 _alat/buat-bacaan.py
Aksara tidak ditulis di sini: diisi di peramban oleh transliterasi.js (data-aks / data-lirik),
jadi selalu sama dengan alat alih aksara.

Hanya teks tradisional (pencipta tidak diketahui) atau teks yang sudah berizin.
"""
import html, json, os
from string import Template
from urllib.parse import quote

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://aksara.terus.in/sunda/bacaan/'
e = html.escape

PELAJARAN = {
    'swara': ('../../belajar/swara/', 'Swara'),
    'vokal': ('../../belajar/rarangken-vokal/', 'Rarangkén vokal'),
    'konsonan': ('../../belajar/rarangken-konsonan/', 'Rarangkén konsonan'),
    'pasangan': ('../../belajar/pamaeh-pasangan/', 'Pamaéh dan pasangan'),
}

# amati: (teks Latin untuk aksaranya, judul, keterangan HTML, kunci PELAJARAN)
BACAAN = [
    dict(
        slug='tokecang', judul='Tokécang', aks='tokécang', kategori='Kakawihan barudak',
        ringkas='Sindiran untuk sifat rakus',
        lead='Lagu permainan anak dari Tatar Sunda yang penciptanya tidak diketahui. Pendek, berulang, dan cocok untuk <b>latihan membaca aksara Sunda pertama kali</b>.',
        bait=['Tokécang, tokécang\nbalagendir tosblong\nangeun kacang, angeun kacang\nsapariuk kosong'],
        catatan='Baris 3 dan 4 biasanya dinyanyikan dua kali.',
        arti=[('Tokécang, tokécang', 'Judul sekaligus seruan pembuka. Kata ini lebih berfungsi sebagai bunyi daripada makna.'),
              ('balagendir tosblong', 'Permainan bunyi yang menjaga irama. Maknanya tidak baku.'),
              ('angeun kacang, angeun kacang', 'Sayur kacang, sayur kacang'),
              ('sapariuk kosong', 'Satu periuk habis (kosong)')],
        makna='Lagu ini umumnya dimaknai sebagai <b>sindiran untuk sifat rakus</b>: sepanci sayur kacang habis tak bersisa. Anak-anak menyanyikannya sambil bermain, dan dari situ belajar untuk berbagi.',
        kosakata=[('angeun', 'sayur berkuah'), ('kacang', 'kacang'), ('pariuk', 'periuk, panci nasi'), ('sapariuk', 'sa- = satu; satu periuk'), ('kosong', 'kosong, habis')],
        amati=[('ké', 'Taling pada tokécang', 'Bunyi é ditulis dengan taling di kiri aksara.', 'vokal'),
               ('ngeun', 'Paneuleung pada angeun', 'Bunyi eu, lalu pamaéh karena n mati di akhir kata.', 'pasangan'),
               ('cang', 'Panyecek pada kacang dan kosong', 'Akhiran ng memakai panyecek, bukan pamaéh.', 'konsonan'),
               ('gendir', 'Pasangan pada balagendir', 'n mati di tengah kata: <span class="aks" lang="su-Sund">ᮓ</span> turun menjadi pasangan, dan -r memakai panglayar.', 'pasangan'),
               ('tosblong', 'Pasangan dan panyiku pada tosblong', 's mati diikuti <span class="aks" lang="su-Sund">ᮘ</span> sebagai pasangan, lalu l sisipan ditulis dengan panyiku.', 'konsonan'),
               ('riuk', 'Swara di tengah kata pada pariuk', 'u sesudah vokal ditulis dengan swara <span class="aks" lang="su-Sund">ᮅ</span>.', 'swara')],
    ),
    dict(
        slug='cingcangkeling', judul='Cingcangkeling', aks='cingcangkeling', kategori='Kakawihan barudak',
        ringkas='Lagu jenaka penuh permainan bunyi',
        lead='Kakawihan jenaka yang penciptanya tidak diketahui. Hanya empat baris, tetapi penuh <b>gugus konsonan</b>: pas untuk berlatih panyecek, panyiku, dan pasangan.',
        bait=['Cing cangkeling\nmanuk cingkleung cindeten\nplos ka kolong\nbapa satar buleneng'],
        catatan='Ada juga yang menyanyikan baris ketiga sebagai <i>blos ka kolong</i>.',
        arti=[('Cing cangkeling', 'Seruan pembuka, permainan bunyi.'),
              ('manuk cingkleung cindeten', 'Burung (manuk) yang bergaya lucu; <i>cingkleung cindeten</i> lebih berfungsi sebagai bunyi.'),
              ('plos ka kolong', 'Menyelinap masuk ke kolong (rumah panggung)'),
              ('bapa satar buleneng', 'Pak Satar yang kepalanya plontos')],
        makna='Lagu ini <b>tidak membawa pesan khusus</b>. Kekuatannya ada pada bunyi yang lucu dan mudah diingat, sehingga anak-anak menyanyikannya bersahut-sahutan sambil bermain.',
        kosakata=[('manuk', 'burung'), ('plos', 'menyelinap masuk'), ('kolong', 'kolong rumah'), ('bapa', 'bapak'), ('buleneng', 'plontos, gundul')],
        amati=[('cing', 'Panyecek pada cing dan cangkeling', 'Bunyi ng mati ditulis dengan panyecek di atas aksara.', 'konsonan'),
               ('cingkleung', 'Panyiku dan paneuleung pada cingkleung', 'l sisipan ditulis dengan panyiku di bawah, lalu bunyi eu dengan paneuleung.', 'konsonan'),
               ('cindeten', 'Pasangan pada cindeten', 'n mati di tengah kata: <span class="aks" lang="su-Sund">ᮓ</span> menjadi pasangan, dan n di akhir memakai pamaéh.', 'pasangan'),
               ('plos', 'Panyiku dan pamaéh pada plos', 'pl di awal kata memakai panyiku, s di akhir kata memakai pamaéh.', 'pasangan'),
               ('satar', 'Panglayar pada satar', 'Akhiran r memakai panglayar di atas aksara.', 'konsonan')],
    ),
    dict(
        slug='oray-orayan', judul='Oray-orayan', aks='oray-orayan', kategori='Kakawihan barudak',
        ringkas='Lagu permainan ular-ularan',
        lead='Kakawihan pengiring permainan <b>ular-ularan</b>: anak-anak berbaris sambil memegang bahu teman di depannya, lalu meliuk seperti ular. Penciptanya tidak diketahui.',
        bait=['Oray-orayan\nluar-léor mapay sawah\nentong ka sawah\nparéna keur sedeng beukah',
              'mending ka leuwi\ndi leuwi loba nu mandi\nsaha nu mandi\nanu mandi pandeuri'],
        catatan='Di akhir lagu, "kepala" ular berusaha menangkap anak yang paling belakang.',
        arti=[('Oray-orayan', 'Ular-ularan'),
              ('luar-léor mapay sawah', 'Meliuk-liuk menyusuri sawah'),
              ('entong ka sawah', 'Jangan ke sawah'),
              ('paréna keur sedeng beukah', 'Padinya sedang mulai berbuah'),
              ('mending ka leuwi', 'Lebih baik ke lubuk sungai'),
              ('di leuwi loba nu mandi', 'Di lubuk banyak yang mandi'),
              ('saha nu mandi', 'Siapa yang mandi'),
              ('anu mandi pandeuri', 'Yang mandi paling belakang')],
        makna='Selain mengiringi permainan, lagu ini menyelipkan <b>nasihat menjaga sawah</b>: jangan bermain di sawah ketika padi sedang berbuah.',
        kosakata=[('oray', 'ular'), ('paré', 'padi'), ('leuwi', 'lubuk sungai'), ('entong', 'jangan'), ('pandeuri', 'paling belakang')],
        amati=[('oray', 'Swara dan pamaéh pada oray', 'o di awal kata ditulis dengan swara, y di akhir kata dengan pamaéh.', 'swara'),
               ('luar', 'Swara di tengah kata pada luar dan léor', 'a dan o sesudah vokal ditulis dengan swara, lalu panglayar untuk r.', 'swara'),
               ('entong', 'Swara e pada entong', 'Pepet di awal kata ditulis dengan swara <span class="aks" lang="su-Sund">ᮈ</span>, lalu n mati menjadi pasangan.', 'swara'),
               ('beukah', 'Paneuleung dan pangwisad pada beukah', 'Bunyi eu dengan paneuleung, akhiran h dengan pangwisad.', 'konsonan'),
               ('pandeuri', 'Pasangan pada mandi dan pandeuri', 'n mati di tengah kata: <span class="aks" lang="su-Sund">ᮓ</span> menjadi pasangan, dan rarangkén ikut pada pasangannya.', 'pasangan')],
    ),
    dict(
        slug='ayang-ayang-gung', judul='Ayang-ayang Gung', aks='ayang-ayang gung', kategori='Kakawihan barudak',
        ringkas='Sindiran untuk pejabat yang menjilat penjajah',
        lead='Kakawihan yang terdengar riang, tetapi isinya <b>sindiran tajam</b> dari masa penjajahan. Penciptanya tidak diketahui. Paling panjang di sini, cocok sebagai bacaan lanjutan.',
        bait=['Ayang-ayang gung\ngung goongna ramé\nménak Ki Mas Tanu\nnu jadi wadana',
              'naha manéh kitu\ntukang olo-olo\nloba anu giruk\nruket jeung kompeni',
              'niat jadi pangkat\nkaton kagorengan\nngantos Kangjeng Dalem\nlempa lempi lempong\nngadu pipi jeung nu ompong\njalan ka Batawi ngemplong'],
        catatan='Lirik kakawihan ini banyak versinya. Beberapa baris bisa berbeda atau berganti urutan.',
        arti=[('Ayang-ayang gung, gung goongna ramé', 'Ayang-ayang gung, gongnya ramai'),
              ('ménak Ki Mas Tanu, nu jadi wadana', 'Bangsawan Ki Mas Tanu, yang menjadi wedana'),
              ('naha manéh kitu, tukang olo-olo', 'Mengapa kamu begitu, tukang membujuk'),
              ('loba anu giruk, ruket jeung kompeni', 'Banyak yang benci, (karena) akrab dengan Kompeni'),
              ('niat jadi pangkat, katon kagorengan', 'Berniat mendapat pangkat, tampak keburukannya'),
              ('ngantos Kangjeng Dalem', 'Menanti Kangjeng Dalem (bupati)'),
              ('lempa lempi lempong', 'Permainan bunyi'),
              ('ngadu pipi jeung nu ompong', 'Beradu pipi dengan yang ompong'),
              ('jalan ka Batawi ngemplong', 'Jalan ke Batavia terbuka lapang')],
        makna='Lagu ini umumnya dimaknai sebagai <b>sindiran untuk pejabat pribumi yang menjilat penjajah</b> demi pangkat. Dibungkus sebagai lagu anak, kritiknya bisa dinyanyikan terang-terangan.',
        kosakata=[('goong', 'gong'), ('ménak', 'bangsawan'), ('wadana', 'wedana'), ('kompeni', 'Kompeni, VOC/Belanda'), ('ompong', 'ompong'), ('ngemplong', 'terbuka lapang')],
        amati=[('goong', 'Swara di tengah kata pada goong', 'o kedua ditulis dengan swara <span class="aks" lang="su-Sund">ᮇ</span>, lalu panyecek untuk ng.', 'swara'),
               ('ménak', 'Taling dan pamaéh pada ménak', 'é dengan taling di kiri, k di akhir kata dengan pamaéh.', 'vokal'),
               ('manéh', 'Pangwisad pada manéh', 'Akhiran h memakai pangwisad, bukan pamaéh.', 'konsonan'),
               ('pangkat', 'Panyecek di tengah kata pada pangkat', 'ng mati di tengah kata tetap memakai panyecek, bukan pasangan.', 'pasangan'),
               ('kompeni', 'Pasangan pada kompeni dan ompong', 'm mati di tengah kata: <span class="aks" lang="su-Sund">ᮕ</span> menjadi pasangan.', 'pasangan'),
               ('ngemplong', 'Pasangan dan panyiku pada ngemplong', 'Tiga konsonan berturut-turut: m mati, p sebagai pasangan, l dengan panyiku.', 'konsonan')],
    ),
]

HALAMAN = Template(r'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lirik ${judul} dalam Aksara Sunda, Bacaan dan Artinya · Bacaan Aksara Sunda</title>
<meta name="description" content="${deskripsi}">
<meta name="author" content="Mahesa Muhammad Elba">
<link rel="canonical" href="${url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#e3eade" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141e18" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" sizes="32x32" href="../../ikon/favicon-32.png">
<link rel="apple-touch-icon" href="../../ikon/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="aksara.terus.in">
<meta property="og:locale" content="id_ID">
<meta property="og:url" content="${url}">
<meta property="og:title" content="${judul} dalam aksara Sunda">
<meta property="og:description" content="Lirik kakawihan ${judul} dalam aksara Sunda, dengan bacaan dan artinya.">
<meta property="og:image" content="https://aksara.terus.in/sunda/og.png?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="../../fonts/SundaPasanganVariable.woff2?v=1.102" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../belajar/belajar.css">
<link rel="stylesheet" href="../bacaan.css">
<script type="application/ld+json">
${jsonld}
</script>
<script src="/alat/tema.js"></script>
</head>
<body>

<header><div class="wrap">
  <nav class="atas" aria-label="Utama">
    <a class="merek" href="../../"><span class="aks" aria-hidden="true">ᮃ</span>Alih aksara Sunda</a>
    <button type="button" class="burger" aria-expanded="false" aria-controls="menu-utama" aria-label="Buka menu"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path class="garis-buka" d="M4 7h16M4 12h16M4 17h16"/><path class="garis-tutup" d="M6 6l12 12M18 6 6 18"/></svg></button>
    <ul id="menu-utama">
      <li class="teks"><a href="../../#alat">Alih aksara</a></li>
      <li class="teks"><a href="../../dokumen/">Dokumen</a></li>
      <li class="teks"><a href="../../#font">Font</a></li>
      <li class="teks"><a href="../../#keyboard">Keyboard</a></li>
      <li class="teks turun"><button type="button" class="buka-turun aktif" aria-expanded="false" aria-controls="menu-belajar">Belajar<svg width="12" height="12" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></button>
      <ul class="turun-isi" id="menu-belajar">
        <li><a href="../../belajar/"><b>7 Pelajaran</b><small>Belajar aksara Sunda dari nol</small></a></li>
        <li><a href="../../bacaan/" aria-current="true"><b>Bacaan</b><small>Kakawihan dalam aksara Sunda</small></a></li>
        <li><a href="../../lembar-kerja/"><b>Lembar kerja</b><small>Soal latihan dan kunci jawaban</small></a></li>
        <li><a href="../../namaku/"><b>Namaku</b><small>Kartu nama dan stiker untuk anak</small></a></li>
      </ul></li>
      <li><a class="unduh" href="https://github.com/mahessassin/sunda-pasangan/releases/download/v1.102/SundaPasangan-1.102.zip">Unduh font</a></li>
    </ul>
  </nav>
  <p class="jejak"><a href="../">Bacaan aksara Sunda</a> › ${kategori}</p>
  <p class="kicker"><span class="aks" aria-hidden="true" data-aks="kakawihan"></span> ${kategori}</p>
  <h1>${judul} <span class="aks" lang="su-Sund" data-aks="${aks}"></span></h1>
  <p class="lead">${lead}</p>
</div></header>

<main><div class="wrap sempit">

  <section>
    <h2>Lirik</h2>
    <p>Baca dulu aksaranya. Ketuk sebuah baris untuk melihat bacaannya.</p>
    <div class="alat-baca">
      <div class="seg" role="group" aria-label="Cara menulis konsonan mati">
        <button type="button" id="m-pas" aria-pressed="true">Pasangan</button>
        <button type="button" id="m-mati" aria-pressed="false">Pamaéh</button>
      </div>
      <div class="seg" role="group" aria-label="Bacaan Latin">
        <button type="button" id="b-tutup" aria-pressed="true">Sembunyikan bacaan</button>
        <button type="button" id="b-buka" aria-pressed="false">Tampilkan semua</button>
      </div>
    </div>
    <div class="lirik" id="lirik">
${bait}
    </div>
    <p class="sumber">${catatan} Kakawihan diwariskan dari mulut ke mulut, jadi di tempat lain mungkin ada versi yang sedikit berbeda.</p>
  </section>

  <section>
    <h2>Artinya</h2>
    <table class="arti">
      <thead><tr><th>Bacaan</th><th>Arti</th></tr></thead>
      <tbody>
${arti}
      </tbody>
    </table>
    <p>${makna}</p>
    <div class="kata-baris">
${kosakata}
    </div>
  </section>

  <section>
    <h2>Yang perlu diperhatikan</h2>
    <p>Hubungkan dengan yang sudah dipelajari di <a href="../../belajar/">7 pelajaran</a>:</p>
    <div class="amati">
${amati}
    </div>
  </section>

  <section>
    <div class="coba">
      <p><span class="aks" lang="su-Sund" data-aks="tulis"></span><br>Coba tulis ulang liriknya di alat alih aksara, lalu jadikan gambar.</p>
      <a class="tombol" href="../../?teks=${teks_alat}#alat">Buka di alat</a>
    </div>
  </section>

  <nav class="pager" aria-label="Bacaan">
${pager}
  </nav>

</div></main>

<footer><div class="wrap sempit">
  <span class="aks" lang="su-Sund">ᮠᮒᮥᮁ ᮔᮥᮠᮥᮔ᮪</span>
  Bagian dari <a href="../../">Alih aksara Sunda</a>, dibuat oleh <a href="https://github.com/mahessassin">Mahesa Muhammad Elba</a>. Aksara ditampilkan dengan font <a href="https://github.com/mahessassin/sunda-pasangan">Sunda Pasangan</a>. Lirik kakawihan tradisional, pencipta tidak diketahui.
</div></footer>

<script src="../../transliterasi.js"></script>
<script src="../../belajar/belajar.js"></script>
<script src="../bacaan.js"></script>
</body>
</html>
''')

INDEKS = Template(r'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bacaan Aksara Sunda: Kakawihan, Pupuh, dan Sisindiran dengan Artinya</title>
<meta name="description" content="Kumpulan teks Sunda tradisional dalam aksara Sunda: kakawihan barudak, pupuh, dan sisindiran, lengkap dengan bacaan Latin per baris dan artinya. Untuk latihan membaca aksara Sunda. Gratis.">
<meta name="author" content="Mahesa Muhammad Elba">
<link rel="canonical" href="https://aksara.terus.in/sunda/bacaan/">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#e3eade" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141e18" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" sizes="32x32" href="../ikon/favicon-32.png">
<link rel="apple-touch-icon" href="../ikon/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="aksara.terus.in">
<meta property="og:locale" content="id_ID">
<meta property="og:url" content="https://aksara.terus.in/sunda/bacaan/">
<meta property="og:title" content="Bacaan aksara Sunda: kakawihan, pupuh, sisindiran">
<meta property="og:description" content="Teks Sunda tradisional dalam aksara Sunda, dengan bacaan dan artinya.">
<meta property="og:image" content="https://aksara.terus.in/sunda/og.png?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="../fonts/SundaPasanganVariable.woff2?v=1.102" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../belajar/belajar.css">
<link rel="stylesheet" href="bacaan.css">
<script type="application/ld+json">
${jsonld}
</script>
<script src="/alat/tema.js"></script>
</head>
<body>

<header><div class="wrap">
  <nav class="atas" aria-label="Utama">
    <a class="merek" href="../"><span class="aks" aria-hidden="true">ᮃ</span>Alih aksara Sunda</a>
    <button type="button" class="burger" aria-expanded="false" aria-controls="menu-utama" aria-label="Buka menu"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path class="garis-buka" d="M4 7h16M4 12h16M4 17h16"/><path class="garis-tutup" d="M6 6l12 12M18 6 6 18"/></svg></button>
    <ul id="menu-utama">
      <li class="teks"><a href="../#alat">Alih aksara</a></li>
      <li class="teks"><a href="../dokumen/">Dokumen</a></li>
      <li class="teks"><a href="../#font">Font</a></li>
      <li class="teks"><a href="../#keyboard">Keyboard</a></li>
      <li class="teks turun"><button type="button" class="buka-turun aktif" aria-expanded="false" aria-controls="menu-belajar">Belajar<svg width="12" height="12" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></button>
      <ul class="turun-isi" id="menu-belajar">
        <li><a href="../belajar/"><b>7 Pelajaran</b><small>Belajar aksara Sunda dari nol</small></a></li>
        <li><a href="../bacaan/" aria-current="page"><b>Bacaan</b><small>Kakawihan dalam aksara Sunda</small></a></li>
        <li><a href="../lembar-kerja/"><b>Lembar kerja</b><small>Soal latihan dan kunci jawaban</small></a></li>
        <li><a href="../namaku/"><b>Namaku</b><small>Kartu nama dan stiker untuk anak</small></a></li>
      </ul></li>
      <li><a class="unduh" href="https://github.com/mahessassin/sunda-pasangan/releases/download/v1.102/SundaPasangan-1.102.zip">Unduh font</a></li>
    </ul>
  </nav>
  <p class="kicker"><span class="aks" aria-hidden="true" data-aks="bacaan"></span> Latihan membaca</p>
  <h1>Bacaan <i>aksara Sunda</i></h1>
  <p class="lead">Teks Sunda tradisional dalam aksara Sunda. Baca aksaranya dulu, lalu ketuk baris untuk memeriksa bacaannya. Setiap bacaan dilengkapi arti dan catatan cara membacanya.</p>
</div></header>

<main><div class="wrap sempit">

  <section>
    <h2>Kakawihan barudak</h2>
    <p>Lagu permainan anak. Pendek dan berulang, jadi paling cocok untuk mulai membaca. Urutannya dari yang paling pendek.</p>
    <ul class="bacaan-daftar">
${daftar}
    </ul>
  </section>

  <section>
    <h2>Pupuh dan sisindiran</h2>
    <p>Puisi tradisional dengan aturan jumlah suku kata dan bunyi akhir. Segera hadir.</p>
  </section>

  <div class="catatan">
    <p><b>Tentang teks di sini:</b> yang dimuat hanya teks tradisional yang penciptanya tidak diketahui, atau teks yang sudah mendapat izin dari pencipta atau ahli warisnya. Punya usulan bacaan atau versi lirik lain? <a href="../#tanya">Kabari kami</a>.</p>
  </div>

  <nav class="pager" aria-label="Halaman lain">
    <a href="../"><small>← Alat</small>Alih aksara Sunda</a>
    <a class="kanan" href="../belajar/"><small>Belum lancar?</small>Belajar dari awal</a>
  </nav>

</div></main>

<footer><div class="wrap sempit">
  <span class="aks" lang="su-Sund">ᮠᮒᮥᮁ ᮔᮥᮠᮥᮔ᮪</span>
  Bagian dari <a href="../">Alih aksara Sunda</a>, dibuat oleh <a href="https://github.com/mahessassin">Mahesa Muhammad Elba</a>. Aksara ditampilkan dengan font <a href="https://github.com/mahessassin/sunda-pasangan">Sunda Pasangan</a>.
</div></footer>

<script src="../transliterasi.js"></script>
<script src="../belajar/belajar.js"></script>
</body>
</html>
''')


def jumlah_baris(b):
    return sum(len([x for x in t.split('\n') if x.strip()]) for t in b['bait'])


def halaman(i, b):
    url = URL + b['slug'] + '/'
    baris = jumlah_baris(b)
    jsonld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'LearningResource', '@id': url + '#bacaan', 'name': f"{b['judul']} dalam aksara Sunda",
             'description': f"Lirik kakawihan {b['judul']} dalam aksara Sunda, dengan bacaan Latin, arti, dan catatan cara membacanya.",
             'url': url, 'inLanguage': ['id', 'su'], 'learningResourceType': 'Bacaan', 'educationalLevel': 'Pemula',
             'isAccessibleForFree': True,
             'about': {'@type': 'MusicComposition', 'name': b['judul'], 'genre': b['kategori'], 'inLanguage': 'su'},
             'author': {'@type': 'Person', '@id': 'https://aksara.terus.in/#mahesa', 'name': 'Mahesa Muhammad Elba'},
             'isPartOf': {'@id': URL + '#koleksi'}},
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Alih aksara Sunda', 'item': 'https://aksara.terus.in/sunda/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Bacaan aksara Sunda', 'item': URL},
                {'@type': 'ListItem', 'position': 3, 'name': b['judul']}]},
        ]}
    bait = '\n'.join(f'      <ol class="bait" data-lirik="{e(t)}"></ol>' for t in b['bait'])
    arti = '\n'.join(f'        <tr><td>{e(l)}</td><td>{a}</td></tr>' for l, a in b['arti'])
    kosakata = '\n'.join(f'      <div class="kata" data-w="{e(k)}"><i>{e(k)}</i><small>{e(a)}</small></div>' for k, a in b['kosakata'])
    amati = '\n'.join(
        f'      <div><span class="aks" lang="su-Sund" data-aks="{e(a)}"></span><b>{e(j)}</b><small>{k} <a href="{PELAJARAN[p][0]}">{PELAJARAN[p][1]}</a></small></div>'
        for a, j, k, p in b['amati'])
    teks_alat = quote('\n\n'.join(b['bait']), safe='')
    kiri = (f'    <a href="../{BACAAN[i-1]["slug"]}/"><small>← Sebelumnya</small>{e(BACAAN[i-1]["judul"])}</a>' if i > 0
            else '    <a href="../"><small>← Semua bacaan</small>Bacaan aksara Sunda</a>')
    kanan = (f'    <a class="kanan" href="../{BACAAN[i+1]["slug"]}/"><small>Berikutnya →</small>{e(BACAAN[i+1]["judul"])}</a>' if i + 1 < len(BACAAN)
             else '    <a class="kanan" href="../"><small>Selesai →</small>Semua bacaan</a>')
    deskripsi = (f"Lirik kakawihan {b['judul']} ditulis dalam aksara Sunda dengan pasangan, lengkap dengan bacaan Latin per baris, "
                 f"arti dalam bahasa Indonesia, dan catatan cara membacanya. {baris} baris. Gratis.")
    return HALAMAN.substitute(
        judul=e(b['judul']), aks=e(b['aks']), kategori=e(b['kategori']), lead=b['lead'], url=url,
        deskripsi=e(deskripsi), jsonld=json.dumps(jsonld, ensure_ascii=False, indent=1),
        bait=bait, catatan=b['catatan'], arti=arti, makna=b['makna'], kosakata=kosakata, amati=amati,
        teks_alat=teks_alat, pager=kiri + '\n' + kanan)


def indeks():
    daftar = '\n'.join(
        f'      <li><a href="{b["slug"]}/"><b>{e(b["judul"])} <span class="aks" data-aks="{e(b["aks"])}"></span></b>'
        f'<small>{e(b["ringkas"])} · {jumlah_baris(b)} baris</small><span class="label">Baca</span></a></li>' for b in BACAAN)
    jsonld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'CollectionPage', '@id': URL + '#koleksi', 'name': 'Bacaan aksara Sunda',
             'description': 'Teks Sunda tradisional dalam aksara Sunda, dengan bacaan Latin dan artinya.',
             'url': URL, 'inLanguage': ['id', 'su'],
             'author': {'@type': 'Person', '@id': 'https://aksara.terus.in/#mahesa', 'name': 'Mahesa Muhammad Elba'},
             'hasPart': [{'@type': 'LearningResource', 'name': f"{b['judul']} dalam aksara Sunda", 'url': URL + b['slug'] + '/'} for b in BACAAN]},
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Alih aksara Sunda', 'item': 'https://aksara.terus.in/sunda/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Bacaan aksara Sunda'}]},
        ]}
    return INDEKS.substitute(daftar=daftar, jsonld=json.dumps(jsonld, ensure_ascii=False, indent=1))


def main():
    for i, b in enumerate(BACAAN):
        d = os.path.join(AKAR, 'bacaan', b['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(halaman(i, b))
        print('Ditulis: bacaan/' + b['slug'] + '/index.html')
    open(os.path.join(AKAR, 'bacaan', 'index.html'), 'w', encoding='utf-8').write(indeks())
    print('Ditulis: bacaan/index.html')


if __name__ == '__main__':
    main()
