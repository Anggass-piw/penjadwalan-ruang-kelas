# penjadwalan-ruang-kelas

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pendidikan-3B82F6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Penjadwalan ruang kelas dan dosen dengan pewarnaan graf DSATUR, penugasan ruang berbasis kapasitas, pemeriksaan bentrok, dan ekspor jadwal.

![Preview penjadwalan-ruang-kelas](assets/preview.png)

## Struktur Proyek

```
penjadwalan-ruang-kelas/
├── .gitignore
├── requirements.txt
├── data/
│   ├── courses.csv
│   ├── lecturers.csv
│   ├── rooms.csv
├── src/
│   ├── conflict_checker.py
│   ├── graph_coloring.py
│   ├── timetable_export.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/timetable_export.py
```

Jadwal tersimpan di `jadwal_kuliah.csv`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
