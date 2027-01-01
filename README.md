# EDDCALX — Workdays Calculator

Kalkulator estimasi packing dan pickup berdasarkan hari kerja serta hari libur negara.

## Jalankan lokal

Karena halaman memuat `public-holidays.json` melalui `fetch`, jalankan project melalui server lokal (jangan buka `index.html` langsung sebagai `file://`):

```bash
python -m http.server 8000
```

Lalu buka <http://localhost:8000>.

## File utama

- `index.html` — antarmuka dan logika kalkulator.
- `public-holidays.json` — database hari libur yang dipakai aplikasi. Setiap entri hanya berisi dua field: `country` dan `date` (`YYYY-MM-DD`).
- `public holiday.md` — daftar operasional per negara; isinya harus sama persis dengan JSON. Ada ringkasan, catatan sumber, dan konvensi format di dalamnya.
- `publicHolidayPH.md` — referensi resmi Filipina 2027 (Proclamation No. 1427) yang **tidak** dipakai JSON.

## Layanan pengiriman

Estimasi pickup dihitung dari tabel estimasi pengiriman company. Batas atas menjadi hasil utama, batas bawah tampil di kotak **Earliest estimation date** per layanan.

| Negara | Layanan | Rentang | Mode |
| --- | --- | --- | --- |
| Malaysia | Standard International | 9–25 | hari kerja |
| Malaysia | FBS | 1–7 | hari kalender |
| Malaysia | 5DD | 5 | hari kerja |
| Philippines | Standard International | 9–18 | hari kerja |
| Philippines | FBS | 4–12 | hari kerja |
| Singapore | Standard International | 9–25 | hari kerja |
| Singapore | Doorstep Delivery | 5–10 | hari kerja |
| Brazil | Standard International | 30–50 | hari kalender |
| Thailand | Standard International | 7–15 | hari kalender |
| Vietnam | Standard International | 7–15 | hari kalender |
| Cambodia | Standard International | 7–15 | hari kalender |
| Taiwan | Standard International | 5–14 | hari kerja |

Ketentuan 5DD Malaysia: D0 adalah hari order bila order sebelum pukul 14.00 pada hari kerja; jika order setelah pukul 14.00 atau hari order bukan hari kerja, D0 adalah hari kerja berikutnya. D5 adalah 5 hari kerja Malaysia setelah D0. Badge **Sisa** menunjukkan jumlah hari kerja tersisa menuju D5.

## Format tanggal

- Input tanggal diisi `DD/MM/YYYY` dan topeng ketik dipasang otomatis.
- Hasil kalkulasi memakai nama bulan bahasa Inggris tanpa tahun: Filipina bulan dulu (`January 28`), negara lain tanggal dulu (`28 January`).

## Memperbarui data hari libur

1. Perbarui daftar negara terkait di `public holiday.md`, di subbagian `### 2027` atau `### 2026`, dengan format `- YYYY-MM-DD — Nama` dan urut tanggal menaik.
2. Perbarui `public-holidays.json` dengan pasangan `country` dan `date` yang sama. Nilai `country` harus sama dengan judul bagian di Markdown.
3. Perbarui tabel Ringkasan di `public holiday.md` bila jumlah entri berubah.
4. Jalankan `python -m unittest discover -s tests -v`; `tests/test_data_sync.py` gagal jika Markdown dan JSON berbeda.
5. Commit dan push ke `main` agar GitHub Actions menerbitkan ulang GitHub Pages.

## GitHub Pages

Workflow GitHub Actions pada `.github/workflows/pages.yml` menerbitkan isi root project ke GitHub Pages saat ada push ke branch `main`. Setelah deployment pertama berhasil, situs tersedia di:

<https://bhizta.github.io/EDDCALX/>

Kalender ini memuat tanggal sesuai cakupan yang tercantum dalam database. Hari libur lokal/negeri dan tanggal yang belum diumumkan resmi mungkin belum tercakup.
