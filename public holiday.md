# Public Holidays — Data Operasional

Catatan sumber dan daftar tanggal untuk `public-holidays.json` (database yang dipakai aplikasi EDDCALX).
Isi bagian negara di file ini harus sama persis dengan data JSON. Jika company mengirim pembaruan, perbarui bagian negara terkait di sini dan di JSON sekaligus.

## Konvensi

- Satu entri per baris: `- YYYY-MM-DD — Nama` (em dash dengan spasi di kiri dan kanan).
- Urut tanggal menaik di dalam setiap bagian tahun.
- Judul negara `## <Negara>` memakai nilai yang sama persis dengan field `country` di JSON: `Brazil`, `Cambodia`, `Indonesia`, `Malaysia`, `Philippines`, `Singapore`, `Taiwan`, `Thailand`, `Vietnam`.
- Asal-usul, status, dan peringatan ditulis di blok **Catatan** bagian negara, bukan di dalam baris tanggal.
- Tahun dipisah dengan subbagian `### 2026` dan `### 2027` supaya penggantian per tahun aman dilakukan.
- Sumber data operasional 2027: kalender company (screenshot yang dikirim user; arsip HTML aslinya sudah dihapus dari repo). Data 2026 berasal dari catatan resmi masing-masing negara.

## Ringkasan

| Negara | Entri | 2026 | 2027 | Sumber operasional |
| --- | ---: | ---: | ---: | --- |
| Brazil | 15 | 3 | 12 | Kalender company 2026 dan 2027 |
| Cambodia | 16 | 1 | 15 | Kalender company 2026 dan 2027 |
| Indonesia | 18 | 1 | 17 | Kalender company 2027; SKB 3 Menteri 2026 |
| Malaysia | 17 | 1 | 16 | Kalender company 2027 (gabungan Malay & Brunei); kalender federal Malaysia 2026 |
| Philippines | 19 | 4 | 15 | Kalender company (screenshot) 2026 dan 2027 |
| Singapore | 16 | 1 | 15 | Kalender company 2027; MOM 2026 |
| Taiwan | 10 | 1 | 9 | Kalender company 2026 dan 2027 |
| Thailand | 20 | 2 | 18 | Kalender company 2026 dan 2027 |
| Vietnam | 7 | 0 | 7 | Kalender company 2027 |
| **Total** | **138** | **14** | **124** | |

## Brazil

### 2026

- 2026-12-24 — Libur Desember 2026 (company)
- 2026-12-25 — Libur Desember 2026 (company)
- 2026-12-31 — Libur Desember 2026 (company)

Catatan 2026: tiga tanggal dari kalender company; bukan daftar libur nasional Brasil.

### 2027

- 2027-01-01 — New Year
- 2027-02-08 — Carnival
- 2027-02-09 — Carnival
- 2027-03-26 — Good Friday
- 2027-04-21 — Tiradentes Day
- 2027-05-01 — Labor Day
- 2027-05-27 — Corpus Christi
- 2027-09-07 — Independence Day
- 2027-10-12 — Our Lady of Aparecida’s Day
- 2027-11-02 — All Souls’ Day
- 2027-11-15 — Republic Proclamation Day
- 2027-12-25 — Christmas Day

Catatan: seluruh entri 2027 berasal dari kalender company.

## Cambodia

### 2026

- 2026-12-29 — Libur Desember 2026 (company)

Catatan 2026: tanggal dari kalender company; bukan daftar libur nasional Kamboja.

### 2027

- 2027-01-01 — New Year
- 2027-01-07 — Victory over Genocide Day
- 2027-03-08 — International Women’s Day
- 2027-04-14 — Khmer New Year Days
- 2027-04-15 — Khmer New Year Days
- 2027-04-16 — Khmer New Year Days
- 2027-05-01 — Labour Day
- 2027-05-14 — King Norodom Sihamoni’s Birthday
- 2027-05-20 — Vesak
- 2027-06-18 — Queen Mother’s Birthday
- 2027-09-24 — Constitution Day
- 2027-10-15 — Commemoration Day of the King’s Father (Norodom Sihanouk)
- 2027-10-29 — King’s Coronation Day
- 2027-11-09 — Independence Day
- 2027-12-29 — Peace Day

Catatan: seluruh entri 2027 berasal dari kalender company.

## Indonesia

### 2026

- 2026-12-25 — Kelahiran Yesus Kristus (Natal), hari libur nasional

Catatan 2026: berdasarkan SKB 3 Menteri Libur Nasional dan Cuti Bersama 2026. Tanggal 2026-12-24 adalah cuti bersama Natal, bukan hari libur nasional, dan tidak ada di JSON. Sumber: <https://setneg.go.id/baca/index/inilah_skb_3_menteri_libur_nasional_dan_cuti_bersama_2026>

### 2027

- 2027-01-01 — New Year
- 2027-01-05 — Isra Mi’raj
- 2027-02-06 — Chinese New Year
- 2027-03-09 — Hari Raya Nyepi
- 2027-03-10 — Hari Raya Idul Fitri
- 2027-03-11 — Hari Raya Idul Fitri
- 2027-03-26 — Jumat Agung
- 2027-05-01 — Hari Buruh
- 2027-05-06 — Kenaikan Isa Almasih
- 2027-05-17 — Idul Adha
- 2027-05-20 — Hari Raya Waisak
- 2027-06-01 — Hari Lahir Pancasila
- 2027-06-06 — Tahun Baru Islam
- 2027-08-15 — Maulid Nabi Muhammad SAW
- 2027-08-17 — Hari Kemerdekaan
- 2027-12-25 — Hari Natal
- 2027-12-26 — Isra Mi’raj

Catatan 2027: 17 tanggal dari kalender company. Nama entri dipertahankan seperti di kalender; tidak divalidasi ulang terhadap SKB 2027.

## Malaysia

### 2026

- 2026-12-25 — Hari Krismas (Christmas Day)

Catatan 2026: kalender federal Malaysia; libur negeri dapat berbeda.

### 2027

- 2027-01-01 — New Year
- 2027-01-06 — Isra’ Mi’raj
- 2027-02-06 — Chinese New Year
- 2027-02-07 — Chinese New Year
- 2027-03-10 — Hari Raya Aidil Fitri
- 2027-03-11 — Hari Raya Aidil Fitri
- 2027-05-01 — Labour Day
- 2027-05-17 — Hari Raya Aidil Adha
- 2027-05-20 — Wesak Day
- 2027-06-06 — Awal Muharram
- 2027-06-07 — Agong’s Birthday
- 2027-08-15 — Prophet Muhammad’s Birthday
- 2027-08-31 — Merdeka Day
- 2027-09-16 — Malaysia Day
- 2027-10-28 — Deepavali
- 2027-12-25 — Christmas

Catatan 2027: kalender company menyediakan satu bagian gabungan “Malay & Brunei” tanpa penanda negara untuk sebagian besar entri. Sesuai keputusan user, seluruh 16 tanggal bagian itu disimpan di JSON dengan `country: "Malaysia"`. Hanya Agong’s Birthday, Merdeka Day, dan Malaysia Day yang secara label menyebut Malaysia.

## Philippines

### 2026

- 2026-12-24 — Company holiday (workplace calendar)
- 2026-12-25 — Christmas Day (regular holiday)
- 2026-12-30 — Company holiday (workplace calendar)
- 2026-12-31 — Company holiday (workplace calendar)

Catatan 2026: 2026-12-24, 2026-12-30, dan 2026-12-31 adalah libur company menurut kalender tempat kerja user, bukan klaim libur nasional.

### 2027

- 2027-01-01 — New Year
- 2027-02-06 — Chinese New Year
- 2027-02-27 — EDSA Revolution Anniversary
- 2027-03-10 — Hari Raya Aidil Fitri
- 2027-03-11 — Hari Raya Aidil Fitri
- 2027-05-01 — Labour Day
- 2027-05-17 — Hari Raya Aidil Adha
- 2027-05-20 — Wesak Day
- 2027-06-06 — Awal Muharram
- 2027-06-07 — Araw ng Birth
- 2027-08-15 — Prophet Muhammad’s Birthday
- 2027-08-31 — Merdeka Day
- 2027-09-16 — Malaysia Day
- 2027-10-28 — Deepavali
- 2027-12-25 — Christmas

Catatan 2027: 15 tanggal ini berasal dari kalender company (screenshot) dan **wajib dipakai apa adanya** sesuai permintaan perusahaan, meskipun berbeda dari jadwal resmi Filipina. Jangan menggantinya dengan daftar Proclamation No. 1427. Daftar resmi hanya disimpan sebagai referensi di `publicHolidayPH.md`. Label “Araw ng Birth” kurang jelas di sumber dan dipertahankan.

## Singapore

### 2026

- 2026-12-25 — Christmas Day

### 2027

- 2027-01-01 — New Year
- 2027-02-06 — Chinese New Year
- 2027-02-27 — EDSA Revolution Anniversary
- 2027-03-10 — Hari Raya Aidilfitri
- 2027-03-11 — Hari Raya Aidilfitri
- 2027-05-01 — Labour Day
- 2027-05-17 — Hari Raya Aidil Adha
- 2027-05-20 — Wesak Day
- 2027-06-06 — Awal Muharram
- 2027-06-07 — Agong’s Birthday
- 2027-08-15 — Prophet Muhammad’s Birthday
- 2027-08-31 — Merdeka Day
- 2027-09-16 — Malaysia Day
- 2027-10-28 — Deepavali
- 2027-12-25 — Christmas

Catatan 2027: sejumlah label di kalender company bukan libur resmi Singapura. Daftar ini mengikuti kalender apa adanya sesuai keputusan user, bukan jadwal MOM.

## Taiwan

### 2026

- 2026-12-25 — Libur Desember 2026 (company)

### 2027

- 2027-01-01 — New Year
- 2027-02-05 — Chinese New Year’s Eve
- 2027-02-06 — Chinese New Year
- 2027-03-01 — Peace Memorial Day
- 2027-04-05 — Children’s Day & Tomb Sweeping Day
- 2027-04-30 — Labour Day
- 2027-06-09 — Dragon Boat Festival
- 2027-09-15 — Mid-Autumn Festival
- 2027-10-11 — National Day

Catatan 2027: tanggal Labour Day ditulis 2027-04-30 sesuai kalender company, meskipun umumnya Labour Day jatuh 1 Mei.

## Thailand

### 2026

- 2026-12-07 — Libur Desember 2026 (company)
- 2026-12-31 — Libur Desember 2026 (company)

### 2027

- 2027-01-01 — New Year
- 2027-02-22 — Makha Bucha Day
- 2027-04-06 — Chakri Day
- 2027-04-13 — Songkran Festival
- 2027-04-14 — Songkran Festival
- 2027-04-15 — Songkran Festival
- 2027-05-03 — Labour Day
- 2027-05-04 — Coronation Day
- 2027-05-20 — Vesak Day
- 2027-06-03 — Queen Suthida’s Birthday
- 2027-07-18 — Asalha Puja
- 2027-07-19 — Asalha Puja
- 2027-08-12 — H.M. Queen Sirikit Birthday
- 2027-10-13 — King Bhumibol Memorial Day
- 2027-10-25 — Chulalongkorn Memorial Day
- 2027-12-06 — Father’s Day & King Bhumibol’s Birthday
- 2027-12-10 — Constitution Day
- 2027-12-31 — New Year’s Eve

## Vietnam

### 2027

- 2027-01-01 — New Year
- 2027-02-05 — Vietnamese New Year’s Eve
- 2027-02-07 — Tết Nguyên Đán
- 2027-04-16 — Hung Kings’ Festival
- 2027-04-30 — Reunification Day
- 2027-05-03 — International Labor Day
- 2027-09-02 — National Day

## Format pembaruan

Saat company mengirim pembaruan:

1. Ganti seluruh daftar di subbagian `### 2027` negara terkait, tetap urut tanggal menaik dan memakai format `- YYYY-MM-DD — Nama`.
2. Samakan `public-holidays.json`: tiap objek hanya `{"country": "<Negara>", "date": "YYYY-MM-DD"}`.
3. Perbarui tabel Ringkasan di atas.
4. Jalankan `python -m unittest discover -s tests -v`; tes `tests/test_data_sync.py` akan gagal jika Markdown dan JSON tidak sama.
