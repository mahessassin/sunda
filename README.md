# Alih Aksara Sunda

Kode sumber situs **[aksara.terus.in/sunda](https://aksara.terus.in/sunda/)**: alat dan materi gratis untuk menulis dan belajar aksara Sunda.

- **Alih aksara**: ubah tulisan Latin ke aksara Sunda dan sebaliknya, dengan pasangan atau pamaéh, lalu jadikan gambar.
- **Dokumen**: tulis dokumen panjang dalam aksara Sunda, lengkap dengan judul, daftar, tebal/miring, tautan, dan gambar, lalu cetak atau simpan PDF. Dokumen hanya disimpan di perangkat pengguna.
- **Belajar**: 7 pelajaran singkat, dari swara sampai membaca paribasa.
- **Bacaan**: kakawihan (lagu anak Sunda) dalam aksara Sunda, lengkap dengan arti.
- **Lembar kerja**: pembuat soal latihan untuk dicetak, dengan kunci jawaban.
- **Namaku**: kartu nama, label buku, pembatas, dan stiker bertuliskan nama dalam aksara Sunda.

Aksara ditampilkan dengan font **[Sunda Pasangan](https://github.com/mahessassin/sunda-pasangan)**, yang menulis pasangan di bawah huruf seperti dalam tulisan tangan.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa, tanpa proses build. Mesin alih aksara ada di `transliterasi.js`. Beberapa halaman dibuat oleh skrip di `_alat/`:

| Skrip | Fungsinya |
|---|---|
| `_alat/menu.py` | Memasang menu atas di semua halaman berbahasa Indonesia |
| `_alat/buat-bacaan.py` | Membuat halaman bacaan dari data kakawihan |
| `_alat/buat-su.py` | Membuat versi bahasa Sunda dari `index.html` |

Semua pengolahan teks terjadi di browser pengguna. Tidak ada teks atau nama yang dikirim ke server.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0. Boleh dipakai dan dicetak untuk sekolah, asal mencantumkan nama pembuat dan tidak dijual.
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
