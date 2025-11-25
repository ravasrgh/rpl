# Healthy Buddy - Aplikasi Manajemen Kesehatan

**Kelompok:** K02-G08-404 Not Found  
**Mata Kuliah:** IF2150 Rekayasa Perangkat Lunak  
**Tahun Ajaran:** 2024/2025

## Deskripsi Aplikasi
Healthy Buddy adalah aplikasi desktop untuk membantu pengguna memantau, mengelola, dan meningkatkan gaya hidup sehat mereka dengan dukungan sistem mentoring.

## Fitur Utama
- 📊 Manajemen Profil Kesehatan
- 🎯 Penetapan Target Harian
- 📝 Pencatatan Aktivitas
- 📈 Visualisasi Progress
- 💡 Rekomendasi Personal
- 👨‍🏫 Sistem Mentoring

## Anggota Kelompok
- 13524066 - Nathanael Gunawan
- 13524070 - A. Fawwaz Azam Wicaksono
- 13524076 - Fayyaz Akmal Lauda
- 13524097 - Muhammad Faiz Alfada Dharma
- 13524107 - Rava Khoman Tuah Saragih

## Prasyarat
- Python 3.10 atau lebih tinggi
- PyQt6/Tkinter/Flet (Tergantung mana yang dipilih)
- SQLite3

## Instalasi

### 1. Clone Repository
```bash
git clone <repository-url>
cd IF2150-2025-K02-G08-HealthyBuddy
```

### 2. Setup Virtual Environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## Cara Menjalankan
```bash
python src/main.py
```

## Struktur Project
```
src/
├── models/          # Domain models
├── controllers/     # Business logic
├── views/          # User interface
├── database/       # Database management
├── utils/          # Helper utilities
└── config/         # Configuration files
```

## Daftar Modul yang Diimplementasi

|          Modul         |          Deskripsi          |  PIC   |
|------------------------|-----------------------------|--------|
| Login & Authentication | Sistem login pengguna       | [Nama] |
| Profile Management     | Manajemen profil kesehatan  | [Nama] |
| Target Kesehatan       | Penetapan & tracking target | [Nama] |
| Aktivitas Harian       | Pencatatan aktivitas        | [Nama] |
| Progress Visualization | Visualisasi kemajuan        | [Nama] |
| Rekomendasi            | Sistem rekomendasi personal | [Nama] |
| Mentor System          | Sistem bimbingan mentor     | [Nama] |
| Notifikasi             | Sistem notifikasi           | [Nama] |


## Testing
```bash
pytest tests/
```

## Dokumentasi
Dokumentasi lengkap tersedia di folder `doc/`:
- DPPL (Deskripsi Perancangan Perangkat Lunak)
- Screenshot UI
- Manual Pengguna

## Lisensi
Software Engineering - ITB 2025