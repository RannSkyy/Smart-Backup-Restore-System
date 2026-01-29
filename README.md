# Smart Backup & Restore System (GUI)

Smart Backup & Restore System adalah aplikasi Python berbasis GUI yang melakukan backup dan restore file secara cerdas dengan hanya menyimpan file yang berubah
menggunakan metode hash, sehingga lebih efisien, aman, dan mudah digunakan.

## 🚀 Fitur Utama
- 📁 Backup folder otomatis
- 🧠 Smart backup (hanya file yang berubah)
- 🔐 Validasi integritas file dengan SHA-256 hash
- ♻️ Restore file dari backup terakhir
- 🪟 Antarmuka GUI (tidak menggunakan terminal)
- 📄 Metadata backup tersimpan otomatis (JSON)
- ❌ Tanpa library eksternal

## 🧠 Cara Kerja Singkat
1. Pengguna memilih folder melalui GUI  
2. Sistem menghitung hash setiap file  
3. File yang baru atau berubah akan dibackup  
4. Informasi backup disimpan dalam metadata  
5. Restore mengambil file dari backup versi terakhir

## ♻️ Fungsi Restore
Fitur restore digunakan untuk mengembalikan file dari hasil backup terakhir ke folder `restore_output`, tanpa menimpa file asli, 
sehingga aman untuk pengecekan sebelum digunakan kembali.

## 💡 Kegunaan
- Mencegah kehilangan data
- Backup dokumen dan source code
- Menghemat ruang penyimpanan
- Cocok untuk pemula maupun project portofolio GitHub

## 🛠️ Teknologi
- Python
- Tkinter (GUI)
- SHA-256 Hash
- JSON Metadata

## 📌 Catatan
Semua folder backup dan file metadata dibuat otomatis oleh sistem, pengguna hanya perlu menjalankan satu file Python.
