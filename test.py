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
    print(f"{counter}. {np} - Rp. {hargaProduk[counter - 1]}")
    index += 1

print("\n5. Selesai belanja")
print("6. Tidak jadi belanja")
print("7. Hapus produk yang dipilih")
print("8. Hapus semua produk")

while True:
    pilihan = int(input("Mau belanja apa hari ini (1/2/3/4/5/6/7/8)? "))

    if pilihan == 1:  # Pilihan 1
        totalBelanja += hargaProduk[0]
        produkDipilih["Sunco"] = produkDipilih.get("Sunco", {'harga': hargaProduk[0], 'jumlah': 0})
        produkDipilih["Sunco"]['jumlah'] += 1

    elif pilihan == 2:  # Pilihan 2
        totalBelanja += hargaProduk[1]
        produkDipilih["So Klin"] = produkDipilih.get("So Klin", {'harga': hargaProduk[1], 'jumlah': 0})
        produkDipilih["So Klin"]['jumlah'] += 1

    elif pilihan == 3:  # Pilihan 3
        totalBelanja += hargaProduk[2]
        produkDipilih["Sun Light"] = produkDipilih.get("Sun Light", {'harga': hargaProduk[2], 'jumlah': 0})
        produkDipilih["Sun Light"]['jumlah'] += 1

    elif pilihan == 4:  # Pilihan 4
        totalBelanja += hargaProduk[3]
        produkDipilih["Mie Telor"] = produkDipilih.get("Mie Telor", {'harga': hargaProduk[3], 'jumlah': 0})
        produkDipilih["Mie Telor"]['jumlah'] += 1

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
            for i, (nama, data) in enumerate(produkDipilih.items(), start=1):
                print(f"{i}. {nama} ×{data['jumlah']} - Rp. {data['jumlah'] * data['harga']}")

            hapus = int(input("Masukkan nomor produk yang ingin dihapus: ")) - 1
            if 0 <= hapus < len(produkDipilih):
                namaProdukHapus = list(produkDipilih.keys())[hapus]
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
        print("Pilihan tidak valid.")