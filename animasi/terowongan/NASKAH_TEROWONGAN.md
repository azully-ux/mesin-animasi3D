# Bikin Terowongan Biar Nggak Ketemu Tamu
Durasi sekitar 65 detik · vertikal 9:16 · narator manggil "kamu"

## Naskah per adegan

| # | Waktu | Gambar | Narasi |
|---|---|---|---|
| 1 ✅ | 0–2 | Kamar. Kamu jinjit-jinjit nahan pipis di depan pintu | Kamu kebelet pipis. |
| 2 ✅ | 2–4,5 | Ngintip ruang tamu: 12 tamu, toples kue, sirup merah | Tapi di ruang tamu, ada dua belas tamu Ibu! |
| 3 ✅ | 4,5–6 | Muka kamu keringetan | Kalau kamu keluar, pasti ditanya: |
| 4 ✅ | 6–8,5 | Semua tamu nengok barengan ke kamera | (para tamu) KAPAN NIKAH? |
| 5 ✅ | 8,5–10 | Kamu berlutut, angkat sendok, sendoknya berkilau | Jadi kamu ambil sendok. |
| 6 ✅ | 10–14 | Lantai ditusuk, retak, lalu kamu udah di dalam lubang | Dan mulai gali terowongan! |
| 7 | 14–19 | Montase: tanah menumpuk sampai kasur ketimbun | Satu jam. Tiga jam. Tamunya belum pulang juga. |
| 8 | 19–24 | Terowongan gelap, kamu pasang lampu dan AC | Karena gerah, kamu pasang lampu. Terus AC. |
| 9 | 24–30 | Eskalator, papan stasiun "KAMAR – WC – DAPUR" | Karena capek jalan, kamu bikin eskalator. Terus... stasiun kereta. |
| 10 | 30–34 | Kereta kecil lewat, kamu jadi masinis dan masih goyang-goyang | Keren banget. Tapi kamu masih kebelet. |
| 11 | 34–40 | Dinding tanah retak, muncul tangan megang garpu | Tiba-tiba, dari balik tembok, ada yang gali juga. |
| 12 | 40–46 | Seorang pemuda nongol, kotor, sama-sama kaget | Ternyata dia anak tamu. Dipaksa ikut. Dan mau kabur juga. |
| 13 | 46–51 | Salaman, lalu gali bareng ke atas | Akhirnya ada yang ngerti kamu. Kalian gali ke atas, menuju kebebasan. |
| 14 | 51–56 | Lantai jebol, kepala kalian nongol PAS di tengah ruang tamu. Hening | Dan kalian keluar... tepat di tengah ruang tamu. |
| 15 | 56–61 | Ibu senyum, 12 tamu nengok | (Ibu) Nah, ini anaknya! Sini, salim dulu. |
| 16 | 61–65 | Kamu salim satu-satu, kaki masih nyilang | Dua belas tamu. Dua belas salaman. Dan kamu... masih kebelet. |

✅ = sudah ada di video contoh.

**Kenapa lucu:** masalahnya kecil, solusinya kebangetan, dan akhirnya balik ke masalah awal.
**Komentar pancingan:** "Lu tim ngumpet atau tim salim?"

---

# Prompt ElevenLabs

## 1. Bikin suaranya (Voice Design)
Tempel di kolom deskripsi suara:

```
A young Indonesian man in his mid-20s with a natural Jakarta accent, narrating a comedic short video in casual Indonesian. Warm, slightly raspy mid-range voice, close to the microphone, studio-quality audio. He tells ridiculous events with total seriousness, like a dramatic documentary, with a hint of a smile. Very expressive with a wide emotional range: panicked whispers, sudden excitement, smug confidence, and dry deadpan punchlines. Fast, punchy pacing with clear diction.
```

Teks buat tes suaranya:

```
Kamu kebelet pipis. Tapi di ruang tamu, ada dua belas tamu Ibu! Kalau kamu keluar, pasti ditanya, kapan nikah? Jadi kamu ambil sendok. Dan mulai gali terowongan!
```

## 2. Narasi video contoh (14 detik)

```
[whispers] [nervous] Kamu kebelet pipis.

[panicked] Tapi di ruang tamu, ada DUA BELAS tamu Ibu!

[dramatic] Kalau kamu keluar, pasti ditanya...

[short pause]

[smug] Jadi kamu ambil... sendok.

[excited] Dan mulai gali TEROWONGAN!
```

Suara tamu, generate terpisah pakai suara ibu-ibu:

```
[cheerful] Kapan nikah?
```

## 3. Narasi lengkap (65 detik)

```
[whispers] [nervous] Kamu kebelet pipis.

[panicked] Tapi di ruang tamu, ada DUA BELAS tamu Ibu!

[dramatic] Kalau kamu keluar, pasti ditanya...

[pause]

[smug] Jadi kamu ambil... sendok.

[excited] Dan mulai gali TEROWONGAN!

[tired] Satu jam. Tiga jam. [sighs] Tamunya belum pulang juga.

[casual] Karena gerah, kamu pasang lampu. Terus AC.

[proud] Karena capek jalan, kamu bikin eskalator. Terus... stasiun KERETA.

[impressed] Keren banget. [short pause] [deadpan] Tapi kamu masih kebelet.

[whispers] [suspicious] Tiba-tiba, dari balik tembok... ada yang gali juga.

[surprised] Ternyata dia anak tamu! Dipaksa ikut. Dan mau kabur juga.

[emotional] Akhirnya, ada yang ngerti kamu. [excited] Kalian gali ke atas, menuju KEBEBASAN!

[slowly] Dan kalian keluar... [pause] [deadpan] tepat di tengah ruang tamu.

[pause]

[tired] Dua belas tamu. Dua belas salaman. [short pause] [whispers] Dan kamu... masih kebelet.
```

Suara Ibu, generate terpisah:

```
[cheerful] [warmly] Nah, ini anaknya! Sini, salim dulu.
```

## 4. Setelan
- **Model:** Eleven v3 atau v4 (tanda kurung seperti [whispers] dibuat untuk model ini).
- **Bahasa:** Indonesian.
- **Stability:** mulai dari 50. Kalau kurang ekspresif, turunkan sedikit. Kalau mulai aneh, naikkan lagi.
- **Similarity:** 75. **Style:** 0.
- Generate 3–4 kali, lalu pilih yang paling hidup.
- Kalau tandanya malah ikut dibaca, hapus tanda itu atau generate ulang.
- Jeda pakai "..." atau [pause]. Jangan pakai kode `<break>`, karena tidak didukung v3 dan v4.
- HURUF BESAR dipakai untuk penekanan.

**Lisensi:** paket gratis ElevenLabs tidak boleh dipakai untuk konten komersial dan wajib mencantumkan ElevenLabs di judul. Kalau videonya mau dimonetisasi, pakai paket berbayar.
