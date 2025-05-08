hargaProduk = [32000, 13000, 15000, 11000]
namaProduk = ["Sunco", "So Klin", "Sun Light", "Mie Telor"]
totalBelanja = 0
counter = 0
index = 0
produkDipilih = {}

print("SELAMAT DATANG DI TOKO MAKMUR JAYA")
print("DAFTAR PRODUK HARI INI :")

for np in namaProduk:
    counter += 1
    print(f"{counter}. {np} - Rp. {hargaProduk[counter-1]}")
    index += 1

print("\n5. Selesai belanja")
print("6. Tidak jadi belanja")
print("7. Hapus produk yang dipilih")
print("8. Hapus semua produk")

while True:
    pilihan = int(input("Mau belanja apa hari ini (1/2/3/4/5/6/7/8)? "))

    if pilihan in [1, 2, 3, 4]:  
        idx = pilihan - 1
        nama, harga = namaProduk[idx], hargaProduk[idx]

        produkDipilih[nama] = produkDipilih.get(nama, {'harga': harga, 'jumlah': 0})
        produkDipilih[nama]['jumlah'] += 1
        totalBelanja += harga

    elif pilihan == 5:  # Selesai belanja
        if produkDipilih:
            print("------------------------------------------------")
            print("DETAIL BELANJA")
            for i, (nama, data) in enumerate(produkDipilih.items(), start=1):
                print(f"{i}. {nama} ×{data['jumlah']} | Rp. {data['jumlah'] * data['harga']}")
            print("------------------------------------------------")
            print(f"Total Belanja anda adalah Rp. {totalBelanja}")
            print("\nTERIMA KASIH SUDAH BERBELANJA")
        else:
            print("Anda belum memilih produk.")
            continue
        break

    elif pilihan == 6:  # Tidak jadi belanja
        print("------------------------------------------------")
        print("Anda tidak jadi berbelanja")
        break

    elif pilihan == 7:  # Hapus produk tertentu
        if not produkDipilih:
            print("Belum ada produk yang dipilih.")
        else:
            print("Produk yang dipilih:")
            listProduk = list(produkDipilih.keys())
            for i, nama in enumerate(listProduk, start=1):
                print(f"{i}. {nama} ×{produkDipilih[nama]['jumlah']} - Rp. {produkDipilih[nama]['jumlah'] * produkDipilih[nama]['harga']}")

            hapus = int(input("Masukkan nomor produk yang ingin dihapus: ")) - 1
            if 0 <= hapus < len(listProduk):
                namaProdukHapus = listProduk[hapus]
                jumlahTersedia = produkDipilih[namaProdukHapus]['jumlah']
                jumlahHapus = int(input(f"Masukkan jumlah yang ingin dihapus (maks {jumlahTersedia}): "))

                if 0 < jumlahHapus <= jumlahTersedia:
                    totalBelanja -= jumlahHapus * produkDipilih[namaProdukHapus]['harga']
                    produkDipilih[namaProdukHapus]['jumlah'] -= jumlahHapus
                    if produkDipilih[namaProdukHapus]['jumlah'] == 0:
                        del produkDipilih[namaProdukHapus]
                    print(f"✔ {jumlahHapus} {namaProdukHapus} telah dihapus.")
                else:
                    print("Jumlah tidak valid.")
            else:
                print("Nomor tidak valid.")

    elif pilihan == 8:  # Hapus semua produk
        if produkDipilih:
            produkDipilih.clear()
            totalBelanja = 0
            print("✔ Semua produk telah dihapus dari keranjang.")
        else:
            print("Keranjang belanja sudah kosong.")

    else:
        print("Mohon maaf, pilihan tidak tersedia")