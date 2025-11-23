""" Implementation of BimbinganController from DPPL2 """
""" Temporary, testing kalau UI and model udah jadi """

from typing import Dict, Any, List, Optional
from ..database import db_manager

class BimbinganController():
    def __init__(self, bimbingan_ui, feedback):
        """ Butuh kode UI and Model """
        self.db = db_manager
        self.UI = bimbingan_ui
        self.Feedback = feedback

    def buatRequest(self, user_id: int, mentor_id: int, target: Optional[str] = None):
        """ Membuat permintaan bimbingan baru oleh pengguna """
        query = """ INSERT INTO request_bimbingan (user_id, mentor_id, status)
                    VALUES (?, ?, 'PENDING')
                """
        request = self.db.execute_query(query, (user_id, mentor_id))
        self.tampilkanSukses("Permintaan bimbingam berhasil diajukan")
        return request
    
    def giveFeedback(self, mentor_id: int, user_id: int, isi_feedback: str, motivation: str):
        """ Menyimpan feedback yang diberikan setelah sesi bimbingan """
        if not self.Feedback.isFeedbackValid(isi_feedback, motivation):
            self.tampilkanError("Feedback tidak valid")
            return None

        query = """
            INSERT INTO feedback (mentor_id, user_id, isi_feedback, motivation)
            VALUES (?, ?, ?, ?)
        """
        feedback = self.db.execute_insert(query, (mentor_id, user_id, isi_feedback, motivation))
        self.tampilkanSukses("Feedback berhasil disimpan.")
        return feedback
    
    def validasiFeedback(self, isi_feedback: str):
        """ Memeriksa validitas feedback sebelum disimpan """
        return isi_feedback is not None and len(isi_feedback) >= 10

    def ubahTarget(self, user_id: int, target_baru: str):
        """ Mengubah target bimbingan pengguna """
        pass        

    def prosesTerima(self, user_id: int, request_id: int):
        """ Memproses penerimaan permintaan bimbingan oleh mentor """
        query = """ UPDATE request_bimbingan 
                    SET status = 'DITERIMA' 
                    WHERE request_id = ?
                """
        
        self.db.execute_update(query, (request_id, ))
        self.kirimNotifikasi(user_id, "Permintaan bimbingan diterima")
        return True

    def prosesTolak(self, user_id: int, request_id: int):
        """ Memproses penolakan permintaan bimbingan oleh mentor """
        query = """ UPDATE request_bimbingan 
                    SET status = 'DITOLAK' 
                    WHERE request_id = ?
                """
        
        self.db.execute_update(query, (request_id, ))
        self.kirimNotifikasi(user_id, "Permintaan bimbingan ditolak")
        return True

    def kirimNotifikasi(self, user_id: int, msg: str):
        """ Mengirim notifikasi kepada pengguna terkait status bimbingan """
        query = """ INSERT INTO notifikasi (user_id, pesan) 
                    VALUES (?, ?)
                """
        notifikasi = self.db.execute_insert(query, (user_id, msg))
        return notifikasi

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

