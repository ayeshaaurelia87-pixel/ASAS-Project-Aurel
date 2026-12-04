## IDENTITAS
Nama: Aurelia Ayesha Azzahratunnisa

Absen: 06

Kelas: X-PPLG

# PERPUSTAKAAN MINI

## 1. Deskripsi Aplikasi

Perpustakaan Mini adalah aplikasi sederhana berbasis console/terminal yang dibuat menggunakan bahasa pemrograman Python. Aplikasi ini bertujuan untuk membantu mengelola data buku serta proses peminjaman dan pengembalian buku di perpustakaan.

Aplikasi ini memiliki fitur login agar pengguna dapat masuk sebelum menggunakan menu utama. Setelah login berhasil, pengguna dapat mengelola data buku, mencari buku, melakukan peminjaman, dan pengembalian buku.

**Fitur Aplikasi:**
1. Login pengguna.
![Gambar](login.png)
2. Menambahkan data buku.
![Gambar](Output1.png)
3. Menampilkan dan mencari data buku.
![Gambar](OutPut2.png)
4. Mengubah data buku.
![Gambar](OutPut3.png)
5. Menghapus data buku.
![Gambar](OutPut4.png)
6. Melakukan peminjaman buku.
![Gambar](OutPut5.png)
7. Melakukan pengembalian buku.
![Gambar](OutPut6.png)
8. Menghitung denda keterlambatan.
![Gambar](Denda.png)
10. Keluar dari aplikasi.
![Gambar](OutPut7.png)

## 2. Use Case Diagram

Use Case Diagram menggambarkan hubungan antara pengguna (admin) dengan fitur-fitur yang tersedia dalam aplikasi Perpustakaan Mini.

**Aktor:** Admin / Pengguna

**Use Case:**
1. Login
2. Melihat daftar buku
3. Menambahkan data buku
4. Menampilkan data buku
5. Mencari buku
6. Mengubah data buku
7. Menghapus data buku
8. Meminjam buku
9. Mengembalikan buku
10. Menghitung denda
11. Logout

**Gambar Use Case Diagram:**

![Use Case Diagram](UseCase.png)

## 3. Rancangan UI (Mockup)

Rancangan UI merupakan gambaran tampilan aplikasi sebelum dijalankan. Mockup aplikasi Perpustakaan Mini terdiri dari beberapa tampilan berikut:

1. **Halaman Utama (Menu)**  
   Menampilkan pilihan menu untuk mengelola data buku dan peminjaman.

2. **Halaman Tambah Data Buku**  
   Digunakan untuk memasukkan judul dan nama penulis buku baru.

3. **Halaman Ubah Data Buku**  
   Digunakan untuk mengubah judul atau nama penulis buku.

4. **Halaman Hapus Data Buku**  
   Digunakan untuk menghapus data buku yang sudah tidak diperlukan.

5. **Halaman Peminjaman dan Pengembalian**  
   Digunakan untuk mencatat peminjaman, pengembalian, serta denda keterlambatan buku.

**Gambar Rancangan UI:**

![Mockup UI](UC1.png)
![Mockup UI](UC2.png)
![Mockup UI](UC3.png)
![Mockup UI](UC4.png)
![Mockup UI](UC5.png)


## 4. Cara Menjalankan Aplikasi

Berikut langkah-langkah untuk menjalankan aplikasi Perpustakaan Mini:

1. Pastikan komputer atau laptop sudah memiliki Python.
2. Buka aplikasi Visual Studio Code.
3. Buka folder tempat menyimpan program.
4. Buat atau buka file Python dengan nama `perpustakaan.py`.
5. Masukkan kode program ke dalam file tersebut.
6. Buka terminal pada Visual Studio Code.
7. Jalankan perintah berikut:

```bash
python perpustakaan.py
```

8. Tekan Enter untuk menjalankan aplikasi.
9. Setelah program berjalan, halaman login akan muncul.

**Data Login:**
- Nama: `alya`
- Sandi: `12345`

Masukkan nama dan sandi dengan benar agar dapat masuk ke menu utama.

## 5. Cara Menggunakan Setiap Fitur

### A. Login
Pengguna harus memasukkan nama dan sandi yang sudah ditentukan. Jika benar, pengguna akan berhasil masuk. Jika salah, pengguna dapat mencoba kembali hingga tiga kali.

### B. Tambah Data Buku
1. Pilih menu nomor 1.
2. Masukkan judul buku.
3. Masukkan nama penulis.
4. Data buku akan tersimpan dan status otomatis menjadi Tersedia.

### C. Tampilkan Data Buku
1. Pilih menu nomor 2.
2. Sistem akan menampilkan seluruh daftar buku.
3. Pengguna dapat mencari buku dengan mengetik judul buku.
4. Jika buku ditemukan, sistem akan menampilkan informasi buku dan statusnya.

### D. Ubah Data Buku
1. Pilih menu nomor 3.
2. Pilih nomor buku yang ingin diubah.
3. Masukkan judul baru dan nama penulis baru.
4. Data buku akan diperbarui.

### E. Hapus Data Buku
1. Pilih menu nomor 4.
2. Pilih nomor buku yang ingin dihapus.
3. Jika buku masih berstatus Dipinjam, buku tidak dapat dihapus.
4. Jika buku berstatus Tersedia, data buku berhasil dihapus.

### F. Peminjaman Buku
1. Pilih menu nomor 5.
2. Pilih nomor buku yang ingin dipinjam.
3. Masukkan nama peminjam.
4. Masukkan tanggal batas pengembalian.
5. Status buku akan berubah menjadi Dipinjam.

Buku yang sedang dipinjam tidak dapat dipinjam kembali.

### G. Pengembalian Buku
1. Pilih menu nomor 6.
2. Pilih buku yang ingin dikembalikan.
3. Masukkan jumlah hari keterlambatan.
4. Jika terlambat, sistem akan menghitung denda sebesar Rp2.000 per hari.
5. Setelah berhasil dikembalikan, status buku berubah menjadi Tersedia.

### H. Keluar dari Aplikasi
1. Pilih menu nomor 7.
2. Masukkan pilihan Ya untuk keluar.
3. Sistem akan menampilkan pesan terima kasih dan program selesai.

## 6. Kesimpulan

Aplikasi Perpustakaan Mini dibuat untuk mempermudah pengelolaan data buku dan proses peminjaman serta pengembalian buku. Dengan adanya aplikasi ini, pengguna dapat menambahkan, menampilkan, mengubah, menghapus, mencari, dan mengelola status buku dengan lebih mudah.
