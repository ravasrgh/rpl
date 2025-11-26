from ..database.db_manager import db_manager
from typing import Dict, Any, List
from ..models.mentor import Mentor
from ..models.user import User

class MentorController():
    def __init__(self, mentor_ui):
        self.UI = mentor_ui
        self.db = db_manager
        self.mentor = Mentor()
        self.user = User()

    def ambilDataUser(self, user_id: int):
        """ Mengambil data pengguna untuk kebutuha mentor """
        user = self.user.find_by_id(user_id)
        if not user:
            self.tampilkanError("Data pengguna tidak ditemukan")
            return None
        
        return user

    def tampilkanProgress(self, user_id: int):
        """ Menampilkan progress pengguna kepada mentor """
        query = """ SELECT tanggal, durasi, kalori, catatan
                    FROM progress_data
                    WHERE user_id = ?
                """

        data = self.db.execute_query(query, (user_id, ))
        if not data:
            self.tampilkanError("Belum ada progress untuk pengguna ini")
            return []

        self.tampilkanSukses("Data progress berhasil ditampilkan")
        return data

    def ambilDataMentor(self, mentor_id: int) -> List[Dict[str, Any]]:
        """ Mengambil data mentor """
        list = self.mentor.get_all_with_details()
        if not list:
            self.tampilkanError("Belum ada mentor terdaftar")
            return []
        return list
    
    def filterMentor(self, spesialisasi: str) -> List[Dict[str, Any]]:
        """ Menyaring daftar mentor berdasarkan sepsialisasinya """
        list = self.mentor.filter_by_spesialisasi(spesialisasi)
        if not list:
            self.tampilkanError("Tidak ada mentor dengan spesialisasi tersebut")
            return []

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