# Thread Vault (thread.taufik.fyi)

Laman statik (GitHub Pages, tiada build). `index.html` + `data/<siri>.js` (dimuat lazy) + `tools/` (penukar docx dan pembersih).

## Peraturan wajib

- Tiada em dash (U+2014) dalam kandungan; "999.9" jadi "999" dalam teks skrip. Jalankan `python3 -I tools/buang_emdash.py` selepas jana set baru.
- Tiada tandatangan 'Taufik Musa' / 'Taufik | Dealer Public Gold' di hujung skrip (skrip akan dijadikan audio). Jalankan `python3 -I tools/buang_tandatangan.py --tulis` selepas jana set baru (selepas `buang_emdash.py`). Alat sama membuang link pg2u.my, '#HappyLoop' dan ayat 'Klik ikon WhatsApp di website tersebut ...' (Taufik minta buang; ':' sebelum link jadi '.'). Baris 'Moga perkongsian ... bermanfaat.' TIDAK dibuang kecuali diminta.
- Jangan ubah perkataan docx selain peraturan di atas. Id cerita mesti stabil (disimpan di localStorage `dahPost`).
- Koleksi bukan-Sirah: buang cerita perang/Israel/Yahudi dan duplikat. Sirah dikecualikan.
- Push ke branch kerja DAN `main`. Laporkan perenggan >500 aksara, cerita yang dilangkau, dan tema yang saya tetapkan.

## Butang Carousel

"🎠 Carousel 7 Slide" pada setiap kad: salin satu prompt Gemini (7 imej 1:1, gaya foto sinematik minimalis Malaysia (satu subjek, ruang kosong, teks serif krim terus atas langit, tiada overlay, palet seragam; slide 1 hook + "Swipe →"), adegan khas ikut cerita dalam `data/adegan.js` (`ADEGAN_CERITA[id]` = 7 adegan; sudah ada untuk Emas Set 01 dan Mentor Set 01), kalau tiada guna bank `ADEGAN` ikut kata kunci, watermark kecil "@taufikpg" tengah bawah, teks slaid dari skrip, zip, nama fail `<Kumpulan>-<no>-carousel01.png`..07). Dibina oleh `promptCarousel()` dalam index.html; tiada data tambahan.

## Butang kad skrip

Copy Thread, 💬 Caption Pendek, Carousel 7 Slide, Tanda dah post. `captionPendek(s)` dalam index.html menjana caption pendek automatik (tajuk berbentuk soalan, atau ayat pertama hook 30-140 aksara, kalau tak tajuk/hook dipotong) + hashtag tetap `#taufikpg #emas #publicgold`; tiada data tambahan. Image Prompt per kad dan panel "Semua Prompt Set" sudah DIBUANG; data `images` dalam `data/*.js` tinggal tidak digunakan, tak perlu dijana untuk skrip baru. Tiada Copy Hook / Pecah 500.

## Tab Animation

Cerita dalam `Animation-NN` ada medan `prompt` (prompt 18 imej 9:16 daripada docx, disimpan utuh). Kad yang ada `prompt` memaparkan butang "🖼️ Image" (salin `s.prompt`) menggantikan "🎠 Carousel 7 Slide". Set baru: `python3 -I tools/animation_ke_data.py <skrip.docx> <prompt.docx> --siri Animation-NN --mula <id> --fail data/Animation-NN.js` (id Set 01 = 21001.., Set 02 = 21101..). Nombor cerita ikut docx (Set 02 = 31-60) supaya sama dengan nama fail imej.

## Tab Series

Siri drama bersambung, satu `Series-NN` = satu siri (Series-01 = Peti Besi Ayah, 20 episod, id 22001..; Series-02 = Group WhatsApp Keluarga, 20 episod, 22101..; Series-03 = Sebenarnya, Aku Masih Menunggu, 20 episod, 22201..; Series-04 = Fail Emas 09, 20 episod, 22301..; Series-05 = Bilik 100 Hari, 20 episod, 22401..; Series-06 = Lorong 7: Siapa Paling Kaya?, 20 episod, 22501..; Series-07 = Satu Nama, Satu Kunci, 20 episod, 22601..; Series-08 = Dua Biras, Satu Meja, 20 episod, 22701..; Series-09 = Pemandu Baru Di Tingkat 18, 20 episod, 22801..; Series-10 = Lepas Lampu Kamera Padam, 20 episod, 22901..; Series-11 = Musim Bunga, Musim Ribut, 20 episod, 23001..; Series-12 = Aku Satu Gram, 20 episod, 23101..; Series-13 = 23201..). Butang "🖼️ Image" sama seperti Animation; `nota` (Visual/Audio) dipaparkan di bawah kad, tak ikut Copy Thread; tema = tajuk Babak. Caption Pendek = '<label siri> | Episod N: Tajuk' + hashtag; Cadangan hari ni = episod terawal yang belum ditanda post. Set baru: `python3 -I tools/series_ke_data.py <skrip.docx> <prompt.docx> --siri Series-NN --mula <id> --fail data/Series-NN.js`, dan tambah nama siri dalam `label` di `data/index.js`. Ayat 'Sambung di Episod N.' dibuang oleh penukar (Taufik sebut sendiri dalam video). Series-01 Ep 3 dibetulkan dengan tangan ("beratus ribu" jadi "puluhan ribu"); Series-03 Ep 14 juga ("Namun keesokan paginya," jadi "Hampir tiga tahun berlalu. Satu pagi,"); Series-04 Ep 13 ("saya jumpa peti simpanan sebenar" jadi "saya pegang buku lejar asal mereka", dan prompt fe13-15 jadi fe13-15-lejar-asal); Series-05 Ep 13 ("menahan tangannya" jadi "menegurnya") dan Ep 16 ("Pintu besi terakhir" jadi "Dua puluh lima hari berlalu. Pada Hari ke-100, pintu besi terakhir"); Series-06 Ep 8 ("Datin Tipah juga sedang menghadapi tekanan yang tidak diketahui jiran-jirannya" jadi "tekanan Datin Tipah rupanya jauh lebih berat daripada apa yang jiran-jiran nampak malam itu"); Series-07 Ep 1 (tambah "Anak perempuannya sudah ke sekolah." selepas "pukul tujuh langsung tidak ada.") dan prompt Ep 19, 20 ("teenage daughter" jadi "ten-year-old daughter"); Series-08 Ep 11 ("Seperti biasa, dia memandang" jadi "Dalam panik, dia terlupa semuanya dan tetap memandang") dan Ep 18 ("jual kereta mewah yang membebankan" jadi "lupakan kereta mewah"); Series-09 Ep 13 ("menunjukkan Encik Zaki sendiri menghantar beg hitam tanpa resit ke alamat syarikat palsu" jadi "membuktikan beg hitam tanpa resit itu dihantar ke alamat syarikat palsu atas arahan Encik Zaki sendiri", dan prompt pb-ep13-03 jadi Rizal menyerahkan beg waktu siang); ulang kalau dijana semula.
