# #* 1
# def namaFungsi(): # mendefinisikan fungsi
#   print("Hello World") # badan / blok fungsi

# namaFungsi() # memanggil fungsi

# #* 2
# def pembukaan():
#   print("=======================================")
#   print("Selamat datang di PT SIDO MAKMUR SELALU")
#   print("=======================================\n")
#   print("Hai, Admin.. ")

# pembukaan() #memanggil fungsi

# #* 3
# def pembukaan(namaPT, namaAdmin):
#   print("============================")
#   print(f"Selamat datang di PT {namaPT}")
#   print("============================\n")
#   print(f"Hai, Admin {namaAdmin} ")

# daftar_admin = {"1345" : "Nadia" , "3212" : "Tonny"}
# admin = input("Masukkan kode Pegawai = ")
# pembukaan("SIDO MAKMUR SELALU", daftar_admin[admin])

#* 4
pendapatan = 1500000
saldo = 2000000
def pembukaan(namaPT, namaAdmin):
  print("============================")
  print(f"Selamat datang di PT {namaPT}")
  print("============================\n")
  print(f"Hai, Admin {namaAdmin} ")

  pilih = input(f"Pendapatan kemarin adalah Rp.{pendapatan} , apakah anda ingin menambah pendapatan ke saldo? (y/n): ") # menghapus input data spesifik
  if pilih == "y":
    print(f"Saldo sekarang adalah Rp. {tambah_saldo(pendapatan)}")
  else:
    print("Peringata : pendapatan kemarin belum direkap")

def tambah_saldo(dt):
  global saldo
  saldo += dt
  return saldo # menambahkan return

daftar_admin = {"1345" : "Nadia" , "3212" : "Tonny"}
admin = input("Masukkan kode Pegawai = ")
pembukaan("SIDO MAKMUR SELALU", daftar_admin[admin])
