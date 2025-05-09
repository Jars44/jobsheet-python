daftar_siswa = []

def tambah_siswa(daftar_siswa):
    nama = input("Masukkan nama siswa: ")
    kelas = input("Masukkan kelas siswa: ")

    try:
        nilai = float(input("Masukkan nilai siswa: "))
    except ValueError:
        print("Input nilai tidak valid. Harap masukkan angka.") 
        return daftar_siswa #Tidak menambahkan siswa jika input nilai salah

    siswa_baru = {"nama": nama, "kelas": kelas, "nilai": nilai}
    daftar_siswa.append(siswa_baru)
    print(f"Siswa {nama} berhasil ditambahkan.")
    return daftar_siswa

def tampilkan_siswa(daftar_siswa):
    if not daftar_siswa:
        print("Belum ada data siswa.")
        return

    print("Data Siswa:")
    print("-" * 30)
    print("{:<15} {:<10} {:<5.2}".format("Nama", "Kelas", "Nilai"))
    print("-" * 30)
    for siswa in daftar_siswa:
        print("{:<15} {:<10} {:<5.2}".format(siswa["nama"], siswa["kelas"], siswa["nilai"]))
    print("-" * 30)

def hapus_siswa(daftar_siswa):
    for i in range(len(daftar_siswa)):
        if daftar_siswa[i]["nama"].lower() == nama_dihapus.lower():
            del daftar_siswa[i]
            print(f"Siswa dengan nama {nama_dihapus} berhasil dihapus.")
            return daftar_siswa
    print(f"Siswa dengan nama {nama_dihapus} tidak ditemukan.")

def cari_siswa(daftar_siswa):
    for i in range(len(daftar_siswa)):
        daftar_siswa = nama
        print(nama)

def update_siswa():
    pass

while True:
    print("\nMenu Manajemen Data Siswa:")
    print("1. Tambah Siswa")
    print("2. Tampilkan Semua Siswa")
    print("3. Hapus Siswa")
    print("4. Cari Siswa")
    print("0. Keluar")

    pilihan = input("Masukkan pilihan Anda: ")

    if pilihan == "1":
        daftar_siswa = tambah_siswa(daftar_siswa)
    elif pilihan == "2":
        tampilkan_siswa(daftar_siswa)
    elif pilihan == "3":
        nama_dihapus = input("Masukkan nama siswa yang akan dihapus: ")
        daftar_siswa = hapus_siswa(daftar_siswa, nama_dihapus)
    elif pilihan == "4":
        nama = input("Masukkan nama siswa: ")
        cari_siswa()
    elif pilihan == "0":
        break
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")