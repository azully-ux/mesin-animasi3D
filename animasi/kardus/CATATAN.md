# Anak di Dalam Kardus — status kerja (28 Des 2026)
Cerita: Nara 7 tahun diumpetin di sel penjara pakai kardus roti; Bapaknya tukang sapu yang nggak bisa baca. Part 1 + Part 2 dalam satu proyek.

**Butuh** folder `animasi/terakhir/` dari branch `claude/focused-bell-fezej3` (mesin kepala/badan/gerak):
`git checkout origin/claude/focused-bell-fezej3 -- animasi/terakhir` dan `pip install scikit-image`.

Sudah: naskah (`naskah.md`), judul/deskripsi/komen pin (`unggah.md`), 2 thumbnail, tokoh, tempat, semua adegan, musik (`python3 sfx/musik.py` bikin ulang `sfx/musik.wav`), efek suara CC0, subtitle, gabung.
Suara 5 tokoh sudah masuk (`suara/semua.mp3`, satu berkas; batas tiap kalimat di `potong.json`, waktu kata di `kata.json`, A6 dan B2 disetel tangan). Versi kebut Part 1, Part 2, full sudah dikirim. Belum: render halus (12 gambar per detik penuh, mulut dari suara asli).

Lanjutnya:
1. `ffmpeg -i suara/semua.mp3 -ar 48000 -ac 1 suara/semua.wav && python3 potong.py`
2. `python3 urutan.py && python3 sfx/musik.py`
3. `LENGKAP=1 PC=60 python3 garap.py FOLDER` (tanpa LENGKAP=1: gambar diselang dulu, kasar tapi cepat). Yang sudah jadi dilewati.
4. `python3 gabung.py FOLDER HASIL` -> HASIL_full.mp4, HASIL_part1.mp4, HASIL_part2.mp4 (suara -14 LUFS masing-masing).
Kalau di FOLDER gambar ada `waktu_render.json` (salinan `waktu.json` saat gambar dirender sebelum suara asli masuk), `tampil.py` mencocokkan gambar itu ke suara. Render baru dengan suara asli tidak butuh ini.
Kecepatan nyata di mesin 4 CPU: SPP=1 + simplify (bawaan sekarang) sekitar 1,5-3 detik per gambar per proses, tampilannya hampir sama dengan SPP=3 yang 5-15 detik.
