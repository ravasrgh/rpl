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

    def uploadDataUI(self, user_id: int) -> None:
        """ Ambil data profil kesehatan dari DB dan isi ke ProfileUI """
        rows = self.profile.find_by_user_id(user_id)
        if not rows:
            return  

        row = rows[0]
        ui_data = {
            "name": "",
            "nickname": "",
            "bio": "",
            "gender": row.get("jenis_kelamin", "") or "",
            "age": row.get("usia", "") or "",
            "height": row.get("tinggi_badan", "") or "",
            "weight": row.get("berat_badan", "") or "",
            "history": row.get("riwayat_penyakit", "") or "",
            "alergi": row.get("alergi", "") or "",
        }
        self.UI.set_profile_data(ui_data)
        
    def simpanDariUI(self, user_id: int, ui_data: Dict[str, Any]) -> bool:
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