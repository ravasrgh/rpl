""" Implementation of MentorController from DPPL2 """
""" Temporary, testing kalau UI and model udah jadi """

from ..database.db_manager import db_manager
from typing import Dict, Any, List, Optional

class MentorController():
    def __init__(self, mentor_ui):
        """ Butuh kode UI and Model """
        self.UI = mentor_ui
        self.db = db_manager

    def ambilDataUser(self, user_id: int):
        """ Mengambil data pengguna untuk kebutuha mentor """
        query = """
                SELECT * FROM users WHERE user_id = ?
        """

        result = self.db.execute_query(query, (user_id,), fetch_one=True)
        if result is None:
            self.tampilkanError("Data pengguna tidak ditemukan")
            return None
        
        return None

    def tampilkanProgress(self, user_id: int):
        """ Menampilkan progress pengguna kepada mentor """
        query = """ SELECT tanggal, durasi, kalori, catatan,
                    FROM progress_data
                    WHERE user_id = ?
                """

        data = self.db.execute_query(query, (user_id, ), fetch_one= True)
        if data is None:
            self.tampilkanError("Belum ada progress untuk pengguna ini")
            return None

        self.UI.tampilkanProgress(data)
        self.tampilkanSukses("Data progress berhasil ditampilkan")

    def ambilDataMentor(self, mentor_id: int) -> List[Dict[str, Any]]:
        """ Mengambil data mentor """
        query = """ SELECT mentor_id, spesialisasi
                    FROM mentor
                """
        list = self.db.execute_query(query, (mentor_id, ), fetch_one = True)
        return list
    
    def filterMentor(self, spesialisasi: str) -> List[Dict[str, Any]]:
        """ Menyaring daftar mentor berdasarkan sepsialisasinya """
        query = """ SELECT mentor_id, spesialisasi
                    FROM mentor
                    WHERE spesialisasi = ?
                """
        
        list = self.db.execute_query(query, (spesialisasi, ))
        if list is None:
            self.tampilkanError("Tidak ada mentor dengan spesialisasi tersebut")
        else:
            self.UI.tampilkanDaftarMentor(list)

        return list

    def tampilkanError(self, msg: str):
        """
        Menampilkan pesan error ke UI.
        """
        self.UI.tampilkanError(msg)

    def tampilkanSukses(self, msg: str):
        """
        Menampilkan pesan sukses ke UI.
        """
        self.UI.tampilkanSukses(msg)