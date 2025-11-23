""" Implementation of NotifikasiController from DPPL2 """
""" Temporary, testing kalau UI and model udah jadi """

from ..database.db_manager import db_manager
from ..utils.validator import ValidationError

class NotifikasiController():
    def __init__(self, notifikasi_ui):
        """ Butuh kode UI and Model """
        self.db = db_manager
        self.UI = notifikasi_ui

    def kirimNotifikasi(self, user_id: int, message: str):
        """ Menyimpan notifikasi baru untuk pengguna dengan status awal """
        query = """ INSERT INTO notifikasi (user_id, pesan, status) 
                    VALUES (?, ?, "UNREAD")
                """
        
        if user_id is None or message is None:
            return -1
        
        try:
            notifikasi = self.db.execute_insert(query, (user_id, message))
            self.UI.tampilkanDaftarNotifikasi()
            self.UI.tampilkanPopup(message)
            return notifikasi
        except Exception:
            return -1
        
    def getNotifikasiForUser(self, user_id: int, status: str):
        """ Mengambil daftar notifikasi pengguna berdasarkan status """
        query = """ SELECT * 
                    FROM notifikasi
                    WHERE user_id = ? AND status = ? 
                    ORDER BY waktu DESC
                """
        listNotif = self.db.execute_query(query, (user_id, status))
        self.UI.tampilkanDaftarNotifikasi(listNotif)
        return listNotif

    def tandaiSudahBaca(self, notif_id):
        """ Memperbarui status notifikasi """
        query = """ UPDATE notifikasi 
                    SET status = "READ"
                    WHERE notif_id = ?
                """
        status = self.db.execute_update(query, (notif_id, ))
        if status > 0:
            self.UI.tampilkanDaftarNotifikasi()
        
        return status
