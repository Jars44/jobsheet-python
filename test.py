hargaProduk = [32000, 13000, 15000, 11000]
namaProduk = ["Sunco", "So Klin", "Sun Light", "Mie Telor"]
counter = 0
index = 0
totalBelanja = 0
selectedProducts = []

print("SELAMAT DATANG DI TOKO MAKMUR JAYA")
print("DAFTAR PRODUK HARI INI :")

for np in namaProduk:
    counter += 1
    print(f"{counter}. {np} | Rp. {hargaProduk[counter-1]} ")

    index += 1

print("5. Selesai belanja")
print("6. Gak jadi belanja deh")
print("7. Hapus produk yang dipilih")
print("8. Hapus semua produk")

while True:
    pilihan = int(input("Mau belanja apa hari ini (1/2/3/4/5/6/7/8)? "))

    if pilihan == 1:
        totalBelanja += hargaProduk[0]
        selectedProducts.append((namaProduk[0], hargaProduk[0]))

    elif pilihan == 2:
        totalBelanja += hargaProduk[1]
        selectedProducts.append((namaProduk[1], hargaProduk[1]))

    elif pilihan == 3:
        totalBelanja += hargaProduk[2]
        selectedProducts.append((namaProduk[2], hargaProduk[2]))

    elif pilihan == 4:
        totalBelanja += hargaProduk[3]
        selectedProducts.append((namaProduk[3], hargaProduk[3]))

    elif pilihan == 5:  # Selesai belanja
        print("------------------------------------------------")
        print("Detail Belanja Anda:")
        belanja_summary = {}  # Simpan jumlah & subtotal tiap produk

        for nama, harga in selectedProducts:
            belanja_summary[nama] = belanja_summary.get(nama, 0) + harga

        for nama, subtotal in belanja_summary.items():
            jumlah = subtotal // hargaProduk[namaProduk.index(nama)]  # Hitung jumlah barang
            print(f"{i}. {nama} x{jumlah} | Rp. {subtotal}")


        print("------------------------------------------------")
        print(f"Total Belanja anda adalah Rp. {totalBelanja}\n")
        print("TERIMA KASIH SUDAH BERBELANJA")                                                                                            
        break

    elif pilihan == 6:
        print("------------------------------------------------")
        print("Anda tidak jadi berbelanja")
        break

    elif pilihan == 7:  # Hapus produk yang dipilih
        if not selectedProducts:
            print("Belum ada produk yang dipilih.")
        else:
            print("Produk yang dipilih:")
            for i in range(len(selectedProducts)):
                product = selectedProducts[i]
                print(f"{i+1}. {product[0]} - Rp. {product[1]}")
            choice = int(input("Masukkan nomor produk yang ingin dihapus: ")) - 1

            if 0 <= choice < len(selectedProducts):
                totalBelanja -= selectedProducts[choice][1]
                del selectedProducts[choice]
                print("Produk berhasil dihapus.")
                if not selectedProducts:  # Jika tidak ada produk tersisa
                    print("Keranjang belanja sudah kosong.")
            else:
                print("Nomor tidak valid.")

    elif pilihan == 8:  # Hapus semua produk
        if selectedProducts:
            selectedProducts.clear()
            totalBelanja = 0
            print("✔ Semua produk telah dihapus dari keranjang.")
        else:
            print("Keranjang belanja sudah kosong.")

    else:
        print("Mohon maaf pilihan tidak tersedia")
