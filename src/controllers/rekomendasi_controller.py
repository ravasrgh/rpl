from typing import Dict, Any, List, Optional
from PyQt6.QtWidgets import QMessageBox
from ..models.rekomendasi_engine import RekomendasiEngine
from ..database import db_manager

class RekomendasiController:
    def __init__(self, rekomendasi_UI, engine = None, db = None):
        self.UI = rekomendasi_UI
        self.engine = engine or RekomendasiEngine()
        self.db = db or db_manager

    def getRekomendasi(self, user_id: int) -> List[str]:
        """
        Mengambil rekomendasi personal untuk user.
        Args:
            user_id: ID user yang ingin dihasilkan rekomendasinya.
        Returns:
            List[str]: Daftar rekomendasi untuk user.
                       Jika data kesehatan belum lengkap, return list kosong.
        """
        data = self.getDataKesehatan(user_id)
        if self.isDataValid(data) == False:
            self.tampilkanError("Data kesehatan belum lengkap")
            return []

        try:
            rekomendasi = self.engine.generate_rekomendasi(user_id)
        except Exception as e:
            self.tampilkanError(f"Gagal generate rekomendasi: {e}")
            return []
        
        self.tampilkanSukses("Rekomendasi berhasil dihasilkan")
        return rekomendasi

    def getDataKesehatan(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Mengambil data kesehatan user dari database.
        Args:
            user_id: ID user yang datanya ingin diambil.
        Returns:
            Optional[Dict[str, Any]]:
                - dict berisi data kesehatan jika ada,
                - None jika user belum punya profile_kesehatan.
        """
        query = """ 
            SELECT usia, berat_badan, tinggi_badan, waktu_tidur, 
            preferensi_olahraga, riwayat_penyakit, alergi
            FROM profile_kesehatan
            WHERE user_id = ?
        """
        return self.db.execute_query(query, (user_id,), fetch_one=True)

    def isDataValid(self, data: Optional[Dict[str, Any]]) -> bool:
        """
        Mengecek apakah data kesehatan user sudah lengkap.
        Args:
            data: Dict data kesehatan hasil query, atau None.
        Returns:
            bool: True jika data lengkap, False jika belum lengkap / None.
        """
        if data is None:
            return False

        if (data.get("usia") is None or data.get("berat_badan") is None or data.get("tinggi_badan") is None):
            return False

        return True

    def tampilkanError(self, msg: str):
        """ Menampilkan pesan Error ke UI """
        QMessageBox.critical(self.UI, "Error", msg)

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI """
        QMessageBox.information(self.UI, "Sukses", msg)

    def getKategoriByTeks(self, teks: str) -> str:
        t = teks.lower()
        if any(k in t for k in ["bmi","kalori","makan","air","sayur","buah","zat besi","gula","lemak"]):
            return "Nutrisi"
        if any(k in t for k in ["olahraga","lari","durasi","peregangan","hiit","aktivitas fisik"]):
            return "Kebugaran"
        return "Motivasi"

    def makeCards(self, rekom_list: List[str]):
        cards = []
        for teks in rekom_list:
            judul = teks.split(".")[0].strip()
            cards.append({"judul": judul, "kategori": self.getKategoriByTeks(teks), "deskripsi": teks})
        return cards

    def applyRekomendasiToUI(self, user_id: int):
        rekom_list = self.getRekomendasi(user_id)
        cards = self.makeCards(rekom_list)
        if hasattr(self.UI, "update_recommendations"):
            self.UI.update_recommendations(cards)
        return rekom_list
