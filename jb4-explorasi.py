import time

daftar_siswa = []

def delay():
  time.sleep(1.5)

def tambah_siswa(daftar_siswa):
  nama = input("Masukkan nama siswa: ")
  kelas = input("Masukkan kelas siswa: ")

  # Cek duplikat nama dan kelas (case insensitive)
  for siswa in daftar_siswa:
    if siswa["nama"].lower() == nama.lower() and siswa["kelas"].lower() == kelas.lower():
      print(f"\nSiswa dengan nama {nama} dan kelas {kelas} sudah ada. Tidak bisa menambahkan duplikat.")
      return daftar_siswa

  try:
    nilai = int(input("Masukkan nilai siswa: "))
  except ValueError:
    print("\nInput nilai tidak valid. Harap masukkan angka.") 
    return daftar_siswa

  siswa_baru = {"nama": nama, "kelas": kelas, "nilai": nilai}
  daftar_siswa.append(siswa_baru)
  print(f"\nSiswa {nama} berhasil ditambahkan.")
  return daftar_siswa

def tampilkan_siswa(daftar_siswa):
  if not daftar_siswa:
    print("\nBelum ada data siswa.")
    delay()
    return

  print("\nData Siswa:")
  print("-" * 33)
  print("{:<15} {:<10} {:<5}".format("Nama", "Kelas", "Nilai"))
  print("-" * 33)
  for siswa in daftar_siswa:
    print("{:<15} {:<10} {:<5}".format(siswa["nama"], siswa["kelas"], siswa["nilai"]))
  print("-" * 33)

  back = input("\nTekan Enter untuk kembali ke menu utama atau ketik '99' untuk kembali: ")
  if back == "" or back == "99":
    print("Kembali ke menu utama...")
    delay()
    return daftar_siswa

def hapus_siswa(daftar_siswa):
  if not daftar_siswa:
    print("\nBelum ada data siswa.")
    delay()
    return

  for i in range(len(daftar_siswa)):
    if daftar_siswa[i]["nama"].lower() == nama_dihapus.lower():
      del daftar_siswa[i]
      print(f"\nSiswa dengan nama {nama_dihapus} berhasil dihapus.")
      return daftar_siswa
  print(f"\nSiswa dengan nama {nama_dihapus} tidak ditemukan.")
  return daftar_siswa

def cari_siswa(daftar_siswa, nama):
  for siswa in daftar_siswa:
    if siswa["nama"].lower() == nama.lower():
      print(f"\nSiswa dengan nama {nama} ditemukan:")
      print("-" * 33)
      print("{:<15} {:<10} {:<5}".format("Nama", "Kelas", "Nilai"))
      print("-" * 33)
      print("{:<15} {:<10} {:<5}".format(siswa["nama"], siswa["kelas"], siswa["nilai"]))
      print("-" * 33)
      back = input("\nTekan Enter untuk kembali ke menu utama atau ketik '99' untuk kembali: ")
      if back == "" or back == "99":
        print("Kembali ke menu utama...")
        delay()
        return daftar_siswa
      else:
        return daftar_siswa
  print(f"\nSiswa dengan nama {nama} tidak ditemukan.")
  return daftar_siswa

def ganti_siswa(daftar_siswa, nama):
  # Implementasi fungsi ganti_siswa untuk mengganti data siswa berdasarkan nama
  for i in range(len(daftar_siswa)):
    if daftar_siswa[i]["nama"].lower() == nama.lower():
      print(f"\nData siswa dengan nama {nama} ditemukan. Masukkan data baru:")
      nama_baru = input("Nama baru (kosongkan jika tidak diubah): ")
      kelas_baru = input("Kelas baru (kosongkan jika tidak diubah): ")
      nilai_baru = input("Nilai baru (kosongkan jika tidak diubah): ")

      if nama_baru:
        daftar_siswa[i]["nama"] = nama_baru
      if kelas_baru:
        daftar_siswa[i]["kelas"] = kelas_baru
      if nilai_baru:
        try:
          daftar_siswa[i]["nilai"] = int(nilai_baru)
        except ValueError:
          print("\nInput nilai tidak valid. Nilai tidak diubah.")
      print(f"\nData siswa dengan nama {nama} berhasil diperbarui.")
      return daftar_siswa
  print(f"\nSiswa dengan nama {nama} tidak ditemukan.")
  return daftar_siswa

def hitung_rata_rata(daftar_siswa):
  if not daftar_siswa:
    print("\nBelum ada data siswa untuk menghitung rata-rata.")
    return
  total_nilai = sum(siswa["nilai"] for siswa in daftar_siswa)
  rata_rata = total_nilai / len(daftar_siswa)
  print(f"\nRata-rata nilai siswa adalah: {rata_rata:.2f}")

while True:
  print("Menu Manajemen Data Siswa:")
  print("1. Tambah Siswa")
  print("2. Tampilkan Semua Siswa")
  print("3. Hapus Siswa")
  print("4. Cari Siswa")
  print("5. Ganti Siswa")
  print("6. Hitung Rata-rata Nilai")
  print("0. Keluar")

  pilihan = input("\nMasukkan pilihan Anda: ")

  if pilihan == "1":
    daftar_siswa = tambah_siswa(daftar_siswa)
    delay()
  elif pilihan == "2":
    tampilkan_siswa(daftar_siswa)
  elif pilihan == "3":
    nama_dihapus = input("Masukkan nama siswa yang akan dihapus: ")
    daftar_siswa = hapus_siswa(daftar_siswa)
    delay()
  elif pilihan == "4":
    nama = input("Masukkan nama siswa: ")
    cari_siswa(daftar_siswa, nama)
  elif pilihan == "5":
    nama = input("Masukkan nama siswa yang akan diganti datanya: ")
    daftar_siswa = ganti_siswa(daftar_siswa, nama)
    delay()
  elif pilihan == "6":
    hitung_rata_rata(daftar_siswa)
    delay()
  elif pilihan == "0":
    print("Terima kasih telah menggunakan sistem ini.")
    break
  else:
    print("Pilihan tidak valid. Silakan coba lagi.\n")
