# Animation Studio by Megabagus

**Ubah cerita menjadi video animasi bernarasi, lewat prompt Google Flow / Gemini Omni yang disusun Claude.**

Berikan cerita, legenda, cerita rakyat, sejarah, profil tokoh, atau materi pelajaran. Claude memilihkan gaya, menyusun rencana adegan dalam bahasa sederhana, lalu menulis prompt lengkap untuk setiap adegan 10 detik: aset (style key, model sheet karakter, lokasi), narasi, teks di layar, transisi, sampai perakitan akhir. *Gratis untuk pemakaian non-komersial; pemakaian komersial perlu izin ([Lisensi](#lisensi)).*

> [!IMPORTANT]
> **Dibuat untuk Claude.** Skill ini menulis prompt; videonya dibuat di Google Flow dengan Gemini Omni (butuh akun dan kredit Google Flow Anda sendiri). Untuk hasil terbaik, set effort ke **high** (di Claude Code, ketik `/effort high`).

## 30 gaya dalam 5 kategori

| Kategori | Gaya |
|---|---|
| **A. Kerajinan tangan** | K1 kolase flanel/kertas/rajut/kardus, K2 clay, K3 boneka rajut, K4 pop-up book, K5 origami, K6 animasi pasir, K7 siluet potongan kertas |
| **B. 2D ilustratif** | D1 anime, D2 cat air buku cerita, D3 lukisan tinta, D4 kartun klasik, D5 flat vector, D6 doodle papan tulis, D7 komik halftone, D8 infografis data, D9 miniatur Persia/Utsmani |
| **C. 3D** | T1 3D sinematik, T2 low-poly, T3 isometrik, T4 holografik, T5 figur mainan vinyl |
| **D. Nusantara** | N1 wayang kulit, N2 wayang golek, N3 relief candi hidup, N4 batik bergerak, N5 lukisan Bali, N6 wayang beber, N7 baliho bioskop jadul |
| **E. Film realistis** | R1 film sinematik live-action, R2 dokumenter alam |
| **F. Ikuti referensi** | X1 karakter dan gaya dari gambar Anda sendiri (3D tetap 3D, 2D tetap 2D, realistis tetap realistis) |

Status gaya: **K1, T1, dan R1** (preset Drama hangat) sudah *teruji* di generasi nyata. Gaya lain berstatus *uji coba*: aturannya disusun dari prinsip yang sama, dan Adegan 1 selalu dibuat dulu sebagai uji gaya.

## Cara kerjanya

1. **Install skill-nya** (sekali saja, lihat di bawah).
2. **Minta ke Claude dalam satu kalimat:**

```text
Buatkan video animasi 40 detik tentang kisah Malin Kundang untuk anak-anak.
```

3. **Claude memandu enam langkah:**
   - **Langkah 0:** menampilkan menu gaya, lalu menanyakan durasi, audiens, palet, rasio, narator, dan teks di layar.
   - **Langkah 1:** cerita dan naskah per adegan dan per beat, lengkap dengan batas kata. Anda setujui dulu sebelum ada prompt (supaya kredit tidak terbuang).
   - **Langkah 2:** prompt aset: style key, model sheet karakter, dan lokasi.
   - **Langkah 3:** prompt adegan 10 detik yang siap ditempel ke Flow.
   - **Langkah 4–5:** generate satu adegan, unggah klipnya, Claude memeriksa lewat contact sheet dan memberi perbaikan.
   - **Langkah 6:** perakitan klip menjadi satu video dengan ffmpeg.

Prinsip yang dipegang skill ini:
- **Gaya boleh, tokoh tidak.** Tidak meniru tokoh, studio, atau merek mana pun.
- **Rencana dulu, baru prompt.**
- **Satu adegan = satu generasi 10 detik**, 3–4 beat per adegan, setiap beat punya satu baris ucapan.
- **Fakta dari sumber**, bukan karangan Omni.
- **Topik sensitif ditulis netral**, dan gaya realistis punya batas tambahan (tidak meniru orang nyata, tidak menggambarkan nabi).

## Install

**Sebagai plugin Claude Code (disarankan).** Di terminal:

```sh
claude plugin marketplace add pendekarAI/animation-studio
claude plugin install animation-studio-megabagus@megabagus-animation-studio
```

Setelah itu skill bisa dipakai dari folder mana pun. Panggil langsung dengan `/animation-studio-megabagus:animation-studio-megabagus`, atau cukup minta "buatkan video animasi ...". Untuk memperbarui ke versi terbaru:

```sh
claude plugin marketplace update megabagus-animation-studio
```

**Manual.** Salin folder [`plugin/skills/animation-studio-megabagus`](plugin/skills/animation-studio-megabagus) ke `~/.claude/skills/`.

**Kebutuhan:**
- Akun Google Flow dengan akses Gemini Omni (untuk membuat videonya).
- `ffmpeg` dan `ffprobe` (untuk contact sheet dan perakitan).
- Python 3 untuk `rakit_realistis.py`. Untuk `transkrip.py` (opsional, memeriksa ucapan klip secara offline) tambah `numpy` dan `faster-whisper` dengan model `small` yang sudah ada di cache.

## Isi repo

| Path | Isi |
|---|---|
| [`plugin/skills/animation-studio-megabagus/SKILL.md`](plugin/skills/animation-studio-megabagus/SKILL.md) | Instruksi utama untuk Claude: menu gaya, alur kerja, tempo, template prompt, katalog 30 gaya, panduan gaya realistis, catatan kegagalan, contoh teruji |
| [`…/scripts/rakit_realistis.py`](plugin/skills/animation-studio-megabagus/scripts/rakit_realistis.py) | Menyambung klip, menyamakan keras suara (sekitar -16 LUFS), dan menambah kartu penutup |
| [`…/scripts/transkrip.py`](plugin/skills/animation-studio-megabagus/scripts/transkrip.py) | Transkripsi ucapan klip secara offline untuk memeriksa urutan dan pengulangan |

## Lisensi

> [!WARNING]
> **Tidak boleh dipakai untuk kepentingan komersial tanpa izin tertulis dari pemilik.**

**Boleh, gratis:** pemakaian pribadi, belajar, riset, hobi, pendidikan non-berbayar, lembaga nirlaba, dan instansi pemerintah. Kredit dan file lisensi wajib ikut disertakan.

**Perlu izin:** memasukkan skill atau skripnya ke produk atau layanan berbayar, menjual atau menyewakan skill ini, dan kursus berbayar yang menjadikan skill ini produknya.

**Minta izin komersial:** buka [issue berjudul "Izin komersial"](https://github.com/pendekarAI/animation-studio/issues/new?title=Izin%20komersial), atau hubungi lewat [megabagus.id](https://megabagus.id).

**Lisensi per bagian:**
- **Skrip** (`scripts/` dan manifest plugin): [PolyForm Noncommercial 1.0.0](LICENSES/PolyForm-Noncommercial-1.0.0.txt).
- **Panduan dan prompt** (semua file `.md`, termasuk `SKILL.md`): [CC BY-NC 4.0](LICENSES/CC-BY-NC-4.0.txt).
- **Cerita, aset, dan video milik Anda** tetap milik Anda. Video dari Google Flow / Gemini Omni mengikuti ketentuan layanan Google.

Detail ada di [LICENSE](LICENSE).

Dibuat oleh [megabagus](https://github.com/pendekarAI).
