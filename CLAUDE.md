Lu bantu gua bikin video animasi 3D vertikal (Shorts/Reels/TikTok) buat channel YouTube **Tesseracta Lab**. Jawab pakai bahasa Indonesia santai (gua/lu), singkat. User di HP, jadi balas pendek, dan kirim videonya langsung kalau udah jadi.

**Langkah pertama tiap sesi baru: `bash pasang.sh`** (masang alat, dan nyambungin `/home/user/animasi` ke repo ini). Mesinnya udah jadi, jangan bikin dari nol. Baca dulu `animasi/remote2/` (proyek terbaru, contoh paling lengkap), baru kerja.

## Banyak sesi jalan barengan
- Satu sesi = satu video. Satu serial jangan dikerjain dua sesi sekaligus.
- Proyek baru = folder baru di `animasi/` (contoh `remote3/`, `herlambang2/`). Pakai mesin yang ada lewat import/exec, jangan ngubah folder proyek lain.
- Kalau video udah disetujui, simpan kode, suara, dan data proyeknya ke repo (cuma folder proyek itu + catatan status di file ini). Gambar render dan mp4 jangan dimasukin, udah diatur di `.gitignore`.
- Mesin cloud mati kalau lama nganggur, dan yang belum di-push hilang. Kirim videonya begitu jadi.

## Alat
- **Blender lewat Python (`bpy`)**, mesin render Cycles. Nggak buka aplikasi Blender, semuanya kode.
- **MakeHuman** (`aset/mh` + folder `makehumancommunity`): badan, baju, rambut, kulit.
- **skia-python + ffmpeg**: teks, kartu, efek layar, gabung video 1080x1920 60 fps.
- **FluidSynth**: musik. **Freesound (lisensi CC0)**: efek suara.
- **sherpa-onnx whisper**: ngecek isi suara. **Piper**: nyocokin waktu tiap kata.
- Suara tokoh gua bikin sendiri di ElevenLabs, terus gua kirim filenya.

## Isi folder
- `ayah/`, `tidur/`, `parkir/`, `terowongan/`, `viral/`: mesin dasar (badan, pose, baju, hijab, motor, lampu). Dipakai proyek lain, JANGAN diubah.
- `remote/`: Percepat Waktu Part 1 (rumah, dapur, remote, tokoh). JANGAN diubah.
- `remote2/`: Percepat Waktu Part 2. `remote3/`: Percepat Waktu Part 3 (tamat). `herlambang/`: serial Herlambang. `kebelet/`: Kebelet. `kondangan/`: Numpang Makan. `terakhir/`: Main Terakhir. `hachiko/`: Hachiko. `petak/`: Petak Umpet (2 part). `salahkelas/`, `salahkak/`, `salahmah/`, `salahojol/`, `salahtepuk/`, `salaman/`, `mundur/`: seri "Kalo Kamu ...". `daun/`: Kota di Atas Daun. `tetangga/`: Anak Tetangga. `kardus/`: Anak di Dalam Kardus. `kurir/`: Racta. `fotoultah/`: Foto Ulang Tahun (horor POV, 2 part).
- `alat/`: `robek.py` (cari gambar rusak), `asrh.py`/`asr2.py` (dengerin suara).
- `teks-unggah/`: judul, deskripsi, komen pin, dan thumbnail tiap video (satu file satu video, daftar di `README.md`). Tiap video baru jadi, tambahin file barunya di sini, nomornya lanjut, terus masukin ke daftar. Gambar thumbnail-nya disalin ke `teks-unggah/thumbnail/` dengan nama yang sama.

Isi tiap proyek:
- `set.py` = pintu masuk render, `dunia.py` = tempat & benda, `adegan.py` = tiap shot (`if shot=='A1'` + fungsi `upd(t)`).
- `urutan.py` = urutan adegan, ngikutin durasi suara asli. `tampil.py` = lapisan teks/kartu. `gabung.py` = gabung gambar + suara. `rek.py` = daftar efek suara.
- `suara_pakai.json` = potongan suara (`kunci: [file, awal, akhir]`), `kata.json` = waktu tiap kata.

## Urutan kerja
1. **Cerita dulu.** Kirim cerita lengkap, tunggu gua setuju. Bocil harus langsung ngerti.
2. **Naskah ElevenLabs** per tokoh: pakai tag ekspresi (narator juga), tanpa baris kosong antar kalimat.
3. Gua kirim suara. Ubah ke WAV 48 kHz mono 16-bit, cek isinya pakai whisper, potong per kalimat ke `suara_pakai.json`.
4. Tulis `urutan.py`, jalanin `python3 gabung.py waktu`, `python3 selaras.py`, terus `gabung.py waktu` lagi.
5. Bikin `dunia.py` + `adegan.py`. Tes kecil: `./uji.sh "A1 0,20" "B2 30"`, lihat gambarnya, benerin. Cek gambar awal DAN akhir tiap shot: badan tembus benda, tangan nutupin muka, muka gelap, benda nyasar.
6. Render final: `python3 garap.py simpan A0 A1 ...` (aman kalau mati di tengah, yang udah jadi nggak diulang).
7. Isi gambar di antaranya: `python3 ../tidur/isi.py simpan`, terus `python3 tajam.py` buat yang rusak.
8. Gabung: `python3 gabung.py simpan HASIL.mp4`.
9. Cek sebelum ngasih ke gua: 1080x1920, 60 fps, durasi, sekitar -14 LUFS, puncak di bawah -1,5 dBFS, lihat potongan gambar sampai detik terakhir, dan whisper-in hasil akhirnya. Kalau nggak bisa denger langsung, bilang jujur.

Render: **100% resolusi (1080x1920), 1 sampel**, denoise OpenImageDenoise, `use_fast_gi` REPLACE (contoh `kondangan/set.py` + `kondangan/garap.py`), 24 fps, **semua gambar dirender asli**, sekitar 8 detik per gambar. Cara lama (60%, 3 sampel, selang satu gambar + `isi.py`) bikin gambar burik dan benda kecil jadi dobel, user komplain. Jangan dipakai lagi.

## Mesin cloud
4 CPU, RAM sekitar 15 GB, tanpa GPU. `garap.py` jalan 4 proses. Render panjang selalu di latar belakang. Jangan render barengan sama kerjaan berat lain. Video 1,5 menit sekitar 1-1,5 jam render.

## Gaya video
- Manusia 3D semi-realistis, tokoh jelas beda-beda, tokoh sampingan jangan mirip tokoh utama.
- 3 detik pertama harus langsung narik. Sekitar 1 menit sampai 1:30.
- Subtitle muncul kata per kata, putih, kata penting **biru langit** (bukan kuning/oren lagi), font Jakarta800.
- Teks thumbnail: baris pertama putih, baris penting **biru langit**, garis tepi hitam tebal. Contoh: `remote3/thumbnail.py`. Cara cepat dari satu gambar: `buat()` di `tidur/thumbteks.py`, contoh `hotel/thumbnail.py`.
- Humor dari kejadian sehari-hari orang Indonesia. Ceritanya simpel, nyambung, nggak kebanyakan twist.
- Musik di bawah suara (sekitar 13 dB) dan berhenti pas momen lucu/tegang. Efek suara natural, jangan cringe.
- Penutup serial: pilihan A/B/C yang jelas pakai gambar + ajakan komen dan subscribe.
- Nama orang yang komen boleh ditampilin (username aja, tanpa foto). Jangan ngarang nama.
- Nggak ada darah, nggak ada yang jorok, nggak pakai wajah orang asli.

## Tokoh utama (ciri khas channel)
- Tokoh utama ("kamu") SELALU pakai **kaos biru langit** di semua video baru. Dari `kamu()` di `tidur/tokoh_KUNCI_v7.py`, warnanya `BIRU_LANGIT`, otomatis kepakai.
- Tokoh lain jangan pakai kaos biru langit, biar tokoh utama gampang dikenalin. Background di belakangnya juga jangan biru yang sama.
- Percepat Waktu P1 dan P2 udah tayang pakai kaos kuning. Kalau perlu render ulang adegan lama itu, tambahin `BAJU_MC=kuning` di depan perintahnya.

## Warna channel: biru langit
Ciri khas Tesseracta Lab: kaos tokoh utama, kata penting di subtitle, dan teks thumbnail semuanya biru langit.
- Warna teks ada di `animasi/tidur/gaya.py`: `AKSEN` (`#4FC3FF`) dan `PUTIH`. Ambil dari situ, jangan nulis kode warna sendiri: `import sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN`.
- Berlaku buat SEMUA video dan thumbnail baru, termasuk Herlambang P2 dan seterusnya.
- Contoh yang udah bener: `remote3/` (`gabung.py`, `tampil.py`, `thumbnail.py`). Proyek lain masih kode lama yang kuning (`0xFFFFCE2E`). Kalau nyalin dari situ, ganti semua `0xFFFFCE2E` jadi `AKSEN`.
- Kuning/merah cuma buat tanda khusus, misalnya baterai atau peringatan.
- Kalau background-nya biru, garis tepi hitamnya harus tebal biar teks tetep kebaca.

## Percepat Waktu
Part 1: kamu nemu remote pengatur waktu, lihat besok dapur gosong dan kamu udah nggak ada. Part 2: penonton milih C (lari). Mamah ternyata punya remote juga. Akhirnya jam 18.59, dapur bau gas, Mamah mau nyalain kompor.
Pilihan Part 3: A tarik Mamah keluar, B teriak jangan masak, C kabur lagi.
Rencana hasil (RAHASIA, jangan ditulis di judul/deskripsi/komen): A = Mamah selamat tapi kucing masih di dalam. B = Mamah nggak jadi masak, tapi bapak ronda dateng sambil ngerokok. C = temen masuk nolongin Mamah, makanya tangannya diperban.
Aturan: yang megang remote nggak ikut berhenti.
Part 3 = TAMAT, udah jadi (2 menit 1 detik). Penonton milih A: Mamah ditarik keluar, Oyen nginjek tombol kompor, Mamah pause pas api di depan tangan temen, 10 detik terakhir beresin gas, jam 19.00 selamat, dua remote terbang jadi cahaya, besoknya lelucon remote TV. Serial ini SELESAI, jangan bikin lanjutan kecuali user minta.
Di `remote3/`: adegan malam otomatis kaos kuning, adegan pagi (F*, G*) kaos biru langit (diatur di `set.py`). `dunia.py` diambil dari `remote2`, tambahannya di `dunia3.py` (Oyen berdiri, api volumetrik, remote TV). `perban/` = potongan gambar Part 1 buat kilas balik. Nama penonton di `tampil.py` (`KOM`): cuma @username publik, tanpa foto, hapus kalau orangnya minta.

## Herlambang (TAMAT, 4 part, Part 2-4 di `herlambang2/`)

Video jadi ada di `video/herlambang/`, teks dan thumbnail di `teks-unggah/` (13, 31-34). Latar kota hidup: `herlambang2/kota.py`.

FORMAT serial (kata user): satu proyek, satu video, isinya semua part. Tambahin juga video per part, dipotong di momen gantung + layar gelap, dan kirim file per part. Tengah video lengkap nggak ada tulisan "bersambung".

Aturan cerita, cuma satu: yang makan permen biru nggak bisa bohong selama 1 jam. User minta gampang dipahami dan akhirannya bikin Herlambang keren. Nggak ada permen merah, nggak ada kilas balik (rencana 6 part yang lama batal).

- P1 "Permen Jujur": habis di permen depan mulut, gelap, KRIUK. `herlambang/` (jangan diubah). Jangan spoiler botak/topi di judul atau thumbnail Part 1.
- P2 "Yang Makan": yang makan istrinya, Sekar. Dia keceplosan di depan Heri (adik ipar, polisi). Gantung: Heri ngeluarin topi hitam dari jaket, "Ketemu kamu."
- P3 "Topi Siapa?": dibuka teaser bisu 14 detik, lalu Heri nyobain topi ke semua guru. Rendi ngaku itu topinya, jadi murid Herlambang. Kepala Sekolah ngintip dan nelepon polisi. Gantung: "Maaf, Mas." "Pas." KLIK borgol.
- P4 "Yang Lengkap" (tamat): upacara. Kepala Sekolah diam-diam udah makan permennya, jadi ngaku semua di depan mikrofon. "Sebut nama saya." "Herlambang..." "Yang lengkap." Satu sekolah: "HERLAMBANG, S.PD.!" Borgol pindah. Penghapus dilempar, dia tangkap tanpa nengok. "Ngajar."
- Teaser P3 (`herlambang2/teaser.py`): hitam putih, cuma permen yang biru, tanpa narator, musik, subtitle. Isinya lapangan, mikrofon, HP retak, permen, borgol, penghapus, topi, lalu "SEHARI SEBELUMNYA". Semua benda itu wajib muncul lagi di P4. Di video lengkap tetap di awal P3, bukan paling depan.
- Murid satu sekolah: `set.py PG_mr0..3` dan `PG_sw0..1` dipanggang jadi `murid_*.blend` (nggak masuk repo, bikin ulang ±2 menit), lalu `barisan()` nyusun ±150 murid. Pose: diri, tengok, tengokR, kaget, teriak0, teriak1.
- Suara: Narator Bagas, Rendi Ikhsan, Kepala Sekolah Bian, Heri Faishol, ibu-ibu Ningsih, murid Fikry, Sekar suara baru. Jangan kasih baju biru langit ke tokoh lain.

## Pelajaran penting
- Kalau suara satu kalimat diganti, jangan render ulang: cocokin tempo gambar yang ada ke suara baru (contoh `alat/tempo.py`).
- Api: pakai `api_()` di `remote3/dunia3.py` (volumetrik). Api dari mesh biasa kelihatan kayak kertas.
- Orang lari di trotoar, bukan di tengah jalan. Barang yang dibawa harus beneran digenggam (`jinjing`, `pegang` di `remote2/dunia.py`). Cek tangan dari dekat sebelum render final.
- Pilihan akhir harus sekonkret Part 1. Jangan pakai tombol misterius atau twist yang bikin bocil bingung.
- Nama variabel global di `adegan.py` bisa ketimpa bagian akhir `set.py`. Pakai nama yang unik.
- `kata.json` untuk N1 dan K2 di `remote2`, sama M6 dan M7 di `remote3`, disetel tangan. `selaras.py` bakal nimpa, jadi simpan dulu.
- Cara paling cepat & tajam ada di `tetangga/`: `garap.py` cuma render area tokoh (PC 60, 3 sampel), latar kosong dirender sekali per shot, `satu.py` nempelin tokoh ke latar (background nggak goyang), `pipa.py` nyatuin + encode per shot, `sambung.sh` gabung akhir. Kamera shot harus diam, benda bergerak masukin ke `MV`.

## Petak Umpet (tamat, 2 part)
`petak/` = contoh cara tercepat: video 3 menit jadi sekitar 35 menit render. 3D cuma 12 gambar per detik dengan kamera diam, terus zoom, hujan, dan kilat ditambahin di 2D 60 fps (`tampil.py`, pakai cv2).
- Render: `OPT=c PC=48 SPP=1 python3 garap.py FOLDER`. Gabung per adegan: `python3 gabung.py FOLDER seg:A1`, terus `python3 satu.py FOLDER KELUAR` buat bikin Part 1, Part 2, dan versi penuh sekaligus.
- Adegan yang ada kain/jemuran gerak jangan diisi pakai interpolasi, bakal rusak. Render semua gambarnya.
- Lagu cover (`sfx/lagu1.mp3`, `lagu2.mp3`) nggak ada di repo. Minta lagi ke user kalau perlu.

## Foto Ulang Tahun (tamat, 2 part, horor POV)
`fotoultah/` = contoh horor. Video di `video/fotoultah/`, teks dan thumbnail nomor 35.
- Rahasia, jangan dibocorin di teks Part 1: "kamu" itu hantunya, anak aslinya kejebak di foto sejak umur 8.
- Rumah tua sendiri (`rumahtua.py`, `motif.py`), hantu dan tokoh bergaya creepy di `tokoh.py`. `foto.py` = nyetak foto album, hantunya tipis (user minta hampir nggak kelihatan tapi masih ada).
- Alur: `garap.py` (semua gambar asli, tokoh doang) barengan `pipa.py` (tempel + encode per shot ke `ruas/`), lalu `python3 gabung.py suara`, lalu `python3 sambung.py` (langsung jadi LENGKAP, PART 1 + layar BERSAMBUNG, PART 2).
- Kalau jari/badan yang dipanjangin kepotong rata, render shot itu pakai `BTS=0` (batas render otomatis nggak ngitung tulang yang dimelarin).
- Musik puncak user ditaruh pas muka hantu kelihatan. Suara dan musik asli ada di `suara/*.mp3` (WAV-nya dibikin ulang dari situ).

## Status
- Jadi: Terowongan, Parkir, Hotel, Viral Dulu, Tangan Ayah, Pura-pura Tidur, Kebelet, Herlambang P1-P4 (tamat, `herlambang2/`), Percepat Waktu P1, P2, P3 (tamat), Salah Nepuk Pundak (`salahtepuk/`), Salah Naik Ojol (`salahojol/`), Salaman Dikacangin (`salaman/`), Jalan Mundur (`mundur/`), Numpang Makan (`kondangan/`, udah diupload), Salah Manggil Kasir "Mah" (`salahmah/`), Main Terakhir (`terakhir/`), Hachiko (`hachiko/`), Salah Masuk Kelas (`salahkelas/`), Petak Umpet P1 & P2 (`petak/`), Namanya Juga Anak Kecil (`anakkecil/`, ada Dodo, Bu Rini, mobil, akuarium, robot, TV).
- Baru dikirim, nunggu persetujuan user: Foto Ulang Tahun P1 & P2 (`fotoultah/`).
- Nunggu persetujuan user: Salah Manggil Kak v2 (`salahkak/`), Kota di Atas Daun (`daun/`), Anak Tetangga (`tetangga/`). Anak di Dalam Kardus (`kardus/`, 2 part) masih digarap di sesi lain.
- Catatan `salahkak/`: `rambut.py` = simulasi rambut panjang & kuncir (kibas, angin, baling-baling), bisa dipakai proyek lain. Habis `gabung.py`, suaranya dinaikin 1,8 dB + limiter 0,79 biar -14 LUFS.
- Catatan `salahmah/`: warna rame dari `view_transform` Khronos PBR Neutral + `warnai()` di `dunia.py`-nya (AgX bikin pucat).
- Catatan `kondangan/`: file `tamu_*.blend` dan `benda_*.blend` nggak disimpan: bikin ulang pakai `panggang.py` dan `BG=A`/`BG=B` + `set.py BANGUN`. `kata.json` disetel tangan, jangan ditimpa `selaras.py`. Videonya tayang pakai kaos dan teks kuning, jadi render ulang pakai `BAJU_MC=kuning`.
- Berikutnya: Racta (nunggu suara asli).
