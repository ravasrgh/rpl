from database import db_manager
from PyQt6.QtWidgets import QMessageBox
from utils.helpers import trim_string, safe_float, safe_int
from models.profile_kesehatan import ProfileKesehatan
from utils.validator import validator, ValidationError
from typing import Dict, Any


class ProfileController():
    def __init__(self, profile_ui):
        self.db = db_manager
        self.UI = profile_ui
        self.profile = ProfileKesehatan()
        # ensure easy access to DB
        self.conn = self.db.get_connection()

    def uploadDataUI(self, user_id: int) -> None:
        """ Ambil data profil kesehatan dari DB dan isi ke ProfileUI """
        # load health profile
        rows = self.profile.find_by_user_id(user_id)
        health = rows[0] if rows else None

        # load user basic info (name/nickname/bio may be stored with users)
        user_row = self.db.execute_query("SELECT * FROM users WHERE user_id = ?", (user_id,), fetch_one=True)

        ui_data = {
            "name": user_row.get("nama") if user_row else "",
            "nickname": user_row.get("nickname") if user_row and "nickname" in user_row else "",
            "bio": user_row.get("bio") if user_row and "bio" in user_row else "",
            "gender": (health.get("jenis_kelamin") if health else "") or "",
            "age": (health.get("usia") if health else "") or "",
            "height": (health.get("tinggi_badan") if health else "") or "",
            "weight": (health.get("berat_badan") if health else "") or "",
            "history": (health.get("riwayat_penyakit") if health else "") or "",
            "alergi": (health.get("alergi") if health else "") or "",
        }

        self.UI.set_profile_data(ui_data)

    def _ensure_user_columns(self):
        """Tambahkan kolom `nickname` dan `bio` ke tabel users jika belum ada."""
        cur = self.conn.cursor()
        cur.execute("PRAGMA table_info(users)")
        cols = [r[1] for r in cur.fetchall()]
        altered = False
        if 'nickname' not in cols:
            cur.execute("ALTER TABLE users ADD COLUMN nickname TEXT")
            altered = True
        if 'bio' not in cols:
            cur.execute("ALTER TABLE users ADD COLUMN bio TEXT")
            altered = True
        if altered:
            self.conn.commit()
        
    def simpanDariUI(self, user_id: int, ui_data: Dict[str, Any]) -> bool:
        # Save basic user info (name / nickname / bio) into users table
        name = trim_string(ui_data.get("name") or "")
        nickname = trim_string(ui_data.get("nickname") or "")
        bio = trim_string(ui_data.get("bio") or "")

        try:
            # ensure columns exist
            self._ensure_user_columns()
            # update users table
            update_query = "UPDATE users SET nama = ?, nickname = ?, bio = ? WHERE user_id = ?"
            self.db.execute_update(update_query, (name or None, nickname or None, bio or None, user_id))
        except Exception:
            # non-fatal — continue saving health profile
            pass

        data = {
            "usia": ui_data.get("age"),
            "tinggi_badan": ui_data.get("height"),
            "berat_badan": ui_data.get("weight"),
            "jenis_kelamin": ui_data.get("gender"),
            "riwayat_penyakit": ui_data.get("history"),
            "alergi": ui_data.get("alergi"),
            "preferensi_olahraga": None,
            "waktu_tidur": None,
        }

        existing = self.profile.find_by_user_id(user_id)
        if existing:
            return self.updateProfile(user_id, data)
        return self.simpanProfile(user_id, data)

    def simpanProfile(self, user_id: int, data: Dict[str, Any]) -> bool:
        """ Menyimpan profil kesehatan baru untuk user yang belum memiliki profil. Melakukan validasi sebelum menyimpan """
        if data is None:
            self.tampilkanError("Data Profile Kosong")
            return False
        
        self.profile = ProfileKesehatan()

        self.profile.usia = safe_int(data.get("usia"), default= None)
        self.profile.tinggi_badan = safe_float(data.get("tinggi_badan"), default= None)
        self.profile.berat_badan = safe_float(data.get("berat_badan"), default= None)
        self.profile.jenis_kelamin = trim_string(data.get("jenis_kelamin")).upper()
        self.profile.riwayat_penyakit = trim_string(data.get("riwayat_penyakit")) or None
        self.profile.alergi = trim_string(data.get("alergi")) or None
        self.profile.preferensi_olahraga = trim_string(data.get("preferensi_olahraga")) or None
        self.profile.waktu_tidur = trim_string(data.get("waktu_tidur")) or None

        if self.profile.usia is None or self.profile.tinggi_badan is None or self.profile.berat_badan is None or self.profile.jenis_kelamin is None or self.profile.jenis_kelamin == "":
            self.tampilkanError("Data profil minimal (usia/tinggi/berat/jenis kelamin) belum lengkap")
            return False
        
        try:
            validator.validate_range(self.profile.usia, 13, 120, "usia")
            validator.validate_range(self.profile.tinggi_badan, 50, 250, "tinggi_badan")
            validator.validate_range(self.profile.berat_badan, 2, 300, "berat_badan")
            validator.validate_in_list(self.profile.jenis_kelamin, ["L", "P"], "jenis_kelamin")

        except ValidationError as e:
            self.tampilkanError(str(e))
            return False
        
        checkProfile = self.profile.find_by_user_id(user_id)
        if checkProfile:
            self.tampilkanError("Profile sudah ada")
            return False
        
        insert = {
            "user_id": user_id,
            "usia": self.profile.usia,
            "tinggi_badan": self.profile.tinggi_badan,
            "berat_badan": self.profile.berat_badan,
            "jenis_kelamin": self.profile.jenis_kelamin,
            "riwayat_penyakit": self.profile.riwayat_penyakit,
            "alergi": self.profile.alergi,
            "preferensi_olahraga": self.profile.preferensi_olahraga,
            "waktu_tidur": self.profile.waktu_tidur
        }

        try:
            newProfile = self.profile.insert(insert)
            if newProfile:
                self.tampilkanSukses("Profile berhasil disimpan")
                return True
            else:
                self.tampilkanError("Gagal menyimpan profile")
                return False
            
        except Exception as e:
            self.tampilkanError(f"Gagal menyimpan Profil {e}")
            return False

    def updateProfile(self, user_id: int, data: Dict[str, Any]) -> bool:
        """ Mengubah data profil kesehatan user yang sudah ada """
        if data is None:
            self.tampilkanError("Data Profile Kosong")
            return False        
        
        checkProfile = self.profile.find_by_user_id(user_id)
        if not checkProfile:
            self.tampilkanError("Profile belum ada")
            return False

        profile_id = checkProfile[0]["profile_id"]

        changes = {}

        try:
            if data.get("usia") is not None:
                usia = safe_int(data.get("usia"), default=None)
                validator.validate_range(usia, 13, 120, "usia")
                changes["usia"] = usia

            if data.get("tinggi_badan") is not None:
                tinggi_badan = safe_float(data.get("tinggi_badan"), default=None)
                validator.validate_range(tinggi_badan, 50, 250, "tinggi_badan")
                changes["tinggi_badan"] = tinggi_badan

            if data.get("berat_badan") is not None:
                berat_badan = safe_float(data.get("berat_badan"), default=None)
                validator.validate_range(berat_badan, 2, 300, "berat_badan")
                changes["berat_badan"] = berat_badan

            if data.get("jenis_kelamin") is not None and trim_string(data.get("jenis_kelamin")) != "":
                jenis_kelamin = trim_string(data.get("jenis_kelamin")).upper()
                validator.validate_in_list(jenis_kelamin, ["L", "P"], "jenis_kelamin")
                changes["jenis_kelamin"] = jenis_kelamin

            if data.get("riwayat_penyakit") is not None:
                riwayat_penyakit = trim_string(data.get("riwayat_penyakit"))
                changes["riwayat_penyakit"] = riwayat_penyakit or None

            if data.get("alergi") is not None:
                alergi = trim_string(data.get("alergi"))
                changes["alergi"] = alergi or None

            if data.get("preferensi_olahraga") is not None:
                preferensi_olahraga = trim_string(data.get("preferensi_olahraga"))
                changes["preferensi_olahraga"] = preferensi_olahraga or None

            if data.get("waktu_tidur") is not None:
                tidur = trim_string(data.get("waktu_tidur"))
                changes["waktu_tidur"] = tidur or None

        except ValidationError as e:
            self.tampilkanError(str(e))
            return False

        if not changes:
            self.tampilkanError("Tidak ada perubahan profil")
            return False
        
        try:
            update = self.profile.update(profile_id, changes)
            if update > 0:
                self.tampilkanSukses("Profil berhasil diperbarui")
                return True
            else:
                self.tampilkanError("Gagal memperbarui profile")
                return False

        except Exception as e:
            self.tampilkanError(f"Gagal memperbarui profile {e}")
            return False
        
    def tampilkanError(self, msg: str):
        """ Menampilkan pesan Error ke UI """
        QMessageBox.critical(self.UI, "Error", msg)

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI """
        QMessageBox.information(self.UI, "Sukses", msg)