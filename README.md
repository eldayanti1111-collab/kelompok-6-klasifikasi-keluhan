
# Klasifikasi Keluhan Fasilitas Umum / Ruang Bersama
## Dokumentasi Proyek — Sprint 1 dan Sprint 2

Proyek ini merupakan sistem klasifikasi keluhan fasilitas umum atau ruang bersama menggunakan kecerdasan buatan (AI). Sistem membantu menganalisis laporan pengguna berdasarkan jenis fasilitas, lokasi, tingkat urgensi, dan indikasi keselamatan.

## 1. Clone Repositori

```bash
git clone <url-repositori-tim>
cd "Kelompok 6-klasifikasi-Keluhan"
```

## 2. Aktivasi Virtual Environment dan Instalasi Dependensi

Buat virtual environment:

```bash
python -m venv .venv
```

Aktifkan virtual environment pada Windows PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

Instal seluruh library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

## 3. Konfigurasi Environment (.env)

Salin file `.env.example` menjadi `.env`, kemudian isi `GEMINI_API_KEY` menggunakan API Key milik masing-masing anggota.

```bash
copy .env.example .env
```

Contoh format isi file `.env`:

```env
GEMINI_API_KEY=masukkan_api_key_anda
```

**Catatan Keamanan:**
- Jangan membagikan API Key kepada orang lain.
- Jangan mengunggah file `.env` ke GitHub.
- File `.env.example` boleh diunggah ke GitHub sebagai template.

## 4. Menjalankan Modul Inti (Sprint 1)

Modul `core.py` merupakan bagian inti sistem yang bertugas menganalisis keluhan menggunakan AI.

Jalankan perintah:

```bash
python core.py
```

Masukkan teks keluhan ketika diminta oleh program. Sistem akan memberikan hasil analisis berupa:

- Jenis Fasilitas
- Lokasi
- Tingkat Urgensi
- Indikasi Keselamatan

## 5. Menjalankan Antarmuka Web (Sprint 2)

Pada Sprint 2, sistem dikembangkan menggunakan Streamlit agar pengguna dapat menjalankan analisis keluhan melalui browser tanpa harus membuka terminal.

Jalankan aplikasi dengan perintah:

```bash
streamlit run app.py
```

Setelah berhasil dijalankan, buka browser dan akses alamat:

```text
http://localhost:8501
```

## 6. Fitur Aplikasi Sprint 2

Antarmuka aplikasi menyediakan beberapa fitur:

1. Formulir untuk memasukkan keluhan fasilitas umum.
2. Tombol contoh keluhan untuk membantu pengguna.
3. Tombol Analisis Laporan untuk memproses keluhan.
4. Tampilan hasil analisis dalam bentuk informasi yang mudah dibaca.
5. Peringatan apabila pengguna tidak mengisi keluhan.
6. Indikator loading selama proses analisis berlangsung.
7. Pesan kesalahan apabila koneksi API mengalami kegagalan.
8. Pengingat verifikasi petugas untuk laporan dengan urgensi tinggi atau indikasi keselamatan.
9. Tampilan data teknis JSON untuk keperluan pemeriksaan.

## 7. Struktur Program

Struktur folder proyek:

```text
Kelompok 6-klasifikasi-Keluhan/
│
├── .venv/
├── data_set/
│   └── keluhan.csv
│
├── .env
├── .env.example
├── .gitignore
├── app.py
├── core.py
├── main.py
├── README.md
└── requirements.txt
```

Keterangan:

- `core.py`: Modul inti AI untuk menganalisis keluhan.
- `app.py`: Antarmuka pengguna berbasis Streamlit.
- `.env`: Menyimpan API Key secara lokal.
- `.env.example`: Template konfigurasi API Key.
- `.gitignore`: Mengabaikan file atau folder yang tidak boleh diunggah ke Git.
- `requirements.txt`: Daftar library yang dibutuhkan.
- `data_set/keluhan.csv`: Dataset keluhan fasilitas umum.
- `main.py`: File program utama sebelumnya.

## 8. Pengujian Aplikasi Sprint 2

Pengujian dilakukan untuk memastikan seluruh fitur berjalan dengan baik.

Skenario pengujian meliputi:

1. Membuka halaman awal aplikasi tanpa memasukkan keluhan.
2. Menekan tombol analisis ketika kolom keluhan kosong.
3. Memasukkan keluhan dan melihat hasil analisis AI.
4. Memasukkan keluhan tanpa menyebutkan lokasi.
5. Memutuskan koneksi internet untuk menguji penanganan kegagalan API.

Hasil pengujian digunakan untuk memastikan aplikasi berjalan sesuai dengan kebutuhan Sprint 2.

## 9. Pengembangan Selanjutnya

Pengembangan berikutnya akan difokuskan pada pengujian lebih lanjut, perbaikan sistem, serta peningkatan kualitas klasifikasi keluhan fasilitas umum.
