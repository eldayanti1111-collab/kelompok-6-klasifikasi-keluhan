# Klasifikasi Keluhan Fasilitas Umum / Ruang Bersama (Sprint 1)

## 1. Clone Repositori
```bash
git clone <url-repositori-tim>
cd "Kelompok 6-klasifikasi-Keluhan"
```

## 2. Aktivasi Virtual Environment & Instalasi Dependensi
```bash
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## 3. Konfigurasi Environment (.env)
Salin `.env.example` menjadi `.env`, lalu isi `GEMINI_API_KEY` dengan kunci API milikmu sendiri (jangan unggah `.env` ke Git):
```bash
copy .env.example .env
```

## 4. Menjalankan Modul Inti (`core.py`)
```bash
python core.py
```