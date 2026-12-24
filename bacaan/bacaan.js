/* Bacaan beraksara Sunda · lirik per baris, pilihan pasangan/pamaéh, bacaan bisa disembunyikan */
{
  const { alihAksara } = window.AksaraSunda;
  const garis = window.latihan_garis || (s => s);
  const $ = id => document.getElementById(id);
  const lirik = $('lirik');
  let pasangan = true;

  // <ol class="bait" data-lirik="baris 1\nbaris 2"> → satu tombol per baris
  const bait = [...document.querySelectorAll('.bait[data-lirik]')];
  bait.forEach(ol => {
    ol.dataset.lirik.split('\n').map(s => s.trim()).filter(Boolean).forEach(teks => {
      const li = document.createElement('li'); li.className = 'baris';
      const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-expanded', 'false');
      b.dataset.teks = teks;
      b.innerHTML = `<span class="aks" lang="su-Sund"></span><span class="lat"><span class="lat-isi"></span></span>`;
      b.querySelector('.lat-isi').textContent = teks;
      b.addEventListener('click', () => b.setAttribute('aria-expanded', b.getAttribute('aria-expanded') === 'true' ? 'false' : 'true'));
      li.append(b); ol.append(li);
    });
  });

  const tulis = () => document.querySelectorAll('.baris button').forEach(b => {
    const aks = alihAksara(b.dataset.teks, { pasangan });
    b.querySelector('.aks').innerHTML = garis(aks);
    b.setAttribute('aria-label', b.dataset.teks);
  });
  tulis();

  const pasang = (a, b, nilai) => { $(a).setAttribute('aria-pressed', nilai); $(b).setAttribute('aria-pressed', !nilai); };
  $('m-pas')?.addEventListener('click', () => { pasangan = true; pasang('m-pas', 'm-mati', true); tulis(); });
  $('m-mati')?.addEventListener('click', () => { pasangan = false; pasang('m-pas', 'm-mati', false); tulis(); });
  $('b-buka')?.addEventListener('click', () => { lirik.classList.add('buka'); pasang('b-buka', 'b-tutup', true); window.lacak?.('bacaan_buka', { halaman: location.pathname }); });
  $('b-tutup')?.addEventListener('click', () => {
    lirik.classList.remove('buka'); pasang('b-buka', 'b-tutup', false);
    document.querySelectorAll('.baris button').forEach(b => b.setAttribute('aria-expanded', 'false'));
  });
}
