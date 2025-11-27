-- Database Schema untuk Healthy Buddy
-- Sesuai dengan ERD dari dokumen DPPL

-- Tabel Users
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    nama TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('User', 'Mentor')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabel Mentor (extends User)
CREATE TABLE IF NOT EXISTS mentors (
    mentor_id INTEGER PRIMARY KEY,
    spesialisasi TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('Tersedia', 'Penuh')),
    FOREIGN KEY (mentor_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Tabel Profile Kesehatan
CREATE TABLE IF NOT EXISTS profile_kesehatan (
    profile_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE NOT NULL,
    usia INTEGER NOT NULL,
    tinggi_badan REAL NOT NULL,
    berat_badan REAL NOT NULL,
    jenis_kelamin TEXT NOT NULL CHECK(jenis_kelamin IN ('L', 'P')),
    riwayat_penyakit TEXT,
    alergi TEXT,
    preferensi_olahraga TEXT,
    waktu_tidur TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Tabel Target
CREATE TABLE IF NOT EXISTS targets (
    target_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    jenis_target TEXT NOT NULL,
    nilai REAL NOT NULL,
    dibuat_oleh TEXT NOT NULL CHECK(dibuat_oleh IN ('User', 'Mentor')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Tabel Aktivitas
-- Tabel Aktivitas
CREATE TABLE IF NOT EXISTS aktivitas (
    aktivitas_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    jenis TEXT NOT NULL,
    durasi INTEGER NOT NULL, -- Durasi (menit) atau Volume (ml)
    tanggal DATE NOT NULL,
    intensitas TEXT CHECK(intensitas IN ('Rendah', 'Sedang', 'Tinggi')),
    catatan TEXT,
    kalori REAL DEFAULT 0, -- <--- BARU: Kolom Kalori
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Tabel Progress Data
CREATE TABLE IF NOT EXISTS progress_data (
    progress_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    tanggal DATE NOT NULL,
    durasi INTEGER,
    kalori REAL,
    catatan TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Tabel Feedback
CREATE TABLE IF NOT EXISTS feedback (
    feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
    mentor_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    isi_feedback TEXT NOT NULL,
    motivation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (mentor_id) REFERENCES mentors(mentor_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Tabel Request Bimbingan
CREATE TABLE IF NOT EXISTS request_bimbingan (
    request_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    mentor_id INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING' CHECK(status IN ('PENDING', 'DITERIMA', 'DITOLAK')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (mentor_id) REFERENCES mentors(mentor_id) ON DELETE CASCADE
);

-- Tabel Notifikasi
CREATE TABLE IF NOT EXISTS notifikasi (
    notif_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    pesan TEXT NOT NULL,
    waktu TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT NOT NULL DEFAULT 'UNREAD' CHECK(status IN ('UNREAD', 'READ', 'ARCHIVED')),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Tabel Sessions (untuk manajemen sesi login)
CREATE TABLE IF NOT EXISTS sessions (
    session_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    token TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Indexes untuk performa
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_aktivitas_user_tanggal ON aktivitas(user_id, tanggal);
CREATE INDEX IF NOT EXISTS idx_progress_user_tanggal ON progress_data(user_id, tanggal);
CREATE INDEX IF NOT EXISTS idx_sessions_token ON sessions(token);
CREATE INDEX IF NOT EXISTS idx_notifikasi_user_status ON notifikasi(user_id, status);