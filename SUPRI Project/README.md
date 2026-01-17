# SUPRI - Sistem Unit Pelayan Resto Interaktif 

**SUPRI** adalah sistem manajemen pesanan kantin sederhana berbasis **Telegram Bot** yang dilengkapi dengan fitur notifikasi suara (**Text-to-Speech**). Proyek ini dirancang untuk membantu operasional UMKM "Solo Fighter" agar dapat menerima pesanan tanpa harus terus-menerus melihat layar HP.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Telegram](https://img.shields.io/badge/Telegram-Bot-blue)
![Ubuntu](https://img.shields.io/badge/OS-Ubuntu_Linux-orange)

## Fitur Utama

1.  **Pemesanan via Chatbot:** Pelanggan memilih menu melalui tombol interaktif Telegram (Inline Keyboard).
2.  **Voice Notification (TTS):** Setiap pesanan masuk akan otomatis "dibacakan" oleh server/laptop di dapur menggunakan Google Text-to-Speech.
3.  **Kitchen Display System (CLI):** Tampilan terminal sederhana untuk monitoring pesanan masuk.
4.  **Fitur Gacha:** Rekomendasi menu acak untuk pelanggan yang bingung memilih.
5.  **Tanpa Layar:** Memungkinkan juru masak bekerja secara *hands-free* dan *eyes-free*.

## Teknologi yang Digunakan

* **Python 3.x**
* **python-telegram-bot** (Interface Bot API)
* **gTTS** (Google Text-to-Speech Engine)
* **mpg123** (Audio Player CLI untuk Linux)

## Cara Instalasi & Menjalankan

### Prasyarat
Pastikan Anda menggunakan OS Linux (Ubuntu/Debian) untuk fitur audio player `mpg123`.

1. **Clone Repository**
   ```bash
   git clone [https://github.com/USERNAME_ANDA/SUPRI.git](https://github.com/USERNAME_ANDA/SUPRI.git)
   cd SUPRI

### 1. Sisi Pelanggan (Telegram)
1.  Buka aplikasi Telegram dan cari nama bot Anda.
2.  Klik tombol **Start** atau ketik `/start`.
3.  Menu makanan akan muncul beserta harganya.
4.  Klik tombol menu yang diinginkan untuk memasukkannya ke keranjang.
5.  Jika bingung, klik tombol ** Gacha Menu** untuk dipilihkan secara acak.
6.  Klik ** Lihat Keranjang** untuk meninjau pesanan.
7.  Tekan ** KIRIM PESANAN SEKARANG** untuk checkout.

### 2. Sisi Admin (Server/Dapur)
1.  Pastikan skrip `main.py` sedang berjalan di terminal.
2.  Saat pelanggan menekan tombol checkout, terminal akan menampilkan detail pesanan dengan teks besar.
3.  **Speaker akan otomatis berbunyi** membacakan pesanan (Contoh: *"Pesanan baru dari Budi. 2 buah Nasi Goreng, 1 buah Es Teh"*).
4.  Juru masak dapat langsung menyiapkan pesanan tanpa perlu menyentuh komputer.