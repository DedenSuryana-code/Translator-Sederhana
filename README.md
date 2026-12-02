# Penerjemah Teks Offline dengan Python

Program penerjemah bahasa berbasih Python yang berjalan sepenuhnya secara **offline** menggunakan library `argostranslate`. Dirancang agar bebas dari batasan *rate-limit* API, tidak membutuhkan kuota internet setelah instalasi awal, dan menjaga privasi teks.

## Fitur Utama
* **100% Offline:** Tidak memerlukan koneksi internet saat menerjemahkan.
* **Bebas Blokir IP:** Tidak bergantung pada server API publik seperti Google Translate.
* **Instalasi Paket Otomatis:** Mengecek dan mengunduh model bahasa secara otomatis pada penggunaan pertama.

## Persyaratan & Instalasi

1. Pastikan **Python 3.8+** sudah terpasang di komputer Anda.
2. Instal library `argostranslate` melalui terminal atau Command Prompt:
    ```bash
    pip install argostranslate
    ```

## Cara Menjalankan Program
```bash 
python translator.py
```

## Cara Kerja Program

Program ini dibagi menjadi dua fungsi utama agar berjalan otomatis:

### 1. Fungsi `setup_bahasa(dari_kode, ke_kode)`
Berfungsi untuk mengunduh dan memasang paket bahasa ke komputer Anda (hanya berjalan satu kali di awal):
* `update_package_index()`: Mengambil daftar paket bahasa terbaru dari server Argos Translate.
* `filter(...)`: Mencari paket yang cocok sesuai bahasa asal (`id`) dan bahasa tujuan (`en`).
* `install_from_path(...)`: Mengunduh file model bahasa lalu memasangnya secara permanen di penyimpanan lokal.

### 2. Fungsi `terjemahan_offline()`
Berfungsi sebagai program utama untuk menerima input dan menerjemahkan teks:
* `get_translation_from_codes(...)`: Mengecek apakah paket bahasa sudah terpasang di komputer. Jika belum, program otomatis memanggil fungsi `setup_bahasa`.
* `while True`: Membuat program terus berjalan berulang-ulang sampai Anda mengetik kata `keluar`.
* `translate(...)`: Menerjemahkan kalimat menggunakan model AI lokal di komputer tanpa mengirim data ke internet.

## Catatan Penting
* **Koneksi Internet:** Hanya dibutuhkan **saat pertama kali** program dijalankan untuk mengunduh model bahasa (ukuran sekitar 100 MB). Setelah itu, internet bisa dimatikan sepenuhnya.
* **Pengembangan:** Jika ingin mengubah arah bahasa (misalnya Inggris ke Indonesia), cukup tukar nilai variabel `dari_bahasa = "en"` dan `ke_bahasa = "id"`.
