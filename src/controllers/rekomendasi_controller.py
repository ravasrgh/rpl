from typing import Dict, Any, List, Optional
from ..models.rekomendasi_engine import RekomendasiEngine
from ..database import db_manager

class RekomendasiController():
    def __init__(self, rekomendasi_UI):
        """ Butuh kode UI """
        self.UI = rekomendasi_UI
        self.engine = RekomendasiEngine()
        self.db = db_manager

    def getRekomendasi(self, user_id :int) -> List[str]:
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
        
        rekomendasi = RekomendasiEngine.generate_rekomendasi(user_id)
        self.tampilkanSukses("Rekomendasi berhasil dihasilkan")
        return rekomendasi

    def getDataKesehatan(self, user_id : int):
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
            SELECT usia,
                berat_badan,
                tinggi_badan,
                waktu_tidur,
                preferensi_olahraga,
                riwayat_penyakit,
                alergi
            FROM profile_kesehatan
            WHERE user_id = ?
        """
        return self.db.execute_query(query, (user_id, ), fetch_one= True)

    def isDataValid(self, data : Optional[Dict[str, Any]]) -> bool:
        """
        Mengecek apakah data kesehatan user sudah lengkap.

        Args:
            data: Dict data kesehatan hasil query, atau None.

        Returns:
            bool: True jika data lengkap, False jika belum lengkap / None.
        """
        if data is None:
            return False
        
        if data.get("usia") is None or data.get("berat_badan") is None or data.get("tinggi_badan") is None:
            return False
        else:
            return True

    def tampilkanError(self, msg: str):
        """
        Menampilkan pesan error ke UI.

        Args:
            msg: Pesan error yang akan ditampilkan ke user.

        Returns:
            None
        """
        self.UI.tampilkanError(msg)

    def tampilkanSukses(self, msg: str):
        """
        Menampilkan pesan sukses ke UI.

        Args:
            msg: Pesan sukses yang akan ditampilkan ke user.

        Returns:
            None
        """
        self.UI.tampilkanSukses(msg)
