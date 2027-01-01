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
