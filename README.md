# Jobsheet Python

> **Repo Tugas Sekolah**
>
> Repo ini berisi kumpulan tugas sekolah berupa pengerjaan jobsheet Python. Repo dikelola terutama untuk keperluan tugas dan pembelajaran, bukan untuk penggunaan produksi.

## Deskripsi

Repo ini berisi kumpulan script Python dari tiga jobsheet: jobsheet 3, jobsheet 4, dan jobsheet 5. Setiap jobsheet disimpan dalam folder tersendiri, dengan nama file yang mengikuti jenis pengerjaannya, misalnya eksplorasi, praktikum, dan study case. Repo ini dibuat untuk keperluan pengumpulan tugas dan pembelajaran, bukan sebagai aplikasi yang dipakai di lingkungan produksi.

## Isi Proyek

Isi repo berdasarkan folder dan file yang ada:

- `jobsheet-3/` — pengerjaan jobsheet 3, berisi:
  - `jb3-explorasi.py`
  - `jb3-study-case.py`
- `jobsheet-4/` — pengerjaan jobsheet 4, berisi:
  - `jb4-explorasi.py`
  - `jb4-praktikum.py`
- `jobsheet-5/` — pengerjaan jobsheet 5, berisi:
  - `jb5-explorasi.py`
  - `jb5-study-case.py`
  - `tes.py`

## Struktur Proyek

```text
.
├── .github/
│   └── PULL_REQUEST_TEMPLATE.md
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── jobsheet-3/
│   ├── jb3-explorasi.py
│   └── jb3-study-case.py
├── jobsheet-4/
│   ├── jb4-explorasi.py
│   └── jb4-praktikum.py
└── jobsheet-5/
    ├── jb5-explorasi.py
    ├── jb5-study-case.py
    └── tes.py
```

Keterangan singkat:

- Folder `jobsheet-*` berisi script Python sesuai nomor jobsheet.
- File `LICENSE`, `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, dan `SECURITY.md` berisi dokumen repo.
- Folder `.github/` berisi template pull request.

## Cara Menjalankan

Prasyarat: Python 3 sudah terpasang. File `jobsheet-5/tes.py` juga membutuhkan library `pygame` (terlihat dari import di dalam file tersebut).

Jalankan file Python yang diinginkan dari root repo, misalnya:

```bash
python3 jobsheet-3/jb3-explorasi.py
python3 jobsheet-3/jb3-study-case.py
python3 jobsheet-4/jb4-explorasi.py
python3 jobsheet-4/jb4-praktikum.py
python3 jobsheet-5/jb5-explorasi.py
python3 jobsheet-5/jb5-study-case.py
python3 jobsheet-5/tes.py
```

Ganti path file sesuai script yang ingin dijalankan.

## Lisensi

Repo ini dilisensikan di bawah lisensi MIT. Lihat file [LICENSE](LICENSE) untuk detail lengkap.
