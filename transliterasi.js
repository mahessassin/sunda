/*!
 * Alih aksara Sunda: mesin alih aksara Latin ⇄ aksara Sunda
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/sunda
 */
// Alih aksara Latin ⇄ aksara Sunda (Unicode), untuk font Sunda Pasangan.
// Gugus konsonan di tengah kata ditulis dengan pasangan (U+1BAB),
// atau dengan pamaéh (U+1BAA) bila mode baku dipilih.
(function (root) {
  const NGALAGENA = {
    k: 'ᮊ', q: 'ᮋ', g: 'ᮌ', ng: 'ᮍ', c: 'ᮎ', j: 'ᮏ', z: 'ᮐ', ny: 'ᮑ',
    t: 'ᮒ', d: 'ᮓ', n: 'ᮔ', p: 'ᮕ', f: 'ᮖ', v: 'ᮗ', b: 'ᮘ', m: 'ᮙ',
    y: 'ᮚ', r: 'ᮛ', l: 'ᮜ', w: 'ᮝ', s: 'ᮞ', x: 'ᮟ', h: 'ᮠ', kh: 'ᮮ', sy: 'ᮯ'
  };
  const SWARA = { a: 'ᮃ', i: 'ᮄ', u: 'ᮅ', 'é': 'ᮆ', o: 'ᮇ', e: 'ᮈ', eu: 'ᮉ' };
  const VOKAL = { a: '', i: 'ᮤ', u: 'ᮥ', 'é': 'ᮦ', o: 'ᮧ', e: 'ᮨ', eu: 'ᮩ' };
  const AKHIR = { ng: 'ᮀ', r: 'ᮁ', h: 'ᮂ' };      // panyecek, panglayar, pangwisad
  const SISIP = { y: 'ᮡ', r: 'ᮢ', l: 'ᮣ' };       // pamingkal, panyakra, panyiku
  const PAMAEH = '᮪', PASANGAN = '᮫';
  const ANGKA = '᮰᮱᮲᮳᮴᮵᮶᮷᮸᮹';

  const NAMA_VOKAL = { i: 'panghulu', u: 'panyuku', 'é': 'panéléng', o: 'panolong', e: 'pamepet', eu: 'paneuleung' };
  const NAMA_AKHIR = { ng: 'panyecek', r: 'panglayar', h: 'pangwisad' };
  const NAMA_SISIP = { y: 'pamingkal', r: 'panyakra', l: 'panyiku' };

  const TOKEN = /eu|ng|ny|kh|sy|[aiuéoe]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|[\s\S]/g;

  function siapkan(teks) {
    return teks.normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')   // .e = é (taling), pintasan untuk keyboard tanpa é
      .replace(/[èëê]/g, m => (m === 'è' ? 'é' : 'e'));
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  // Bagian yang bukan huruf (spasi, tanda baca) mendapat k = ''.
  // pasangan: true = gugus konsonan memakai pasangan, false = pamaéh
  function analisisInti(teks, { pasangan = true } = {}) {
    const t = siapkan(teks).match(TOKEN) || [];
    const sambung = pasangan ? PASANGAN : PAMAEH;
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false, putus = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      const lanjutVokal = lanjut in VOKAL;

      if (x in VOKAL) {
        if (mati) tambah(VOKAL[x], x, x === 'a' ? '' : `${NAMA_VOKAL[x]} (${x})`);
        else baru(SWARA[x], x, `swara ${x}`);
        mati = false; sesudahVokal = true; putus = false;
        continue;
      }

      if (x in NGALAGENA) {
        if (mati) {
          if (x in SISIP && lanjutVokal && !putus) {
            tambah(SISIP[x], x, `${NAMA_SISIP[x]} (${x})`);          // bra, putra
          } else {
            tambah(sambung + NGALAGENA[x], x,                          // Sunda → ᮞᮥᮔ᮫ᮓ
              pasangan ? `pasangan ${x}a` : `pamaéh, lalu ${x}a`);
          }
        } else if (x in AKHIR && sesudahVokal && !lanjutVokal) {
          tambah(AKHIR[x], x, `${NAMA_AKHIR[x]} (${x})`);              // tangga, karya, bodoh
          sesudahVokal = false; putus = false;
          continue;
        } else {
          baru(NGALAGENA[x], x, `${x}a`);
        }
        mati = true; sesudahVokal = false; putus = false;
        continue;
      }

      // Bukan huruf: tutup konsonan yang masih mati.
      if (x === "'" && mati) { putus = true; continue; }  // pemisah suku kata
      if (mati) tambah(PAMAEH, '', 'pamaéh');
      mati = false; sesudahVokal = false; putus = false;
      if (/^[0-9]+$/.test(x)) {
        seg.push({ a: '|' + [...x].map(d => ANGKA[d]).join('') + '|', l: x, k: ['angka'] });
      } else if (x !== "'") {
        seg.push({ a: x, l: x, k: [] });
      }
      cur = null;
    }
    if (mati) tambah(PAMAEH, '', 'pamaéh');
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Sunda → Latin
  const BALIK_K = Object.fromEntries(Object.entries(NGALAGENA).map(([l, a]) => [a, l]));
  const BALIK_SWARA = Object.fromEntries(Object.entries(SWARA).map(([l, a]) => [a, l]));
  const BALIK_VOKAL = Object.fromEntries(Object.entries(VOKAL).filter(([l]) => l !== 'a').map(([l, a]) => [a, l]));
  const BALIK_AKHIR = Object.fromEntries(Object.entries(AKHIR).map(([l, a]) => [a, l]));
  const BALIK_SISIP = { 'ᮡ': 'y', 'ᮢ': 'r', 'ᮣ': 'l', 'ᮬ': 'm', 'ᮭ': 'w' };
  const KUNA = { 'ᮻ': ['r', 'eu'], 'ᮼ': ['l', 'eu'], 'ᮽ': ['bh', 'a'] };   // reu, leu, bha
  const MATI_KUNA = { 'ᮾ': 'k', 'ᮿ': 'm' };                                // k dan m akhir

  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v + suku.f; suku = null; } };
    for (const c of teks.normalize('NFC')) {
      if (c in BALIK_K) { tutup(); suku = { c: BALIK_K[c], v: 'a', f: '' }; }
      else if (c in KUNA) { tutup(); suku = { c: KUNA[c][0], v: KUNA[c][1], f: '' }; }
      else if (suku && c in BALIK_SISIP) suku.c += BALIK_SISIP[c];
      else if (suku && c in BALIK_VOKAL) suku.v = BALIK_VOKAL[c];
      else if (suku && (c === PAMAEH || c === PASANGAN)) suku.v = '';
      else if (c in BALIK_AKHIR) { if (suku) suku.f += BALIK_AKHIR[c]; else out += BALIK_AKHIR[c]; }
      else if (c in MATI_KUNA) { tutup(); out += MATI_KUNA[c]; }
      else if (c in BALIK_SWARA) { tutup(); out += BALIK_SWARA[c]; }
      else if (ANGKA.includes(c)) { tutup(); out += ANGKA.indexOf(c); }
      else if (c === 'ᮺ') { tutup(); out += "'"; }
      else { tutup(); out += c; }
    }
    tutup();
    // Angka aksara ditulis di antara garis: |᮲᮰᮲᮶| → 2026
    out = out.replace(/\|(\d+)\|/g, '$1');
    // Huruf besar di awal kalimat
    return out.replace(/(^|[.!?]\s+|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Sunda',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/sunda',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraSunda = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, NGALAGENA, SWARA, VOKAL, AKHIR, SISIP, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraSunda;
})(typeof window !== 'undefined' ? window : globalThis);
