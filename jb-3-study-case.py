antrian = []
catatan_harian = []

# Menambahkan pasien baru ke dalam antrian.
def daftar_pasien():
    nama = input("Masukkan nama pasien: ")
    umur = int(input("Masukkan umur pasien: "))
    antrian.append({"nama": nama, "umur": umur})
    print(f"{nama} telah ditambahkan ke dalam antrian.\n")

# Memanggil pasien berikutnya dalam antrian untuk pemeriksaan.
def panggil_pasien():
    if antrian:
        pasien = antrian.pop(0)
        print(f"Memanggil {pasien['nama']} untuk pemeriksaan...")
        proses_pemeriksaan(pasien)
    else:
        print("Tidak ada pasien dalam antrian.\n")

# Memproses hasil pemeriksaan pasien dan mencatat status serta biaya.
def proses_pemeriksaan(pasien):
    print("Hasil Pemeriksaan:")
    print("1. Rawat Jalan")
    print("2. Rawat Inap")
    pilihan = input("Pilih jenis perawatan (1/2): ")

    if pilihan == "1":
        pasien["status"] = "Rawat Jalan"
        pasien["biaya"] = int(input("Masukkan biaya pemeriksaan: "))
    elif pilihan == "2":
        pasien["status"] = "Rawat Inap"
        pasien["biaya"] = 0  # Pembayaran akan ditangani terpisah
    else:
        print("Pilihan tidak valid, dianggap Rawat Jalan.")
        pasien["status"] = "Rawat Jalan"
        pasien["biaya"] = int(input("Masukkan biaya pemeriksaan: "))

    catatan_harian.append(pasien)
    print(f"{pasien['nama']} terdaftar sebagai {pasien['status']}.\n")

# Menampilkan rekap pasien yang diperiksa hari ini.
def tampilkan_rekap_harian():
    if catatan_harian:
        print("\nRekap Pasien Hari Ini:")
        for p in catatan_harian:
            print(f"Nama: {p['nama']}, Umur: {p['umur']}, Status: {p['status']}, Biaya: {p.get('biaya', 'N/A')}")
    else:
        print("Belum ada pasien yang diperiksa hari ini.\n")

# Menampilkan daftar pasien yang sedang dalam antrian.
def tampilkan_antrian():
    if antrian:
        print("\nPasien dalam antrian:")
        for p in antrian:
            print(f"Nama: {p['nama']}, Umur: {p['umur']}")
    else:
        print("Tidak ada pasien dalam antrian.\n")

# Menampilkan menu utama sistem informasi rumah sakit dan menangani input pengguna.
def menu():
    while True:
        print("\nSistem Informasi Rumah Sakit")
        print("1. Tambah Pasien ke Antrian")
        print("2. Panggil Pasien untuk Pemeriksaan")
        print("3. Tampilkan Rekap Pasien Hari Ini")
        print("4. Tampilkan Data Antrian")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            daftar_pasien()
        elif pilihan == "2":
            panggil_pasien()
        elif pilihan == "3":
            tampilkan_rekap_harian()
        elif pilihan == "4":
            tampilkan_antrian()
        elif pilihan == "5":
            print("Terima kasih telah menggunakan sistem ini.")
            break
        else:
            print("Pilihan tidak valid, coba lagi.\n")

