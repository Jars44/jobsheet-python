# Jobsheet Python

> **Repo Tugas Sekolah**
>
> Repo ini dibuat untuk keperluan tugas sekolah dan dikelola terutama untuk coursework/pembelajaran, bukan untuk penggunaan produksi.

## Deskripsi

Jobsheet 3 berisi simulasi belanja di toko dan sistem antrian rumah sakit berbasis menu teks, jobsheet 4 berisi program manajemen data siswa dan latihan fungsi pembukaan admin yang berhubungan dengan saldo, dan jobsheet 5 berisi latihan pemrograman berorientasi objek lewat kelas-kelas permainan, mulai dari definisi kelasnya saja dalam `jb5-explorasi.py` sampai simulasi teks dan satu permainan bergambar memakai pygame. Sebagian besar program jobsheet 3 dan 4 berjalan lewat menu di terminal dan meminta masukan dari pengguna, sedangkan file jobsheet 5 langsung menjalankan urutan aksi yang sudah ditulis di dalam file, kecuali `tes.py` yang menunggu tombol panah dan spasi di jendela pygame. Susunan foldernya mengikuti nomor jobsheet supaya tiap pengerjaan mudah dicari lagi berdasarkan nomor jobsheetnya.

## Isi Proyek

- `jobsheet-3/jb3-explorasi.py`: simulasi belanja di Toko Makmur Jaya yang dijalankan lewat menu terminal. Pengguna memilih produk bernomor, menyelesaikan belanja, membatalkan belanja, menghapus satu produk tertentu, atau menghapus semua produk yang sudah dipilih. Masukan pengguna berupa nomor pilihan menu, dan saat menghapus produk juga nomor produk dan jumlah yang dihapus. Hasil akhirnya berupa rincian belanja beserta total harga, atau pesan status seperti produk belum dipilih, produk berhasil dihapus, dan keranjang belanja sudah kosong. File ini tidak mengimpor library apa pun.
- `jobsheet-3/jb3-study-case.py`: sistem informasi rumah sakit berbasis menu dengan fungsi untuk mendaftarkan pasien, memanggil pasien berikutnya, memproses pemeriksaan, menampilkan antrian, dan menampilkan rekap harian. Pengguna memasukkan nama, umur, dan keterangan urgensi pasien, lalu memilih dokter umum atau salah satu dari delapan dokter spesialis. Pasien urgensi diletakkan di depan antrian, pasien biasa di belakang. Saat pemeriksaan, pengguna memilih rawat jalan atau rawat inap dan memasukkan biayanya. Tampilannya berupa tabel antrian dan tabel rekap pasien hari ini yang memuat nama, umur, status, biaya, urgensi, dan dokter. File ini memakai `time` untuk memberi jeda lewat fungsi `delay`.
- `jobsheet-4/jb4-explorasi.py`: program manajemen data siswa berbasis menu dengan fungsi untuk menambah, menampilkan, menghapus, mencari, dan memperbarui data siswa, termasuk menghitung rata-rata nilai. Data siswa disimpan sebagai daftar berisi nama, kelas, dan nilai. Pengguna memasukkan data lewat menu, dengan pemeriksaan nama dan kelas yang sama agar siswa yang sama tidak ditambahkan dua kali. Kolom yang dikosongkan saat pembaruan tidak mengubah data lama. Tampilannya berupa tabel data siswa, pesan hasil pencarian dan perubahan data, dan nilai rata-rata dengan dua angka di belakang koma. File ini memakai `time` untuk memberi jeda lewat fungsi `delay`.
- `jobsheet-4/jb4-praktikum.py`: latihan fungsi `pembukaan` dan `tambah_saldo` yang bagian awal filenya juga berisi contoh latihan sebelumnya dalam keadaan dikomentari. Program meminta kode pegawai dari pengguna dan mencocokkannya dengan daftar admin yang ditulis di dalam file. Setelah sapaan pembukaan untuk admin tersebut ditampilkan, pengguna ditanya apakah pendapatan kemarin mau ditambahkan ke saldo. Jika dijawab ya, saldo baru ditampilkan di terminal. Jika tidak, program menampilkan peringatan bahwa pendapatan kemarin belum direkap. File ini tidak mengimpor library apa pun.
- `jobsheet-5/jb5-explorasi.py`: definisi lima kelas permainan bernama `hero`, `enemy`, `item`, `dungeon`, dan `position`, lengkap dengan atribut awal seperti kesehatan, kerusakan, posisi, dan isi tas pada kelas `hero`. Sebagian besar metode di dalamnya masih kosong dan belum menjalankan apa pun, misalnya `attack`, `pickup`, `patr`, `enter`, dan `exit`. Pengecualiannya adalah `move` pada kelas `position` yang benar-benar mengubah nilai koordinat x dan y. File ini tidak meminta masukan dan tidak menampilkan apa pun saat dijalankan, karena isinya hanya definisi kelas dan variabel `movement`.
- `jobsheet-5/jb5-study-case.py`: simulasi permainan teks berjalan otomatis dengan kelas `Hero`, `Enemy`, dan `Coin` yang bergerak pada posisi koordinat. Di awal permainan, hero bernama Anya, musuh bernama Treg, dan sebuah koin ditempatkan pada posisi yang sudah ditulis di dalam file. Urutan aksinya sudah ditentukan di dalam file: hero bergerak ke kanan, mengambil koin, bergerak ke atas dan ke kanan, diserang musuh, lalu menyerang balik sampai musuh kalah atau menyerang balik bila masih hidup. Pengguna tidak diminta memasukkan apa pun. Tampilannya berupa pesan posisi, nyawa, dan jumlah koin setelah tiap aksi. File ini memakai `time` untuk memberi jeda antar-aksi.
- `jobsheet-5/tes.py`: permainan bergambar memakai `pygame` dengan kelas `Hero`, `Enemy`, dan `Coin` berbentuk persegi di dalam jendela berukuran 800 kali 480. Pengguna menggerakkan hero ke kiri dan kanan dengan tombol panah, menyerang musuh dengan spasi, dan mengumpulkan koin yang muncul pada posisi acak. Serangan mengurangi nyawa musuh bila posisi hero dan musuh bertabrakan, dan pengumpulan koin menambah emas hero lalu menempatkan koin baru. Tampilannya berupa hero berwarna hitam, musuh berwarna merah selama nyawanya masih ada, koin berwarna emas, teks nyawa hero, emas, dan nyawa musuh, serta tulisan kemenangan bila musuh kalah. File ini mengimpor `pygame`, `sys`, dan `random`.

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

## Cara Menjalankan

Prasyarat: Python 3 terpasang, dan paket `pygame` untuk file `jobsheet-5/tes.py`.

```bash
python3 jobsheet-3/jb3-explorasi.py
python3 jobsheet-3/jb3-study-case.py
python3 jobsheet-4/jb4-explorasi.py
python3 jobsheet-4/jb4-praktikum.py
python3 jobsheet-5/jb5-explorasi.py
python3 jobsheet-5/jb5-study-case.py
python3 jobsheet-5/tes.py
```

## Lisensi

Lisensi proyek ini adalah MIT. Baca berkas [LICENSE](LICENSE) untuk isi lengkapnya.
