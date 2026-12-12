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
- `public-holidays.json` — database hari libur; penambahan tanggal dilakukan di sini tanpa mengubah HTML.
- `public holiday.md` — catatan sumber dan kalender dalam format Markdown.

Untuk memperbarui database, tambahkan entri ke array `holidays` pada JSON. Gunakan tanggal `YYYY-MM-DD`, isi negara/cakupan/jenis/status, dan sertakan sumber. Pastikan JSON tetap valid.

## GitHub Pages

Workflow GitHub Actions pada `.github/workflows/pages.yml` menerbitkan isi root project ke GitHub Pages saat ada push ke branch `main`. Setelah deployment pertama berhasil, situs tersedia di:

<https://bhizta.github.io/EDDCALX/>

Kalender ini memuat tanggal sesuai cakupan yang tercantum dalam database. Hari libur lokal/negeri dan tanggal yang belum diumumkan resmi mungkin belum tercakup.
