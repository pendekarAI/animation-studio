---
name: "animation-studio-megabagus"
description: "Prompt Google Flow / Gemini Omni untuk video bernarasi: 30 gaya animasi dan realistis, atau mengikuti gaya gambar karakter user (X1). Komunikasi dalam Bahasa Indonesia."
---

# Animation Studio by Mega Bagus

Ubah cerita, legenda, cerita rakyat, sejarah, profil tokoh, atau materi pelajaran menjadi video animasi bernarasi yang dibangun dari generasi Gemini Omni berdurasi 10 detik di Google Flow. Ada 30 gaya dalam 5 kategori, termasuk dua gaya film realistis (live-action, bukan animasi), ditambah kategori F (X1) yang gayanya mengikuti gambar karakter yang diunggah user. Gaya dipilih di awal, lalu semua gaya memakai alur kerja yang sama.

Skill ini menggabungkan `omni-storybook-by-megabagus` (kolase kerajinan) dan `pixar-animation-megabagus` (3D sinematik). Kedua gaya itu sudah **Teruji** di generasi nyata, begitu juga **R1** (film realistis, preset Drama hangat). Untuk R1 dan X1 bergambar realistis, **wajib** ikuti bagian **Panduan khusus gaya realistis**. Gaya lain berstatus **Uji coba**: aturannya disusun dari prinsip yang sama tetapi belum dibuktikan. Untuk gaya Uji coba, selalu generate Adegan 1 sebagai uji gaya sebelum menulis adegan lain, lalu catat hasilnya di Catatan kegagalan.

Bagian di file ini:
- **Menu gaya** dan **Katalog gaya** (Langkah 0 dan 2–3)
- **Alur kerja** (Langkah 0–7; musik dipasang terakhir di Langkah 7)
- **Tempo**: durasi, adegan, batas kata
- **Template prompt umum**: diisi dengan slot dari modul gaya
- **Panduan khusus gaya realistis** (R1 dan X1 realistis; mengalahkan aturan umum bila berbeda)
- **Catatan kegagalan**: umum dan per gaya
- **Contoh teruji**: Salahuddin al-Ayyubi (T1), Hidup adalah Perjuangan (R1), dan Pedang di Batu (K1)
- **Perintah contact sheet dan perakitan**

Istilah: **beat** adalah satu momen di dalam adegan, berisi satu baris ucapan dan satu aksi visual. Satu adegan 10 detik terdiri dari 3–4 beat.

---

# Menu gaya

Tampilkan menu ini sebagai langkah pertama setiap kali skill dijalankan (kecuali user sudah menyebut gayanya). Kalau user mengunggah gambar karakter atau gambar contoh gaya, langsung tawarkan X1. Minta user membalas dengan kode gaya, atau menulis "rekomendasikan" agar Claude mengusulkan 2–3 gaya yang cocok dengan topiknya beserta alasannya.

| Kode | Gaya | Status | Paling cocok untuk |
|---|---|---|---|
| **A. Kerajinan tangan** | | | |
| K1 | Kolase flanel / kertas / rajut / kardus | Teruji | dongeng, legenda, anak |
| K2 | Clay / plastisin | Uji coba | komedi, maskot, anak |
| K3 | Boneka rajut / needle felt | Uji coba | cerita hangat, anak kecil |
| K4 | Pop-up book / papercraft 3D | Uji coba | legenda, sejarah |
| K5 | Origami | Uji coba | sains, alam, hewan |
| K6 | Animasi pasir | Uji coba | kisah haru, refleksi |
| K7 | Siluet potongan kertas | Uji coba | dongeng klasik, legenda |
| **B. 2D ilustratif** | | | |
| D1 | Anime / cel-shading 2D | Uji coba | petualangan, remaja |
| D2 | Cat air buku cerita | Uji coba | dongeng sebelum tidur, puisi |
| D3 | Lukisan tinta (sumi-e) | Uji coba | tokoh Asia, filosofi |
| D4 | Kartun 2D klasik (rubber hose) | Uji coba | humor, edukasi ringan |
| D5 | Flat vector / motion explainer | Uji coba | pelatihan, bisnis, data |
| D6 | Doodle papan tulis (whiteboard) | Uji coba | edukasi, konsep, tutorial |
| D7 | Komik / halftone | Uji coba | sejarah dramatis, aksi |
| D8 | Infografis data animasi | Uji coba | pelatihan data, statistik, laporan |
| D9 | Miniatur Persia / Utsmani | Uji coba | sejarah Islam klasik, kisah 1001 malam |
| **C. 3D** | | | |
| T1 | 3D sinematik (ala Pixar) | Teruji | cerita keluarga, profil tokoh |
| T2 | Low-poly | Uji coba | sains, geografi, teknologi |
| T3 | Isometrik / miniatur | Uji coba | proses bisnis, alur kerja, kota |
| T4 | Holografik / antarmuka sci-fi | Uji coba | AI, data, teknologi masa depan |
| T5 | Figur mainan vinyl | Uji coba | maskot brand, promosi UMKM |
| **D. Nusantara** | | | |
| N1 | Wayang kulit | Uji coba | Mahabharata, Ramayana, cerita rakyat Jawa |
| N2 | Wayang golek | Uji coba | cerita Sunda, humor |
| N3 | Relief candi hidup | Uji coba | sejarah kerajaan Nusantara |
| N4 | Batik bergerak | Uji coba | budaya, promosi daerah |
| N5 | Lukisan tradisional Bali (Kamasan / kaca) | Uji coba | legenda Bali |
| N6 | Wayang beber | Uji coba | cerita Panji, kisah Jawa kuno |
| N7 | Lukisan baliho bioskop jadul | Uji coba | nostalgia, humor, promosi |
| **E. Film realistis** | | | |
| R1 | Film sinematik realistis (manusia seperti film live-action) | Teruji | profil tokoh sejarah, drama, kisah inspiratif, iklan |
| R2 | Dokumenter alam | Uji coba | sains, lingkungan, hewan |
| **F. Ikuti referensi** | | | |
| X1 | Karakter dan gaya dari gambar user (jenis render mengikuti gambar) | Uji coba | maskot, avatar, karakter brand sendiri |

---

# Prinsip inti (berlaku untuk semua gaya)

1. **Gaya boleh, tokoh tidak.** Yang ditiru hanya bahasa visualnya. Jangan pernah membuat ulang tokoh, makhluk, logo, judul, adegan, atau lagu dari film, studio, game, atau merek mana pun. Kalau desain mengingatkan pada tokoh tertentu, ubah warna, siluet, dan aksesorinya.
2. **Jangan tulis nama studio, film, game, atau merek di prompt generasi.** Deskripsikan gaya dengan kata generik dari modul gaya. Nama studio berisiko ditolak atau menarik hasil ke tokoh yang sudah ada.
3. **Orisinalitas cerita.** Video referensi dari user hanya untuk mempelajari teknik. Cerita ulang memakai sumber domain publik (cerita rakyat, legenda, sejarah) dan menghindari adaptasi studio mana pun.
4. **Rencana dulu, baru prompt.** Sajikan rencana dalam bahasa sederhana, minta persetujuan, baru tulis prompt. User kehilangan kredit kalau prompt datang sebelum idenya disepakati.
5. **Satu adegan = satu generasi 10 detik.** Lokasi baru berarti generasi baru, kecuali pergantian lokasi dilakukan lewat transisi bernama di dalam satu adegan. Scene extension hanya untuk shot yang berlanjut di tempat yang sama.
6. **Hidup di setiap frame.** Tokoh berakting, lingkungan bergerak, kamera selalu bergerak, dan pergantian shot memakai transisi bernama dari modul gaya, bukan potongan mendadak.
7. **Omni tidak menerima input audio.** Omni membuat suara narator dan tokoh sendiri, jadi semua ucapan ditulis di dalam prompt. Jangan merencanakan lip sync ke rekaman yang sudah ada.
8. **Topik sensitif ditulis netral.** Nama tempat suci yang nyata, landmark keagamaan, dan kata bernuansa konflik (membebaskan, pasukan, pembantaian, darah, senjata) bisa membuat prompt atau aset diblokir Flow. Pakai sebutan generik di prompt, tulis kunci kondisi dengan kalimat positif ("suasana damai"), dan tambahkan nama aslinya sebagai teks di editor saat perakitan.
9. **Gaya realistis punya batas tambahan.** Jangan membuat tampilan realistis yang meniru orang nyata yang masih hidup atau dikenal publik (politisi, selebritas, tokoh agama masa kini), dan jangan memakai foto orang nyata sebagai referensi, kecuali lewat X1 untuk foto user sendiri atau orang yang sudah memberi izin, dan tidak pernah untuk tokoh publik. Tokoh sejarah boleh, sebagai interpretasi aktor fiktif. Jangan menggambarkan nabi; untuk tokoh agama yang sensitif, tampilkan dari belakang atau sebagai siluet. Jangan membuat rekaman realistis dari peristiwa berita nyata yang bisa dikira rekaman asli. Jangan menempelkan label "Ilustrasi AI" atau "Dramatisasi" di layar kecuali user memintanya. Sebagai gantinya, saat menyerahkan video bergaya realistis, ingatkan user untuk mengaktifkan penanda "konten buatan AI" di platform saat mengunggah. Untuk dramatisasi sejarah atau tema yang bisa disangka peristiwa nyata, sarankan label di layar satu kali dan ikuti keputusan user.
10. **Klip tanpa musik; musik dipasang terakhir.** Setiap prompt adegan meminta klip tanpa musik latar (hanya ucapan dan efek suara pelan), karena musik bawaan setiap klip berbeda dan tidak menyatu saat disambung (R-8). Satu musik untuk seluruh film dibuat dan dipasang setelah rakitan tanpa musik disetujui user (Langkah 7).

---

# Alur kerja

### Langkah 0: Pilih gaya, lalu kumpulkan kebutuhan
1. Tampilkan **Menu gaya**. Tunggu user memilih kode (atau minta rekomendasi). Kalau user mengunggah gambar karakter, ikuti alur X1.
2. Baca modul gaya yang dipilih di **Katalog gaya**. Kalau statusnya Uji coba, beri tahu user dalam satu kalimat bahwa Adegan 1 akan menjadi uji gaya. Kalau gayanya realistis (R1, R2, atau X1 bergambar realistis), baca juga **Panduan khusus gaya realistis** sebelum menulis naskah.
3. Kumpulkan hal berikut, dan tanyakan hanya yang belum ada. Usulkan nilai default agar user cukup menjawab "ok":
   - **Cerita atau topik** beserta sumbernya.
   - **Durasi:** 20, 30, 40, 60, 80 detik, atau custom (lihat Tempo).
   - **Audiens dan tingkat detail:** Sederhana (anak), Standar (umum), Edukasi (fakta, nama, tanggal).
   - **Palet:** 4–5 warna bernama (modul gaya memberi usulan).
   - **Rasio:** 9:16 (Reels/Shorts/TikTok) atau 16:9 (YouTube).
   - **Teks di layar:** Dengan teks (default) atau Tanpa teks. Beberapa gaya menyarankan Tanpa teks.
   - **Dialog tokoh:** Tidak (default) atau Ya (maksimal satu baris pendek per adegan).
   - **Narator:** deskripsi suara dan bahasanya.
   - **End card:** nama channel atau ajakan, ditambahkan saat perakitan.
   - **Musik:** suasana yang diinginkan (mis. hangat dan penuh harapan, tegang lalu lega). Musik baru dibuat di Langkah 7, setelah rakitan disetujui; klip video sendiri dibuat tanpa musik.
4. Untuk konten sejarah atau edukasi, fakta berasal dari user atau pencarian web. Jangan biarkan Omni mengarang tanggal, nama, atau angka. Jangan melebih-lebihkan fakta dalam narasi.

### Langkah 1: Cerita dan naskah (bahasa sederhana, belum ada prompt)
1. Tentukan jumlah adegan dari tabel tempo. Beri setiap adegan satu fungsi cerita.
2. Bagi setiap adegan menjadi **3–4 beat**. Setiap beat punya satu baris ucapan dan satu momen visual.
3. Patuhi batas kata (lihat Tempo). **Hitung kata seperti diucapkan**: "1137" diucapkan lima kata.
4. **Setiap beat wajib punya satu baris ucapan.** Beat sunyi membuat Omni mengulang atau mengarang ucapan.
5. Kalau dialog aktif: maksimal satu baris dialog per adegan, maksimal 6 kata, satu pembicara per beat, narator diam di beat itu.
6. Kalau Dengan teks: setiap beat punya frasa teks 2–4 kata dengan maksimal satu kata sorot (lihat batasan per gaya).
7. Tulis **momen akting utama** per adegan: emosi yang harus terbaca di wajah atau gestur tokoh.
8. Untuk tokoh sejarah atau keagamaan, rancang tokoh yang berwibawa dan pilih visual yang damai. Jangan menggambarkan kekerasan atau pihak lawan.

Tunjukkan rencananya (tabel adegan, beat, ucapan, frasa teks, visual, momen akting). Tunggu persetujuan.

### Langkah 2: Aset (buat sebelum video apa pun)
Gunakan template di bagian Template prompt umum, diisi dengan slot dari modul gaya:
1. **Style key**: satu gambar dunia yang menentukan gaya, cahaya, dan palet.
2. **Karakter**: satu model sheet per tokoh bernama (tampak depan dan tiga perempat, latar polos), dengan style key terlampir. Gaya realistis memakai model sheet empat foto **termasuk tampak belakang** (lihat modul R1).
3. **Lokasi**: satu gambar per lokasi, dengan style key terlampir.

Aturan aset:
- Patuhi daftar **Hindari kata** di modul gaya.
- Rancang tokoh agar jauh dari tokoh terkenal mana pun. Sebutkan warna, bentuk, dan bahan, lalu tambahkan pengecualian.
- Tokoh yang tampil bersama wajib punya **siluet dan ciri khas berbeda**.
- Tulis satu **deskripsi kanon** per tokoh (2–3 kalimat) yang menyebut **potongan pakaian** juga, bukan hanya warnanya (mis. "jubah tertutup dari leher sampai kaki, kerah V kecil"). Salin kata per kata ke setiap prompt adegan.
- Jangan memasukkan landmark keagamaan atau tempat suci nyata yang mudah dikenali ke gambar aset. Aset seperti itu bisa ditandai abu-abu oleh Flow dan tidak bisa dipakai.
- Periksa setiap aset sebelum lanjut. Teks di dalam gambar biasanya rusak; hapus atau ganti dengan simbol.

Simpan aset di Flow dengan nama bertanda hubung tanpa spasi (mis. `Gaya-Ayyubi`, `Salahuddin`, `Kota-Tikrit`).

### Langkah 3: Prompt adegan
Tulis setiap adegan dengan **Template adegan** dan slot dari modul gaya. Bagian yang tidak bisa ditawar:
- **Penandaan referensi:** tandai setiap aset satu kali dengan @ dan namanya dalam kurung, mis. `@Salahuddin (Salahuddin)`. Minta user memilih aset dari daftar popup @ Flow dan melampirkannya **ke generasi itu sendiri**.
- **Lokasi diberi nama deskriptif** di isi prompt, bukan nama file.
- **Di dalam setiap beat:** shot dan satu gerakan kamera, aksi dan akting, satu baris ucapan, `Teks:`, dan `Suara:`.
- **Transisi antar-beat** dari set transisi gaya, berbeda di setiap pergantian dalam satu adegan.
- **Kunci kondisi** untuk benda dan posisi penting. Larangan "tidak terlihat" lemah; lebih kuat menutupi secara fisik ("ayunan tertutup kelambu tipis sehingga isinya tidak terlihat").
- **Aturan karakter** setiap kali ada 2+ tokoh bernama.
- **Angka tahun ditulis dengan huruf di narasi** ("seribu seratus tiga puluh tujuh"), angkanya hanya di teks layar.
- **Batas per adegan:** maksimal 4 beat, 2 tokoh bernama yang beraksi ditambah figuran, satu peristiwa besar per beat, satu baris dialog.

Serahkan setiap adegan sebagai prompt lengkap. Saat merevisi, kirim ulang seluruh prompt.

### Langkah 4: Generate berurutan
Generate satu adegan, review, baru lanjut. Perbaikan di adegan N diterapkan ke semua adegan sesudahnya.

### Langkah 5: Review setiap klip
Kalau user mengunggah klip, buat contact sheet (lihat perintah di bawah) dan periksa:
- **Gaya:** sesuai modul dan style key, konsisten antaradegan.
- **Tokoh:** wajah, warna, dan **potongan pakaian** sama dengan model sheet dan adegan sebelumnya; tidak mirip tokoh terkenal.
- **Akting:** momen akting utama terbaca.
- **Kunci kondisi:** dipatuhi, termasuk hal yang dilarang muncul.
- **Cerita:** aksi setiap beat terjadi.
- **Gerak:** tidak ada bagian yang membeku, transisi terjadi.
- **Teks:** kata benar, beat benar, terbaca, kata sorot berwarna penuh, gaya huruf sama dengan adegan lain, tidak menutupi wajah.
- **Audio:** Claude tidak bisa mendengar audio. Minta user memastikan setiap baris diucapkan satu kali, sesuai urutan, oleh pembicara yang benar, angka dibaca dengan benar, dan **tidak ada musik latar** di klip. Bantu dengan angka: ukur level di jeda antarbaris (letak jeda dari `scripts/transkrip.py`); jeda yang tetap di atas sekitar -40 dB biasanya berarti ada musik atau suasana yang terlalu keras. Kalau klip tetap bermusik, generate ulang dengan kalimat larangan musik yang lebih tegas (lihat Antisipasi).

Untuk memeriksa detail, ambil frame resolusi penuh atau crop di detik tertentu (mis. untuk memastikan isi ayunan atau warna sorot).

Kalau ada yang gagal, cari penyebabnya di Catatan kegagalan, ubah prompt, generate ulang, dan terapkan ke adegan berikutnya. Kalau kegagalannya baru, usulkan satu baris tambahan untuk Catatan kegagalan.

**Referensi kostum dari klip jadi:** kalau tokoh di satu adegan sudah tepat, potong satu frame seluruh badan tokoh itu dari klipnya (buang teks, landmark, dan tokoh lain), kirim ke user, dan minta diunggah ke Flow sebagai aset tambahan (mis. `Salahuddin-Kostum`). Lampirkan bersama model sheet di adegan berikutnya.

### Langkah 6: Perakitan (tanpa musik)
Kalau user mengunggah semua klip, Claude menggabungkannya sendiri dengan `scripts/rakit_realistis.py` (dipakai untuk semua gaya, lihat Perakitan realistis): sambung klip berurutan dengan L-cut, samakan keras suara, lalu end card kalau user memberi isinya. Teks tambahan (mis. nama asli tempat yang tidak boleh ditulis di prompt) ditambahkan dengan perintah perakitan ffmpeg di bawah. Atur waktu teks tambahan berdasarkan frame: tampilkan hanya saat teks bawaan Omni sudah diam, dan hilangkan sebelum kamera berayun. Pertahankan resolusi asli klip, jangan diperbesar.

Rakitan ini **belum bermusik**. Serahkan ke user dan minta persetujuan atas urutan, potongan, ucapan, dan durasinya. Musik baru dibuat setelah rakitan disetujui, karena panjang dan titik penting musik mengikuti rakitan final.

### Langkah 7: Musik (setelah rakitan disetujui)
1. **Ukur rakitan final:** durasi total (termasuk kartu penutup) dan detik titik penting, mis. titik balik, klimaks, dan baris terakhir (dari `scripts/transkrip.py`).
2. **Tulis prompt musik** untuk alat pembuat musik AI yang dipakai user (mis. Suno atau ElevenLabs Music), atau beri arahan kalau user memilih musik bebas royalti:
   ```
   Musik instrumental tanpa vokal dan tanpa lirik, panjang [durasi total + 5] detik, untuk video bernarasi [topik singkat]. Genre [genre], tempo sekitar [BPM] BPM, instrumen [2–4 instrumen]. Alur suasana: [awal, 0–X detik] → [titik balik sekitar detik X] → [klimaks sekitar detik Y] → penutup yang mengalir dan selesai dengan lembut (legato, bantalan akor, gema), bukan berhenti mendadak. Dinamika rendah sampai sedang dan nada tengah tidak padat agar narasi tetap jelas; tanpa ketukan drum keras dan tanpa efek tepuk tangan atau klik.
   ```
   Ingatkan user untuk memeriksa lisensi alat musiknya kalau video dipakai untuk keperluan komersial.
3. **Pasang musik:** rakit ulang dengan klip dan teks yang sama, ditambah `--musik musik.mp3` (lihat Perakitan realistis). Musik otomatis diatur sekitar 6 dB di bawah narasi saat bicara, tetap terdengar jelas, dan terus mengalir di bawah kartu penutup sampai memudar di akhir.
4. Simpan dengan nama baru, lalu minta user mendengarkan: musik terlalu keras atau pelan → `--musik-db` (mis. -2 atau -6); intro lagu terlalu panjang → `--musik-mulai`.

---

# Tempo: durasi, adegan, dan batas kata

| Target durasi | Adegan | Bentuk cerita |
|---|---|---|
| 20 detik | 2 | pembuka/siapa → titik balik/penyelesaian |
| 30 detik | 3 | pembuka → titik balik → penyelesaian |
| 40 detik | 4 | pembuka → masalah → titik balik → penyelesaian |
| 50 detik | 5 | pembuka → masalah → percobaan gagal → titik balik → penyelesaian |
| 60 detik | 6 | pembuka → masalah → percobaan gagal → titik balik → klimaks → penyelesaian |
| 80 detik | 8 | pembuka → dunia cerita → masalah → percobaan 1 → percobaan 2 → titik balik → klimaks → penyelesaian |
| custom | durasi ÷ 10, dibulatkan | tambahkan adegan di tengah |

| Tingkat detail | Kata ucapan per adegan | Panjang frasa teks |
|---|---|---|
| Sederhana (anak) | 15–18 | 1–3 kata |
| Standar | 20–25 | 2–4 kata |
| Edukasi | 22–27 | 2–4 kata |

- Batas atas mutlak sekitar 2,5 kata per detik per beat; beat berisi angka tahun yang diucapkan butuh minimal 3,5 detik.
- Batas bawah mutlak: setiap beat punya satu baris ucapan.
- 3 beat (sekitar 3–3,5 detik per beat) untuk aksi atau akting besar; 4 beat (sekitar 2–2,5 detik) untuk membangun suasana; jangan pernah 5 beat.
- Pecah adegan kalau ada lebih dari satu peristiwa besar, lebih dari 2 tokoh bernama beraksi, ucapan lebih dari 27 kata, atau lebih dari satu baris dialog.

---

# Template prompt umum

Isi slot dalam [KURUNG BESAR] dari modul gaya, dan slot dalam [kurung kecil] dari proyek.

## Style key
```
Dunia satu bingkai penuh dalam gaya [BARIS GAYA]: [latar dunia cerita], dalam palet [4–5 warna]. [Cahaya]. Sudut pandang dari dalam dunia itu, adegan memenuhi seluruh bingkai dari tepi ke tepi. [BINGKAI KHUSUS bila ada di modul]. [Rasio]. Tanpa teks, tanpa tokoh.
```

## Model sheet karakter (lampirkan style key)
```
Model sheet karakter dengan gaya seperti gambar terlampir, [BARIS GAYA]: [Nama], [usia/spesies dan peran], [wajah, mata, rambut], [postur dan proporsi], [pakaian: warna, bahan, dan potongan], [aksesori khas]. [Pengecualian]. Dua pose berdampingan: tampak depan dan tampak tiga perempat, seluruh badan, ekspresi ramah netral, di atas latar polos [warna netral]. Tanpa teks.
```

## Lokasi (lampirkan style key)
```
Dengan gaya seperti gambar terlampir, [interior/eksterior] satu bingkai penuh dari [tempat], dilihat seolah berdiri di dalamnya. [Benda utama, warna, posisi]. [Cahaya]. Adegan memenuhi seluruh bingkai dan berlanjut melewati bingkai. [BINGKAI KHUSUS bila ada]. [Rasio]. Tanpa teks, tanpa tokoh, tanpa simbol atau tulisan.
```

## Template adegan (10 detik)
```
[BARIS GAYA], sesuai dengan @[Style-Key] ([Style-Key]). [Cahaya dan palet]. Gerak hidup di setiap frame: [GERAK KHAS], [2–3 gerakan suasana]. Kamera selalu bergerak perlahan dan tidak pernah diam. Tidak ada yang diam lebih dari 1,5 detik. Setiap pergantian shot memakai transisi yang dinamai di bawah, bukan potongan mendadak. [Rasio], subjek utama di sepertiga tengah dan bawah frame.
Karakter: @[Nama] ([Nama]), [deskripsi kanon, kata per kata]. [Figuran.]
Aturan karakter: [hanya jika 2+ tokoh bernama: ciri eksklusif, siapa menyentuh benda kunci, siapa berbicara].
Lokasi: [nama deskriptif], ditampilkan di @[File-Lokasi] ([File-Lokasi]): [deskripsi singkat].
Aturan untuk seluruh adegan: [kunci kondisi; kalimat positif untuk hal sensitif].
Ucapan: narator bersuara [deskripsi]. [Kalau dialog: [Nama] bersuara [deskripsi], mulutnya bergerak hanya saat ia berbicara.] Setiap baris di bawah diucapkan tepat satu kali, sesuai urutan, hanya oleh pembicara yang ditulis. Tidak ada ucapan lain. Tanpa musik latar sama sekali: tidak ada musik, lagu, atau nada instrumen apa pun, hanya ucapan dan efek suara pelan.
Aturan teks: di setiap beat, frasa pendek setelah "Teks:" muncul sebagai [HURUF TEKS], berukuran besar, tersusun kata demi kata di sepertiga atas frame tanpa menutupi wajah, terbaca dengan jelas, dengan gaya huruf yang sama di semua adegan. Kata yang diberi warna berwarna pada seluruh hurufnya, dari huruf pertama sampai terakhir; jangan pernah mewarnai hanya sebagian kata. Jangan pernah menampilkan nama referensi, nama file, atau kata lain apa pun.
(Mode Tanpa teks: "Jangan menampilkan teks, huruf, atau tulisan apa pun di layar.")

Beat 1 (0–[t] detik): [PEMBUKA KHAS bila beat pertama atau lokasi baru]. [Shot, satu gerakan kamera, aksi, akting.]
Narator berkata: "[baris]"
Teks: "[2–4 kata]" [opsional: dengan kata "[kata]" seluruhnya berwarna [warna] pada semua hurufnya.]
Suara: [efek suara].

Transisi, [nama dari modul]: [deskripsi].

Beat 2 ([t]–[t] detik): ...
(total 3–4 beat, berakhir di detik ke-10)
```

---

# Katalog gaya

Setiap modul berisi slot untuk template: **Baris gaya**, **Gerak khas**, **Huruf teks**, **Transisi**, **Pembuka khas**, **Palet usulan**, **Hindari kata**, dan **Risiko**. Kalau modul tidak menyebut aturan, pakai aturan umum.

## A. Kerajinan tangan

### K1 · Kolase flanel / kertas / rajut / kardus — Teruji
- **Baris gaya:** "Animasi kolase [material] buatan tangan. Latar [material] datar berlapis dengan karakter boneka [material] berbentuk bulat".
- **Material:**

| Material | Kata tampilan | Transisi |
|---|---|---|
| Flanel (default) | flanel buatan tangan dengan serat terlihat, tepi berjahit, potongan bentuk berlapis, bayangan lembut di antara lapisan | **Tempel tambalan:** tambalan flanel besar menempel ke layar lalu berubah menjadi adegan berikutnya. **Sapuan jahitan:** jarum menjahit garis melintasi layar dan flanel terbelah di sepanjang jahitan. **Iris kancing:** adegan menutup menjadi kancing flanel bundar lalu membuka ke adegan berikutnya. |
| Potongan kertas | kertas kerajinan berlapis dengan tepi sobek dan tepi gunting, tekstur serat kertas, bayangan jatuh kecil | **Balik halaman**, **Sobekan kertas** (adegan robek terbuka di tengah), **Lipat origami** |
| Rajutan / wol | tekstur rajutan, garis tepi dari benang, pom-pom | **Urai benang** (adegan terurai lalu merajut ulang), **Tarik benang** |
| Kardus | kardus bergelombang, garis spidol, selotip | **Buka tutup kotak**, **Geser panel** |

- **Gerak khas:** potongan [material] bergeser, muncul, memantul, lalu mantap di tempatnya.
- **Huruf teks:** huruf [material] krem besar.
- **Pembuka khas (build-in):** "latar [material] polos. [Lokasi] tersusun sendiri sepotong demi sepotong: [lapisan] bergeser naik, [benda] muncul satu per satu, [benda utama] jatuh masuk lalu memantul ke tempatnya."
- **Palet usulan:** krem, terakota, hijau sage, kuning mustard, biru langit.
- **Hindari kata:** diorama, di atas meja, set miniatur, maket, kotak bayangan. Selalu tulis "satu bingkai penuh, sejajar mata, dari tepi ke tepi; tanpa meja, tanpa kotak, tanpa tepi kardus, tanpa gunting atau benang, tanpa ruang kerja".
- **Risiko teruji:** lokasi menjadi kotak di atas meja (kata diorama); raja tua mirip Sinterklas (jubah merah, bulu putih, janggut putih); teks tidak muncul kalau ditulis "kecil".

### K2 · Clay / plastisin — Uji coba
- **Baris gaya:** "Animasi stop-motion tanah liat plastisin: tokoh dan dunia dari plastisin berwarna dengan sidik jari halus dan bekas alat pahat terlihat, bentuk membulat, permukaan sedikit mengilap".
- **Gerak khas:** gerak stop-motion sedikit tersendat 12 frame per detik, bentuk tokoh sedikit berubah setiap frame, mata bulat berkedip.
- **Huruf teks:** huruf plastisin tebal berwarna krem.
- **Transisi:** **Pipih telapak** (gumpalan plastisin dipipihkan menutupi layar lalu dibentuk ulang menjadi adegan berikutnya); **Gulung adonan** (layar tergulung seperti adonan plastisin); **Leleh bentuk** (benda meleleh lalu dibentuk menjadi benda di adegan berikutnya).
- **Pembuka khas:** gumpalan-gumpalan plastisin melompat masuk lalu membentuk sendiri bangunan dan pohon.
- **Palet usulan:** merah tomat, kuning jagung, hijau daun, biru laut, krem.
- **Hindari:** mulut sangat lebar dengan gigi besar dan alis tebal tunggal (mirip studio claymation terkenal); pakai "mulut kecil, mata bulat sederhana". Hindari diorama dan meja.
- **Risiko:** kemiripan dengan tokoh clay terkenal; gerak terlalu mulus sehingga hilang rasa stop-motion.

### K3 · Boneka rajut / needle felt — Uji coba
- **Baris gaya:** "Animasi stop-motion boneka wol needle felt dan rajutan: tokoh berbulu lembut dengan serat wol halus, mata manik-manik hitam, dunia dari kain rajut dan wol".
- **Gerak khas:** gerak lambat dan lembut, serat wol bergetar tertiup angin, sedikit loncatan stop-motion.
- **Huruf teks:** huruf wol rajut krem tebal.
- **Transisi:** **Urai benang**, **Tarik benang**, **Pom-pom membesar** (pom-pom membesar menutupi layar lalu mengecil memperlihatkan adegan berikutnya).
- **Palet usulan:** pink pastel, krem, hijau mint, kuning mentega, biru langit.
- **Hindari:** gerak cepat; diorama dan meja.
- **Risiko:** wajah terlalu sederhana sehingga emosi kurang terbaca; tulis akting lewat gestur tubuh dan telinga.

### K4 · Pop-up book / papercraft 3D — Uji coba
- **Baris gaya:** "Animasi buku pop-up dan papercraft 3D: bangunan, pohon, dan tokoh dari karton tebal yang berdiri dari halaman buku terbuka, lipatan dan tab kertas terlihat, tekstur karton".
- **Gerak khas:** elemen berdiri dan rebah mengikuti lipatan, tab kertas ditarik menggerakkan tokoh, roda kertas berputar.
- **Huruf teks:** huruf karton tebal yang berdiri dari halaman.
- **Transisi:** **Balik halaman pop-up** (halaman dibalik, adegan lama rebah, adegan baru berdiri); **Tarik tab** (tab kertas ditarik dan panel bergeser); **Buka lipatan**.
- **Bingkai khusus:** "buku terbuka memenuhi seluruh bingkai, tanpa tangan manusia, tanpa meja terlihat".
- **Palet usulan:** krem karton, merah bata, biru tua, hijau zaitun, emas.
- **Risiko:** tangan manusia ikut muncul; tulis "tanpa tangan".

### K5 · Origami — Uji coba
- **Baris gaya:** "Animasi origami: semua tokoh dan dunia dari kertas lipat dengan garis lipatan tajam dan bidang bersudut, kertas washi bertekstur halus".
- **Gerak khas:** tokoh terlipat dan terbuka saat bergerak, bentuk berubah lewat lipatan.
- **Huruf teks:** huruf kertas lipat krem.
- **Transisi:** **Lipat-buka** (adegan terlipat menjadi bentuk kecil lalu membuka menjadi adegan berikutnya); **Metamorfosis lipatan** (benda dilipat ulang menjadi benda lain); **Burung kertas terbang** (burung origami terbang di depan lensa).
- **Palet usulan:** putih gading, merah, biru indigo, hijau pucat, emas.
- **Risiko:** wajah hampir tidak ada; akting lewat gestur dan postur. Kurang cocok untuk dialog.

### K6 · Animasi pasir — Uji coba
- **Baris gaya:** "Animasi pasir di atas kaca bercahaya dari bawah: gambar terbentuk dari pasir halus yang disapu jari, siluet gelap di atas cahaya hangat".
- **Gerak khas:** pasir disapu dan dibentuk ulang terus-menerus, butiran pasir berjatuhan.
- **Huruf teks:** sarankan **mode Tanpa teks** dan tambahkan teks di editor. Kalau tetap dengan teks: huruf yang terbentuk dari pasir, maksimal 2 kata.
- **Transisi:** **Sapuan telapak** (pasir disapu menutupi adegan lalu membentuk adegan baru); **Tabur pasir**; **Tiup pasir**.
- **Bingkai khusus:** "permukaan kaca bercahaya memenuhi bingkai, tangan tidak terlihat" (atau sengaja tampilkan siluet tangan sebagai ciri khas).
- **Palet usulan:** cokelat sepia di atas cahaya kuning keemasan.
- **Risiko:** detail tokoh tidak konsisten antaradegan; pakai satu tokoh dengan siluet yang sangat khas.

### K7 · Siluet potongan kertas — Uji coba
- **Baris gaya:** "Animasi siluet potongan kertas hitam: tokoh dan dunia berupa siluet kertas hitam yang dipotong halus dengan detail seperti renda, di depan latar cahaya bergradasi warna, tokoh bersendi seperti boneka kertas".
- **Gerak khas:** tokoh bergerak dengan sendi berengsel, lapisan latar bergeser parallax, partikel cahaya melayang.
- **Huruf teks:** huruf siluet hitam dengan tepi tipis keemasan, atau mode Tanpa teks.
- **Transisi:** **Iris lingkaran siluet** (lingkaran hitam menutup lalu membuka adegan berikutnya); **Lapisan bergeser** (lapisan depan bergeser keluar memperlihatkan adegan berikutnya); **Gradasi berganti** (warna latar berubah menandai waktu, misalnya senja ke malam).
- **Palet usulan:** siluet hitam di atas gradasi jingga senja, biru tua, dan ungu.
- **Hindari kata:** diorama, di atas meja, maket.
- **Risiko:** wajah tidak terlihat, jadi akting lewat gestur dan profil; tokoh wajib punya siluet sangat berbeda (topi, jubah, tongkat). Risiko generasi tergolong rendah.

## B. 2D ilustratif

### D1 · Anime / cel-shading 2D — Uji coba
- **Baris gaya:** "Animasi 2D gaya anime: garis tepi tegas, cel shading dua tingkat, mata besar ekspresif, latar dilukis tangan dengan cat air dan gouache, awan kumulus besar, cahaya matahari berkilau".
- **Gerak khas:** rambut dan pakaian berkibar, kelopak bunga atau daun beterbangan, kilau cahaya di udara.
- **Huruf teks:** huruf tebal putih dengan garis tepi berwarna.
- **Transisi:** **Kilau cahaya**; **Wipe kelopak** (kelopak bunga beterbangan menutupi layar); **Tembus awan**.
- **Palet usulan:** biru langit cerah, hijau rumput, putih awan, krem, merah aksen.
- **Hindari:** nama studio atau sutradara anime; tokoh dengan seragam atau rambut khas anime terkenal.
- **Risiko:** hasil berubah semi-3D; tegaskan "2D datar, bukan 3D".

### D2 · Cat air buku cerita — Uji coba
- **Baris gaya:** "Animasi ilustrasi cat air buku cerita: warna merembes lembut di tepi, kertas cat air bertekstur, garis pensil tipis, area putih kertas dibiarkan".
- **Gerak khas:** warna perlahan menyebar dan mengering, tetesan air berkilau, tokoh bergerak lembut.
- **Huruf teks:** huruf tulisan tangan kuas berwarna cokelat tua.
- **Transisi:** **Cat merembes** (tetesan cat jatuh dan menyebar menjadi adegan berikutnya); **Sapuan kuas basah**; **Kertas basah memudar**.
- **Palet usulan:** biru muda, merah muda pucat, hijau pupus, kuning lembut, cokelat sepia.
- **Risiko:** wajah luntur atau berubah; jaga close-up seminimal mungkin dan perkuat deskripsi kanon.

### D3 · Lukisan tinta (sumi-e) — Uji coba
- **Baris gaya:** "Animasi lukisan tinta tradisional: sapuan kuas tinta hitam pekat dan abu-abu di atas kertas serat, ruang kosong luas, aksen satu warna merah".
- **Gerak khas:** sapuan tinta muncul seolah baru dilukis, kabut tinta bergerak, daun bambu bergoyang.
- **Huruf teks:** huruf kuas tinta hitam (aksen merah untuk kata sorot).
- **Transisi:** **Tinta di air** (tetesan tinta jatuh di air dan menyebar menjadi adegan berikutnya); **Sapuan kuas** (kuas besar menyapu layar); **Kabut tinta**.
- **Palet usulan:** hitam, abu-abu bertingkat, krem kertas, satu aksen merah.
- **Hindari:** stempel atau kaligrafi berhuruf (akan rusak); tulis "stempel merah polos tanpa huruf".
- **Risiko:** teks bergaya kaligrafi menjadi huruf acak.

### D4 · Kartun 2D klasik (rubber hose) — Uji coba
- **Baris gaya:** "Animasi kartun 2D gaya tahun 1930-an: tangan dan kaki lentur seperti selang, mata oval besar, gerak memantul berirama, warna pudar atau hitam putih, butiran film tua".
- **Gerak khas:** semua benda (pohon, rumah) ikut bergoyang mengikuti irama, squash and stretch berlebihan.
- **Huruf teks:** huruf kartun tebal bergaya poster lama.
- **Transisi:** **Iris lingkaran** (lingkaran hitam menutup lalu membuka); **Kartu judul berbingkai**; **Goyang berirama**.
- **Palet usulan:** hitam, putih, krem tua, merah pudar.
- **Hindari:** tikus bersarung tangan putih, kucing hitam, kelinci, bebek bertopi pelaut, sarung tangan putih bergaya maskot terkenal. Buat tokoh orisinal (mis. hewan Nusantara).
- **Risiko:** kemiripan maskot studio era 1930-an; ini gaya dengan risiko kemiripan paling tinggi.

### D5 · Flat vector / motion explainer — Uji coba
- **Baris gaya:** "Animasi motion graphics flat vector: bentuk geometris sederhana, warna datar tanpa gradien atau dengan gradien halus, ikon bersih, tokoh bergaya flat dengan proporsi sederhana, latar bersih".
- **Gerak khas:** elemen muncul dengan pop dan bounce, ikon berputar, garis menggambar sendiri, grafik tumbuh.
- **Huruf teks:** huruf sans-serif tebal bersih berwarna gelap atau putih di atas kartu atau label.
- **Transisi:** **Wipe bentuk** (lingkaran atau persegi membesar menutupi layar); **Zoom ke ikon** (kamera masuk ke dalam ikon menuju adegan berikutnya); **Geser panel**.
- **Palet usulan:** biru primer, oranye aksen, putih, abu-abu terang, navy.
- **Hindari:** angka, grafik, atau data yang panjang (akan rusak); maksimal satu angka per beat. Logo merek nyata.
- **Risiko:** teks UI dan angka rusak; tambahkan data penting di editor. Gaya paling cocok untuk materi pelatihan AI dan data.

### D6 · Doodle papan tulis (whiteboard) — Uji coba
- **Baris gaya:** "Animasi doodle papan tulis putih: sketsa spidol hitam yang digambar tangan secara langsung, aksen warna spidol merah dan biru, gaya sederhana dan jelas".
- **Gerak khas:** tangan memegang spidol menggambar garis demi garis, gambar selesai lalu bergerak sederhana.
- **Huruf teks:** tulisan tangan spidol yang ditulis langsung oleh tangan di papan.
- **Transisi:** **Hapus papan** (penghapus menyapu papan lalu tangan mulai menggambar adegan berikutnya); **Geser papan** (kamera bergeser ke bagian papan berikutnya); **Zoom ke sketsa**.
- **Bingkai khusus:** "papan tulis putih memenuhi bingkai".
- **Palet usulan:** putih, hitam, satu aksen merah, satu aksen biru.
- **Risiko:** jari tangan aneh (pakai "tangan sederhana, terlihat sebagian dari tepi frame"); tulisan panjang rusak, jadi tetap 2–4 kata.

### D7 · Komik / halftone — Uji coba
- **Baris gaya:** "Animasi gaya buku komik: garis tinta tebal, bayangan hitam pekat, titik-titik halftone, warna cetak klasik yang sedikit pudar, komposisi panel dinamis".
- **Gerak khas:** garis kecepatan, efek benturan bergaya komik tanpa tulisan, kamera berpindah antarpanel.
- **Huruf teks:** huruf komik tebal dalam kotak narasi kuning. Jangan pakai balon kata.
- **Transisi:** **Masuk panel** (kamera masuk ke panel berikutnya); **Robek halaman komik**; **Garis kecepatan**.
- **Palet usulan:** merah, kuning, biru cetak, hitam, krem kertas.
- **Hindari:** onomatopoeia tertulis (rusak); pahlawan bertopeng atau berkostum mirip superhero terkenal.
- **Risiko:** teks onomatopoeia acak muncul sendiri; tulis "tanpa tulisan efek suara".

### D8 · Infografis data animasi — Uji coba
- **Baris gaya:** "Animasi infografis data yang bersih: grafik batang, garis, dan donat yang tumbuh, ikon datar, kartu data dengan sudut membulat, latar terang bersih, gaya presentasi bisnis modern".
- **Gerak khas:** batang grafik tumbuh dari bawah, garis menggambar sendiri, angka menghitung naik, ikon muncul dengan pop, panah alur menyala.
- **Huruf teks:** huruf sans-serif tebal; maksimal satu angka besar per beat (misalnya "73%").
- **Transisi:** **Zoom ke titik data** (kamera masuk ke satu batang atau titik lalu keluar di adegan berikutnya); **Morph grafik** (grafik batang berubah bentuk menjadi grafik donat); **Geser kartu**.
- **Aturan data:** angka hanya dari user atau sumber, jangan pernah dikarang Omni. Grafik dibuat tanpa label sumbu dan legenda bertulisan; perbandingan cukup visual (batang A lebih tinggi dari B). Label, sumber, dan angka presisi ditambahkan di editor.
- **Palet usulan:** navy, biru primer, toska, oranye aksen, abu-abu terang (atau warna brand user).
- **Hindari:** logo merek nyata; banyak angka dalam satu frame.
- **Risiko:** angka dan label acak muncul sendiri (tulis "tanpa angka atau tulisan lain selain teks yang ditulis"); proporsi grafik tidak akurat, jadi gaya ini untuk menyampaikan konsep, bukan data presisi. Paling relevan untuk materi pelatihan data dan AI.

### D9 · Miniatur Persia / Utsmani — Uji coba
- **Baris gaya:** "Animasi lukisan miniatur Persia dan Utsmani: komposisi datar tanpa perspektif, warna mineral cerah (biru lapis lazuli, merah, hijau, emas), garis halus, ornamen geometris dan tumbuhan di tepi, figur bergaya elegan, langit berwarna emas".
- **Gerak khas:** figur bergerak datar seperti potongan lukisan, ornamen tepi berputar perlahan, air dan daun bergerak bergaya.
- **Huruf teks:** huruf serif emas di dalam kartu berbingkai ornamen.
- **Transisi:** **Balik halaman manuskrip**; **Bingkai ornamen menutup** (ornamen geometris tumbuh dari tepi, menutupi layar, lalu membuka adegan berikutnya); **Gulungan emas**.
- **Palet usulan:** biru lapis lazuli, merah vermilion, hijau malakit, emas, krem.
- **Hindari:** tulisan atau kaligrafi Arab di mana pun (hasilnya akan rusak dan bisa bermakna keliru); landmark keagamaan nyata; penggambaran nabi (Prinsip inti nomor 9).
- **Risiko:** tulisan mirip huruf Arab muncul sendiri di ornamen; tulis "ornamen murni geometris dan tumbuhan, tanpa huruf atau tulisan apa pun". Cocok untuk sejarah Islam klasik seperti kisah Salahuddin.

## C. 3D

### T1 · 3D sinematik (ala Pixar) — Teruji
- **Baris gaya:** "Film animasi 3D sinematik, animasi 3D CGI bergaya film animasi keluarga: karakter stylized dengan proporsi kartun, bentuk membulat, mata besar ekspresif, ekspresi wajah yang jelas; permukaan bertekstur halus ([tekstur relevan]); bukan fotorealistik". Untuk tokoh sejarah: "proporsi kartun yang berwibawa (kepala sedikit besar, mata ekspresif)".
- **Gerak khas:** antisipasi sebelum setiap gerakan, squash and stretch halus, follow-through pada rambut dan pakaian, ekspresi wajah jelas.
- **Cahaya (preset):** Hangat Sinematik (default: golden hour, rim light, berkas cahaya volumetrik, depth of field); Cerah Ceria (siang terang, warna jenuh); Senja Emosional (senja biru keunguan, lampu hangat); Malam Petualangan (cahaya bulan biru, obor hangat, kabut).
- **Huruf teks:** huruf 3D tebal berwarna krem dengan tepi membulat, bergaya serif tebal. Kunci gaya huruf ini di semua adegan.
- **Transisi (teruji: tembus objek, flare putih, wipe benda lewat, whip pan):** **Tembus objek** (kamera menembus jendela, celah daun, atau awan); **Whip pan**; **Match cut bentuk**; **Wipe benda lewat** (kain, daun, merpati lewat di depan lensa); **Rack focus** (lokasi sama saja); **Flare putih** (lompatan waktu).
- **Pembuka khas:** establishing shot lebar, kamera turun dari langit atau menembus kanopi menuju lokasi, lalu berhenti di titik fokus beat berikutnya.
- **Palet usulan:** tergantung latar; mis. krem pasir, emas senja, hijau zaitun, biru sungai, terakota.
- **Hindari kata:** miniatur, mainan, tilt-shift, diorama, maket, set studio. Tulis "bukan miniatur, bukan mainan".
- **Risiko teruji:** lingkungan terlalu realistis walau tokoh stylized (tambahkan "bentuk bangunan, bukit, dan pohon disederhanakan dan membulat" sejak adegan pertama); kostum bergeser antaradegan; font berubah antaradegan.

### T2 · Low-poly — Uji coba
- **Baris gaya:** "Animasi 3D low-poly: semua bentuk tersusun dari bidang segitiga datar yang terlihat jelas, flat shading tanpa tekstur, warna pastel cerah, cahaya lembut".
- **Gerak khas:** bidang-bidang berputar dan menyusun bentuk, pohon dan awan bergoyang kaku.
- **Huruf teks:** huruf 3D bersudut tegas berwarna putih.
- **Transisi:** **Pecah bidang** (adegan pecah menjadi segitiga lalu tersusun ulang); **Orbit planet** (kamera berputar mengelilingi dunia kecil); **Zoom terbang**.
- **Palet usulan:** toska, kuning pastel, oranye salem, hijau mint, ungu muda.
- **Risiko:** wajah tokoh terlalu sederhana; cocok untuk tokoh hewan atau benda, bukan dialog emosional.

### T3 · Isometrik / miniatur — Uji coba
- **Baris gaya:** "Animasi 3D isometrik: dunia miniatur dilihat dari sudut tinggi 45 derajat, blok-blok bangunan rapi seperti maket, figur kecil, cahaya lembut, efek tilt-shift halus".
- **Catatan penting:** di gaya ini kata "miniatur", "maket", dan "tilt-shift" **justru disengaja**, kebalikan dari aturan K1 dan T1.
- **Gerak khas:** figur kecil berjalan, kendaraan bergerak di jalur, blok baru naik dari tanah, panah alur menyala.
- **Huruf teks:** huruf 3D tebal yang melayang di atas blok, atau label kartu kecil.
- **Transisi:** **Putar papan** (seluruh dunia isometrik berputar 90 derajat menjadi adegan berikutnya); **Blok naik-turun**; **Geser petak**.
- **Palet usulan:** putih, biru muda, oranye aksen, hijau mint, abu-abu terang.
- **Risiko:** cocok untuk alur proses (mis. alur data, rantai pasok), kurang cocok untuk akting wajah.

### T4 · Holografik / antarmuka sci-fi — Uji coba
- **Baris gaya:** "Animasi 3D holografik futuristik: objek dan antarmuka tembus pandang dari cahaya biru dan toska yang bercahaya, garis wireframe, partikel cahaya, panel data melayang, latar gelap dengan grid tipis, efek glow".
- **Gerak khas:** hologram muncul dengan kedip pemindaian, jaringan node tersambung satu per satu, partikel data mengalir, panel berputar perlahan.
- **Huruf teks:** huruf sans-serif tipis bercahaya toska.
- **Transisi:** **Pindai garis** (garis pemindai menyapu layar dan menyusun adegan baru); **Pecah partikel** (objek terurai menjadi partikel lalu tersusun ulang); **Zoom ke node** (kamera masuk ke satu titik jaringan).
- **Tokoh:** kalau ada manusia, tampilkan sebagai figur hologram atau siluet; untuk tokoh yang perlu ekspresi wajah, gabungkan dengan T1.
- **Palet usulan:** hitam kebiruan, toska, biru elektrik, putih, satu aksen oranye.
- **Hindari:** teks UI dan angka panjang; logo; robot yang mirip robot film terkenal.
- **Risiko:** panel antarmuka dipenuhi tulisan acak; tulis "panel berisi grafik dan ikon tanpa tulisan". Cocok untuk menjelaskan konsep AI seperti jaringan saraf, alur data, dan model.

### T5 · Figur mainan vinyl — Uji coba
- **Baris gaya:** "Animasi 3D figur mainan koleksi dari vinyl: permukaan halus sedikit mengilap, proporsi chibi (kepala besar, badan kecil), warna solid cerah, sambungan sendi terlihat halus".
- **Gerak khas:** gerak sedikit kaku seperti figur, berputar di tempat, melompat memantul.
- **Huruf teks:** huruf 3D vinyl mengilap.
- **Transisi:** **Kotak kemasan terbuka** (tutup kotak terbuka memperlihatkan adegan berikutnya); **Putar etalase**; **Pop muncul**.
- **Catatan penting:** di gaya ini kata "mainan" disengaja.
- **Palet usulan:** warna brand UMKM user + putih + satu aksen.
- **Hindari:** logo merek nyata, kemasan bermerek, figur mirip mainan koleksi terkenal.
- **Risiko:** cocok untuk maskot dan promosi produk; untuk logo produk user, tambahkan di editor.

## D. Nusantara

### N1 · Wayang kulit — Uji coba
- **Baris gaya:** "Animasi wayang kulit Jawa: tokoh wayang dari kulit kerbau tipis yang diukir halus dan disungging warna (emas, merah, hitam, biru), dilihat dari samping (profil), hidung panjang, lengan panjang ramping yang digerakkan dengan tangkai tuding, dimainkan di depan kelir kain putih yang diterangi lampu minyak blencong". Varian bayangan: "dilihat dari balik kelir sehingga tampak sebagai bayangan hitam keemasan".
- **Gerak khas:** lengan berayun dari bahu dan siku, tokoh masuk dan keluar dari sisi kelir, bayangan bergetar lembut karena nyala blencong.
- **Huruf teks:** huruf emas bergaya ukiran wayang, atau mode Tanpa teks.
- **Transisi:** **Gunungan** (gunungan/kayon diangkat ke tengah kelir, bergetar, lalu diturunkan memperlihatkan adegan berikutnya; ini transisi utama); **Bayangan memudar**; **Geser kelir**.
- **Pembuka khas:** kelir kosong bercahaya hangat, gunungan berdiri di tengah, lalu digetarkan dan disingkirkan.
- **Palet usulan:** emas, merah tua, hitam, biru prada, krem kelir.
- **Hindari:** wayang kulit gaya Tiongkok atau Thailand (tulis "gaya Jawa"); tangan dalang yang terlihat (kecuali disengaja).
- **Risiko:** Omni belum tentu paham bentuk wayang Jawa yang benar; buat model sheet setiap tokoh dan periksa bentuk hidung, mata, dan postur. Tokoh pewayangan yang terkenal (Arjuna, Gatotkaca) adalah warisan budaya, jadi aman digunakan.

### N2 · Wayang golek — Uji coba
- **Baris gaya:** "Animasi wayang golek Sunda: boneka kayu tiga dimensi berukir dan dicat mengilap, kepala dan tangan digerakkan dari bawah dengan tangkai, berpakaian kain batik dan beludru, di depan latar panggung berhiaskan gunungan".
- **Gerak khas:** kepala menoleh patah-patah, tangan bergerak dengan tangkai, tubuh bergoyang ringan, tangan dalang tidak terlihat.
- **Huruf teks:** huruf kayu berukir berwarna emas.
- **Transisi:** **Gunungan kayu** (gunungan diangkat menutupi panggung lalu diturunkan); **Tirai panggung**; **Putar boneka**.
- **Palet usulan:** merah, emas, hijau tua, hitam, krem kayu.
- **Risiko:** cocok untuk humor (mis. tokoh punakawan), sehingga dialog pendek layak dicoba.

### N3 · Relief candi hidup — Uji coba
- **Baris gaya:** "Animasi relief candi Jawa kuno: figur semi-timbul yang dipahat di panel batu andesit abu-abu, tekstur batu berpori dengan lumut halus, figur yang hidup dan bergerak keluar sedikit dari permukaan batu".
- **Gerak khas:** figur batu perlahan hidup dan bergerak, debu batu berjatuhan, cahaya matahari bergeser di permukaan relief.
- **Huruf teks:** huruf pahatan batu di bingkai bawah panel, atau mode Tanpa teks.
- **Transisi:** **Geser panel** (kamera bergeser menyusuri dinding ke panel relief berikutnya); **Retak dan susun** (batu retak lalu tersusun menjadi panel baru); **Lumut tumbuh**.
- **Palet usulan:** abu-abu andesit, hijau lumut, emas cahaya pagi, cokelat tanah.
- **Hindari:** menyebut nama candi nyata bersamaan dengan kata konflik.
- **Risiko:** wajah relief sulit ekspresif; akting lewat gestur.

### N4 · Batik bergerak — Uji coba
- **Baris gaya:** "Animasi batik tulis: dunia dan tokoh tersusun dari motif batik di atas kain mori, garis malam yang ditorehkan canting, pewarnaan celup bertingkat, tekstur kain katun".
- **Gerak khas:** motif tumbuh dari garis canting, warna merembes seperti proses celup, motif parang atau kawung bergerak mengalir.
- **Huruf teks:** huruf bergaya garis canting berwarna cokelat soga.
- **Transisi:** **Torehan canting** (canting menorehkan garis yang menjadi adegan berikutnya); **Celup warna** (kain tercelup dan warnanya berubah menjadi adegan baru); **Kain berkibar**.
- **Palet usulan:** cokelat soga, biru indigo, krem mori, merah mengkudu, hitam.
- **Risiko:** tokoh sulit konsisten; cocok untuk narasi puitis dan promosi daerah, dengan tokoh minimal.

### N5 · Lukisan tradisional Bali (Kamasan / kaca) — Uji coba
- **Baris gaya:** varian Kamasan: "Animasi lukisan Kamasan Bali: figur datar bergaya wayang Bali dengan garis kontur hitam halus, palet merah bata, oker, biru indigo, dan krem di atas kain, komposisi padat penuh ornamen". Varian kaca: "Animasi lukisan kaca tradisional: warna cerah dan rata dengan garis kontur hitam tebal, permukaan kaca sedikit mengilap".
- **Gerak khas:** figur bergerak datar seperti wayang, ornamen awan dan api berputar perlahan.
- **Huruf teks:** huruf hitam berkontur dengan isi oker.
- **Transisi:** **Gulung kain lukisan** (kain lukisan tergulung lalu membuka adegan baru); **Kaca berkilau**; **Ornamen awan** (awan ornamen menutupi layar).
- **Palet usulan:** merah bata, oker, biru indigo, krem, hitam.
- **Risiko:** komposisi terlalu padat sehingga tokoh utama tenggelam; tulis "tokoh utama di tengah, ornamen di tepi".

### N6 · Wayang beber — Uji coba
- **Baris gaya:** "Animasi wayang beber Jawa: lukisan cerita di atas gulungan kertas atau kain tua yang dibentangkan, figur bergaya wayang dilihat dari samping dengan mata sipit dan hidung panjang, warna alami yang pudar, latar penuh ornamen tumbuhan dan awan".
- **Gerak khas:** gulungan dibentangkan perlahan, figur bergerak datar di dalam lukisan, ornamen awan dan daun bergoyang.
- **Huruf teks:** huruf hitam bergaya tulisan tangan lama di atas kertas, atau mode Tanpa teks.
- **Transisi:** **Bentang gulungan** (gulungan bergulir ke samping memperlihatkan babak berikutnya; transisi utama); **Gulung tutup**; **Cahaya pelita** (cahaya lampu minyak bergeser menyorot bagian lain gulungan).
- **Pembuka khas:** gulungan yang masih tergulung pada tiang kayu mulai terbuka di bawah cahaya pelita yang hangat.
- **Palet usulan:** krem kertas tua, merah bata, oker, hijau tua, hitam.
- **Risiko:** Omni mungkin belum mengenal wayang beber; style key dan model sheet wajib dibuat dan diperiksa bentuk figurnya. Cocok untuk cerita Panji dan kisah Jawa kuno.

### N7 · Lukisan baliho bioskop jadul — Uji coba
- **Baris gaya:** "Animasi bergaya lukisan tangan baliho bioskop Indonesia tahun 1970–80-an: cat poster tebal dengan sapuan kuas terlihat, warna mencolok dan kontras tinggi, wajah dramatis dengan bayangan tegas, komposisi heroik, proporsi sedikit tidak sempurna seperti lukisan baliho asli".
- **Gerak khas:** rambut dan kain berkibar dramatis, latar sinar warna yang memancar, zoom dramatis ke wajah.
- **Huruf teks:** huruf judul film jadul yang tebal, berbayang tiga dimensi, berwarna merah dan kuning.
- **Transisi:** **Sinar memancar** (sinar berwarna memancar dari tengah lalu membuka adegan baru); **Sapuan cat** (kuas besar mengecat adegan berikutnya); **Zoom kejut** (zoom cepat ke wajah lalu berganti adegan).
- **Palet usulan:** merah menyala, kuning, biru tua, hitam, kulit sawo matang.
- **Hindari:** wajah aktor film Indonesia yang nyata; judul film nyata; senjata dan ledakan (ganti dengan sinar dan efek warna).
- **Risiko:** wajah tokoh bisa mirip aktor lama yang terkenal, jadi generate ulang dengan ciri berbeda. Kuat untuk humor, nostalgia, dan promosi.

## E. Film realistis

### R1 · Film sinematik realistis (live-action) — Teruji
Preset **Drama hangat** sudah teruji (40 detik, 9:16). Preset lain belum. Template adegan, aturan suara, review, dan perakitan ada di **Panduan khusus gaya realistis**.
- **Kapan dipakai:** profil tokoh sejarah, drama, kisah inspiratif, dramatisasi sejarah, dan video promosi bergaya iklan. Untuk penonton anak kecil, gaya animasi biasanya lebih cocok. Patuhi Prinsip inti nomor 9.
- **Baris gaya:** "Film live-action sinematik yang fotorealistis: manusia nyata yang diperankan aktor, kulit dengan pori dan tekstur alami, rambut dan kain dengan detail nyata, fisika gerak yang alami, direkam dengan kamera sinema digital, lensa [35mm / 50mm / 85mm], depth of field dangkal, butiran film halus, color grading [preset]. Bukan animasi, bukan kartun, bukan 3D render, bukan ilustrasi".
- **Preset tampilan (color grading):**

| Preset | Kata tampilan | Cocok untuk |
|---|---|---|
| Epik sejarah (default) | cahaya matahari keemasan, debu di udara, grading hangat oranye-cokelat dengan bayangan teal, lensa anamorfik dengan flare horizontal tipis | tokoh dan peristiwa sejarah |
| Drama hangat | cahaya jendela lembut, warna natural hangat, kontras rendah | kisah keluarga, inspiratif |
| Dokumenter | kamera handheld stabil, cahaya natural apa adanya, warna netral | edukasi, profil, sains |
| Iklan komersial | cahaya studio bersih dan terang, warna jenuh rapi, gerak kamera mulus, produk tajam | promosi UMKM, brand |
| Malam noir | cahaya rendah, lampu praktis hangat, bayangan dalam, sedikit kabut | misteri, ketegangan ringan |

- **Gerak khas:** mikro-ekspresi wajah, napas dan kedipan alami, rambut dan kain bergerak ditiup angin, debu atau partikel di berkas cahaya, gerak kamera seperti film (dolly, crane, gimbal, handheld lembut).
- **Akting:** tulis emosi sebagai ekspresi halus yang realistis ("mata berkaca-kaca, rahang mengeras sejenak, lalu senyum tipis"), bukan ekspresi berlebihan ala kartun.
- **Huruf teks:** default **Tanpa teks**; judul, nama, dan tahun ditambahkan di editor sebagai lower third atau kartu judul (lihat Perintah perakitan). Kalau tetap dengan teks: "teks judul film serif putih tipis dengan sedikit bayangan, seperti kartu judul film, di sepertiga atas frame".
- **Transisi:** **Match cut** (bentuk atau gerak yang sama menyambung dua shot); **Wipe benda lewat** (orang, kain, atau dahan lewat dekat lensa); **Whip pan**; **Dissolve cahaya** (cahaya matahari atau flare memutih lalu membuka shot berikutnya); **Rack focus** (lokasi sama saja); **Tembus objek** (kamera bergerak melewati pintu atau jendela).
- **Pembuka khas:** establishing shot dari drone atau crane yang bergerak pelan di atas lokasi saat golden hour, lalu turun menuju tokoh.
- **Style key:** "Still frame film sinematik fotorealistis: [latar umum], [preset grading], lensa anamorfik, depth of field dangkal. [Rasio]. Tanpa teks, tanpa orang." Isinya hanya suasana: jangan memuat bangunan atau benda utama yang punya aset lokasi sendiri, dan **jangan dilampirkan ke generasi adegan** (lihat R-1).
- **Model sheet (pengganti template umum), wajib empat foto termasuk tampak belakang:** "Foto referensi karakter fotorealistis untuk casting film, dengan grading seperti gambar terlampir: [deskripsi kanon]. Empat foto berdampingan dari kiri ke kanan: close-up wajah dari depan, close-up tiga perempat, seluruh badan dari depan, dan seluruh badan dari belakang. Di foto keempat orang yang sama berdiri membelakangi kamera dengan kepala lurus sehingga wajahnya tidak terlihat, memperlihatkan [rambut dari belakang] dan [pakaian bagian belakang]. Pakaian, tinggi, dan postur di foto ketiga dan keempat sama persis. Latar abu-abu studio polos, cahaya studio lembut. Orang fiktif, bukan orang nyata yang dikenal. Tanpa teks." Tanpa tampak belakang, Omni mengarang sendiri bagian belakang kepala, punggung, dan pakaian saat tokoh membelakangi kamera, sehingga tokoh tampak berganti orang.
- **Tampak belakang susulan:** kalau model sheet sudah jadi tetapi tidak punya tampak belakang (mis. hanya tiga foto), jangan buat ulang seluruh sheet. Lampirkan sheet itu dan buat satu gambar tambahan, lalu simpan di Flow sebagai `[Nama]-Belakang`: "Foto referensi fotorealistis seluruh badan dari belakang dari orang yang sama persis seperti gambar terlampir: berdiri tegak membelakangi kamera, kepala lurus sehingga wajah tidak terlihat, [rambut dari belakang], [pakaian bagian belakang]. Pakaian, warna, warna kulit, tinggi, dan postur sama persis seperti gambar terlampir, tanpa tambahan apa pun. Latar abu-abu studio polos, cahaya studio lembut, grading sama. Tanpa teks." Periksa hasilnya terhadap foto seluruh badan dari depan: panjang dan warna rambut, warna dan potongan pakaian, ikat pinggang, alas kaki.
- **Deskripsi kanon:** lebih detail daripada gaya animasi. Sebutkan bentuk wajah, warna kulit, bentuk hidung dan alis, warna dan panjang rambut atau janggut, satu ciri khas (tahi lalat, bekas luka kecil, kerutan dahi), tinggi dan postur, serta potongan pakaian. Tambahkan **ciri dari belakang**: bentuk rambut di belakang kepala dan tengkuk (mis. "rambut hitam pendek, bagian tengkuk dicukur rapi"), bagian belakang pakaian (mis. "punggung kemeja polos tanpa tulisan, ujung kemeja dimasukkan ke celana, ikat pinggang hitam terlihat melingkar"), dan alas kaki. Kalimat yang sama dipakai di prompt tampak belakang dan di setiap adegan.
- **Palet usulan:** mengikuti preset grading.
- **Hindari kata:** kartun, stylized, animasi, mata besar, proporsi kartun, CGI, 3D render, mainan, miniatur. Jangan pernah menulis nama aktor, selebritas, sutradara, atau judul film.
- **Risiko (yang sudah terbukti ada di tabel R-1 sampai R-7; sisanya antisipasi):**
  - Wajah tokoh berubah antaradegan lebih mudah terlihat daripada gaya animasi → lampirkan foto referensi dan frame tokoh dari klip jadi (U16) di setiap adegan; salin deskripsi kanon kata per kata.
  - Gerak mulut yang tidak cocok lebih mencolok → utamakan narator (voice-over); dialog hanya bila perlu, ≤6 kata, dalam close-up.
  - Tangan dan jari cacat → hindari close-up tangan yang melakukan pekerjaan rumit.
  - Wajah mirip aktor terkenal → generate ulang dengan ciri wajah yang berbeda.
  - Kekerasan realistis dan anak yang tampil menonjol lebih ketat difilter → visual damai; anak cukup sebagai figuran di latar.
  - Hasil bergeser menjadi semi-animasi atau kulit tampak plastik → tegaskan "fotorealistis, kulit dengan pori alami, bukan 3D render".
  - Teks buatan Omni terasa janggal di gaya realistis → tambahkan teks di editor.

### R2 · Dokumenter alam — Uji coba
- **Baris gaya:** "Rekaman dokumenter alam yang fotorealistis: lensa tele dan makro, detail bulu, kulit, dan daun yang tajam, gerak lambat, cahaya alami pagi atau senja, kamera stabil di atas gimbal atau tripod, depth of field dangkal. Bukan animasi, bukan 3D render".
- **Gerak khas:** hewan bergerak alami, slow-motion pada momen penting (kepakan sayap, tetesan air), kabut dan cahaya bergeser, timelapse awan atau bunga mekar.
- **Huruf teks:** default **Tanpa teks**; nama spesies dan fakta ditambahkan di editor sebagai lower third.
- **Transisi:** **Rack focus** (lokasi sama saja); **Match cut gerak** (kepakan sayap menyambung ke daun yang bergoyang); **Dissolve cahaya**; **Timelapse** (waktu berlalu cepat menjadi adegan berikutnya).
- **Pembuka khas:** aerial drone pelan di atas hutan, laut, atau gunung saat fajar.
- **Palet usulan:** warna alami sesuai lokasi.
- **Hindari:** hewan yang mirip maskot terkenal; manusia di frame kecuali figuran jauh; adegan pemangsaan berdarah.
- **Risiko:** anatomi hewan keliru (jumlah kaki, pola bulu), jadi sebut spesies dan ciri fisiknya dengan jelas dan cek dengan sumber. Fakta perilaku hewan harus dari sumber, bukan dari Omni. Risiko etis rendah; karena tampilannya realistis, ingatkan user untuk mengaktifkan penanda konten AI di platform (label di layar hanya bila diminta).

## F. Ikuti referensi

### X1 · Karakter dan gaya dari gambar user — Uji coba
Gaya tidak dipilih dari katalog, tetapi dibedah dari gambar yang diunggah user. **Jenis render video selalu mengikuti jenis gambar**: gambar 3D menghasilkan video 3D, gambar 2D menghasilkan video 2D, gambar realistis menghasilkan video realistis. Jenis render tidak pernah boleh berpindah.

**Langkah X1**
1. **Klasifikasikan jenis gambar** dengan tabel di bawah, lalu tulis satu baris ke user, misalnya: "Gambar ini 3D CGI stylized, jadi videonya tetap 3D dengan gaya induk T1." Kalau jenisnya ambigu (mis. 3D semi-realistis, atau ilustrasi yang tampak seperti render), sebutkan dua kemungkinan dan minta user memilih sebelum lanjut.

| Jenis gambar | Ciri yang dikenali | Kategori induk | Kalimat pengunci di baris gaya |
|---|---|---|---|
| 3D | volume dan bayangan nyata, kulit halus seperti render, tekstur material 3D | C. 3D (T1–T5) | "tetap animasi 3D CGI seperti gambar referensi, bukan 2D datar, bukan fotorealistik" |
| 2D | garis tepi, warna datar atau cel shading, sapuan kuas, tanpa volume 3D | B. 2D ilustratif (D1–D9) | "tetap animasi 2D datar seperti gambar referensi, bukan 3D, bukan fotorealistik" |
| Realistis | foto, atau render fotorealistis dengan pori kulit dan cahaya alami | E. Film realistis (R1–R2) | "tetap fotorealistis seperti gambar referensi, bukan animasi, bukan kartun" |
| Kerajinan fisik | flanel, clay, kertas, rajutan, boneka yang tampak dibuat tangan | A. Kerajinan tangan (K1–K7) | "tetap stop-motion [material] seperti gambar referensi" |
| Tradisi Nusantara | wayang, batik, relief, lukisan Bali | D. Nusantara (N1–N7) | "tetap bergaya [tradisi] seperti gambar referensi" |
| Campuran | mis. tokoh 3D di atas latar 2D | dua kategori | tulis kedua lapisan secara eksplisit: "tokoh 3D CGI di atas latar ilustrasi 2D datar" |

2. **Cek kepemilikan dan keamanan.** Karakter harus milik user, brand user, atau berlisensi. Tolak karakter dari film, kartun, game, atau merek pihak lain walaupun gambarnya diunggah user. Untuk gambar realistis, pastikan orangnya fiktif atau user sendiri atau orang yang sudah memberi izin, dan bukan tokoh publik (Prinsip inti nomor 9).
3. **Bedah DNA gaya** menjadi tabel: jenis render, proporsi, ciri khas tokoh, kostum (dengan potongannya), properti, tekstur, garis, cahaya, latar dan elemen, palet. Tunjukkan tabelnya ke user.
4. **Pilih gaya induk spesifik** di dalam kategori yang sama (mis. T1 preset Cerah Ceria). Dari gaya induk diwarisi set transisi, huruf teks, preset cahaya, daftar Hindari kata, dan Risiko. Elemen dari gaya lain di kategori yang sama boleh dipinjam (mis. kartu UI dari T4), tetapi tidak boleh meminjam dari kategori lain.
5. **Tulis baris gaya kustom** yang menggantikan baris gaya induk: "[jenis render], [proporsi], [tekstur], [garis bila ada], [cahaya], [palet], persis seperti gambar referensi @[Nama-Ref] ([Nama-Ref]); [kalimat pengunci dari tabel]".
6. **Tulis deskripsi kanon** dari gambar: wajah, mata, rambut, ciri khas (mis. kacamata bulat berbingkai hitam tebal), kostum dengan potongannya, properti, dan pengecualian untuk mencegah pergeseran.
7. **Aset:**
   - Simpan gambar user di Flow **tanpa diubah** dengan nama `[Nama]-Ref`. Gambar ini dilampirkan di setiap generasi.
   - Model sheet tambahan: "Model sheet dengan karakter persis seperti gambar terlampir, gaya dan jenis render yang sama: tampak samping, tampak belakang, tampak tiga perempat, dan tiga ekspresi (senang, kaget, berpikir), di atas latar polos. Tanpa teks." Periksa bahwa wajah dan kostum tidak berubah, dan bahwa tampak belakangnya benar-benar ada. Untuk gambar realistis, pakai model sheet empat foto dari modul R1 (termasuk seluruh badan dari belakang) dengan gambar user terlampir.
   - Style key: "Dunia satu bingkai penuh dalam gaya dan jenis render persis seperti gambar terlampir: [latar cerita]. [Rasio]. Tanpa teks, tanpa tokoh."
8. **Varian gaya saja:** kalau user hanya ingin meniru gaya gambar dengan tokoh baru, jalankan langkah 1–5, lalu buat model sheet tokoh baru "dalam gaya dan jenis render persis seperti gambar terlampir".
9. **Beberapa gambar sekaligus:** semua gambar harus satu jenis render. Kalau jenisnya berbeda, tanyakan mana yang menjadi gaya utama.

**Risiko (antisipasi):**
- Omni menggeser gaya ke arah gayanya sendiri (mis. tokoh 3D menjadi lebih realistis, atau 2D menjadi semi-3D) → kalimat pengunci wajib ada di setiap adegan, dan gambar `[Nama]-Ref` selalu dilampirkan.
- Properti khas hilang atau berganti tangan (mis. stylus dan smartphone) → masukkan ke kunci kondisi ("stylus putih selalu di tangan kanan").
- Latar polos dari gambar referensi terbawa ke adegan → tulis lokasi secara eksplisit: "bukan latar putih polos".
- Ikon, tulisan, atau elemen UI di gambar referensi ikut muncul padahal tidak diinginkan → sebutkan di prompt apakah elemen itu dipakai atau tidak.

**Contoh klasifikasi:** tokoh anak laki-laki berkacamata bulat dengan jaket navy beritsleting, kaos putih, sneakers putih, memegang stylus dan smartphone, dikelilingi kartu UI kaca biru muda → jenis 3D → gaya induk T1 preset Cerah Ceria, dengan kartu UI dipinjam dari T4.

---

# Panduan khusus gaya realistis

Berlaku untuk **R1** dan **X1 bergambar realistis**, dan mengalahkan aturan umum bila berbeda. R2 boleh memakai bagian review, perbaikan, dan perakitan (belum teruji). Sumbernya proyek "Hidup adalah Perjuangan" (lihat Contoh teruji). Yang belum dibuktikan diberi tanda *(belum teruji)*.

## Naskah
- **Format teruji:** tokoh fiktif menceritakan hidupnya. Semua baris berupa suara pengiring, kecuali **satu baris bicara langsung ke kamera** (6 kata) di beat terakhir, close-up 85mm. Gerak mulutnya pas.
- 4 adegan × 3 beat, 20–23 kata per adegan, paling banyak 8 kata per beat 3,3 detik. Semua baris diucapkan satu kali, berurutan.
- Dua lokasi boleh dalam satu adegan kalau disambung **dissolve cahaya** (malam di dalam ruangan → fajar di luar).
- Tanyakan sejak awal apakah user ingin tulisan penutup. Tulisan itu ditambahkan saat perakitan, bukan di prompt.

## Aset
- **Model sheet** empat foto (close-up depan, close-up tiga perempat, seluruh badan dari depan, **seluruh badan dari belakang**) rasio 16:9. Tiga foto pertama sudah teruji menjaga wajah dan pakaian konsisten di semua adegan. Foto keempat menjadi acuan saat tokoh membelakangi kamera *(belum teruji)*. Kalau user mengunggah model sheet tanpa tampak belakang, beri tahu dalam satu kalimat bahwa tampak belakangnya belum ada, lalu berikan prompt **Tampak belakang susulan** (modul R1) sebelum menulis prompt adegan.
- **Style key hanya untuk suasana dan tidak dilampirkan ke adegan.** Di prompt adegan, cahaya dan warna ditulis dengan kata dari preset.
- **Properti berulang** (mis. gerobak) dimasukkan ke gambar lokasi tempatnya muncul, lalu dideskripsikan sama di setiap adegan.
- **Cocokkan keadaan benda di aset dengan aksi.** Kalau pintu di gambar sudah tertutup, tulis aksi menutup daun jendela, bukan menutup pintu.
- Periksa bahwa eksterior dan interior tempat yang sama tidak saling bertentangan (bentuk atap, jendela, pintu).
- **Referensi kostum:** setelah Adegan 1 lolos, potong seluruh badan tokoh dari klipnya (`[Nama]-Kostum`) dan lampirkan di adegan berikutnya.
- Kalau user bilang sudah mengirim gambar tetapi tidak ada di chat, minta kirim ulang.

## Aturan prompt
1. **Pakaian ditulis bentuknya**, bukan nama bahannya saja: "celana panjang hitam model pantalon dengan dua pipa celana terpisah yang membungkus masing-masing kaki sampai mata kaki … Tanpa sarung". "Celana kain" bisa berubah menjadi sarung saat tokoh duduk.
2. **Bangunan:** "persis seperti gambar acuan, kecil dan sederhana, tidak diperbesar, tanpa tambahan apa pun".
3. **Blok suara dikunci sejak Adegan 1** dan disalin kata per kata ke semua adegan (isi dalam kurung siku sekali saja untuk satu proyek):
   ```
   Suara narator, sama dari awal sampai akhir: [pria/perempuan] Indonesia berusia [usia] tahun, suara [bariton rendah / alto] yang hangat [ciri, mis. sedikit serak halus], logat Indonesia netral, tempo pelan, nada tenang seperti bercerita kepada anaknya. Direkam dekat mikrofon di ruangan studio yang sunyi: jernih, tanpa gema. Suaranya tidak meninggi, tidak berteriak, tidak dramatis, tidak berbisik, dan tidak berubah karena hujan atau pergantian tempat. [Nama] di beat bicara memakai suara yang sama persis dengan narator.
   ```
4. **Tanpa musik latar, efek suara sangat pelan.** Musik dipasang terakhir (Langkah 7). Hujan ditulis "hujan sangat pelan di kejauhan".
5. **Mulut dikunci di setiap beat narasi**, bukan hanya di aturan adegan: tambahkan "Mulutnya tertutup rapat, ia tidak berbicara." di akhir deskripsi visual tiap beat yang menampilkan wajah *(belum teruji per beat; aturan satu kali di awal adegan pernah gagal setelah blok suara dibuat rinci)*.
6. **Hindari tangan yang memanipulasi benda di dekat kamera** (memasang tutup kaleng, membuka kemasan). Pindahkan perhatian dengan rack focus atau tatapan.
7. **Arah aksi terhadap benda ditulis fisik** ("berjalan di depan sambil menarik gerobak dengan memegang pegangan kayunya"). Omni membuat "mendorong" menjadi menarik.
8. **Beat yang memperlihatkan punggung tokoh** (berjalan menjauh, menatap ke luar jendela, kamera mengikuti dari belakang): lampirkan model sheet empat foto atau `[Nama]-Belakang`, dan tulis di beat itu "tampak belakang tokoh persis seperti foto tampak belakang di model sheet: [ciri dari belakang dari deskripsi kanon]" *(belum teruji)*.

## Template adegan realistis (10 detik)
Lampirkan hanya model sheet tokoh (empat foto, atau tiga foto ditambah `[Nama]-Belakang`), referensi kostum, dan gambar lokasi.
```
Film live-action sinematik yang fotorealistis: manusia nyata yang diperankan aktor, kulit dengan pori dan tekstur alami, rambut dan kain dengan detail nyata, gerak alami, direkam dengan kamera sinema digital, lensa 35mm dan 85mm, depth of field dangkal, butiran film halus. Bukan animasi, bukan kartun, bukan 3D render, bukan ilustrasi. [Preset]: [cahaya], kontras rendah, palet [4–5 warna].
Gerak hidup di setiap frame: napas dan kedipan alami, [2–3 gerakan suasana]. Kamera selalu bergerak perlahan dan tidak pernah diam. Setiap pergantian shot memakai transisi yang dinamai di bawah, bukan potongan mendadak. [Rasio], subjek utama di sepertiga tengah dan bawah frame.
Karakter: @[Nama] ([Nama]), dengan pakaian persis seperti @[Nama-Kostum] ([Nama-Kostum]): [deskripsi kanon, kata per kata, bentuk pakaian dan pengecualian]. [Figuran dan di beat mana.]
Aturan karakter: [jika 2+ tokoh bernama.]
Lokasi: [nama deskriptif], ditampilkan di @[File-Lokasi] ([File-Lokasi]): [ciri yang harus tetap].
Aturan untuk seluruh adegan: wajah dan pakaian sama di semua shot. [Bangunan/benda] persis seperti gambar acuan. Di beat narasi tidak ada tokoh yang mengucapkan kata apa pun.
[Blok suara]
Setiap baris di bawah diucapkan tepat satu kali, sesuai urutan, hanya oleh pembicara yang ditulis. Tidak ada ucapan lain, termasuk dari figuran. Tanpa musik latar sama sekali: tidak ada musik, lagu, atau nada instrumen apa pun. Efek suara dibuat sangat pelan.
Jangan menampilkan teks, huruf, atau tulisan apa pun di layar.

Beat 1 (0–3,3 detik): [shot, satu gerakan kamera, aksi, akting halus]. Mulutnya tertutup rapat, ia tidak berbicara.
Narator berkata dengan tenang: "[baris]"
Suara: [efek sangat pelan].

Transisi, [nama]: [deskripsi].

(Beat 2 dan 3 dengan pola yang sama. Beat bicara langsung: "menatap lurus ke lensa kamera" dan "[Nama] berkata:", tanpa kalimat mulut tertutup.)
```

## Review klip realistis
Selain Langkah 5:
- **Frame resolusi penuh** di shot pembuka dan saat tokoh duduk: bentuk pakaian dan atap bangunan.
- **Mulut:** potong area wajah 5–6 frame per detik di setiap beat narasi; bibir tidak boleh membentuk kata. Contact sheet 2 fps tidak cukup untuk ini.
- **Benda yang disentuh tangan:** periksa frame demi frame di sekitar sentuhan.
- **Shot dari belakang:** bandingkan frame resolusi penuh dengan foto tampak belakang: bentuk dan panjang rambut, tengkuk, punggung pakaian, ikat pinggang, alas kaki.
- **Ucapan:** kalau komputer punya faster-whisper, jalankan `scripts/transkrip.py klip.mp4` untuk memeriksa urutan dan pengulangan. Ini tidak menilai warna suara.
- **Warna suara:** Claude tidak bisa menilainya, dan tinggi nada yang sama tidak menjamin suaranya terdengar sama. **Mulai Adegan 2, setiap klip lolos, sambung semua klip yang sudah ada menjadi pratinjau** (`scripts/rakit_realistis.py` tanpa `--baris1`) dan minta user mendengarkan perpindahannya **sebelum** generate adegan berikutnya. Pada proyek teruji, suara berbeda baru ketahuan setelah video selesai digabung.

## Perbaikan lewat penyuntingan (tanpa kredit)
Tawarkan ini sebelum meminta generate ulang. Simpan sebagai file baru, periksa framenya, dan beri tahu user apa yang diubah.

**Cacat pendek di dalam satu shot:** buang frame yang rusak lalu perlambat bagian bagus sebelumnya untuk mengisinya (kecepatan jangan di bawah 0,65). `A` = frame awal shot, `B` = frame pertama yang rusak, `C` = frame awal shot berikutnya (`ffmpeg -vf "select='gt(scene,0.15)',showinfo"` membantu menemukannya).
```bash
ffmpeg -i klip.mp4 -filter_complex "[0:v]split=3[s1][s2][s3];[s1]trim=start_frame=0:end_frame=A,setpts=PTS-STARTPTS[a];[s2]trim=start_frame=A:end_frame=B,setpts=(PTS-STARTPTS)*(C-A)/(B-A),minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,tpad=stop_mode=clone:stop_duration=1,trim=end_frame=(C-A),setpts=PTS-STARTPTS[b];[s3]trim=start_frame=C,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0,setpts=N/(24*TB)[v]" -map "[v]" -map 0:a -r 24 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a copy perbaikan.mp4
```
Ganti `(C-A)`, `(B-A)`, `A`, `B`, `C` dengan angkanya.

**Suara klip baru sudah cocok tetapi satu shot gambarnya salah** (mis. mulut ikut bicara): pakai gambar shot itu dari klip lama dan suara dari klip baru, disambung dengan sapuan buram. `L` = jumlah frame yang diambil dari klip lama, `Y` = frame di klip baru tempat shot berikutnya sudah bersih, `X` = `Y` + 10.
```bash
ffmpeg -i lama.mp4 -i baru.mp4 -filter_complex "[0:v]trim=end_frame=L,setpts=(PTS-STARTPTS)*X/L,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,tpad=stop_mode=clone:stop_duration=1,trim=end_frame=X,setpts=N/(24*TB),fps=24,format=yuv420p,setsar=1,settb=AVTB[a];[1:v]trim=start_frame=Y,setpts=N/(24*TB),fps=24,format=yuv420p,setsar=1,settb=AVTB[b];[a][b]xfade=transition=hblur:duration=0.4166667:offset=T,setpts=N/(24*TB)[v]" -map "[v]" -map 1:a -r 24 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a copy gabungan.mp4
```
`T` adalah `Y` dibagi 24, ditulis desimal (mis. Y = 88 → T = 3.6666667). Kedua perintah ini untuk klip 24 fps.

## Perakitan realistis
```bash
# Langkah 6: rakitan tanpa musik, untuk disetujui
python scripts/rakit_realistis.py --keluaran rakitan.mp4 --baris1 "[kalimat 1]" --baris2 "[kalimat 2]" adegan1.mp4 adegan2.mp4 adegan3.mp4 adegan4.mp4
# Langkah 7: setelah disetujui, klip dan teks yang sama ditambah musik
python scripts/rakit_realistis.py --keluaran final.mp4 --baris1 "[kalimat 1]" --baris2 "[kalimat 2]" --musik musik.mp3 adegan1.mp4 adegan2.mp4 adegan3.mp4 adegan4.mp4
```
Skrip ini dipakai untuk semua gaya. Skrip menyamakan keras suara tiap klip (sekitar -16 LUFS), menyambung klip dengan **L-cut**, membuat kartu penutup 3,5 detik dari frame terakhir yang diburamkan, dan dengan `--musik` memasang satu musik untuk seluruh video.
- **Musik (`--musik`):** musik diatur `--musik-db` (default -3,5 dB) dari target narasi, lalu otomatis turun sekitar 3 dB saat ada suara (ducking). Hasil teruji dengan musik uji: saat narator bicara musik ±6 dB di bawahnya, jelas terdengar tetapi tidak menutupi narasi. Fade-in 0,8 detik, fade-out 3 detik di akhir, dan musik terus mengalir di bawah kartu penutup. Musik harus lebih panjang dari video; `--musik-mulai` melewati intro lagu. Skrip menolak musik yang terlalu pendek.
- **L-cut di setiap sambungan (default `--tumpang 0.6`):** awal klip Omni biasanya hampir senyap selama ±0,3 detik, dan klip lama membawa musiknya sendiri. Kalau disambung biasa, suara putus lalu ada lubang senyap tepat di potongan gambar (R-8). L-cut tetap dipakai walaupun klip tanpa musik, agar suasana dan efek suara tersambung. Skrip memulai audio klip berikutnya sekitar 0,6 detik lebih awal di bawah ekor musik klip sebelumnya, memudarkan ekor itu dengan kurva lembut, lalu membuang awal klip berikutnya yang senyap dari gambar, sehingga potongan gambar jatuh tepat sebelum suaranya masuk. Gambar dan suara tetap sinkron; total durasi berkurang sekitar 0,6 detik per sambungan. Tumpang dikurangi otomatis kalau ucapan klip sebelumnya berakhir terlalu dekat dengan ujung klip. Baca baris `sambungan ...` di keluaran skrip, lalu periksa dengan `scripts/transkrip.py` bahwa semua baris tetap terdengar utuh.
- Klip berukuran berbeda (mis. 1920×1080 dan 1280×720) diperkecil ke ukuran terkecil. Fps dan rasio harus sama.
- **Tidak ada label di layar** kecuali user memintanya.
- Ukuran teks penutup 42 px pada lebar 720; teks yang lebih besar mepet ke tepi di ponsel yang ramping.
- Tanpa `--musik`, kartu penutup tidak bersuara; dengan `--musik`, musik mengalir di bawahnya.
- Pastikan fade-out di akhir tidak memotong kata terakhir.
- Revisi disimpan dengan nama baru (`-v2`), versi lama tidak ditimpa.
- Saat menyerahkan video, ingatkan penanda "konten buatan AI" di platform.

---

# Catatan kegagalan

## Umum (teruji)

| # | Apa yang salah | Penyebab | Perbaikan |
|---|---|---|---|
| U1 | Omni mengarang tempat dan tokoh sendiri | Referensi tidak dilampirkan ke generasi | Lampirkan setiap referensi ke generasi itu sendiri, pilih dari daftar @ |
| U2 | Ucapan tidak selaras dengan visual | Narasi di satu blok audio di akhir | Baris ucapan di dalam setiap beat |
| U3 | Teks kehilangan kata | Teks berupa kalimat panjang | Frasa kunci 2–4 kata |
| U4 | Layar menampilkan nama file | Nama file di isi prompt | Nama deskriptif; aturan teks melarang nama referensi |
| U5 | Benda atau posisi salah | Tidak ada kunci kondisi | Kunci kondisi beserta hasil akhirnya |
| U6 | Pakaian tertukar antartokoh | Tokoh mirip dan adegan terlalu padat | Aturan karakter dengan ciri eksklusif; pecah adegan |
| U7 | Narator mengulang baris | Ada beat tanpa ucapan | Setiap beat satu baris; "tepat satu kali, sesuai urutan" |
| U8 | Teks tidak muncul | Teks disebut "kecil" | "berukuran besar … terbaca dengan jelas" |
| U9 | Aksi besar terlewat | Terlalu banyak peristiwa | Satu peristiwa besar per beat |
| U10 | Klip terasa statis | Sedikit beat, kamera diam | 3–4 beat, gerak konstan, transisi bernama |
| U11 | Adegan baru melanjutkan lokasi yang salah | Scene extension melintasi lokasi | Lokasi baru = generasi baru |
| U12 | Unggahan ditolak ("can't use audio input") | Omni tidak menerima audio | Jangan merencanakan lip sync ke rekaman |
| U13 | Kata sorot hanya berwarna separuh ("**Salah**uddin") | "dengan 'X' berwarna emas" untuk kata panjang | "kata 'X' seluruhnya berwarna [warna] pada semua hurufnya" + aturan seluruh huruf di Aturan teks |
| U14 | Prompt diblokir Flow | Nama tempat suci nyata + kata bernuansa konflik | Sebutan generik ("kota suci"), kalimat positif, nama asli ditambahkan di editor |
| U15 | Aset ditandai abu-abu di Flow dan tidak bisa dipakai | Gambar aset berisi landmark keagamaan nyata | Buat ulang aset tanpa landmark ("tanpa kubah, tanpa menara, tanpa bangunan ibadah") |
| U16 | Kostum tokoh bergeser antaradegan | Deskripsi kanon hanya menyebut warna | Sebut potongan pakaian; lampirkan frame tokoh dari klip jadi sebagai referensi kostum |
| U17 | Gaya huruf berbeda antaradegan | Gaya huruf tidak dikunci | Sebut gaya huruf yang sama persis di Aturan teks setiap adegan |
| U18 | Benda yang dilarang tetap muncul (bayi di ayunan) | Larangan "tidak terlihat" lemah | Tutup secara fisik ("tertutup kelambu tipis"), atau terima kalau sesuai narasi |
| U19 | Lokasi kerajinan menjadi kotak di atas meja | Kata "diorama di atas meja" | Lihat Hindari kata di K1 |
| U20 | Tokoh mirip tokoh terkenal | Kombinasi warna dan pakaian khas | Ubah warna, siluet, aksesori; tambahkan pengecualian |

## Gaya realistis (teruji, R1)

| # | Apa yang salah | Penyebab | Perbaikan |
|---|---|---|---|
| R-1 | Atap bangunan berbeda dari aset lokasi (seng menjadi rumbia) | Style key memuat bangunan menonjol dan ikut dilampirkan; larangan "hanya untuk cahaya" diabaikan | Jangan lampirkan style key ke adegan; tulis preset dengan kata |
| R-2 | Celana panjang berubah menjadi sarung saat duduk | Hanya ditulis "celana kain" | Tulis dua pipa celana terpisah, "tanpa sarung" |
| R-3 | Tutup kaleng menempel janggal, seolah ada dua lubang | Tangan memasang tutup dekat kamera | Hindari aksi itu; atau potong dan perlambat bagian bagus |
| R-4 | Warna suara narator di satu adegan berbeda | Deskripsi suara terlalu singkat; suasana adegan (hujan) mungkin ikut memengaruhi (dugaan) | Blok suara rinci dan sama di semua adegan, efek sangat pelan; pratinjau gabungan sejak Adegan 2 |
| R-5 | Tokoh menggerakkan mulut di beat narasi lalu berhenti di tengah kalimat | Muncul setelah blok suara dibuat rinci; kunci mulut hanya ditulis sekali | Kunci mulut di setiap beat; atau pakai gambar klip lama + suara klip baru |
| R-6 | Bangunan menjadi lebih besar atau penuh barang di adegan penutup | Tidak ada kunci bentuk | "persis seperti gambar acuan, tidak diperbesar, tanpa tambahan" |
| R-7 | Tulisan penutup mepet ke tepi layar | Ukuran 50 px pada lebar 720 | 42 px |
| R-8 | Backsound putus dan tidak mengalir di sambungan antaradegan | Klip disambung biasa: musik klip pertama berhenti di ujungnya, awal klip berikutnya ±0,3 detik hampir senyap (-45 dB), lalu musik yang berbeda masuk | Klip dibuat tanpa musik dan satu musik dipasang setelah rakitan disetujui (Prinsip inti nomor 10, Langkah 7); L-cut `rakit_realistis.py` menumpangkan audio ±0,6 detik dan membuang awal yang senyap dari gambar (lihat Perakitan realistis) |

## Antisipasi (belum teruji)
- Omni tetap menambahkan musik latar walaupun dilarang: tambahkan kalimat larangan di akhir blok suara dan di beat terakhir ("Tidak ada musik sama sekali; jeda antarbaris hanya berisi suara ruangan yang pelan") lalu generate ulang. Musik bawaan yang tersisa akan bertabrakan dengan musik Langkah 7.
- Klip tanpa musik terasa kosong saat direview satu per satu: wajar, karena musik dipasang di akhir. Beri tahu user sejak awal.
- Nama studio atau judul film di prompt bisa ditolak atau menarik hasil ke tokoh terkenal.
- Gerak mulut tidak cocok saat dialog: maksimal satu dialog per adegan, ≤6 kata, satu pembicara per beat.
- Kamera terlalu liar: satu gerakan kamera per beat.
- Emosi datar: tulis emosi dan urutan antisipasi → aksi → reaksi.
- Gaya 2D berubah menjadi semi-3D: tegaskan "2D datar, bukan 3D".
- Gaya realistis (R1) bergeser menjadi semi-animasi, atau wajah tokoh berubah antaradegan: lihat Risiko di modul R1. (Tidak terjadi pada proyek teruji yang memakai model sheet dan referensi kostum.)
- Tokoh realistis yang membelakangi kamera tampak seperti orang lain (rambut, punggung pakaian, atau postur berbeda) karena model sheet tidak punya tampak belakang: pakai model sheet empat foto atau `[Nama]-Belakang`, dan Aturan prompt nomor 8 di Panduan khusus gaya realistis.

## Mendiagnosis klip yang buruk
1. Gaya atau tempat salah → U1, U19, risiko di modul gaya.
2. Tokoh berubah atau mirip tokoh terkenal → U6, U16, U20.
3. Teks salah → U3, U4, U8, U13, U17.
4. Ucapan salah atau berulang → U2, U7.
5. Kondisi benda salah → U5, U18.
6. Aksi terlewat → U9.
7. Statis → U10.
8. Diblokir atau aset abu-abu → U14, U15.
9. Khusus realistis: bangunan atau pakaian berubah → R-1, R-2, R-6; benda di tangan janggal → R-3; suara beda → R-4; backsound putus di sambungan atau klip masih bermusik → R-8 dan Antisipasi; mulut ikut bicara → R-5; tokoh tampak seperti orang lain saat membelakangi kamera → tampak belakang di model sheet (modul R1) dan Aturan prompt nomor 8.

---

# Contoh teruji

## Salahuddin al-Ayyubi (T1, 20 detik, 9:16, Edukasi)
Aset: Gaya-Ayyubi (style key), Salahuddin (model sheet), Salahuddin-Kostum (frame dari klip Adegan 2), Kota-Tikrit, Bukit-Hattin, Gerbang-Kota-Tua.
Keputusan penting: tidak ada adegan perang atau pihak lawan; pedang selalu di sarung; "Baitul Maqdis" ditulis "kota suci" di prompt dan ditambahkan sebagai teks di editor; narasi "Tanpa dendam, warga boleh menebus diri" (akurat, tidak dilebih-lebihkan).

Pola prompt yang terbukti di Adegan 1 (lolos review):
- **Struktur 4 beat:** kota saat fajar (crane turun) → tembus jendela → ayunan berlentera → flare putih → tokoh di atas kuda (dolly in) → wipe kain panji → orbit, tokoh menoleh dan tersenyum.
- **Tokoh dengan referensi kostum:** `Karakter: @Salahuddin (Salahuddin), dengan pakaian persis seperti @Salahuddin-Kostum (Salahuddin-Kostum): ...` diikuti deskripsi kanon yang menyebut potongan pakaian ("jubah panjang hijau zaitun tua yang tertutup rapat dari leher sampai pergelangan kaki dengan kerah V kecil, sorban dililit rapat tanpa ekor menjuntai") dan pengecualian ("tanpa mantel terbuka, tanpa janggut lancip, tanpa mahkota").
- **Angka tahun:** `Narator berkata: "Sekitar tahun seribu seratus tiga puluh tujuh, di kota Tikrit,"` dengan `Teks: "Tikrit, 1137"`.
- **Sorot penuh:** `Teks: "Salahuddin al-Ayyubi" dengan kata "Salahuddin" seluruhnya berwarna emas pada semua hurufnya, dari huruf S pertama sampai huruf n terakhir, sedangkan "al-Ayyubi" seluruhnya krem.`
- **Aturan teks** ditambah kalimat: "Kata yang diberi warna emas berwarna emas pada seluruh hurufnya, dari huruf pertama sampai terakhir; jangan pernah mewarnai hanya sebagian kata."
Hasil: semua beat, transisi, warna sorot, dan kostum lolos. Bayi tetap muncul di ayunan walau dilarang (U18), tetapi diterima karena sesuai narasi. Gaya huruf sedikit berbeda dari Adegan 2 (U17).

## Hidup adalah Perjuangan (R1 Drama hangat, 40 detik, 9:16, Standar, tanpa teks)
Cerita fiktif: Pak Arif, 45 tahun, warungnya sepi, hampir menyerah, dikuatkan istri, mulai lagi dengan gerobak, bangkit. Aset: Gaya-Arif (suasana), Pak-Arif dan Bu-Sari (model sheet), Pak-Arif-Kostum (frame Adegan 1), Warung-Depan, Warung-Dalam, Jalan-Gerobak.

| Adegan | Beat | Narasi |
|---|---|---|
| 1 Awal | crane turun → dissolve cahaya → warung ramai → wipe pembeli → buka jendela | "Nama saya Arif. Hidup mengajari saya satu hal." / "Dulu, warung kecil ini penuh pembeli." / "Setiap pagi, saya bangun dengan harapan." |
| 2 Jatuh | menunggu sendirian → rack focus → kaleng berisi koin → match cut → jendela ditutup, mata basah | "Lalu keadaan berubah. Pembeli makin jarang datang." / "Tabungan habis, dan utang mulai menumpuk." / "Malam itu, saya menutup warung. Saya ingin menyerah." |
| 3 Titik balik | istri membawa teh → rack focus → saling menatap → dissolve cahaya → gerobak saat fajar | "Istri saya duduk di samping saya, tanpa mengeluh." / "Katanya, jatuh itu biasa. Yang penting bangun lagi." / "Besoknya, saya mulai lagi dari sebuah gerobak." |
| 4 Bangkit | gerobak di hujan → whip pan → pembeli kembali → rack focus → bicara ke kamera | "Tidak mudah. Kadang hujan, kadang tak laku." / "Pelan-pelan pembeli kembali. Warung saya buka lagi." / (langsung) "Hidup itu perjuangan. Jangan pernah menyerah." |

Hasil: disetujui user. Adegan 1 dan 4 masing-masing dibuat dua kali (R-1, R-2, R-4); cacat Adegan 2 (R-3) dan Adegan 4 (R-5) diperbaiki lewat penyuntingan. Penutup 3,5 detik: "Hidup adalah perjuangan. Jangan menyerah." Label di layar dihapus atas permintaan user.

## Pedang di Batu (K1 flanel, 50 detik, Standar)
Sumber: *Le Morte d'Arthur* karya Malory (1485, domain publik). Palet: krem, terakota, hijau sage, kuning mustard, biru langit. Adegan 4 awalnya satu adegan dan gagal (tokoh tercampur, adegan berlutut terlewat), lalu dipecah menjadi 4A dan 4B. Detail yang membuatnya berhasil: kunci kondisi "pedang tetap tertancap di batu sampai Arthur mencabutnya di Beat 2; setelah itu pedang tetap di tangan Arthur dan batunya kosong"; aturan karakter "Arthur tidak pernah memakai baju zirah atau jubah dan selalu berambut cokelat. Sir-Kay adalah satu-satunya karakter dengan rambut pirang, baju zirah perak, dan jubah kuning mustard. Hanya Arthur yang pernah menyentuh pedang"; raja tua diberi jubah hijau sage tanpa bulu agar tidak mirip Sinterklas.

---

# Perintah contact sheet

```bash
#!/usr/bin/env bash
# Cara pakai: contact_sheet.sh <video> [hasil.jpg]
set -e
in="${1}"; out="${2:-contact_sheet.jpg}"
[ -f "$in" ] || { echo "file tidak ditemukan: $in"; exit 1; }
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
echo "durasi: ${dur} detik"
ffmpeg -v error -y -i "$in" -vf "fps=2,scale=480:-1,tile=5x4" -frames:v 1 "$out"
echo "tersimpan: $out (frame dari kiri ke kanan, atas ke bawah, berjarak 0,5 detik)"
```
Untuk klip 9:16, ganti `scale=480:-1` menjadi `scale=270:-1`.

# Perintah perakitan

Menyambung dua klip dan menambahkan satu teks tambahan dengan fade (sesuaikan teks, posisi `y`, dan waktu `t` berdasarkan pemeriksaan frame):
```bash
ffmpeg -y -i adegan1.mp4 -i adegan2.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a];[v]drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='Baitul Maqdis':fontsize=50:fontcolor=0xF4DC8E:borderw=2:bordercolor=0x5A3A12:shadowcolor=0x00000088:shadowx=2:shadowy=3:x=(w-text_w)/2:y=378:alpha='if(lt(t,13.28),0,if(lt(t,13.43),(t-13.28)/0.15,if(lt(t,14.08),1,if(lt(t,14.3),(14.3-t)/0.22,0))))'[vo]" -map "[vo]" -map "[a]" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart hasil.mp4
```
Untuk lebih dari dua klip, tambahkan input dan ubah `concat=n=` sesuai jumlah klip. Sebelum menyambung, pastikan semua klip punya resolusi, fps, dan sample rate audio yang sama (cek dengan ffprobe).