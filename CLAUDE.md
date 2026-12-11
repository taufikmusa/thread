# Thread Vault (thread.taufik.fyi)

Laman statik (GitHub Pages, tiada build). `index.html` + `data/<siri>.js` (dimuat lazy) + `tools/` (penukar docx dan pembersih).

## Peraturan wajib

- **Setiap skrip baru WAJIB ada `images` (ikut peraturan langkah 4) sebelum commit.**
  Jana dengan `python3 -I tools/jana_imej.py` (idempotent), lepas tu semak sampel dan betulkan jika perlu.
  - `images = {bg:[{id,name,prompt}], props:[{id,name,prompt,star}]}`; LATAR 12-16 ikut aliran cerita, OBJEK 4-8, ★ pada objek utama.
  - Skrip yang sebut emas/GAP/Public Gold: penutup wajib ada latar emas (bilik kebal, kedai emas moden, rumah selesa), objek yang bertukar versi emas, dan jongkong emas 1 kg.
  - DILARANG dalam prompt: orang/muka, teks/logo/jenama, watak berhak cipta, haiwan dalam LATAR, em dash.
  - Ayat prompt bahasa Inggeris, 1-2 ayat. Jongkong emas kekal "999.9" (medan `images` tidak disentuh oleh `buang_emdash.py`).
- Tiada em dash (U+2014) dalam kandungan; "999.9" jadi "999" dalam teks skrip. Jalankan `python3 -I tools/buang_emdash.py` selepas jana set baru.
- Jangan ubah perkataan docx selain peraturan di atas. Id cerita mesti stabil (disimpan di localStorage `dahPost`).
- Koleksi bukan-Sirah: buang cerita perang/Israel/Yahudi dan duplikat. Sirah dikecualikan.
- Push ke branch kerja DAN `main`. Laporkan perenggan >500 aksara, cerita yang dilangkau, dan tema yang saya tetapkan.

## Gaya & pengulangan imej

- Latar: gaya "Flat 2D cartoon illustration ..." ditambah oleh `index.html` (`STYLE_LATAR`) pada setiap prompt latar semasa paparan/salin; data hanya simpan ayat babak. Objek kekal gaya foto skrin hijau.
- Dalam SATU set (satu fail `data/<siri>.js`) imej yang sama tidak dijana dua kali: `jana_imej.py` tanda item berulang dengan `dup` (nama fail asal), tiada `prompt`, dan UI papar "Guna semula". Tak merentas set.

## Panel set (atas senarai)

"Semua Prompt Set": butang di atas setiap tab set, kumpul semua latar dan objek baru dalam set (tanpa ulang), dipecah seimbang kepada 3 prompt setiap bahagian (latar 3, objek 3; tiada had 30), siap paste. Panel dalam cerita: maks `BATCH`=30. Dibina dalam `renderSetAll()`.

## Butang Carousel

"🎠 Carousel 7 Slide" pada setiap kad: salin satu prompt Gemini (7 imej 1:1, latar foto realistik Malaysia BUKAN kartun, overlay gelap + teks putih/kuning, watermark kecil "@taufikpg" tengah bawah, teks slaid dari skrip, zip, nama fail `<Kumpulan>-<no>-carousel01.png`..07). Dibina oleh `promptCarousel()` dalam index.html; tiada data tambahan.

## Butang kad skrip

Copy Thread, Carousel 7 Slide, Tanda dah post (butang Image Prompt per kad DIBUANG; data `images` dikekalkan untuk panel "Semua Prompt Set"). Butang batch menyalin setup + arahan "satu .zip, nama fail .png" + senarai (paste sekali jalan di Gemini). Nama fail salinan: `<Kumpulan>-<no cerita 2 digit>-bg01_nama` dan `...-prop01_nama` (contoh cerita no 2 dalam STUDIO: `Studio-02-bg01_jalan_hujan`; nombor ikut cerita 1-30 dalam set, bukan nombor set). Tiada Copy Hook / Pecah 500.
