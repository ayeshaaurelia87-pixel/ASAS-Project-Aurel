# PERPUSTAKAAN MINI - Versi Dasar

print("Mulai")
print("=========================")
print("  PERPUSTAKAAN MINI")
print("=========================")

# --- LOGIN ---
nama_benar = "alya"
sandi_benar = "12345"
login_berhasil = False

for i in range(3):
    nama = input("Masukkan Nama : ")
    sandi = input("Masukkan Sandi: ")
    if nama == nama_benar and sandi == sandi_benar:
        print("Login Berhasil!")
        print("Selamat datang,", nama)
        login_berhasil = True
        break
    else:
        print("Nama / Sandi Salah! Coba lagi.")

if login_berhasil == True:
    judul_buku = ["Matematika", "Pathway to English", "Kompeten Berbahasa Indonesia", "Biologi"]
    penulis_buku = ["Imam Santoso", "Bahasa Inggris", "Bahasa Indonesia", "Biologi"]
    status_buku = ["Tersedia", "Tersedia", "Tersedia", "Tersedia"]

    pinjam_judul = []
    pinjam_nama = []
    pinjam_batas = []

    # INI YANG BIKIN SAMA KAYAK PUNYA TEMEN KAMU
    # Daftar buku langsung muncul abis login, gak nunggu ketik 2
    print("\n--- Daftar Data Buku ---")
    for i in range(len(judul_buku)):
        print(i + 1, ".", judul_buku[i], "-", penulis_buku[i], "|", status_buku[i])

    keluar = False
    while keluar == False:
        print("")
        print("=========================")
        print(" MENU UTAMA")
        print("=========================")
        print("1. Tambah Data Buku")
        print("2. Tampilkan Data Buku")
        print("3. Ubah Data Buku")
        print("4. Hapus Data Buku")
        print("5. Peminjaman Buku")
        print("6. Pengembalian Buku")
        print("7. Keluar")
        pilihan = input("Input Pilihan Menu (1-7): ")

        if pilihan == "1":
            print("\n--- Tambah Data Buku ---")
            judul_baru = input("Judul Buku : ")
            penulis_baru = input("Penulis    : ")
            judul_buku.append(judul_baru)
            penulis_buku.append(penulis_baru)
            status_buku.append("Tersedia")
            print("Simpan Data -> Buku berhasil ditambahkan!")

        elif pilihan == "2":
            print("\n--- Tampilkan Data Buku ---")
            for i in range(len(judul_buku)):
                print(i + 1, ".", judul_buku[i], "-", penulis_buku[i], "|", status_buku[i])
            print("Tampilkan Daftar Baru")
            cari = input("\nCari buku (ketik judul / Enter untuk lewati): ")
            if cari != "":
                ketemu = False
                for i in range(len(judul_buku)):
                    if cari.lower() in judul_buku[i].lower():
                        print("Ditemukan:", judul_buku[i], "|", status_buku[i])
                        ketemu = True
                if ketemu == False:
                    print("Buku tidak ditemukan.")

        elif pilihan == "3":
            print("\n--- Ubah Data Buku ---")
            for i in range(len(judul_buku)):
                print(i + 1, ".", judul_buku[i], "-", penulis_buku[i])
            nomor = input("Nomor buku yang diubah: ")
            if nomor.isdigit():
                nomor = int(nomor)
                if nomor >= 1 and nomor <= len(judul_buku):
                    judul_baru = input("Judul baru: ")
                    penulis_baru = input("Penulis baru: ")
                    if judul_baru != "":
                        judul_buku[nomor - 1] = judul_baru
                    if penulis_baru != "":
                        penulis_buku[nomor - 1] = penulis_baru
                    print("Update Data -> Berhasil diubah!")
                else:
                    print("Nomor tidak ada!")
            else:
                print("Harus angka!")

        elif pilihan == "4":
            print("\n--- Hapus Data Buku ---")
            for i in range(len(judul_buku)):
                print(i + 1, ".", judul_buku[i], "|", status_buku[i])
            nomor = input("Nomor buku yang dihapus: ")
            if nomor.isdigit():
                nomor = int(nomor)
                if nomor >= 1 and nomor <= len(judul_buku):
                    if status_buku[nomor - 1] == "Dipinjam":
                        print("GAGAL! Buku sedang Dipinjam.")
                    else:
                        del judul_buku[nomor - 1]
                        del penulis_buku[nomor - 1]
                        del status_buku[nomor - 1]
                        print("Buku berhasil dihapus!")
                else:
                    print("Nomor tidak ada!")
            else:
                print("Harus angka!")

        elif pilihan == "5":
            print("\n--- Peminjaman Buku ---")
            for i in range(len(judul_buku)):
                print(i + 1, ".", judul_buku[i], "|", status_buku[i])
            nomor = input("Nomor buku yang dipinjam: ")
            if nomor.isdigit():
                nomor = int(nomor)
                if nomor >= 1 and nomor <= len(judul_buku):
                    if status_buku[nomor - 1] == "Dipinjam":
                        print("Buku sedang dipinjam orang lain!")
                    else:
                        nama_peminjam = input("Nama Peminjam: ")
                        batas = input("Pinjam sampai tanggal berapa? (misal 10-12-2026): ")
                        status_buku[nomor - 1] = "Dipinjam"
                        pinjam_judul.append(judul_buku[nomor - 1])
                        pinjam_nama.append(nama_peminjam)
                        pinjam_batas.append(batas)
                        print("Ubah Status Menjadi Dipinjam")
                        print("Berhasil! Harus kembali paling lambat:", batas)
                else:
                    print("Nomor tidak ada!")
            else:
                print("Harus angka!")

        elif pilihan == "6":
            print("\n--- Pengembalian Buku ---")
            if len(pinjam_judul) == 0:
                print("Tidak ada buku yang sedang dipinjam.")
            else:
                for i in range(len(pinjam_judul)):
                    print(i + 1, ".", pinjam_judul[i], "-", pinjam_nama[i], "| Batas:", pinjam_batas[i])
                nomor = input("Nomor buku yang dikembalikan: ")
                if nomor.isdigit():
                    nomor = int(nomor)
                    if nomor >= 1 and nomor <= len(pinjam_judul):
                        telat = input("Telat berapa hari? (0 kalau tepat waktu): ")
                        if telat.isdigit():
                            telat = int(telat)
                            if telat > 0:
                                denda = telat * 2000
                                print("Telat", telat, "hari! Dapat Denda: Rp", denda)
                            else:
                                print("Tepat waktu. Tidak ada denda.")
                            judul_kembali = pinjam_judul[nomor - 1]
                            for i in range(len(judul_buku)):
                                if judul_buku[i] == judul_kembali:
                                    status_buku[i] = "Tersedia"
                            del pinjam_judul[nomor - 1]
                            del pinjam_nama[nomor - 1]
                            del pinjam_batas[nomor - 1]
                            print("Ubah Status Menjadi Tersedia -> Berhasil dikembalikan!")
                        else:
                            print("Harus angka!")
                    else:
                        print("Nomor tidak ada!")
                else:
                    print("Harus angka!")

        elif pilihan == "7":
            tanya = input("Keluar? (Ya / Tidak): ")
            if tanya == "Ya" or tanya == "ya":
                print("Logout -> Terima kasih, sampai jumpa!")
                print("Selesai")
                keluar = True
            else:
                print("Kembali ke Menu Utama...")

        else:
            print("Pilihan tidak ada! Pilih 1-7.")

print("Selesai")