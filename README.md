# penjadwalan-ruang-kelas

Penjadwalan ruang kelas dan dosen dengan pewarnaan graf DSATUR, penugasan ruang berbasis kapasitas, pemeriksaan bentrok, dan ekspor jadwal.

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
