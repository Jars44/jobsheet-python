hargaProduk = [32000,13000,15000, 11000]
namaProduk = ["Sunco", "So Klin", "Sun Light", "Mie Telor"]
counter = 0
index = 0
totalBelanja = 0
produkDipilih = []

print("SELAMAT DATANG DI TOKO MAKMUR JAYA")
print("DAFTAR PRODUK HARI INI :")

for np in namaProduk:
    counter += 1
    print(f"{counter}, {np} - Rp. {hargaProduk[counter-1]} ")
    index += 1

print("5. Selesai belanja")
print("6. Gak jadi belanja deh")
print("7. Hapus produk yang dipilih")
print("8. Hapus semua produk")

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
        if produkDipilih:
            print("------------------------------------------------")
            print("Detail Belanja Anda:")

            belanja_summary = {}  # Simpan jumlah & subtotal tiap produk
            
            for nama, harga in produkDipilih:
                belanja_summary[nama] = belanja_summary.get(nama, 0) + harga

            for i, (nama, subtotal) in enumerate(belanja_summary.items()):
                jumlah = subtotal // hargaProduk[namaProduk.index(nama)]
                print(f"{i+1}. {nama} x{jumlah} | Rp. {subtotal}")

            print("------------------------------------------------")
            print(f"Total Belanja anda adalah Rp. {totalBelanja}\n")
            print("TERIMA KASIH SUDAH BERBELANJA")                                                                                            
            break
        else:
            print("Anda belum memilih produk.")
            continue

    elif pilihan == 6:
        print("------------------------------------------------")
        print("Anda tidak jadi berberlanja")
        break

    elif pilihan == 7:  # Hapus produk tertentu
        if not produkDipilih:
            print("Belum ada produk yang dipilih.")
        else:
            print("Produk yang dipilih (x jumlah):")

            belanja_summary = {}
            for nama, harga in produkDipilih:
                belanja_summary[nama] = belanja_summary.get(nama, 0) + harga

            for i, (nama, subtotal) in enumerate(belanja_summary.items()):
                jumlah = subtotal // hargaProduk[namaProduk.index(nama)]
                print(f"{i+1}. {nama} x{jumlah} | Rp. {subtotal}")

            choice = input("Masukkan nomor produk yang ingin dihapus (pisahkan dengan koma untuk beberapa produk): ")
            choices = [int(c.strip()) - 1 for c in choice.split(',')]
            confirm = input("Apakah Anda ingin menghapus semua produk yang dipilih? (ya/tidak): ").strip().lower()
            while confirm not in ['ya', 'tidak']:
                confirm = input("Input tidak valid. Apakah Anda ingin menghapus semua produk yang dipilih? (ya/tidak): ").strip().lower()

            if confirm == 'ya':
                for choice in choices:
                    if 0 <= choice < len(produkDipilih):
                        totalBelanja -= produkDipilih[choice][1]
                        del produkDipilih[choice]
                print("Produk berhasil dihapus.")
            else:
                print("Penghapusan dibatalkan.")

    elif pilihan == 8:  # Hapus semua produk
        if produkDipilih:
            produkDipilih.clear()
            totalBelanja = 0
            print("✔ Semua produk telah dihapus dari keranjang.")
        else:
            print("Keranjang belanja sudah kosong.")

    else:
        print("Mohon maaf pilihan tidak tersedia")
