# Healthy Buddy - Aplikasi Manajemen Kesehatan

**Kelompok:** K02-G08-404 Not Found  
**Mata Kuliah:** IF2150 Rekayasa Perangkat Lunak  
**Tahun Ajaran:** 2024/2025

---

## Deskripsi Aplikasi
Healthy Buddy adalah aplikasi desktop yang membantu pengguna dalam memantau, mengelola, dan meningkatkan gaya hidup sehat melalui pencatatan aktivitas harian, visualisasi progres, serta sistem mentoring.

Aplikasi ini dibangun dengan arsitektur **MVC (Model - View - Controller)** untuk memisahkan tanggung jawab antar komponen agar kode lebih terstruktur, mudah dikembangkan, dan lebih mudah dilakukan pemeliharaan.

---

## Fitur Utama
- 📊 Manajemen Profil Kesehatan  
- 🎯 Penetapan Target Harian  
- 📝 Pencatatan Aktivitas  
- 📈 Visualisasi Progres  
- 💡 Rekomendasi Personal  
- 👨‍🏫 Sistem Mentoring  

---

## Anggota Kelompok

| NIM | Nama |
|------|------|
| 13524066 | Nathanael Gunawan |
| 13524070 | A. Fawwaz Azam Wicaksono |
| 13524076 | Fayyaz Akmal Lauda |
| 13524097 | Muhammad Faiz Alfada Dharma |
| 13524107 | Rava Khoman Tuah Saragih |

---

## Arsitektur MVC

Aplikasi Healthy Buddy menggunakan pola desain **MVC (Model - View - Controller)**:

- **Model**  
  Menyimpan struktur data, validasi, dan logika bisnis.

- **View**  
  Menyediakan tampilan antarmuka pengguna (UI).

- **Controller**  
  Menghubungkan proses bisnis dengan antarmuka pengguna.

- **Database**  
  Menyimpan data pengguna dan aktivitas.

---

## Pembagian Tugas Berdasarkan MVC

### View (UI / Frontend)
Bertanggung jawab atas tampilan antarmuka dan pengalaman pengguna.

- Fayyaz Akmal Lauda  
- Nathanael Gunawan  

### Model (Data & Logic)
Bertanggung jawab atas struktur data dan proses bisnis.

- Rava Khoman Tuah Saragih  
- A. Fawwaz Azam Wicaksono  

### Database & Controller
Mengelola data dan menghubungkan Model ke View.

- Muhammad Faiz Alfada Dharma  

---

## Modul yang Diimplementasi

| Modul | Deskripsi | Penanggung Jawab |
|--------|------------|-----------------|
| Login & Authentication | Autentikasi pengguna | Faiz |
| Profile Management | Data profil user | Rava, Azam |
| Target Kesehatan | Penetapan target | Rava, Azam |
| Aktivitas Harian | Pencatatan kegiatan | Rava, Azam |
| Progress Visualization | Grafik kemajuan | Fayyaz, Nathanael |
| Rekomendasi | Saran kesehatan | Rava, Azam |
| Sistem Mentoring | Fitur mentor | Faiz |
| Notifikasi | Pengingat aktivitas | Faiz |
| Antarmuka UI | Desain UI | Fayyaz, Nathanael |

---

## Prasyarat

- Python 3.10+
- PyQt6 / Tkinter / Flet
- SQLite3
- Git

---

## Instalasi

### Clone Repository
```bash
git clone <repository-url>
cd IF2150-2025-K02-G08-HealthyBuddy
```

### Buat Virtual Environment
```bash
python -m venv venv
```

### Aktifkan Environment
```bash
# Windows
venv\Scripts\activate

# Linux / MacOS
source venv/bin/activate
```

### Install Dependency
```bash
pip install -r requirements.txt
```

---

## Menjalankan Aplikasi

```bash
python src/main.py
```

---

## Struktur Folder

```
src/
├── models/
├── controllers/
├── views/
├── database/
├── utils/
└── config/
```

---

## Testing

```bash
pytest tests/
```

---

## Dokumentasi

Folder dokumentasi:
```
doc/
├── DPPL
├── Screenshot
└── Manual Pengguna
```

---

## Lisensi

Proyek ini digunakan untuk keperluan akademik  
IF2150 Rekayasa Perangkat Lunak  
Institut Teknologi Bandung – 2025
