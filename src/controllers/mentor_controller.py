from typing import List, Dict, Any, Optional
from PyQt6.QtWidgets import QMessageBox, QDialog
from database.db_manager import db_manager
from models.mentor import Mentor
from models.request_bimbingan import RequestBimbingan
from views.daftar_mentor_ui import MentorDetailDialog

class MentorController:
    def __init__(self, mentor_ui, user_id: Optional[int] = None, mentor_id: Optional[int] = None):
        self.UI = mentor_ui
        self.db = db_manager
        self.mentor_model = Mentor()
        self.request_model = RequestBimbingan()

        self.current_user_id: Optional[int] = user_id
        self.current_mentor_id: Optional[int] = mentor_id

        self.UI.mentor_selected.connect(self.on_mentor_selected)

        self._orig_show_mentor_detail = self.UI.show_mentor_detail
        self.UI.show_mentor_detail = self._show_mentor_detail_from_controller

    def applyDataToUI(self, spesialisasi: Optional[str] = None) -> List[Dict[str, Any]]:
        """ Ambil data mentor dari DB dan kirim ke UI """
        if spesialisasi:
            mentors = self.filterMentor(spesialisasi)
        else:
            mentors = self.ambilDataMentor()

        self.UI.display_mentors(mentors)

        return mentors
    
    def ambilDataMentor(self) -> List[Dict[str, Any]]:
        """ Mengambil daftar mentor dari database """
        query = """
                SELECT 
                m.mentor_id AS id,
                u.nama AS nama,
                m.spesialisasi AS spesialisasi,
                m.status AS status
                FROM mentors m
                JOIN users   u ON u.user_id = m.mentor_id
                """
        try:
            rows = self.db.execute_query(query)
        except Exception as e:
            self.tampilkanError(f"Gagal mengambil data mentor: {e}")
            return []

        if not rows:
            return []

        mentors: List[Dict[str, Any]] = []
        for r in rows:
            mentors.append(
                {
                    "id": r.get("id"),
                    "nama": r.get("nama", "-"),
                    "spesialisasi": r.get("spesialisasi", "-"),
                    "kuota": "0/5",
                    "rating": "5.0",
                }
            )
        return mentors

    def filterMentor(self, spesialisasi: str) -> List[Dict[str, Any]]:
        """ Menyaring daftar mentor berdasarkan spesialisasi """
        spes = (spesialisasi or "").strip()
        if not spes or spes.lower() == "semua spesialisasi":
            return self.ambilDataMentor()

        query = """
                SELECT 
                m.mentor_id AS id,
                u.nama AS nama,
                m.spesialisasi AS spesialisasi,
                m.status AS status
                FROM mentors m
                JOIN users   u ON u.user_id = m.mentor_id
                WHERE m.spesialisasi = ?
                """
        try:
            rows = self.db.execute_query(query, (spes,))
        except Exception as e:
            self.tampilkanError(f"Gagal memfilter mentor: {e}")
            return []

        if not rows:
            self.tampilkanError("Tidak ada mentor dengan spesialisasi tersebut.")
            return []

        mentors: List[Dict[str, Any]] = []
        for r in rows:
            mentors.append(
                {
                    "id": r.get("id"),
                    "nama": r.get("nama", "-"),
                    "spesialisasi": r.get("spesialisasi", "-"),
                    "kuota": "0/5",
                    "rating": "5.0",
                }
            )
        return mentors

    def _show_mentor_detail_from_controller(self, mentor: Dict[str, Any]):
        dialog = MentorDetailDialog(mentor, self.UI)

        result = dialog.exec()
        if result == QDialog.DialogCode.Accepted:
            mentor_id = mentor.get("id")
            if mentor_id is not None:
                self.on_mentor_selected([mentor_id])

    def on_mentor_selected(self, mentor_ids: List[int]):
        if not mentor_ids:
            self.tampilkanError("Belum ada mentor yang dipilih.")
            return

        if len(mentor_ids) > 1:
            self.tampilkanError("Kamu hanya bisa memilih 1 mentor saja.")
            return

        if self.current_user_id is None:
            self.tampilkanError("User belum diketahui, tidak bisa membuat permintaan bimbingan")
            return

        mentor_id = mentor_ids[0]
        try:
            req = self.request_model.create(
                user_id = self.current_user_id,
                mentor_id = mentor_id,
            )

        except Exception as e:
            self.tampilkanError(f"Gagal menyimpan permintaan bimbingan: {e}")
            return

        self.tampilkanSukses("Permintaan bimbingan berhasil diajukan ke mentor.")

    def ambilDataUser(self, mentor_id: Optional[int] = None) -> List[Dict[str, Any]]:
        """ Mengambil daftar anak didik untuk mentor tertentu """
        mid = mentor_id or self.current_mentor_id
        if mid is None:
            self.tampilkanError("ID mentor belum diketahui, tidak bisa mengambil anak didik")
            return []

        query = """
                SELECT u.user_id, u.nama
                FROM request_bimbingan rb
                JOIN users u ON u.user_id = rb.user_id
                WHERE rb.mentor_id = ? AND rb.status = 'DITERIMA'
                ORDER BY u.nama ASC
                """
        try:
            rows = self.db.execute_query(query, (mid,))
        except Exception as e:
            self.tampilkanError(f"Gagal mengambil daftar anak didik: {e}")
            return []

        return rows or []

    def tampilkanProgress(self, user_id: int) -> List[Dict[str, Any]]:
        """ Mengambil data progress untuk 1 user dari tabel progress_data """
        query = """
            SELECT tanggal, durasi, kalori, catatan
            FROM progress_data
            WHERE user_id = ?
            ORDER BY tanggal DESC
            """
        try:
            rows = self.db.execute_query(query, (user_id,))
        except Exception as e:
            self.tampilkanError(f"Gagal mengambil data progress: {e}")
            return []

        if not rows:
            self.tampilkanError("Belum ada progress untuk pengguna ini.")
            return []

        return rows

    def on_anak_didik_selected(self, nama: str):
        try:
            user = self.db.execute_query(
                "SELECT user_id, nama FROM users WHERE nama = ? LIMIT 1",
                (nama,),
                fetch_one=True,
            )

        except Exception as e:
            self.tampilkanError(f"Gagal mencari pengguna: {e}")
            return

        if not user:
            self.tampilkanError("Nama anak didik tidak ditemukan di database.")
            return

        uid = user["user_id"]
        progress_rows = self.tampilkanProgress(uid)
        if not progress_rows:
            return

    def tampilkanError(self, msg: str):
        """ Menampilkan pesan Error ke UI """
        QMessageBox.critical(self.UI, "Error", msg)

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI """
        QMessageBox.information(self.UI, "Sukses", msg)
