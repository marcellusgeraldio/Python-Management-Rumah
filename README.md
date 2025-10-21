# 🏠 Real Estate Data Viewer 

<img width="1917" height="1022" alt="image" src="https://github.com/user-attachments/assets/6ac441b0-f8f4-4bf8-82f2-9e98b591b06e" />


## 📖 Deskripsi Proyek

**Real Estate Data Viewer** adalah aplikasi Python berbasis GUI yang dirancang untuk menampilkan, mencari, mengurutkan, dan mengekspor data dari file **CSV** secara interaktif.
Aplikasi ini merupakan pengembangan dari versi C yang berbasis CLI (Command Line Interface), kini diubah menjadi versi **lebih modern dan user-friendly** menggunakan **Tkinter**.

Aplikasi ini ideal digunakan untuk memvisualisasikan data perumahan seperti:

* Lokasi dan kota,
* Harga rumah,
* Jumlah kamar & kamar mandi,
* Kapasitas parkir,
* Tipe properti dan status perabotan.

---

## ✨ Fitur Utama

| Fitur                     | Deskripsi                                                                              |
| ------------------------- | -------------------------------------------------------------------------------------- |
| 📂 **Load Data CSV**      | Membuka file CSV dengan mudah melalui tombol *Open File*.                              |
| 🔍 **Pencarian Cepat**    | Memilih kolom pencarian dan mengetikkan kata kunci untuk mencari data secara langsung. |
| 🔄 **Sorting Interaktif** | Mengurutkan kolom hanya dengan klik header tabel (naik/turun otomatis).                |
| 💾 **Ekspor Data**        | Menyimpan hasil data yang sudah difilter atau diurutkan ke file CSV baru.              |
| 🪟 **Tampilan Modern**    | Menggunakan *Treeview Table* yang clean dan responsif.                                 |
| ⚙️ **Cross-Platform**     | Berjalan di Windows, macOS, dan Linux tanpa perlu instalasi tambahan selain Python.    |

---

## 🧱 Struktur Data CSV

Pastikan file `file.csv` memiliki format sebagai berikut (dengan delimiter `;`):

```
Location;City;Price;Rooms;Bathrooms;CarParks;Type;Furnish
Mont-Kiara;Kuala-Lumpur;1000000;2;2;0;Built-up;Partly
Cheras;Kuala-Lumpur;310000;3;2;0;Built-up;Partly
```

---

## ⚙️ Cara Menjalankan

### 1️⃣ Persyaratan

Pastikan kamu sudah menginstal **Python 3.8+**.
Untuk menjalankan GUI, tidak perlu library tambahan selain bawaan Python (`tkinter` dan `csv`).

### 2️⃣ Jalankan Program

Simpan file Python sebagai `real_estate_viewer.py`, lalu jalankan:

```bash
python real_estate_viewer.py
```

### 3️⃣ Gunakan Fitur

1. Tekan **📂 Open CSV** untuk memuat file `file.csv`.
2. Pilih kolom & ketik kata kunci di bagian pencarian.
3. Klik header tabel untuk **mengurutkan data** naik/turun.
4. Tekan **💾 Export Data** untuk menyimpan hasil data ke file baru.

---

## 🧠 Struktur Kode Utama

| Fungsi           | Deskripsi                                                |
| ---------------- | -------------------------------------------------------- |
| `open_file()`    | Membaca file CSV dan menampilkan datanya ke tabel.       |
| `update_table()` | Memperbarui isi tabel berdasarkan data yang ditampilkan. |
| `search_data()`  | Melakukan pencarian berdasarkan kolom dan keyword.       |
| `sort_column()`  | Mengurutkan kolom sesuai klik pengguna.                  |
| `export_data()`  | Menyimpan hasil data ke file CSV baru.                   |

---

## 🌈 Rencana Pengembangan (Versi Lanjutan)

Beberapa ide untuk memperkaya aplikasi:

* 🌙 **Dark Mode Toggle**
* 📊 **Grafik Statistik Harga per Kota (Matplotlib)**
* ⚡ **Filter Range Harga (Slider Interaktif)**
* 🧭 **Auto Load File Terakhir**
* 💬 **Tooltip & Status Bar untuk info cepat**

---

## 👨‍💻 Teknologi yang Digunakan

| Komponen        | Deskripsi                          |
| --------------- | ---------------------------------- |
| **Python 3**    | Bahasa utama                       |
| **Tkinter**     | GUI Framework                      |
| **CSV Module**  | Untuk membaca dan menulis file CSV |
| **ttk.Style()** | Untuk mempercantik tampilan tabel  |

---

---

Kamu mau aku tambahkan **bagian dokumentasi screenshot + flowchart UI** juga biar README-nya bisa kamu pakai buat laporan proyek (bukan cuma GitHub)?
