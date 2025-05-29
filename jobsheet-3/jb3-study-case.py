import time

antrian = []
catatan_harian = []

# Daftar dokter spesialis yang tersedia
daftar_dokter_spesialis = [
    "Dokter Spesialis Jantung",
    "Dokter Spesialis Saraf",
    "Dokter Spesialis Anak",
    "Dokter Spesialis Kulit",
    "Dokter Spesialis Mata",
    "Dokter Spesialis THT",
    "Dokter Spesialis Gigi",
    "Dokter Spesialis Bedah",
]

def delay():
  time.sleep(1.5)

# Menambahkan pasien baru ke dalam antrian.
def daftar_pasien():
  nama = input("Masukkan nama pasien: ")
  try:
    umur = int(input("Masukkan umur pasien: "))
  except ValueError:
    print("\nInput tidak valid. Umur harus berupa angka.")
    return

  urgensi_input = input("Apakah pasien memiliki kondisi khusus (urgensi)? (y/n): ").lower()
  urgensi = "Ya" if urgensi_input == 'y' else "Tidak"

  print("\nPilih dokter spesialis:")
  for i, dokter in enumerate(daftar_dokter_spesialis, start=1):
    print(f"{i}. {dokter}")
  try:
    pilihan_dokter = int(input("Masukkan nomor dokter spesialis yang dipilih: (1-8) \n(ketik '0' untuk umum): "))
  except ValueError:
    print("\nPilihan tidak valid. Harap masukkan angka.")
    return
  
  if 1 <= pilihan_dokter <= len(daftar_dokter_spesialis):
    dokter = daftar_dokter_spesialis[pilihan_dokter - 1]
  elif pilihan_dokter == 0:
    dokter = "Umum"
  else:
    print("\nPilihan tidak valid.")
    return

  pasien_baru = {
    "nama": nama,
    "umur": umur,
    "urgensi": urgensi,
    "dokter": dokter
  }

  if urgensi == "Ya":
    antrian.insert(0, pasien_baru)  # Pasien dengan urgensi didahulukan
  else:
    antrian.append(pasien_baru)  # Pasien biasa masuk antrian di akhir

  print(f"\n{nama} telah ditambahkan ke dalam antrian dengan dokter {dokter}.")
  return pasien_baru

# Memanggil pasien berikutnya dalam antrian untuk pemeriksaan.
def panggil_pasien():
  if not antrian:
    print("\nTidak ada pasien dalam antrian.")
    delay()
    return

  pasien = antrian.pop(0)
  print(f"\nMemanggil {pasien['nama']} untuk pemeriksaan...")
  delay()
  proses_pemeriksaan(pasien)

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
    biaya_rawat_inap = int(input("Masukkan biaya rawat inap: "))
    pasien["biaya"] = biaya_rawat_inap
  else:
    print("\nPilihan tidak valid")
    return pasien

  catatan_harian.append(pasien)
  print(f"\n{pasien['nama']} terdaftar sebagai {pasien['status']}.")

# Menampilkan rekap pasien yang diperiksa hari ini.
def tampilkan_rekap_harian():
  if not catatan_harian:
    print("\nBelum ada pasien yang diperiksa hari ini.")
    delay()
    return

  print("\nRekap Pasien Hari Ini:")
  col_widths = {
    "Nama": 15,
    "Umur": 5,
    "Status": 13,
    "Biaya": 10,
    "Urgensi": 8,
    "Dokter": 20
  }
  total_width = sum(col_widths.values()) + len(col_widths) - 1  # spasi antar kolom

  print("-" * total_width)
  print("{:^{Nama}} {:^{Umur}} {:^{Status}} {:^{Biaya}} {:^{Urgensi}} {:^{Dokter}}".format(
    "Nama", "Umur", "Status", "Biaya", "Urgensi", "Dokter", **col_widths))
  print("-" * total_width)
  for p in catatan_harian:
    print("{:^{Nama}} {:^{Umur}} {:^{Status}} {:^{Biaya}} {:^{Urgensi}} {:^{Dokter}}".format(
      p['nama'],
      p['umur'],
      p['status'],
      p.get('biaya', 'N/A'),
      p.get('urgensi'),
      p.get('dokter', 'Umum'),
      **col_widths))
  print("-" * total_width)

  back = input("\nTekan Enter untuk kembali ke menu utama atau ketik '99' untuk kembali: ")
  if back == "" or back == "99":
    print("Kembali ke menu utama...")
    delay()
    return

# Menampilkan daftar pasien yang sedang dalam antrian.
def tampilkan_antrian():
  if not antrian:
    print("\nTidak ada pasien dalam antrian.")
    delay()
    return

  print("\nPasien dalam antrian:")
  col_widths = {
  "Nama": 15,
  "Umur": 5,
  "Status": 12,
  "Biaya": 10,
  "Urgensi": 8,
  "Dokter": 15
  }
  total_width = sum(col_widths.values()) + len(col_widths) - 1  # spasi antar kolom

  print("-" * total_width)
  print("{:^{Nama}} {:^{Umur}} {:^{Status}} {:^{Biaya}} {:^{Urgensi}} {:^{Dokter}}".format(
    "Nama", "Umur", "Status", "Biaya", "Urgensi", "Dokter", **col_widths))
  print("-" * total_width)
  for p in antrian:
    print("{:^{Nama}} {:^{Umur}} {:^{Status}} {:^{Biaya}} {:^{Urgensi}} {:^{Dokter}}".format(
      p['nama'],
      p['umur'],
      p['status'],
      p.get('biaya', 'N/A'),
      p.get('urgensi'),
      p.get('dokter', 'Umum'),
      **col_widths))
  print("-" * total_width)

  back = input("\nTekan Enter untuk kembali ke menu utama atau ketik '99' untuk kembali: ")
  if back == "" or back == "99":
    print("Kembali ke menu utama...")
    delay()
    return

# Menampilkan menu utama sistem informasi rumah sakit dan menangani input pengguna.
def menu():
  while True:
    print("Sistem Informasi Rumah Sakit")
    print("1. Tambah Pasien ke Antrian")
    print("2. Panggil Pasien untuk Pemeriksaan")
    print("3. Tampilkan Rekap Pasien Hari Ini")
    print("4. Tampilkan Data Antrian")
    print("0. Keluar")

    pilihan = input("\nPilih menu (1-4): ")

    if pilihan == "1":
      daftar_pasien()
      delay()
    elif pilihan == "2":
      panggil_pasien()
      delay()
    elif pilihan == "3":
      tampilkan_rekap_harian()
    elif pilihan == "4":
      tampilkan_antrian()
    elif pilihan == "0":
      print("Terima kasih telah menggunakan sistem ini.")
      break
    else:
      print("\nPilihan tidak valid, coba lagi.")
      delay()

menu()