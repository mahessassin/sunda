#!/usr/bin/env python3
"""Membuat su/index.html (versi basa Sunda) dari index.html (versi Indonesia).

Jalankan dari folder situs setiap kali index.html berubah:
    python3 _alat/buat-su.py

Setiap pasangan (asal, ganti) diganti di seluruh berkas, berurutan dari atas.
Kalau ada teks asal yang tidak ditemukan (karena index.html sudah diubah),
skrip berhenti dan menyebutkannya, supaya terjemahannya ikut diperbarui.
"""
import os, re, sys
from urllib.parse import quote

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL_ID = 'https://aksara.terus.in/sunda/'
URL_SU = 'https://aksara.terus.in/sunda/su/'

BAGI_ID = 'Tulis aksara Sunda lengkap dengan pasangannya, lalu jadikan gambar:'
BAGI_SU = 'Tulis aksara Sunda lengkep jeung pasanganana, tuluy jieun gambar:'

def enc(s):
    return quote(s, safe='')

T = [
    # Kalimat panjang yang memuat label tombol: diganti lebih dulu
    # Nama menu di peramban tetap bahasa Indonesia (sesuai bahasa perangkat)
    ('Tekan lama gambar (ponsel) atau klik kanan (komputer), lalu pilih <b>Simpan gambar</b> atau <b>Salin gambar</b>.',
     'Pencét lila gambar (HP) atawa klik katuhu (komputer), tuluy pilih <b>Simpan gambar</b> atawa <b>Salin gambar</b>.'),
    ('. Di alat ini, ketik é dengan tombol <b>Sisipkan é</b>, atau ketik è yang otomatis menjadi é.',
     '. Dina alat ieu, ketik é ku tombol <b>Selapkeun é</b>, atawa ketik è anu otomatis jadi é.'),
    # Tautan ke pelajaran (halaman belajar hanya berbahasa Indonesia)
    ('Klik huruf untuk menambahkannya ke kotak Latin. Baru mulai? Ikuti <a href="belajar/">7 pelajaran gratis belajar aksara Sunda</a>. Untuk anak-anak: <a href="namaku/">tulis namamu dalam aksara Sunda</a>, lalu cetak jadi kartu nama, label buku, atau stiker.',
     'Klik hurup pikeun nambahkeun kana kotak Latin. Anyar mimiti? Turutan <a href="../belajar/" hreflang="id">7 palajaran gratis diajar aksara Sunda</a> (basa Indonésia). Kanggo barudak: <a href="../namaku/" hreflang="id">tulis ngaran manéh ku aksara Sunda</a>, tuluy citak jadi kartu ngaran, labél buku, atawa stiker.'),
    ('<li class="teks"><a href="belajar/">Belajar</a></li>', '<li class="teks"><a href="../belajar/" hreflang="id">Diajar</a></li>'),
    ('<a href="belajar/">Belajar</a>', '<a href="../belajar/" hreflang="id">Diajar</a>'),
    ('<li class="teks"><a href="bacaan/">Bacaan</a></li>', '<li class="teks"><a href="../bacaan/" hreflang="id">Bacaan</a></li>'),
    ('<a href="bacaan/">Bacaan</a>', '<a href="../bacaan/" hreflang="id">Bacaan</a>'),
    ('Kalau situs ini bermanfaat, dukung pembuatnya lewat <a href="https://saweria.co/terusin" target="_blank" rel="noopener">Saweria</a>.',
     'Upami situs ieu aya mangpaatna, rojong nu ngadamelna ngalangkungan <a href="https://saweria.co/terusin" target="_blank" rel="noopener">Saweria</a>.'),
    ('aria-label="Traktir kopi untuk pembuatnya di Saweria (tab baru)">', 'aria-label="Traktir kopi kanggo nu ngadamelna di Saweria (tab anyar)">'),
    ('<li class="teks sela"><a href="lembar-kerja/">Lembar kerja</a></li>', '<li class="teks sela"><a href="../lembar-kerja/" hreflang="id">Lembar kerja</a></li>'),
    ('<a href="lembar-kerja/">Lembar kerja</a>', '<a href="../lembar-kerja/" hreflang="id">Lembar kerja</a>'),
    ('<li class="teks sela"><a href="namaku/">Namaku</a></li>', '<li class="teks sela"><a href="../namaku/" hreflang="id">Ngaran abdi</a></li>'),
    ('<a href="namaku/">Namaku</a>', '<a href="../namaku/" hreflang="id">Ngaran abdi</a>'),
    # ---------- Kepala halaman ----------
    ('<html lang="id">', '<html lang="su">'),
    ('<title>Alih Aksara Sunda Online: Latin ke Aksara Sunda dan Sebaliknya</title>',
     '<title>Alih Aksara Sunda Online: Latin ka Aksara Sunda jeung Sabalikna</title>'),
    ('Ubah tulisan Latin ke aksara Sunda secara langsung, lengkap dengan pasangan dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.',
     'Robah tulisan Latin jadi aksara Sunda sacara langsung, lengkep jeung pasangan sarta pedaran unggal engang. Bisa sabalikna, jeung bisa dijieun gambar. Gratis.'),
    ('<link rel="canonical" href="https://aksara.terus.in/sunda/">', '<link rel="canonical" href="https://aksara.terus.in/sunda/su/">'),
    ('<meta property="og:locale" content="id_ID">', '<meta property="og:locale" content="su_ID">\n<meta property="og:locale:alternate" content="id_ID">'),
    ('<meta property="og:url" content="https://aksara.terus.in/sunda/">', '<meta property="og:url" content="https://aksara.terus.in/sunda/su/">'),
    ('Alih Aksara Sunda: Latin ⇄ aksara Sunda dengan pasangan', 'Alih Aksara Sunda: Latin ⇄ aksara Sunda jeung pasangan'),
    ('ᮞᮥᮔ᮪ᮓ dan gambar kujang', 'ᮞᮥᮔ᮪ᮓ jeung gambar kujang'),
    ('href="ikon/', 'href="../ikon/'),
    ('src="ikon/', 'src="../ikon/'),
    ('href="site.webmanifest"', 'href="../site.webmanifest"'),
    ('href="fonts/', 'href="../fonts/'),
    ("url('fonts/", "url('../fonts/"),
    ('<script src="transliterasi.js">', '<script src="../transliterasi.js">'),
    ("berkas: 'pola-rereng.js'", "berkas: '../pola-rereng.js'"),
    ("berkas: 'pola-mega.js'", "berkas: '../pola-mega.js'"),

    # ---------- JSON-LD ----------
    ('"@id": "https://aksara.terus.in/sunda/#aplikasi"', '"@id": "https://aksara.terus.in/sunda/su/#aplikasi"'),
    ('"url": "https://aksara.terus.in/sunda/",\n   "description"', '"url": "https://aksara.terus.in/sunda/su/",\n   "description"'),
    ('"operatingSystem": "Semua (berjalan di browser)",\n   "inLanguage": "id"',
     '"operatingSystem": "Sadaya (lumangsung dina browser)",\n   "inLanguage": "su"'),
    ('"Alih aksara Latin ke aksara Sunda"', '"Alih aksara Latin ka aksara Sunda"'),
    ('"Alih aksara aksara Sunda ke Latin"', '"Alih aksara aksara Sunda ka Latin"'),
    ('"Pasangan dan pamaéh"', '"Pasangan jeung pamaéh"'),
    ('"Uraian tiap suku kata"', '"Pedaran unggal engang"'),
    ('"Editor gambar aksara Sunda"', '"Éditor gambar aksara Sunda"'),
    ('"@id": "https://aksara.terus.in/sunda/#tanya"', '"@id": "https://aksara.terus.in/sunda/su/#tanya",\n   "inLanguage": "su"'),
    ('"text": "Aksara Sunda adalah sistem tulisan untuk bahasa Sunda. Bentuk yang diajarkan di sekolah sekarang adalah Aksara Sunda Baku, yang dibakukan di Jawa Barat pada akhir 1990-an dengan bersumber pada aksara Sunda kuna. Hurufnya terdiri atas swara (vokal mandiri), ngalagena (konsonan), rarangkén (tanda yang mengubah bunyi), dan angka."',
     '"text": "Aksara Sunda nyaéta sistem tulisan pikeun basa Sunda. Wangun anu diajarkeun di sakola ayeuna nyaéta Aksara Sunda Baku, anu dibakukeun di Jawa Barat dina ahir taun 1990-an kalawan sumberna tina aksara Sunda kuna. Hurupna diwangun ku swara (vokal mandiri), ngalagena (konsonan), rarangkén (tanda anu ngarobah sora), jeung angka."'),
    ('"text": "Ketik atau tempel tulisan Latin di kotak alih aksara di halaman ini. Aksara Sunda langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya nda = na + pasangan da. Untuk arah sebaliknya, pilih Aksara → Latin."',
     '"text": "Ketik atawa témpélkeun tulisan Latin dina kotak alih aksara di kaca ieu. Aksara Sunda langsung némbongan di gigireunana. Sorot atawa toél engang pikeun ningali pedaranana, contona nda = na + pasangan da. Pikeun arah sabalikna, pilih Aksara → Latin."'),
    ('"text": "Keduanya dipakai untuk konsonan mati di tengah kata, misalnya n pada kata Sunda. Aksara Sunda Baku memakai pamaéh: konsonan mati diberi tanda pamaéh, lalu konsonan berikutnya ditulis biasa. Dengan pasangan, konsonan berikutnya ditulis di bawah konsonan sebelumnya sehingga tulisan lebih ringkas. Alat ini mendukung keduanya."',
     '"text": "Duanana dipaké pikeun konsonan paéh di tengah kecap, contona n dina kecap Sunda. Aksara Sunda Baku maké pamaéh: konsonan paéh dibéré tanda pamaéh, tuluy konsonan saterusna ditulis biasa. Ku pasangan, konsonan saterusna ditulis di handapeun konsonan saméméhna sangkan tulisan leuwih ringkes. Alat ieu ngarojong duanana."'),
    ('"text": "Bahasa Sunda punya tiga bunyi e. Huruf e (pepet) ditulis dengan rarangkén pamepet, é (taling) dengan panéléng, dan eu dengan paneuleung. Di alat ini, ketik é dengan tombol Sisipkan é, atau ketik è yang otomatis menjadi é."',
     '"text": "Basa Sunda boga tilu sora e. Hurup e (pepet) ditulis ku rarangkén pamepet, é (taling) ku panéléng, jeung eu ku paneuleung. Dina alat ieu, ketik é ku tombol Selapkeun é, atawa ketik è anu otomatis jadi é."'),
    ('"text": "Perangkat belum punya font aksara Sunda, atau fontnya tidak mendukung pasangan. Pasang font gratis Sunda Pasangan agar aksara dan pasangannya tampil benar di semua aplikasi. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor di halaman ini."',
     '"text": "Paranti can boga font aksara Sunda, atawa fontna teu ngarojong pasangan. Pasang font gratis Sunda Pasangan sangkan aksara jeung pasanganana némbongan bener dina sakabéh aplikasi. Pikeun dibagikeun ka WhatsApp atawa Instagram, jieun gambar ku éditor di kaca ieu."'),
    ('"text": "Pasang keyboard Keyman Complete Standard Sundanese. Keyboard ini gratis dan tersedia untuk Windows, macOS, Linux, Android, dan iPhone, sehingga aksara Sunda bisa diketik langsung di aplikasi apa pun."',
     '"text": "Pasang keyboard Keyman Complete Standard Sundanese. Keyboard ieu gratis jeung sayogi pikeun Windows, macOS, Linux, Android, jeung iPhone, jadi aksara Sunda bisa diketik langsung dina aplikasi naon waé."'),
    ('"text": "Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server."',
     '"text": "Leres, gratis. Sakabéh prosés lumangsung dina browser, jadi téks anu diketik jeung poto anu diunggah henteu dikirim ka server."'),
    ('"text": "Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga merancang font Sunda Pasangan dan keyboard Keyman Complete Standard Sundanese. Aturan penulisannya mengikuti Panduan Baca Tulis Aksara Sunda. Masukan atau laporan kesalahan bisa dikirim lewat email yang tercantum di halaman ini."',
     '"text": "Situs ieu dijieun ku Mahesa Muhammad Elba, anu ogé ngarancang font Sunda Pasangan jeung keyboard Keyman Complete Standard Sundanese. Aturan nulisna nuturkeun Panduan Baca Tulis Aksara Sunda. Saran atawa laporan kasalahan bisa dikirim ngaliwatan email anu kacantum di kaca ieu."'),

    # ---------- Pertanyaan (HTML dan JSON-LD sekaligus) ----------
    ('Apa itu aksara Sunda?', 'Naon ari aksara Sunda?'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Sunda?', 'Kumaha cara ngarobah tulisan Latin jadi aksara Sunda?'),
    ('Apa bedanya pasangan dan pamaéh dalam aksara Sunda?', 'Naon bédana pasangan jeung pamaéh dina aksara Sunda?'),
    ('Bagaimana menulis e, é, dan eu dalam aksara Sunda?', 'Kumaha nulis e, é, jeung eu dina aksara Sunda?'),
    ('Kenapa aksara Sunda tampil kotak-kotak atau pasangannya tidak muncul?', 'Naha aksara Sunda némbongan kotak-kotak atawa pasanganana teu muncul?'),
    ('Bagaimana cara mengetik aksara Sunda di HP dan komputer?', 'Kumaha cara ngetik aksara Sunda dina HP jeung komputer?'),
    ('Apakah alih aksara Sunda ini gratis dan aman?', 'Naha alih aksara Sunda ieu gratis jeung aman?'),
    ('Siapa yang membuat alih aksara Sunda ini?', 'Saha anu nyieun alih aksara Sunda ieu?'),

    # ---------- CSS ----------
    ("content:'Hasil aksara tampil di sini'", "content:'Hasil aksara némbongan di dieu'"),
    ("content:'Contoh'", "content:'Conto'"),

    # ---------- Hero ----------
    ('<li class="basa"><a href="su/" hreflang="su" lang="su">Basa Sunda</a></li>',
     '<li class="basa"><a href="../" hreflang="id" lang="id">Bahasa Indonesia</a></li>'),
    ('<a class="ganti-basa" href="su/" hreflang="su" lang="su">Basa Sunda</a>',
     '<a class="ganti-basa" href="../" hreflang="id" lang="id">Bahasa Indonesia</a>'),
    ('>Unduh font', '>Undeur font'),
    ('aria-label="Bagian halaman"', 'aria-label="Bagéan kaca"'),
    ('>Huruf</a>', '>Hurup</a>'),
    ('Ketik dalam huruf Latin, aksaranya langsung muncul. Gugus konsonan di tengah kata ditulis dengan pasangan, memakai font Sunda Pasangan.',
     'Ketik ku hurup Latin, aksarana langsung némbongan. Gugus konsonan di tengah kecap ditulis ku pasangan, maké font Sunda Pasangan.'),
    ('>atau pasang keyboard-nya<', '>atawa pasang keyboard-na<'),
    ('keyboard Keyman untuk Windows, macOS, Linux, Android dan iPhone', 'keyboard Keyman pikeun Windows, macOS, Linux, Android jeung iPhone'),
    ('aria-label="Tulis Aksara Sunda di kotak Latin"', 'aria-label="Tulis Aksara Sunda dina kotak Latin"'),

    # ---------- Alat alih aksara ----------
    ('aria-label="Sisipkan é"', 'aria-label="Selapkeun é"'),
    ('title="Sisipkan é"', 'title="Selapkeun é"'),
    ('>Sisipkan é<', '>Selapkeun é<'),
    ('>Kosongkan<', '>Kosongkeun<'),
    ('aria-label="Contoh"', 'aria-label="Conto"'),
    ('Tempel tulisan aksara Sunda di sini, atau ketik memakai tata letak keyboard Complete Standard Sundanese:',
     'Témpélkeun tulisan aksara Sunda di dieu, atawa ketik maké tata perenah keyboard Complete Standard Sundanese:'),
    ("e = pepet, é = taling (ketik è juga bisa), eu = paneuleung. Tanda petik memisahkan suku kata: <b>pir'la</b> tidak jadi panyiku, <b>ma'af</b> jadi",
     "e = pepet, é = taling (ngetik è ogé bisa), eu = paneuleung. Tanda petik misahkeun engang: <b>pir'la</b> henteu jadi panyiku, <b>ma'af</b> jadi"),
    ('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atawa toél engang pikeun ningali cara macana.'),
    ('Sentuh aksara untuk melihat bacaannya.', 'Toél aksara pikeun ningali bacaanana.'),
    ('Salin aksara', 'Tiron aksara'),
    ("'Salin Latin'", "'Tiron Latin'"),
    ('>Buat gambar<', '>Jieun gambar<'),
    ('Cara menulis gugus konsonan', 'Cara nulis gugus konsonan'),
    ('<b>Mau menulis aksara Sunda di aplikasi lain?</b> Pasang keyboard Keyman untuk mengetik, dan font Sunda Pasangan agar pasangannya tampil seperti di sini.',
     '<b>Hoyong nulis aksara Sunda dina aplikasi séjén?</b> Pasang keyboard Keyman pikeun ngetik, jeung font Sunda Pasangan sangkan pasanganana némbongan saperti di dieu.'),
    ('>Ketebalan <span', '>Kandelna <span'),
    ("'Tersalin. Pasang font Sunda Pasangan agar pasangan tampil, atau pakai Buat gambar.'",
     "'Katiron. Pasang font Sunda Pasangan sangkan pasangan némbongan, atawa paké Jieun gambar.'"),
    ("'Tersalin'", "'Katiron'"),
    ("'Teks dipilih, tekan Ctrl/⌘ + C'", "'Téks dipilih, pencét Ctrl/⌘ + C'"),

    # ---------- Editor gambar ----------
    ('Bagikan ke media sosial', 'Bagikeun ka média sosial'),
    ('<h2>Buat gambar aksara</h2>', '<h2>Jieun gambar aksara</h2>'),
    ('Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya. Jadikan gambar saja: unggah foto, geser teksnya ke mana pun, lalu pilih gayanya.',
     'Téks anu ditiron ka WhatsApp atawa Instagram biasana leungiteun pasanganana. Jieun baé gambar: unggah poto, geser téksna ka mana waé, tuluy pilih gayana.'),
    ('Pratinjau gambar. Seret teks untuk memindahkan, bulatan di sudut untuk mengubah ukuran, bulatan di atas untuk memutar. Tombol Delete menghapus teks yang dipilih.',
     'Pratinjo gambar. Sérét téks pikeun mindahkeun, buleudan di juru pikeun ngarobah ukuran, buleudan di luhur pikeun muterkeun. Tombol Delete mupus téks anu dipilih.'),
    ('Seret teks untuk memindahkan. Seret bulatan di sudut untuk memperbesar, bulatan di atas untuk memutar, dan klik × untuk menghapus. Seret bagian kosong untuk menggeser foto.',
     'Sérét téks pikeun mindahkeun. Sérét buleudan di juru pikeun ngagedéan, buleudan di luhur pikeun muterkeun, jeung klik × pikeun mupus. Sérét bagéan kosong pikeun ngageser poto.'),
    ('Bagikan gambar<', 'Bagikeun gambar<'),
    ('>Unduh PNG<', '>Undeur PNG<'),
    ('>Salin gambar<', '>Tiron gambar<'),
    ('>Tampilkan gambar<', '>Témbongkeun gambar<'),
    ('><i></i>Tanpa<', '><i></i>Euweuh<'),
    ('>Kepekatan pola <span', '>Kentelna pola <span'),
    ('>Unggah foto<', '>Unggah poto<'),
    ('>Hapus foto<', '>Pupus poto<'),
    ('>Perbesar foto <span', '>Gedéan poto <span'),
    ('Seret bagian foto yang kosong (bukan teks) untuk memilih area yang tampil.',
     'Sérét bagéan poto anu kosong (lain téks) pikeun milih wewengkon anu némbongan.'),
    ('>Redupkan foto <span', '>Poékan poto <span'),
    ('Tampilkan alamat situs', 'Témbongkeun alamat situs'),
    ('<legend>Teks</legend>', '<legend>Téks</legend>'),
    ('Belum ada teks di gambar. Klik <b>Tambah teks</b> untuk menulis.', 'Can aya téks dina gambar. Klik <b>Tambah téks</b> pikeun nulis.'),
    ('aria-label="Daftar teks"', 'aria-label="Daptar téks"'),
    ('>Tambah teks<', '>Tambah téks<'),
    ('>Hapus teks ini<', '>Pupus téks ieu<'),
    ('>Tulis dalam huruf Latin<', '>Tulis ku hurup Latin<'),
    ('aria-label="Format teks"', 'aria-label="Format téks"'),
    ('title="Tebal (Ctrl+B)" aria-label="Tebal"', 'title="Kandel (Ctrl+B)" aria-label="Kandel"'),
    ('Pilih kata lalu tekan <b>B</b> (tebal) atau <i>I</i> (miring). Di kotak ini tampil sebagai <code>*tebal*</code> dan <code>_miring_</code>.',
     'Pilih kecap tuluy pencét <b>B</b> (kandel) atawa <i>I</i> (miring). Dina kotak ieu némbongan jadi <code>*kandel*</code> jeung <code>_miring_</code>.'),
    ('aria-label="Tampilkan" id="g-jenis"', 'aria-label="Témbongkeun" id="g-jenis"'),
    ('> Pakai pasangan<', '> Paké pasangan<'),
    ('>Bayangan<', '>Kalangkang<'),
    ('>Garis tepi<', '>Garis sisi<'),
    ('>Warna huruf<', '>Warna hurup<'),
    ('title="Warna huruf menyesuaikan latar agar tetap terbaca"', 'title="Warna hurup nyaluyukeun kana latar sangkan tetep kabaca"'),
    ('>Pakai warna yang terbaca<', '>Paké warna anu kabaca<'),
    ('>Ketebalan</label>', '>Kandelna</label>'),
    ('>Putar <span', '>Puter <span'),
    ('>Lurus<', '>Lempeng<'),
    ('aria-label="Perataan"', 'aria-label="Rata"'),
    ('>Kiri<', '>Kénca<'),
    ('>Kanan<', '>Katuhu<'),
    ('>Pengaturan lanjutan<', '>Setélan lanjutan<'),
    ('>Tidak ada<', '>Euweuh<'),
    ('>Kepekatan kotak<', '>Kentelna kotak<'),
    ('>Terakhir dipakai<', '>Panungtung dipaké<'),
    ('aria-label="Kode warna, misalnya 4d7c5f"', 'aria-label="Kode warna, contona 4d7c5f"'),
    ('title="Ambil warna dari mana saja di layar, termasuk dari foto"', 'title="Candak warna ti mana waé dina layar, kaasup tina poto"'),
    ('>Warna lain…<', '>Warna séjén…<'),
    ('alt="Gambar yang akan dibagikan"', 'alt="Gambar anu rék dibagikeun"'),
    ('Pilih tujuan. Gambarnya disalin dulu, lalu situs tujuan terbuka. Tinggal tempel dengan <b>Ctrl+V</b> (<b>⌘V</b> di Mac) di kolom unggahan.',
     'Pilih tujuan. Gambarna ditiron heula, tuluy situs tujuan muka. Tinggal témpélkeun ku <b>Ctrl+V</b> (<b>⌘V</b> dina Mac) dina kolom unggahan.'),
    ('>Simpan gambar<', '>Simpen gambar<'),
    ('>Aplikasi lain…<', '>Aplikasi séjén…<'),
    ('alt="Gambar aksara Sunda hasil editor"', 'alt="Gambar aksara Sunda hasil éditor"'),
    ('>Teks ${i + 1}<', '>Téks ${i + 1}<'),
    ('aria-label="Pilih warna latar sendiri"', 'aria-label="Pilih warna latar sorangan"'),
    ('aria-label="Pilih warna huruf sendiri"', 'aria-label="Pilih warna hurup sorangan"'),
    ("'biru laut'", "'bulao laut'"), ("'hijau daun'", "'héjo daun'"), ("'hijau hutan'", "'héjo leuweung'"),
    ("'merah bata'", "'beureum bata'"), ("'senja'", "'layung'"), ("'putih'", "'bodas'"), ("'arang'", "'areng'"),
    ('`Kontras rendah (${r.toFixed(1)}:1): huruf mungkin sulit dibaca.`', '`Kontras handap (${r.toFixed(1)}:1): hurup bisa jadi hésé dibaca.`'),
    ("'Gambar tersalin. Tempel di WhatsApp, Instagram, atau dokumen.'", "'Gambar katiron. Témpélkeun dina WhatsApp, Instagram, atawa dokumén.'"),
    ("'Penyalinan gambar tidak diizinkan di sini. Pakai Tampilkan gambar.'", "'Niron gambar teu diidinan di dieu. Paké Témbongkeun gambar.'"),
    ("'Gambar diunduh.'", "'Gambar diundeur.'"),
    ("'Gambar tersimpan.'", "'Gambar kasimpen.'"),
    ("'Penyimpanan dibatalkan.'", "'Nyimpen dibolaykeun.'"),
    ("'Tunggu sebentar, lalu coba lagi.'", "'Antosan sakedap, tuluy cobian deui.'"),
    ("'Unduhan tidak tersedia di sini. Pakai Tampilkan gambar.'", "'Undeuran teu sayogi di dieu. Paké Témbongkeun gambar.'"),
    ("const URL_SITUS = 'https://aksara.terus.in/sunda/';", "const URL_SITUS = 'https://aksara.terus.in/sunda/su/';"),
    ("'Ditulis dengan aksara Sunda di aksara.terus.in/sunda'", "'Ditulis ku aksara Sunda di aksara.terus.in/sunda'"),
    ("'Halaman ini dibuka lewat http, jadi peramban mematikan menu berbagi bawaan. Di alamat https (aksara.terus.in) gambar bisa langsung dikirim lewat menu berbagi perangkat.'",
     "'Kaca ieu dibuka ngaliwatan http, jadi panyungsi mareuman ménu babagi bawaan. Dina alamat https (aksara.terus.in) gambar bisa langsung dikirim ngaliwatan ménu babagi paranti.'"),
    ("'Peramban ini belum bisa mengirim gambar langsung ke aplikasi lain.'", "'Panyungsi ieu can bisa ngirim gambar langsung ka aplikasi séjén.'"),
    ("'Menu berbagi perangkat tidak bisa dibuka di sini. Pilih salah satu tujuan di atas.'", "'Ménu babagi paranti teu bisa dibuka di dieu. Pilih salah sahiji tujuan di luhur.'"),
    ('`Pilih ${t.nama} di menu berbagi. Kalau ${t.nama} tidak ada di sana, pasang aplikasi desktopnya, atau klik lagi tombol ini sambil menahan Shift untuk cara salin-tempel lewat web.`',
     '`Pilih ${t.nama} dina ménu babagi. Upama ${t.nama} teu aya di dinya, pasang aplikasi desktop-na, atawa klik deui tombol ieu bari nahan Shift pikeun cara tiron-témpél ngaliwatan web.`'),
    ('`Gambar tersalin. Di ${t.nama}, tempel dengan Ctrl+V (⌘V di Mac).`', '`Gambar katiron. Dina ${t.nama}, témpélkeun ku Ctrl+V (⌘V dina Mac).`'),
    ('`Gambar tersimpan. Di ${t.nama}, unggah dari folder Unduhan.`', '`Gambar kasimpen. Dina ${t.nama}, unggah tina folder Unduhan.`'),
    ("'Gambar tersimpan. Sekarang unggah dari aplikasi tujuan.'", "'Gambar kasimpen. Ayeuna unggah tina aplikasi tujuan.'"),
    ("'Gambar tersalin. Tempel di aplikasi tujuan.'", "'Gambar katiron. Témpélkeun dina aplikasi tujuan.'"),
    ("'Penyalinan gambar tidak diizinkan di sini. Pakai Simpan gambar.'", "'Niron gambar teu diidinan di dieu. Paké Simpen gambar.'"),

    # ---------- Font ----------
    ('Font aksara Sunda yang menampilkan pasangan sebagai huruf utuh di kanan bawah huruf sebelumnya, sesuai <i>Panduan Baca Tulis Aksara Sunda</i>. Tanpa font ini, pasangan biasanya tampil sebagai dua huruf berdampingan dengan tanda pasangan di antaranya.',
     'Font aksara Sunda anu némbongkeun pasangan minangka hurup utuh di katuhu handap hurup saméméhna, luyu jeung <i>Panduan Baca Tulis Aksara Sunda</i>. Tanpa font ieu, pasangan biasana némbongan jadi dua hurup papareng jeung tanda pasangan di antarana.'),
    ('Pasangan untuk semua konsonan, termasuk dengan rarangkén', 'Pasangan pikeun sakabéh konsonan, kaasup jeung rarangkén'),
    ('Empat ketebalan (Regular, Medium, SemiBold, Bold) dan satu font variabel', 'Opat kandel (Regular, Medium, SemiBold, Bold) jeung hiji font variabel'),
    ('Jarak antarhuruf diatur optis agar enak dibaca', 'Jarak antarhurup diatur sacara optis sangkan merenah dibaca'),
    ('Gratis untuk pribadi maupun komersial', 'Gratis pikeun pribadi boh komersial'),
    ('>Unduh versi 1.102 <', '>Undeur vérsi 1.102 <'),
    ('>Lihat di GitHub<', '>Tingali di GitHub<'),
    ('Klik dua kali berkas .ttf, lalu pilih Install Font.', 'Klik dua kali file .ttf, tuluy pilih Install Font.'),
    ('Klik kanan berkas .ttf, lalu pilih Install.', 'Klik katuhu file .ttf, tuluy pilih Install.'),
    ('sudah menyertakan font ini.', 'geus ngawengku font ieu.'),
    ('kata berpasangan dari kotak alih aksara', 'kecap nu mibanda pasangan tina kotak alih aksara'),
    ('Perhatikan huruf setelah tanda pasangan: di font biasa ia berdiri sejajar dan tertimpa tanda kecil berbentuk +, di Sunda Pasangan ia turun ke kanan bawah seperti tulisan tangan.',
     'Titénan hurup sanggeus tanda pasangan: dina font biasa éta hurup nangtung sajajar jeung katindihan tanda leutik wangun +, dina Sunda Pasangan éta hurup turun ka katuhu handap saperti tulisan leungeun.'),
    ('aria-label="Empat ketebalan"', 'aria-label="Opat kandel"'),

    # ---------- Keyboard ----------
    ('Font membuat aksara tampil benar; keyboard ini membuatnya bisa ditulis di mana saja: dokumen, pesan, media sosial, sampai situs web. Sudah resmi ada di katalog Keyman, dan sudah menyertakan font Sunda Pasangan.',
     'Font ngajadikeun aksara némbongan bener; keyboard ieu ngajadikeun aksara bisa ditulis di mana waé: dokumén, pesen, média sosial, nepi ka situs web. Geus resmi aya dina katalog Keyman, sarta geus ngawengku font Sunda Pasangan.'),
    ('Lengkap: semua huruf dan tanda aksara Sunda, termasuk 18 karakter yang belum ada di keyboard Sunda sebelumnya',
     'Lengkep: sakabéh hurup jeung tanda aksara Sunda, kaasup 18 karakter anu can aya dina keyboard Sunda saméméhna'),
    ('Mudah dihafal: tombol mengikuti bunyi Latin,', 'Gampang diapalkeun: tombol nuturkeun sora Latin,'),
    ('Pasangan cukup dengan satu tombol', 'Pasangan cukup ku hiji tombol'),
    ('Ada papan ketik sentuh untuk ponsel dan tablet', 'Aya papan ketik toél pikeun HP jeung tablét'),
    ('aria-label="Tersedia untuk"', 'aria-label="Sayogi pikeun"'),
    ('>Coba keyboard-nya di sini<', '>Cobian keyboard-na di dieu<'),
    ('Ketik dengan keyboard komputermu atau klik tombol di bawah. Coba', 'Ketik ku keyboard komputer anjeun atawa klik tombol di handap. Cobian'),
    ('untuk swara dan rarangkén,', 'pikeun swara jeung rarangkén,'),
    ('untuk huruf kuna dan bindu.', 'pikeun hurup kuna jeung bindu.'),
    ('Alt kanan', 'Alt katuhu'),
    ('<small>Hapus</small>', '<small>Pupus</small>'),

    # ---------- Paribasa ----------
    ('</span> Teks contoh</p>', '</span> Conto téks</p>'),
    ('Teks pengisi untuk mencoba font, poster atau tata letak, dirangkai dari paribasa Sunda. Paragraf pertama selalu memuat semua huruf yang ada dalam paribasa.',
     'Téks eusian pikeun nyobaan font, poster atawa tata perenah, dirangkay tina paribasa Sunda. Paragraf kahiji salawasna ngawengku sakabéh hurup anu aya dina paribasa.'),
    ('aria-label="Tampilan"', 'aria-label="Pintonan"'),
    ('>Keduanya<', '>Duanana<'),
    ('>Acak lagi<', '>Acak deui<'),
    ('>Salin teks<', '>Tiron téks<'),
    ('<b>Huruf yang tercakup</b>', '<b>Hurup anu kawengku</b>'),
    ('Huruf yang pudar belum ada dalam paribasa: huruf serapan (fa, qa, va, xa, za, kha, sya) serta pamingkal dan panyiku.',
     'Hurup anu kulem can aya dina paribasa: hurup serepan (fa, qa, va, xa, za, kha, sya) ogé pamingkal jeung panyiku.'),
    ("? 'ada' : 'belum ada'", "? 'aya' : 'can aya'"),
    ('.length} dari ${SEMUA.length}', '.length} tina ${SEMUA.length}'),

    # ---------- Huruf ----------
    ('<h2>Huruf dan rarangkén</h2>', '<h2>Hurup jeung rarangkén</h2>'),
    ('<small>tanda vokal dan konsonan</small>', '<small>tanda vokal jeung konsonan</small>'),

    # ---------- Tanya jawab ----------
    ('Tanya jawab seputar aksara Sunda', 'Tanya jawab ngeunaan aksara Sunda'),
    ('Aksara Sunda adalah sistem tulisan untuk bahasa Sunda. Bentuk yang diajarkan di sekolah sekarang adalah <b>Aksara Sunda Baku</b>, yang dibakukan di Jawa Barat pada akhir 1990-an dengan bersumber pada aksara Sunda kuna. Hurufnya terdiri atas',
     'Aksara Sunda nyaéta sistem tulisan pikeun basa Sunda. Wangun anu diajarkeun di sakola ayeuna nyaéta <b>Aksara Sunda Baku</b>, anu dibakukeun di Jawa Barat dina ahir taun 1990-an kalawan sumberna tina aksara Sunda kuna. Hurupna diwangun ku'),
    ('rarangkén</a>, dan angka.', 'rarangkén</a>, jeung angka.'),
    ('Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Sunda langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>nda</i> = na + pasangan da. Untuk arah sebaliknya, pilih',
     'Ketik atawa témpélkeun tulisan Latin dina <a href="#alat">kotak alih aksara</a>. Aksara Sunda langsung némbongan di gigireunana. Sorot atawa toél engang pikeun ningali pedaranana, contona <i>nda</i> = na + pasangan da. Pikeun arah sabalikna, pilih'),
    ('Keduanya dipakai untuk konsonan mati di tengah kata, misalnya <i>n</i> pada kata <i>Sunda</i>. Aksara Sunda Baku memakai <b>pamaéh</b>:',
     'Duanana dipaké pikeun konsonan paéh di tengah kecap, contona <i>n</i> dina kecap <i>Sunda</i>. Aksara Sunda Baku maké <b>pamaéh</b>:'),
    ('. Dengan <b>pasangan</b>, konsonan berikutnya ditulis di bawah konsonan sebelumnya sehingga lebih ringkas:',
     '. Ku <b>pasangan</b>, konsonan saterusna ditulis di handapeun konsonan saméméhna sangkan leuwih ringkes:'),
    ('. Alat ini mendukung keduanya.</p>', '. Alat ieu ngarojong duanana.</p>'),
    ('Bahasa Sunda punya tiga bunyi e. <b>e</b> (pepet) ditulis dengan pamepet', 'Basa Sunda boga tilu sora e. <b>e</b> (pepet) ditulis ku pamepet'),
    (', <b>é</b> (taling) dengan panéléng', ', <b>é</b> (taling) ku panéléng'),
    (', dan <b>eu</b> dengan paneuleung', ', jeung <b>eu</b> ku paneuleung'),
    ('Perangkat belum punya font aksara Sunda, atau fontnya tidak mendukung pasangan. Pasang font gratis', 'Paranti can boga font aksara Sunda, atawa fontna teu ngarojong pasangan. Pasang font gratis'),
    ('agar aksara dan pasangannya tampil benar di semua aplikasi. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.',
     'sangkan aksara jeung pasanganana némbongan bener dina sakabéh aplikasi. Pikeun dibagikeun ka WhatsApp atawa Instagram, jieun gambar ku <a href="#gambar">éditor gambar</a>.'),
    ('Complete Standard Sundanese</a>. Keyboard ini gratis dan tersedia untuk Windows, macOS, Linux, Android, dan iPhone, sehingga aksara Sunda bisa diketik langsung di aplikasi apa pun.',
     'Complete Standard Sundanese</a>. Keyboard ieu gratis jeung sayogi pikeun Windows, macOS, Linux, Android, jeung iPhone, jadi aksara Sunda bisa diketik langsung dina aplikasi naon waé.'),
    ('<p>Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.</p>',
     '<p>Leres, gratis. Sakabéh prosés lumangsung dina browser, jadi téks anu diketik jeung poto anu diunggah henteu dikirim ka server.</p>'),
    ('alt="Foto Mahesa Muhammad Elba"', 'alt="Poto Mahesa Muhammad Elba"'),
    ('<p>Situs ini dibuat oleh <b>Mahesa Muhammad Elba</b>, yang juga merancang font', '<p>Situs ieu dijieun ku <b>Mahesa Muhammad Elba</b>, anu ogé ngarancang font'),
    ('</a> dan keyboard Keyman <a', '</a> jeung keyboard Keyman <a'),
    ('Aturan penulisannya mengikuti <i>Panduan Baca Tulis Aksara Sunda</i>. Masukan atau laporan kesalahan bisa dikirim ke',
     'Aturan nulisna nuturkeun <i>Panduan Baca Tulis Aksara Sunda</i>. Saran atawa laporan kasalahan bisa dikirim ka'),

    # ---------- Kaki halaman ----------
    ('Dibuat oleh <a', 'Dijieun ku <a'),
    ('Agar aksara hasil salinan tampil dengan pasangan di aplikasi lain, pasang fontnya dari halaman',
     'Sangkan aksara hasil tironan némbongan jeung pasanganana dina aplikasi séjén, pasang fontna tina kaca'),
    ('Untuk mengetik langsung, pakai keyboard Keyman', 'Pikeun ngetik langsung, paké keyboard Keyman'),
    ('<b>Bagikan situs ini:</b>', '<b>Bagikeun situs ieu:</b>'),
    (enc(BAGI_ID), enc(BAGI_SU)),
    (enc(URL_ID), enc(URL_SU)),
    ('Salin tautan', 'Tiron tautan'),
    ("'Tautan tersalin'", "'Tautan katiron'"),
    ('>Pengaturan privasi<', '>Setélan privasi<'),
    ('Gambar kujang ditelusuri dari', 'Gambar kujang disusud tina'),
    ('Pola latar Mega Mendung dari', 'Pola latar Mega Mendung tina'),
    (', diwarnai ulang.', ', diwarnaan deui.'),
    ('Pola Rereng Kujang dari', 'Pola Rereng Kujang tina'),
    ('<b id="izin-judul">Boleh kami menghitung kunjunganmu?</b> Kami memakai Google Analytics untuk mengetahui fitur mana yang dipakai, misalnya berapa orang mengunduh font. Teks dan foto yang kamu buat tidak ikut terkirim.',
     '<b id="izin-judul">Kénging kami ngitung kunjungan anjeun?</b> Kami maké Google Analytics pikeun nyaho fitur mana anu dipaké, contona sabaraha jalma anu ngundeur font. Téks jeung poto anu ku anjeun dijieun henteu milu dikirim.'),
    ('id="izin-ya">Boleh<', 'id="izin-ya">Mangga<'),
    ('id="izin-tidak">Tidak<', 'id="izin-tidak">Henteu<'),
]

# Tautan ganti bahasa sedang disembunyikan di index.html (versi Sunda belum diumumkan).
# Untuk mengaktifkannya lagi, tambahkan kembali ke index.html:
#   <head>: <link rel="alternate" hreflang="id|su|x-default" ...> (id dan x-default ke /sunda/, su ke /sunda/su/)
#   nav.atas, sebelum tombol Unduh font: <li class="basa"><a href="su/" hreflang="su" lang="su">Basa Sunda</a></li>
#   awal nav.bagian: <a class="ganti-basa" href="su/" hreflang="su" lang="su">Basa Sunda</a>
# lalu hapus baris noindex di bawah, dan tambahkan /sunda/su/ ke sitemap.
SEMBUNYI = True
OPSIONAL = {
    '<li class="basa"><a href="su/" hreflang="su" lang="su">Basa Sunda</a></li>',
    '<a class="ganti-basa" href="su/" hreflang="su" lang="su">Basa Sunda</a>',
}
if SEMBUNYI:
    T.insert(0, ('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, nofollow">'))

def main():
    t = open(os.path.join(AKAR, 'index.html'), encoding='utf-8').read()
    hilang = []
    for asal, ganti in T:
        if asal not in t:
            if asal in OPSIONAL:
                continue
            hilang.append(asal)
            continue
        t = t.replace(asal, ganti)
    if hilang:
        print('Teks asal tidak ditemukan (perbarui terjemahannya):', file=sys.stderr)
        for h in hilang:
            print('  -', h[:120], file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.join(AKAR, 'su'), exist_ok=True)
    tujuan = os.path.join(AKAR, 'su', 'index.html')
    open(tujuan, 'w', encoding='utf-8').write(t)
    print('Ditulis:', os.path.relpath(tujuan, AKAR))

if __name__ == '__main__':
    main()
