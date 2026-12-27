/*!
 * Ketik aksara Sunda langsung seperti keyboard Keyman, plus keyboard aksara di layar.
 * Tata letak utama "Baku" = Complete Sundanese (sundanese_complete.kmn, berdasar Sunda Baku karya Ilham Nurwansah).
 * Pilihan "Fonetis" = aturan sunda_lengkap.kmn (mode pamaéh) dan sunda_pasangan.kmn (mode pasangan).
 * © 2026 Mahesa Muhammad Elba
 */
(function () {
  'use strict';
  const U = c => String.fromCharCode(c);
  const r = (a, b) => { const s = []; for (let c = a; c <= b; c++) s.push(U(c)); return s; };

  // ---------- Data (sama dengan store() di sunda_lengkap.kmn) ----------
  const PAMAEH = U(0x1BAA), PASANGAN = U(0x1BAB);
  const C = new Set([...r(0x1B8A, 0x1BA0), U(0x1BAE), U(0x1BAF), U(0x1BBD)]);
  const MED = new Set(r(0x1BA1, 0x1BA3));
  const VEND = new Set([...C, ...MED, ...r(0x1BA4, 0x1BA9), ...r(0x1B83, 0x1B89), U(0x1BBB), U(0x1BBC), U(0x1BAC), U(0x1BAD)]);
  const CKEY = 'kqgcjztdnpfvbmylwsxhr' + 'CDFGJPQSTVWXYZ';
  const COUT = [0x1B8A, 0x1B8B, 0x1B8C, 0x1B8E, 0x1B8F, 0x1B90, 0x1B92, 0x1B93, 0x1B94, 0x1B95, 0x1B96, 0x1B97, 0x1B98,
    0x1B99, 0x1B9A, 0x1B9C, 0x1B9D, 0x1B9E, 0x1B9F, 0x1BA0, 0x1B9B,
    0x1B8E, 0x1B93, 0x1B96, 0x1B8C, 0x1B8F, 0x1B95, 0x1B8B, 0x1B9E, 0x1B92, 0x1B97, 0x1B9D, 0x1B9F, 0x1B9A, 0x1B90].map(U);
  const VKEY = 'iuoeEIOU';
  const VSIGN = [0x1BA4, 0x1BA5, 0x1BA7, 0x1BA8, 0x1BA6, 0x1BA4, 0x1BA7, 0x1BA5].map(U);
  const VIND = [0x1B84, 0x1B85, 0x1B87, 0x1B88, 0x1B86, 0x1B84, 0x1B87, 0x1B85].map(U);
  const KS = new Set([U(0x1BAE), U(0x1BAF)]);
  const MOUT = { y: U(0x1B9A), r: U(0x1B9B), l: U(0x1B9C) };
  const MEDKEY = { y: U(0x1BA1), r: U(0x1BA2), l: U(0x1BA3) };
  const SUB = new Set([U(0x1BAC), U(0x1BAD)]);
  const FIN = { [U(0x1B80)]: U(0x1B8D), [U(0x1B81)]: U(0x1B9B), [U(0x1B82)]: U(0x1BA0) };
  const KHUSUS = { N: U(0x1B80), H: U(0x1B82), R: U(0x1BBB), L: U(0x1BBC), B: U(0x1BBD) + PAMAEH, K: U(0x1BBE), M: U(0x1BBF), A: U(0x1BBA), '\\': PAMAEH };
  const BINDU = { 1: 0x1CC0, 2: 0x1CC1, 3: 0x1CC2, 4: 0x1CC3, 5: 0x1CC4, 6: 0x1CC5, 7: 0x1CC6, 8: 0x1CC7 };
  const NA = U(0x1B94), KA = U(0x1B8A), SA = U(0x1B9E), LA = U(0x1B9C), RA = U(0x1B9B), YA = U(0x1B9A);

  // ---------- Mesin aturan ----------
  // ctx: teks sebelum kursor; k: tombol; pasangan: mode pasangan; sep: pemisah ` sedang aktif.
  // Hasil: { hapus: jumlah karakter sebelum kursor yang diganti, sisip: teks baru, sep: pemisah aktif sesudahnya }
  // atau null bila tombol tidak punya aturan (karakter biasa diketik apa adanya).
  function tekan(ctx, k, pasangan, sep) {
    if ('éèêÉÈÊ'.includes(k)) k = 'E';   // é yang diketik langsung = tombol E
    const c = [...ctx];
    const a1 = c[c.length - 1], a2 = c[c.length - 2], a3 = c[c.length - 3];
    const hasil = (hapus, sisip, sepBaru = false) => ({ hapus, sisip, sep: sepBaru });

    if (k === '`') return sep ? hasil(0, '`') : hasil(0, '', true);
    if (sep) {
      // Pemisah memutus konteks: aturan otomatis tidak melihat huruf sebelumnya
      if (BINDU[k]) return hasil(0, U(BINDU[k]));
      if (k === 'm') return hasil(0, U(0x1BAC));
      if (k === 'w') return hasil(0, U(0x1BAD));
      return tekan('', k, pasangan, false);
    }
    const mati = a1 === PAMAEH;

    // --- vokal
    if (k === 'a') {
      if (mati && (C.has(a2) || MED.has(a2))) return hasil(2, a2);
      if (mati) return hasil(1, '');
      if (FIN[a1]) return hasil(1, FIN[a1]);
      if (SUB.has(a1)) return hasil(0, '');
      return hasil(0, U(0x1B83));
    }
    const vi = VKEY.indexOf(k);
    if (vi >= 0) {
      if (mati) return hasil(1, VSIGN[vi]);
      if (FIN[a1]) return hasil(1, FIN[a1] + VSIGN[vi]);
      if (SUB.has(a1)) return hasil(0, VSIGN[vi]);
      if (k === 'u' && a1 === U(0x1BA8)) return hasil(1, U(0x1BA9));
      if (k === 'u' && a1 === U(0x1B88)) return hasil(1, U(0x1B89));
      return hasil(0, VIND[vi]);
    }

    // --- konsonan
    if (k === 'g' && mati && a2 === NA && VEND.has(a3)) return hasil(2, U(0x1B80));          // panyecek
    if (mati && a2 === NA && k === 'g') return hasil(2, U(0x1B8D) + PAMAEH);                  // ng
    if (mati && a2 === NA && k === 'y') return hasil(2, U(0x1B91) + PAMAEH);                  // ny
    if (mati && a2 === KA && k === 'h') return hasil(2, U(0x1BAE) + PAMAEH);                  // kh
    if (mati && a2 === SA && k === 'y') return hasil(2, U(0x1BAF) + PAMAEH);                  // sy
    if (mati && MOUT[k]) {
      const kembar = (a2 === LA && k === 'l') || (a2 === RA && k === 'r') || (a2 === YA && k === 'y');
      if (KS.has(a2) || kembar)                                                                // kha/sya dan huruf kembar
        return pasangan ? hasil(1, PASANGAN + MOUT[k] + PAMAEH) : hasil(0, MOUT[k] + PAMAEH);
      if (C.has(a2)) return hasil(1, MEDKEY[k] + PAMAEH);                                     // pamingkal, panyakra, panyiku
    }
    const ci = CKEY.indexOf(k);
    if (pasangan && mati && C.has(a2) && ci >= 0) return hasil(1, PASANGAN + COUT[ci] + PAMAEH); // pasangan otomatis
    if (VEND.has(a1) && k === 'r') return hasil(0, U(0x1B81));                                // panglayar
    if (VEND.has(a1) && k === 'h') return hasil(0, U(0x1B82));                                // pangwisad
    if (ci >= 0) return hasil(0, COUT[ci] + PAMAEH);

    // --- huruf khusus, pasangan manual, angka
    if (KHUSUS[k]) return hasil(0, KHUSUS[k]);
    if (k === '|') return mati ? hasil(1, PASANGAN) : hasil(0, PASANGAN);
    if (k >= '0' && k <= '9') return hasil(0, U(0x1BB0 + +k));
    return null;
  }
  window.KetikSunda = { tekan };

  // ---------- Tata letak Sunda Baku (sundanese_complete.kmn): satu tombol = satu huruf ----------
  // Keyboard fisik: kode tombol → [biasa, Shift, AltGr/Option]
  const FISIK = {};
  const pasang = (daftarStr, i) => daftarStr.split(' ').forEach(p => {
    const [kunci, ...isi] = [...p];
    const kode = /[a-z]/.test(kunci) ? 'Key' + kunci.toUpperCase() : /[0-9]/.test(kunci) ? 'Digit' + kunci : { '[': 'BracketLeft', ']': 'BracketRight', ';': 'Semicolon', '\\': 'Backslash' }[kunci];
    (FISIK[kode] ||= [null, null, null])[i] = isi.join('');
  });
  pasang('qᮋ wᮝ eᮨ rᮛ tᮒ yᮚ uᮥ iᮤ oᮧ pᮕ [ᮦ ]ᮩ aᮃ sᮞ dᮓ fᮖ gᮌ hᮠ jᮏ kᮊ lᮜ ;᮪ zᮐ xᮟ cᮎ vᮗ bᮘ nᮔ mᮙ \\᮫ 1᮱ 2᮲ 3᮳ 4᮴ 5᮵ 6᮶ 7᮷ 8᮸ 9᮹ 0᮰', 0);
  pasang('aᮃ hᮂ jᮑ ]ᮉ [ᮆ oᮇ iᮄ uᮅ gᮍ nᮀ lᮣ yᮡ rᮢ eᮈ qᮁ kᮮ sᮯ mᮬ wᮭ', 1);
  pasang('rᮻ lᮼ bᮽ kᮾ mᮿ aᮺ 1᳀ 2᳁ 3᳂ 4᳃ 5᳄ 6᳅ 7᳆ 8᳇', 2);
  // Hasil satu tombol fisik; null = biarkan browser (tanda baca, angka ber-Shift, dst.)
  function hasilFisik(kode, shift, alt) {
    const t = FISIK[kode]; if (!t) return null;
    if (alt) return t[2];
    if (shift) return t[1] ?? (kode.startsWith('Key') ? t[0] : null);   // huruf ber-Shift tanpa aturan = huruf biasa (Caps Lock tetap jalan)
    return t[0];
  }

  // Keyboard sentuh, sama dengan sundanese_complete.keyman-touch-layout.
  // Token: huruf[pilihan tekan lama]; @lapis:label = pindah lapis; ⌫ ␣ ↵ = hapus, spasi, baris baru.
  const SENTUH = {
    tablet: {
      default: ['ᮁ ᮨ ᮩ ᮦ ᮣ ᮢ ᮧ ᮥ ᮤ ᮂ ᮀ ᮡ', 'ᮉ ᮈ ᮋ ᮝ[ᮭ] ᮛ[ᮻ] ᮒ ᮚ ᮕ ᮍ ᮑ ᮄ ᮅ', 'ᮃ[ᮺ] ᮞ[ᮯ] ᮓ ᮖ ᮌ ᮠ ᮏ ᮊ[ᮮᮾ] ᮜ[ᮼ] ᮪[᮫] ᮆ ᮇ', '@shift:᮱᮲᮳ ᮐ ᮟ ᮎ ᮗ ᮘ[ᮽ] ᮔ ᮙ[ᮬᮿ] , . ⌫', '␣ ↵'],
      shift: ['᮱[᳀] ᮲[᳁] ᮳[᳂] ᮴[᳃] ᮵[᳄] ᮶[᳅] ᮷[᳆] ᮸[᳇] ᮹ ᮰', '! # % ^ & * - _ = + Rp $', '; : { } ( ) — \\ " \' ~ €', '@default:ᮃᮘᮎ @ [ ] < > ? / , . ⌫', '␣ ↵']
    },
    ponsel: {
      default: ['ᮊ[ᮮᮾ] ᮌ ᮍ ᮎ ᮏ ᮑ ᮒ ᮓ ᮔ[ᮀ] ᮕ', 'ᮘ[ᮽ] ᮙ[ᮬᮿ] ᮚ[ᮡ] ᮛ[ᮢᮁᮻ] ᮜ[ᮣᮼ] ᮝ[ᮭ] ᮞ[ᮯ] ᮠ[ᮂ] ᮃ[ᮺ] ᮪[᮫]', '@shift:⇧ ᮤ ᮥ ᮦ ᮧ ᮨ ᮩ , ⌫', '@numeric:᮱᮲᮳ ␣ . ↵'],
      shift: ['ᮖ ᮗ ᮋ ᮟ ᮐ ᮮ ᮯ ᮽ ᮬ ᮭ', 'ᮄ ᮅ ᮆ ᮇ ᮈ ᮉ ᮀ ᮁ ᮂ ᮺ', '@default:⇧ ᮡ ᮢ ᮣ ᮻ ᮼ ᮾ ᮿ ⌫', '@numeric:᮱᮲᮳ ␣ . ↵'],
      numeric: ['᮱[᳀] ᮲[᳁] ᮳[᳂] ᮴[᳃] ᮵[᳄] ᮶[᳅] ᮷[᳆] ᮸[᳇] ᮹ ᮰', '- / : ; ( ) Rp $ " \'', '@symbol:#+= , ? ! — @ & = ⌫', '@default:ᮃᮘᮎ ␣ . ↵'],
      symbol: ['[ ] { } # % ^ * + €', '_ \\ | ~ < > ` $ ᮫', '@numeric:᮱᮲᮳ , . ? ! \' " / ⌫', '@default:ᮃᮘᮎ ␣ . ↵']
    }
  };
  const NAMA = { 'ᮮ': 'kha', 'ᮯ': 'sya', 'ᮬ': '-ma', 'ᮭ': '-wa', 'ᮻ': 'reu', 'ᮼ': 'leu', 'ᮽ': 'bha', 'ᮾ': '-k', 'ᮿ': '-m', 'ᮺ': 'avagraha', '᮫': 'pasangan', '᮪': 'pamaéh' };

  // ---------- Antarmuka ----------
  const $ = id => document.getElementById(id);
  const alat = document.querySelector('.alat-tulis'), daftar = $('daftar');
  if (!alat || !daftar) return;
  const KUNCI = 'aksara-sunda:ketik-aksara', KUNCI_TATA = 'aksara-sunda:tata-ketik';
  let aktif = false, papanTampil = true, sep = false, shift = false, altgr = false, lapis = 'default', kotak = null;
  let tata = 'baku'; try { if (localStorage.getItem(KUNCI_TATA) === 'fonetis') tata = 'fonetis'; } catch (_) {}

  const modePasangan = () => document.querySelector('.seg-mati [data-nilai="1"]')?.getAttribute('aria-pressed') === 'true';
  const kotakBoleh = t => t && t.matches && t.matches('.blok textarea, .blok input[type=text]') && document.contains(t);
  const sentuh = () => matchMedia('(pointer: coarse)').matches;

  const css = document.createElement('style');
  css.textContent = `
.ketik-aks{font-family:var(--sans),'Sunda Pasangan',sans-serif}
.ketik-aks[aria-pressed=true]{background:var(--aksen);border-color:var(--aksen);color:#fff}
body.mode-aksara .blok textarea,body.mode-aksara .blok input[type=text]{font-family:var(--sans),'Sunda Pasangan',sans-serif}
.papan{position:fixed;z-index:2147483000;bottom:0;background:var(--card);border:1px solid var(--line);border-bottom:0;border-radius:16px 16px 0 0;box-shadow:0 -8px 24px rgba(0,0,0,.08);padding:8px 8px calc(8px + env(safe-area-inset-bottom));user-select:none;-webkit-user-select:none;touch-action:manipulation;-webkit-touch-callout:none}
.papan[hidden]{display:none}
.papan-atas{display:flex;align-items:center;gap:8px;margin:0 2px 6px;font:500 12px var(--sans);color:var(--soft)}
.papan-atas .ket{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.papan-atas button{font:500 12px var(--sans);border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:999px;padding:4px 10px;cursor:pointer;white-space:nowrap}
.papan-atas .seg-tata{display:inline-flex;border:1px solid var(--line);border-radius:999px;overflow:hidden;flex:none}
.papan-atas .seg-tata button{border:0;border-radius:0;padding:4px 10px}
.papan-atas .seg-tata button[aria-pressed=true]{background:var(--aksen);color:#fff}
.papan-baris{display:flex;gap:4px;margin-top:4px;justify-content:center}
.papan .t{position:relative;flex:1 1 0;min-width:0;height:48px;border:1px solid var(--line);border-radius:9px;background:var(--bg);color:var(--ink);cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;padding:0;font:inherit}
.papan .t:active,.papan .t.tekan{background:var(--aksen);color:#fff;border-color:var(--aksen)}
.papan .t b{font:400 20px/1 'Sunda Pasangan',sans-serif}
.papan .t small{font:500 10px/1 var(--sans);color:var(--soft);max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.papan .t:active small,.papan .t.tekan small{color:#fff}
.papan .t[data-sk]::after{content:'';position:absolute;top:4px;right:5px;width:4px;height:4px;border-radius:50%;background:var(--soft);opacity:.6}
.papan .t.lebar{flex-grow:1.6}.papan .t.spasi{flex-grow:5}
.papan .t.nyala{border-color:var(--aksen);color:var(--aksen)}
.papan .t.mati{opacity:.35;cursor:default}
.papan .t .ikon{font:500 13px var(--sans)}
.papan-sk{position:fixed;z-index:2147483001;display:flex;gap:4px;padding:5px;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.18)}
.papan-sk button{min-width:46px;height:50px;border:1px solid var(--line);border-radius:9px;background:var(--bg);color:var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;cursor:pointer;padding:0 6px;font:inherit}
.papan-sk button b{font:400 22px/1 'Sunda Pasangan',sans-serif}
.papan-sk button small{font:500 10px/1 var(--sans);color:var(--soft)}
.papan-sk button.pilih{background:var(--aksen);border-color:var(--aksen);color:#fff}
.papan-sk button.pilih small{color:#fff}
body.ada-papan .tulis{padding-bottom:var(--tinggi-papan,0px)}
@media (max-width:480px){.papan-atas .ket{display:none}.papan .t{height:44px}.papan .t b{font-size:18px}}
.kb-bantu{width:min(680px,calc(100vw - 24px))}
.kb-bantu .seg-tata{display:inline-flex;border:1px solid var(--line);border-radius:999px;overflow:hidden;margin:2px 0 8px}
.kb-bantu .seg-tata button{font:500 13px var(--sans);border:0;background:var(--bg);color:var(--ink);padding:6px 14px;cursor:pointer}
.kb-bantu .seg-tata button[aria-pressed=true]{background:var(--aksen);color:#fff}
.kb-bantu table{border-collapse:collapse;width:100%;margin:4px 0 12px;font-size:13.5px}
.kb-bantu th,.kb-bantu td{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left;vertical-align:middle}
.kb-bantu th{font:600 12px var(--sans);color:var(--soft)}
.kb-bantu td .aks{font-size:1.35em;line-height:1.7}
.kb-bantu kbd{font:600 12px var(--sans);border:1px solid var(--line);border-bottom-width:2px;border-radius:6px;padding:1px 6px;background:var(--bg);white-space:nowrap}
.kb-mini{display:flex;flex-direction:column;gap:3px;margin:2px 0 12px;overflow-x:auto}
.kb-mini div{display:flex;gap:3px}
.kb-mini span{flex:none;width:40px;height:44px;border:1px solid var(--line);border-radius:7px;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden}
.kb-mini span.kosong{opacity:.4}
.kb-mini b{font:400 17px/1.25 'Sunda Pasangan',sans-serif;white-space:nowrap}
.kb-mini small{font:500 9px/1 var(--sans);color:var(--soft)}
@media (max-width:560px){.kb-mini span{width:27px;height:40px}.kb-mini b{font-size:14px}}
@media print{.papan,.papan-sk{display:none}}`;
  document.head.appendChild(css);

  // Tombol di bilah alat, setelah tombol é
  const tombol = document.createElement('button');
  tombol.type = 'button'; tombol.className = 'tbl ketik-aks'; tombol.id = 'ketik-aksara';
  tombol.setAttribute('aria-pressed', 'false');
  tombol.title = 'Ketik langsung dalam aksara Sunda, seperti keyboard Keyman';
  tombol.innerHTML = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/></svg>ᮃ';
  tombol.setAttribute('aria-label', 'Ketik aksara langsung');
  ($('sisip-e') || alat.firstChild).after(tombol);

  const papan = document.createElement('div');
  papan.className = 'papan'; papan.hidden = true; papan.setAttribute('role', 'group'); papan.setAttribute('aria-label', 'Keyboard aksara Sunda');
  document.body.appendChild(papan);
  const sk = document.createElement('div'); sk.className = 'papan-sk'; sk.hidden = true;
  document.body.appendChild(sk);

  // Huruf di keyboard QWERTY → kode tombol fisik (e.code), agar tombol layar menyala saat tombol fisiknya ditekan
  const kodeDari = ch => /[a-z]/i.test(ch) ? 'Key' + ch.toUpperCase() : /[0-9]/.test(ch) ? 'Digit' + ch : { '[': 'BracketLeft', ']': 'BracketRight', ';': 'Semicolon', '\\': 'Backslash', '`': 'Backquote', '.': 'Period', ',': 'Comma', ' ': 'Space' }[ch] || '';
  const esc = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  // Satu tombol layar. data-k = tombol khusus/fonetis, data-s = teks yang langsung disisipkan, data-l = pindah lapis
  const t = (atr, label, kecil, kelas = '') => `<button type="button" class="t ${kelas}" ${atr} tabindex="-1"><b>${label}</b><small>${kecil}</small></button>`;
  const khusus = { '⌫': () => t('data-k="Backspace" data-c="Backspace"', '<span class="ikon">⌫</span>', 'hapus', 'lebar'), '␣': () => t('data-k=" " data-c="Space"', '<span class="ikon">spasi</span>', '', 'spasi'), '↵': () => t('data-k="Enter" data-c="Enter"', '<span class="ikon">↵</span>', 'baris', 'lebar') };

  // --- Fonetis (aturan Sunda Lengkap): baris QWERTY, label aksara = hasil tombol tanpa konteks
  const labelTombol = k => {
    if (k === 'a') return U(0x1B83);
    const vi = VKEY.indexOf(k); if (vi >= 0) return '◌' + VSIGN[vi];   // tanda vokal (setelah konsonan) lebih mudah dibedakan daripada huruf vokal mandiri
    const ci = CKEY.indexOf(k); if (ci >= 0) return COUT[ci];
    if (KHUSUS[k]) return KHUSUS[k].replace(PAMAEH, '') || '◌' + PAMAEH;
    if (k >= '0' && k <= '9') return U(0x1BB0 + +k);
    return '';
  };
  const ATAS = { E: 'é', N: 'ng', H: 'h', R: 'reu', L: 'leu', B: 'bha', K: 'k', M: 'm', A: 'a' };
  function htmlFonetis() {
    const besar = k => shift ? k.toUpperCase() : k;
    const tk = (k, label, kecil, kelas) => t(`data-k="${esc(k)}" data-c="${k === '|' ? '' : kodeDari(k)}"${/^[b-zA-Z]$/.test(k) && k !== 'A' ? ' data-v' : ''}`, label, kecil, kelas);
    return ['1234567890', 'qwertyuiop', 'asdfghjkl', 'zxcvbnm'].map((b, i) => {
      let isi = [...b].map(ch => { const k = /[a-z]/.test(ch) ? besar(ch) : ch; const L = labelTombol(k); return tk(k, L || k, ATAS[k] || k); }).join('');
      if (i === 3) isi = tk('Shift', '<span class="ikon">⇧</span>', 'shift', 'lebar' + (shift ? ' nyala' : '')) + isi + khusus['⌫']();
      return `<div class="papan-baris">${isi}</div>`;
    }).join('') + `<div class="papan-baris">${tk('`', '<span class="ikon">`</span>', 'pisah', 'lebar')}${shift ? t('data-k="|" data-c="Backslash"', '◌' + PASANGAN, 'pasangan', 'lebar') : tk('\\', '◌' + PAMAEH, 'pamaéh', 'lebar')}${tk('E', '◌' + U(0x1BA6), 'é', 'lebar')}${khusus['␣']()}${tk('.', '.', 'titik')}${tk(',', ',', 'koma')}${khusus['↵']()}</div>`;
  }

  // --- Baku, layar sentuh: tata letak sentuh Keyman (tablet atau ponsel)
  const tanda = s => /^[\u1BA1-\u1BAD\u1B80-\u1B82]$/.test(s) ? '◌' + s : s;   // tanda vokal/sandangan ditampilkan di atas lingkaran
  function htmlSentuh() {
    const jenis = jenisSentuh = (papan.clientWidth || innerWidth) >= 600 ? 'tablet' : 'ponsel';
    const lap = SENTUH[jenis][lapis] ? lapis : (lapis = 'default');
    return SENTUH[jenis][lap].map(baris => `<div class="papan-baris">${baris.split(' ').map(tok => {
      if (khusus[tok]) return khusus[tok]();
      if (tok[0] === '@' && tok.length > 1) { const [ke, label] = tok.slice(1).split(':'); return t(`data-l="${ke}"`, `<span class="ikon" style="font-family:'Sunda Pasangan',var(--sans)">${label}</span>`, '', 'lebar' + (ke === 'default' && lap === 'shift' && jenis === 'ponsel' ? ' nyala' : '')); }
      const m = tok.match(/^(.+?)(?:\[(.+)\])?$/), s = m[1], pil = m[2];
      return t(`data-s="${esc(s)}"${pil ? ` data-sk="${esc(pil)}"` : ''}`, esc(tanda(s)), NAMA[s] || '');
    }).join('')}</div>`).join('');
  }

  // --- Baku, keyboard fisik: tata letak QWERTY dengan huruf Latin tombolnya, agar mudah dihafal
  function htmlFisik() {
    const baris = ['1234567890', 'qwertyuiop[]', 'asdfghjkl;', 'zxcvbnm\\'];
    return baris.map((b, i) => {
      let isi = [...b].map(ch => {
        const s = hasilFisik(kodeDari(ch), shift, altgr), label = shift && /[a-z]/.test(ch) ? ch.toUpperCase() : ch;
        return s ? t(`data-s="${esc(s)}" data-c="${kodeDari(ch)}"`, esc(tanda(s)), esc(label)) : t(`disabled data-c="${kodeDari(ch)}"`, '', esc(label), 'mati');
      }).join('');
      if (i === 3) isi = t('data-k="Shift"', '<span class="ikon">⇧</span>', 'shift', 'lebar' + (shift ? ' nyala' : '')) + isi + t('data-k="Alt"', '<span class="ikon">Alt</span>', 'AltGr/⌥', 'lebar' + (altgr ? ' nyala' : '')) + khusus['⌫']();
      return `<div class="papan-baris">${isi}</div>`;
    }).join('') + `<div class="papan-baris">${t('data-s="," data-c="Comma"', ',', 'koma')}${khusus['␣']()}${t('data-s="." data-c="Period"', '.', 'titik')}${khusus['↵']()}</div>`;
  }

  function gambarPapan() {
    tutupSk();
    const ket = tata === 'fonetis'
      ? `Fonetis (aturan Keyman Sunda Lengkap${modePasangan() ? ', pasangan' : ', pamaéh'}): ketik <b>ka</b>, <b>ng</b>, <b>eu</b>, <b>E</b> = é.`
      : sentuh() ? 'Sunda Baku: satu tombol satu huruf. Tekan lama untuk huruf lain.' : 'Sunda Baku (Complete Sundanese): satu tombol satu huruf, ketik di keyboard fisik atau klik di sini.';
    papan.innerHTML = `<div class="papan-atas"><span class="seg-tata" role="group" aria-label="Tata letak"><button type="button" data-tata="baku" aria-pressed="${tata === 'baku'}">Baku</button><button type="button" data-tata="fonetis" aria-pressed="${tata === 'fonetis'}">Fonetis</button></span><span class="ket">${ket}</span><button type="button" data-papan="bantu" aria-label="Panduan keyboard" title="Panduan keyboard">?</button><button type="button" data-papan="sembunyi">Sembunyikan</button><button type="button" data-papan="selesai">Selesai</button></div>`
      + (tata === 'fonetis' ? htmlFonetis() : sentuh() ? htmlSentuh() : htmlFisik());
    aturLetak(); perbaruiVokal();
  }

  // Fonetis: label tombol huruf mengikuti posisi kursor, seperti hasilnya nanti.
  // Setelah konsonan tampil tandanya (◌ᮨ ◌ᮦ), di awal kata tampil huruf mandirinya (ᮈ ᮆ), setelah ◌ᮨ tombol u tampil ◌ᮩ (eu).
  function perbaruiVokal() {
    if (tata !== 'fonetis' || papan.hidden) return;
    const x = kotakAktif(), a = x ? x.selectionStart : 0;
    const ctx = x ? x.value.slice(Math.max(0, a - 4), a) : '';
    papan.querySelectorAll('[data-v]').forEach(b => {
      const h = tekan(ctx, b.dataset.k, modePasangan(), sep);
      // Yang ditampilkan: huruf/tanda baru tanpa pamaéh di belakangnya
      let isi = h ? h.sisip.replace(new RegExp(PAMAEH + '$'), '') : '';
      if (isi[0] === PASANGAN && isi.length === 2) isi = isi[1];   // pasangan otomatis: cukup hurufnya, agar tidak ramai
      const label = !isi ? '' : /^[\u1B80-\u1B82\u1BA1-\u1BA9]/.test(isi) ? '◌' + isi : isi;
      const el = b.querySelector('b'); if (label && el.textContent !== label) el.textContent = label;
    });
  }
  document.addEventListener('selectionchange', perbaruiVokal);

  function aturLetak() {
    const tulis = $('tulis'), lebar = innerWidth < 760;
    if (lebar || !tulis) { papan.style.left = '0'; papan.style.width = '100%'; }
    else { const b = tulis.getBoundingClientRect(); papan.style.left = b.left + 'px'; papan.style.width = b.width + 'px'; }
    document.body.style.setProperty('--tinggi-papan', papan.hidden ? '0px' : papan.offsetHeight + 'px');
  }

  const sistemDiam = diam => daftar.querySelectorAll('textarea, input[type=text]').forEach(x => {
    if (diam) x.setAttribute('inputmode', 'none'); else x.removeAttribute('inputmode');
  });
  function tampilkan() {
    papan.hidden = !(aktif && papanTampil);
    document.body.classList.toggle('mode-aksara', aktif);
    document.body.classList.toggle('ada-papan', !papan.hidden);
    tombol.setAttribute('aria-pressed', String(aktif));
    // Di layar sentuh, keyboard sistem disembunyikan selama keyboard aksara tampil
    sistemDiam(!papan.hidden && sentuh());
    if (!papan.hidden) gambarPapan(); else tutupSk();
    aturLetak();
  }
  function setel(on) {
    aktif = on; sep = false; if (on) papanTampil = true;
    try { localStorage.setItem(KUNCI, on ? '1' : '0'); } catch (_) {}
    tampilkan();
  }
  function gantiTata(baru) {
    tata = baru; sep = false; shift = altgr = false; lapis = 'default';
    try { localStorage.setItem(KUNCI_TATA, baru); } catch (_) {}
    gambarPapan();
  }

  // Fonetis: masukkan satu tombol memakai aturan Keyman
  function ketik(x, k) {
    if (!kotakBoleh(x)) return false;
    let a = x.selectionStart, z = x.selectionEnd;
    if (a !== z) { x.setRangeText('', a, z, 'end'); z = a; }
    const h = tekan(x.value.slice(Math.max(0, a - 4), a), k, modePasangan(), sep);
    if (!h) { sep = false; return false; }
    x.setRangeText(h.sisip, a - h.hapus, a, 'end');   // semua huruf Sunda ada di BMP: satu huruf = satu unit
    sep = h.sep; perbaruiVokal();
    x.dispatchEvent(new Event('input', { bubbles: true }));
    return true;
  }
  function sisipBiasa(x, s) {
    if (!kotakBoleh(x)) return;
    x.setRangeText(s, x.selectionStart, x.selectionEnd, 'end'); sep = false;
    x.dispatchEvent(new Event('input', { bubbles: true }));
  }
  function hapusSatu(x) {
    if (!kotakBoleh(x)) return;
    let a = x.selectionStart, z = x.selectionEnd; sep = false;
    if (a === z) { if (!a) return; const s = [...x.value.slice(0, a)]; a -= s[s.length - 1].length; }
    x.setRangeText('', a, z, 'end');
    x.dispatchEvent(new Event('input', { bubbles: true }));
  }
  const kotakAktif = () => kotakBoleh(kotak) ? kotak : daftar.querySelector('textarea');

  // Keyboard layar mengikuti keyboard fisik: Shift/Alt yang ditahan langsung mengganti tampilan,
  // dan tombol yang sedang ditekan ikut menyala.
  const ikutFisik = () => aktif && !papan.hidden && !(tata === 'baku' && sentuh());
  function ikutModifier(e) {
    if (!ikutFisik() || !['Shift', 'Alt', 'AltGraph'].includes(e.key)) return;
    const s = e.shiftKey, a = tata === 'baku' && !!(e.getModifierState?.('AltGraph') || e.altKey);
    if (s !== shift || a !== altgr) { shift = s; altgr = a; gambarPapan(); }
  }
  const nyalakan = (kode, on) => { if (kode) papan.querySelectorAll(`[data-c="${kode}"]`).forEach(b => b.classList.toggle('tekan', on)); };
  document.addEventListener('keydown', e => { ikutModifier(e); if (ikutFisik() && kotakBoleh(e.target)) nyalakan(e.code, true); }, true);
  document.addEventListener('keyup', e => { ikutModifier(e); if (ikutFisik()) nyalakan(e.code, false); }, true);
  addEventListener('blur', () => {
    papan.querySelectorAll('.tekan').forEach(b => b.classList.remove('tekan'));
    if (ikutFisik() && (shift || altgr)) { shift = altgr = false; gambarPapan(); }
  });

  // Keyboard fisik
  document.addEventListener('keydown', e => {
    if (!aktif || e.metaKey || e.isComposing || !kotakBoleh(e.target)) return;
    if (tata === 'baku') {
      const alt = e.getModifierState?.('AltGraph') || e.altKey;   // AltGr di Windows/Linux, Option di Mac
      if (e.ctrlKey && !alt) return;
      const s = hasilFisik(e.code, e.shiftKey, alt);
      if (s) { e.preventDefault(); sisipBiasa(e.target, s); }
      return;
    }
    if (e.ctrlKey || e.altKey) return;
    if (e.key.length !== 1) { if (e.key !== 'Shift') sep = false; return; }
    if (ketik(e.target, e.key)) e.preventDefault();
  }, true);
  document.addEventListener('focusin', e => {
    if (kotakBoleh(e.target)) { kotak = e.target; sep = false; if (aktif && !papan.hidden && sentuh()) e.target.setAttribute('inputmode', 'none'); }
  });
  document.addEventListener('mousedown', e => { if (e.target.closest('.blok textarea, .blok input')) sep = false; });

  // Tekan lama: munculkan pilihan huruf lain di atas tombol (geser ke pilihan lalu lepas, atau ketuk)
  let tahan = null, skDari = null, lama = false, jenisSentuh = 'ponsel';
  function tutupSk() { sk.hidden = true; sk.innerHTML = ''; skDari = null; }
  function bukaSk(b) {
    const pil = [b.dataset.s, ...b.dataset.sk];
    sk.innerHTML = pil.map(s => `<button type="button" data-s="${esc(s)}"><b>${esc(tanda(s))}</b><small>${NAMA[s] || ''}</small></button>`).join('');
    sk.hidden = false; skDari = b; lama = true;
    const r = b.getBoundingClientRect(), w = sk.offsetWidth;
    sk.style.left = Math.max(4, Math.min(innerWidth - w - 4, r.left + r.width / 2 - w / 2)) + 'px';
    sk.style.top = Math.max(4, r.top - sk.offsetHeight - 6) + 'px';
  }
  const skDi = e => { const el = document.elementFromPoint(e.clientX, e.clientY); return el && el.closest('.papan-sk button'); };
  papan.addEventListener('pointerdown', e => {
    const b = e.target.closest('button'); if (!b) return;
    e.preventDefault();                                   // fokus tetap di kotak teks
    clearTimeout(tahan); tutupSk(); lama = false;
    if (b.dataset.sk) tahan = setTimeout(() => { tahan = null; bukaSk(b); }, 420);
  });
  papan.addEventListener('pointermove', e => {
    if (sk.hidden) return;
    const p = skDi(e); sk.querySelectorAll('button').forEach(x => x.classList.toggle('pilih', x === p));
  });
  papan.addEventListener('pointerup', e => {
    clearTimeout(tahan);
    if (sk.hidden) return;
    const p = skDi(e);
    if (p) { const x = kotakAktif(); if (x) { x.focus({ preventScroll: true }); sisipBiasa(x, p.dataset.s); sesudahHuruf(); } tutupSk(); }
  });
  papan.addEventListener('contextmenu', e => e.preventDefault());
  sk.addEventListener('pointerdown', e => e.preventDefault());
  sk.addEventListener('click', e => {
    const p = e.target.closest('button'); if (!p) return;
    const x = kotakAktif(); if (x) { x.focus({ preventScroll: true }); sisipBiasa(x, p.dataset.s); sesudahHuruf(); }
    tutupSk();
  });
  document.addEventListener('pointerdown', e => { if (!sk.hidden && !e.target.closest('.papan-sk, .papan')) tutupSk(); });

  // Sesudah satu huruf: lapis Shift ponsel dan Shift/Alt fisik kembali ke biasa
  function sesudahHuruf() {
    let ubah = false;
    if (lapis === 'shift' && sentuh() && jenisSentuh === 'ponsel') { lapis = 'default'; ubah = true; }
    if (shift || altgr) { shift = altgr = false; ubah = true; }
    if (ubah) gambarPapan();
  }

  papan.addEventListener('click', e => {
    const tt = e.target.closest('[data-tata]'); if (tt) { gantiTata(tt.dataset.tata); return; }
    const p = e.target.closest('[data-papan]');
    if (p) { if (p.dataset.papan === 'bantu') bukaBantuan(); else if (p.dataset.papan === 'selesai') setel(false); else { papanTampil = false; tampilkan(); } return; }
    const b = e.target.closest('.t'); if (!b || b.disabled) return;
    if (lama || !sk.hidden) { lama = false; return; }   // tekan lama sudah menampilkan pilihan
    const x = kotakAktif(); if (!x) return;
    x.focus({ preventScroll: true });
    if (b.dataset.l) { lapis = b.dataset.l; gambarPapan(); return; }
    if (b.dataset.s != null) { sisipBiasa(x, b.dataset.s); sesudahHuruf(); return; }
    const k = b.dataset.k;
    if (k === 'Shift') { shift = !shift; gambarPapan(); return; }
    if (k === 'Alt') { altgr = !altgr; gambarPapan(); return; }
    if (k === 'Backspace') hapusSatu(x);
    else if (k === 'Enter') sisipBiasa(x, '\n');
    else if (tata === 'baku') sisipBiasa(x, k);
    else if (!ketik(x, k)) sisipBiasa(x, k);
    if (shift && k.length === 1) { shift = false; gambarPapan(); }
  });

  // Tombol é di bilah alat dalam mode aksara: Fonetis = tombol E; Baku = tanda é (ᮦ) setelah konsonan, ᮆ bila berdiri sendiri
  $('sisip-e')?.addEventListener('click', e => {
    if (!aktif) return;
    const x = kotakAktif(); if (!x) return;
    e.stopImmediatePropagation(); x.focus({ preventScroll: true });
    if (tata === 'fonetis') { ketik(x, 'E'); return; }
    const a1 = [...x.value.slice(0, x.selectionStart)].pop();
    sisipBiasa(x, (C.has(a1) || MED.has(a1)) ? U(0x1BA6) : U(0x1B86));
  }, true);
  // ---------- Panduan (tombol ? di kepala keyboard) ----------
  // Contoh dihitung langsung oleh mesin di atas, tabel tombol dibuat dari data tata letak: selalu sama dengan hasil ketikan.
  const ALT = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent) ? '⌥' : 'Alt';
  const ketikSemua = (s, pas = modePasangan()) => { let x = '', p = false; for (const k of s) { const h = tekan(x.slice(-4), k, pas, p); if (h) { x = x.slice(0, x.length - h.hapus) + h.sisip; p = h.sep; } else { x += k; p = false; } } return x; };
  const kbd = s => `<kbd>${esc(s)}</kbd>`;
  const aks = s => `<span class="aks" lang="su-Sund">${esc(s)}</span>`;
  const tabel = (kepala, baris) => `<table><thead><tr>${kepala.map(h => `<th>${h}</th>`).join('')}</tr></thead><tbody>${baris.map(r => `<tr>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
  const contoh = daftarContoh => tabel(['Ketik', 'Hasil', 'Keterangan'], daftarContoh.map(([k, ket]) => [k.split(' ').map(kbd).join(' '), aks(ketikSemua(k.replace(/ /g, ''))), ket]));
  function bantuBaku() {
    const baris = ['1234567890', 'qwertyuiop[]', 'asdfghjkl;', 'zxcvbnm\\'];
    const mini = i => `<div class="kb-mini">${baris.map((b, n) => `<div style="padding-left:${n * 12}px">${[...b].map(ch => { const v = hasilFisik(kodeDari(ch), i === 1, i === 2) || ''; const ada = v && !/^[\x20-\x7e]+$/.test(v); return `<span${ada ? '' : ' class="kosong"'}><b lang="su-Sund">${ada ? esc(tanda(v)) : ''}</b><small>${esc(ch.toUpperCase())}</small></span>`; }).join('')}</div>`).join('')}</div>`;
    return `<p>Tata letak <b>Complete Standard Sundanese</b>: satu tombol menghasilkan satu huruf atau rarangkén, tanpa aturan otomatis, jadi cocok bila sudah hafal letaknya.</p>
<h3>Menulis suku kata</h3><p>Ketik huruf lalu rarangkénnya: ${aks('ᮊ')} + ${aks('◌ᮤ')} = ${aks('ᮊᮤ')}. Huruf tanpa rarangkén dibaca <i>-a</i>. Pamaéh ${aks('◌᮪')} ada di tombol ${kbd(';')}.</p>
<h3>Pasangan</h3><p>Ketik ${aks('◌᮫')} (tombol ${kbd('\\')}) lalu hurufnya: ${aks('ᮞ')} ${aks('◌᮫')} ${aks('ᮒ')} = ${aks('ᮞ᮫ᮒ')}.</p>
<h3>Di HP dan tablet</h3><p>Tekan lama tombol bertitik untuk huruf lain, misalnya ${aks('ᮊ')} → ${aks('ᮮ ᮾ')} dan ${aks('᮱')} → ${aks('᳀')} (bindu). Di HP, ⇧ membuka huruf yang jarang dipakai dan kembali sendiri setelah satu huruf.</p>
<h3>Tombol di keyboard fisik</h3><p><b>Biasa</b></p>${mini(0)}<p><b>Dengan Shift</b></p>${mini(1)}<p><b>Dengan ${ALT === '⌥' ? '⌥ Option' : 'AltGr'}</b></p>${mini(2)}
<h3>Sumber</h3><p>Complete Standard Sundanese © 2026 Mahesa Muhammad Elba, berdasarkan keyboard Sunda Baku karya Ilham Nurwansah (lisensi MIT).</p>`;
  }
  function bantuFonetis() {
    const pas = modePasangan();
    return `<p>Ketik bunyinya dengan huruf Latin, aksaranya langsung jadi. Konsonan yang belum diberi vokal tampil dengan pamaéh dulu, lalu pamaéhnya hilang saat vokal diketik. Konsonan beruntun memakai <b>${pas ? 'pasangan' : 'pamaéh'}</b>, sesuai pilihan <b>Pasangan/Pamaéh</b> di bilah alat.</p>
<h3>Vokal</h3>${contoh([['k a', 'konsonan + a'], ['k i', 'panghulu'], ['k u', 'panyuku'], ['k e', '<b>e</b> = pepet (panéléng)'], ['k E', '<b>E</b> atau <b>é</b> = panéléng'], ['k e u', 'paneuleung'], ['k o', 'panolong'], ['a', 'vokal di awal kata = aksara swara'], ['E', 'é di awal kata']])}
<h3>Konsonan</h3>${contoh([['n g', 'nga'], ['n y', 'nya'], ['k h', 'kha'], ['s y', 'sya'], ['s a s t r a', pas ? 'pasangan dan panyakra' : 'pamaéh dan panyakra'], ['t a m b a', pas ? 'pasangan' : 'pamaéh']])}
<h3>Rarangkén</h3>${contoh([['b a n g', 'ng di akhir suku = panyecek'], ['k a r', 'r di akhir suku = panglayar'], ['k a h', 'h di akhir suku = pangwisad'], ['k y a', 'pamingkal'], ['k r a', 'panyakra'], ['k l a', 'panyiku']])}
<h3>Huruf khusus</h3>${contoh([['R', 'reu'], ['L', 'leu'], ['B', 'bha'], ['K', 'k akhir'], ['M', 'm akhir'], ['A', 'avagraha'], ['N', 'panyecek'], ['H', 'pangwisad']])}
<h3>Tanda lain</h3>${tabel(['Ketik', 'Hasil', 'Keterangan'], [[kbd('\\'), aks('◌᮪'), 'pamaéh'], [kbd('|'), aks('◌᮫'), 'pasangan'], [kbd('`'), '', 'pemisah: memutus aturan otomatis dengan huruf sebelumnya'], [kbd('1') + ' … ' + kbd('0'), aks(ketikSemua('1234567890')), 'angka'], [kbd('`') + ' ' + kbd('1') + ' … ' + kbd('8'), aks('᳀ ᳁ ᳂ ᳃ ᳄ ᳅ ᳆ ᳇'), 'bindu'], [kbd('`') + ' ' + kbd('m') + ', ' + kbd('`') + ' ' + kbd('w'), aks('◌ᮬ ◌ᮭ'), 'ma dan wa tumpuk']])}
<h3>Sumber</h3><p>Aturan keyboard <b>Aksara Sunda Lengkap</b> © 2026 Mahesa Muhammad Elba (mode pamaéh dan mode pasangan).</p>`;
  }
  const dlg = document.createElement('dialog');
  dlg.className = 'kb-bantu'; dlg.setAttribute('aria-labelledby', 'kb-bantu-judul');
  document.body.appendChild(dlg);
  function bukaBantuan(jenis = tata) {
    dlg.innerHTML = `<div class="dlg-kepala"><h2 id="kb-bantu-judul">Keyboard aksara Sunda</h2><button type="button" class="tbl" data-kb-tutup aria-label="Tutup">✕</button></div>
<div class="dlg-isi"><div class="seg-tata" role="group" aria-label="Tata letak"><button type="button" data-kb-bantu="baku" aria-pressed="${jenis === 'baku'}">Baku</button><button type="button" data-kb-bantu="fonetis" aria-pressed="${jenis === 'fonetis'}">Fonetis</button></div>${jenis === 'baku' ? bantuBaku() : bantuFonetis()}</div>`;
    if (!dlg.open) dlg.showModal();
    dlg.scrollTop = 0;
  }
  dlg.addEventListener('click', e => {
    if (e.target === dlg || e.target.closest('[data-kb-tutup]')) { dlg.close(); return; }
    const b = e.target.closest('[data-kb-bantu]'); if (b) bukaBantuan(b.dataset.kbBantu);
  });
  dlg.addEventListener('close', () => kotakAktif()?.focus({ preventScroll: true }));

  tombol.addEventListener('mousedown', e => e.preventDefault());
  tombol.addEventListener('click', () => {
    if (aktif && !papanTampil) { papanTampil = true; tampilkan(); return; }
    setel(!aktif);
    if (aktif) kotakAktif()?.focus({ preventScroll: true });
  });
  // Keterangan mengikuti pilihan Pasangan/Pamaéh
  document.querySelectorAll('.seg-mati [data-atur]').forEach(b => b.addEventListener('click', () => setTimeout(() => { if (!papan.hidden) gambarPapan(); }, 0)));
  let lebarLama = innerWidth;
  addEventListener('resize', () => { aturLetak(); if (!papan.hidden && (innerWidth >= 600) !== (lebarLama >= 600)) gambarPapan(); lebarLama = innerWidth; });
  new MutationObserver(() => { if (aktif && !papan.hidden && sentuh()) sistemDiam(true); }).observe(daftar, { childList: true, subtree: true });

  let awal = false; try { awal = localStorage.getItem(KUNCI) === '1'; } catch (_) {}
  if (awal) setel(true);
})();
