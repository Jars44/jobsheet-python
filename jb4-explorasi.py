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
      print(f"Siswa dengan nama {nama} dan kelas {kelas} sudah ada. Tidak bisa menambahkan duplikat.")
      return daftar_siswa

  try:
    nilai = int(input("Masukkan nilai siswa: "))
  except ValueError:
    print("Input nilai tidak valid. Harap masukkan angka.") 
    return daftar_siswa # Tidak menambahkan siswa jika input nilai salah

  siswa_baru = {"nama": nama, "kelas": kelas, "nilai": nilai}
  daftar_siswa.append(siswa_baru)
  print(f"Siswa {nama} berhasil ditambahkan.")
  return daftar_siswa

def tampilkan_siswa(daftar_siswa):
  if not daftar_siswa:
    print("Belum ada data siswa.")
    return

  print("Data Siswa:")
  print("-" * 33)
  print("{:<15} {:<10} {:<5}".format("Nama", "Kelas", "Nilai"))
  print("-" * 33)
  for siswa in daftar_siswa:
    print("{:<15} {:<10} {:<5}".format(siswa["nama"], siswa["kelas"], siswa["nilai"]))
  print("-" * 33)

def hapus_siswa(daftar_siswa, nama_dihapus):
  for i in range(len(daftar_siswa)):
    if daftar_siswa[i]["nama"].lower() == nama_dihapus.lower():
      del daftar_siswa[i]
      print(f"Siswa dengan nama {nama_dihapus} berhasil dihapus.")
      return daftar_siswa
  print(f"Siswa dengan nama {nama_dihapus} tidak ditemukan.")
  return daftar_siswa

def cari_siswa(daftar_siswa, nama):
  for siswa in daftar_siswa:
    if siswa["nama"].lower() == nama.lower():
      print(f"Siswa dengan nama {nama} ditemukan:")
      print("{:<15} {:<10} {:<5}".format("Nama", "Kelas", "Nilai"))
      print("{:<15} {:<10} {:<5}".format(siswa["nama"], siswa["kelas"], siswa["nilai"]))
      return siswa
  print(f"Siswa dengan nama {nama} tidak ditemukan.")
  return None

def update_siswa(daftar_siswa, nama):
  # Implementasi fungsi update_siswa untuk mengganti data siswa berdasarkan nama
  for i in range(len(daftar_siswa)):
    if daftar_siswa[i]["nama"].lower() == nama.lower():
      print(f"Data siswa dengan nama {nama} ditemukan. Masukkan data baru:")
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
          print("Input nilai tidak valid. Nilai tidak diubah.")
      print(f"Data siswa dengan nama {nama} berhasil diperbarui.")
      return daftar_siswa
  print(f"Siswa dengan nama {nama} tidak ditemukan.")
  return daftar_siswa

while True:
  print("Menu Manajemen Data Siswa:")
  print("1. Tambah Siswa")
  print("2. Tampilkan Semua Siswa")
  print("3. Hapus Siswa")
  print("4. Cari Siswa")
  print("5. Ganti Siswa")
  print("0. Keluar")

  pilihan = input("Masukkan pilihan Anda: ")

  if pilihan == "1":
    daftar_siswa = tambah_siswa(daftar_siswa)
    delay()
  elif pilihan == "2":
    tampilkan_siswa(daftar_siswa)
    delay()
  elif pilihan == "3":
    nama_dihapus = input("Masukkan nama siswa yang akan dihapus: ")
    daftar_siswa = hapus_siswa(daftar_siswa, nama_dihapus)
    delay()
  elif pilihan == "4":
    nama = input("Masukkan nama siswa: ")
    cari_siswa(daftar_siswa, nama)
    delay()
  elif pilihan == "5":
    nama = input("Masukkan nama siswa yang akan diganti datanya: ")
    daftar_siswa = update_siswa(daftar_siswa, nama)
    delay()
  elif pilihan == "0":
    break
  else:
    print("Pilihan tidak valid. Silakan coba lagi.")
