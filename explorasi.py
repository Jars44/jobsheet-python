hargaProduk = [32000, 13000, 15000, 11000]
namaProduk = ["Sunco", "So Klin", "Sun Light", "Mie Telor"]
totalBelanja = 0
counter = 0
index = 0
produkDipilih = []

print("SELAMAT DATANG DI TOKO MAKMUR JAYA")
print("DAFTAR PRODUK HARI INI :")

for np in namaProduk:
    counter += 1
    print(f"{counter}. {np} - Rp. {hargaProduk[counter-1]}")
    index += 1

print("5. Selesai belanja")
print("6. Tidak jadi belanja")
print("7. Hapus produk yang dipilih")

while True:
    pilihan = int(input("Mau belanja apa hari ini (1/2/3/4/5/6/7)? "))

    if pilihan == 1:
        totalBelanja += hargaProduk[0]
        produkDipilih.append((namaProduk[0], hargaProduk[0]))

    elif pilihan == 2:
        totalBelanja += hargaProduk[1]
        produkDipilih.append((namaProduk[1], hargaProduk[1]))

    elif pilihan == 3:
        totalBelanja += hargaProduk[2]
        produkDipilih.append((namaProduk[2], hargaProduk[2]))

    elif pilihan == 4:
        totalBelanja += hargaProduk[3]
        produkDipilih.append((namaProduk[3], hargaProduk[3]))

    elif pilihan == 5:
        print("------------------------------------------------")
        print("DETAIL BELANJA")
        if produkDipilih:
            for i in range(len(produkDipilih)):
                print(f"{i+1}. {produkDipilih[i][0]} - Rp. {produkDipilih[i][1]}")
            print(f"\nTotal Belanja anda adalah Rp. {totalBelanja}")
        else:
            print("Anda belum memilih produk.")
        print("TERIMA KASIH SUDAH BERBELANJA")
        print("------------------------------------------------")
        break

    elif pilihan == 6:
        print("------------------------------------------------")
        print("Anda tidak jadi berbelanja")
        break

    elif pilihan == 7:
        if not produkDipilih:
            print("Belum ada produk yang dipilih.")
        else:
            print("Produk yang dipilih:")
            for i in range(len(produkDipilih)):
                print(f"{i+1}. {produkDipilih[i][0]} - Rp. {produkDipilih[i][1]}")

            hapus = int(input("Masukkan nomor produk yang ingin dihapus: ")) - 1

            if 0 <= hapus < len(produkDipilih):
                totalBelanja -= produkDipilih[hapus][1]
                print(f"{produkDipilih[hapus][0]} telah dihapus dari keranjang.")
                del produkDipilih[hapus]
            else:
                print("Nomor tidak valid.")

    else:
        print("Mohon maaf pilihan tidak tersedia")