antrian = []
catatan_harian = []


def register_patient():
    nama = input("Masukkan nama pasien: ")
    umur = int(input("Masukkan umur pasien: "))
    antrian.append({"nama": nama, "umur": umur})
    print(f"{nama} telah ditambahkan ke dalam antrian.\n")

def call_patient():
    if antrian:
        pasien = antrian.pop(0)
        print(f"Memanggil {pasien['nama']} untuk pemeriksaan...")
        process_examination(pasien)
    else:
        print("Tidak ada pasien dalam antrian.\n")

def process_examination(patient):
    print("Hasil Pemeriksaan:")
    print("1. Rawat Jalan")
    print("2. Rawat Inap")
    choice = input("Pilih jenis perawatan (1/2): ")

    if choice == "1":
        patient["status"] = "Rawat Jalan"
        patient["biaya"] = int(input("Masukkan biaya pemeriksaan: "))
    elif choice == "2":
        patient["status"] = "Rawat Inap"
        patient["biaya"] = 0  # Payment will be handled separately
    else:
        print("Pilihan tidak valid, dianggap Rawat Jalan.")
        patient["status"] = "Rawat Jalan"
        patient["biaya"] = int(input("Masukkan biaya pemeriksaan: "))

    catatan_harian.append(patient)
    print(f"{patient['nama']} terdaftar sebagai {patient['status']}.\n")

# Function to Display Daily Patient Records
def display_daily_records():
    if catatan_harian:
        print("\nRekap Pasien Hari Ini:")
        for p in catatan_harian:
            print(f"Nama: {p['nama']}, Umur: {p['umur']}, Status: {p['status']}, Biaya: {p.get('biaya', 'N/A')}")
    else:
        print("Belum ada pasien yang diperiksa hari ini.\n")

# Function to Display Current Queue
def display_queue():
    if antrian:
        print("\nPasien dalam antrian:")
        for p in antrian:
            print(f"Nama: {p['nama']}, Umur: {p['umur']}")
    else:
        print("Tidak ada pasien dalam antrian.\n")

# Main Menu
def menu():
    while True:
        print("\nSistem Informasi Rumah Sakit")
        print("1. Tambah Pasien ke Antrian")
        print("2. Panggil Pasien untuk Pemeriksaan")
        print("3. Tampilkan Rekap Pasien Hari Ini")
        print("4. Tampilkan Data Antrian")
        print("5. Keluar")
        
        choice = input("Pilih menu (1-5): ")

        if choice == "1":
            register_patient()
        elif choice == "2":
            call_patient()
        elif choice == "3":
            display_daily_records()
        elif choice == "4":
            display_queue()
        elif choice == "5":
            print("Terima kasih telah menggunakan sistem ini.")
            break
        else:
            print("Pilihan tidak valid, coba lagi.\n")

# Run the Menu
menu()