from typing import Dict, Any, Optional
from PyQt6.QtWidgets import QMessageBox
from ..database.db_manager import db_manager
from ..models.feedback import Feedback
from ..models.request_bimbingan import RequestBimbingan

class BimbinganController:
    def __init__(self, bimbingan_ui, feedback_ui = None, stacked_widget = None, mentor_id: Optional[int] = None, user_id: Optional[int] = None):
        self.db = db_manager
        self.UI = bimbingan_ui
        self.feedback_ui = feedback_ui
        self.stacked = stacked_widget

        self.request_model = RequestBimbingan()
        self.feedback_model = Feedback()

        self.current_mentor_id: Optional[int] = mentor_id
        self.current_user_id: Optional[int] = user_id
        self.current_student: Optional[Dict[str, Any]] = None

        self.UI.open_feedback_page.connect(self.on_open_feedback_page)
        self._orig_handle_request = self.UI.handle_request
        self.UI.handle_request = self._handle_request_from_ui

        self.feedback_ui.back_clicked.connect(self.on_feedback_back_clicked)
        self.feedback_ui.submit_clicked.connect(self.on_feedback_submitted)

    def _handle_request_from_ui(self, req_id: int, accepted: bool):
        request_list = getattr(self.UI, "request_data", [])
        if not request_list:
            self.tampilkanError("Tidak ada data permintaan bimbingan.")
            return

        req_item = next((r for r in request_list if r.get("id") == req_id), None)
        if req_item is None:
            self.tampilkanError("Permintaan bimbingan tidak ditemukan.")
            return

        user_id = req_item.get("user_id", req_item.get("id"))
        request_id = req_item.get("request_id", req_item.get("id"))

        if accepted:
            acc = self.prosesTerima(user_id=user_id, request_id=request_id)
            if not acc:
                return

            self.UI.request_data = [r for r in request_list if r.get("id") != req_id]
            active_list = getattr(self.UI, "active_data", [])
            new_active = {
                "id": user_id,
                "nama": req_item.get("nama", "Tanpa Nama"),
                "target": req_item.get("target", "-"),
                "last_fb": "Belum ada",
                "status": "On Track",
            }

            active_list.append(new_active)
            self.UI.active_data = active_list
            self.tampilkanSukses("Permintaan bimbingan diterima.")

        else:
            acc = self.prosesTolak(user_id=user_id, request_id=request_id)
            if not acc:
                return

            self.UI.request_data = [r for r in request_list if r.get("id") != req_id]
            self.tampilkanSukses("Permintaan bimbingan ditolak.")

        self.UI.refresh_ui()

    def _on_user_target_updated(self, target_baru: str):
        if self.current_user_id is None:
            return

        self.ubahTarget(self.current_user_id, target_baru)

    def _switch_to(self, widget):
        if self.stacked is not None and widget is not None:
            self.stacked.setCurrentWidget(widget)

    def on_open_feedback_page(self, student_data: Dict[str, Any]):
        self.current_student = student_data
        if self.feedback_ui is not None:
            self.feedback_ui.set_student_data(student_data)

        self._switch_to(self.feedback_ui)

    def on_feedback_back_clicked(self):
        self._switch_to(self.UI)

    def on_feedback_submitted(self, data: Dict[str, Any]):
        student_id = data.get("student_id")
        isi = (data.get("feedback") or "").strip()
        mot = (data.get("motivasi") or "").strip()

        if student_id is None:
            return

        result = self.giveFeedback (
            mentor_id = self.current_mentor_id,
            user_id = student_id,
            isi_feedback = isi,
            motivation = mot,
        )

        if result is not None:
            if self.current_student is not None:
                self.current_student["last_fb"] = "Baru saja"
                self.current_student["status"] = "On Track"

            self.UI.refresh_ui()
            self._switch_to(self.UI)

    def buatRequest(self, user_id: int, mentor_id: int, target: Optional[str] = None):
        """Membuat permintaan bimbingan baru oleh user."""
        try:
            request_id = self.request_model.create(user_id=user_id, mentor_id=mentor_id)
            self.tampilkanSukses("Permintaan bimbingan berhasil diajukan.")
            return request_id
        
        except Exception as e:
            self.tampilkanError(f"Gagal mengajukan bimbingan: {e}")
            return None

    def giveFeedback(self, mentor_id: int, user_id: int, isi_feedback: str, motivation: str,):
        """Menyimpan feedback yang diberikan setelah sesi bimbingan."""
        if not self.feedback_model.is_feedback_valid(isi_feedback, motivation):
            self.tampilkanError("Feedback tidak valid (minimal 10 karakter dan tidak boleh kosong)")
            return None

        try:
            feedback_id = self.feedback_model.create(
                mentor_id = mentor_id,
                user_id = user_id,
                isi_feedback = isi_feedback,
                motivation = motivation,
            )
            self.tampilkanSukses("Feedback berhasil disimpan.")
            return feedback_id
        
        except Exception as e:
            self.tampilkanError(f"Gagal menyimpan feedback: {e}")
            return None

    def validasiFeedback(self, isi_feedback: str) -> bool:
        return self.feedback_model.is_feedback_valid(isi_feedback, motivation = " ")

    def ubahTarget(self, user_id: int, target_baru: str):
        target_baru = (target_baru or "").strip()
        if not target_baru:
            self.tampilkanError("Target baru tidak boleh kosong.")
            return None

        query = """
                INSERT INTO targets (user_id, jenis_target, nilai, dibuat_oleh)
                VALUES (?, ?, ?, ?)
                """
        try:
            self.db.execute_insert(query, (user_id, target_baru, 0.0, "User"))

        except Exception as e:
            self.tampilkanError(f"Gagal menyimpan target baru: {e}")
            return None

        if self.current_mentor_id is not None:
            pesan = f"User {user_id} mengajukan perubahan target: {target_baru}"
            self.kirimNotifikasi(self.current_mentor_id, pesan)

        return True

    def prosesTerima(self, user_id: int, request_id: Optional[int]) -> bool:
        if self.current_mentor_id is None:
            return False

        try:
            row = self.db.execute_query(
                """
                SELECT request_id, status
                FROM request_bimbingan
                WHERE user_id = ?
                  AND mentor_id = ?
                ORDER BY created_at DESC
                LIMIT 1
                """,
                (user_id, self.current_mentor_id),
                fetch_one=True,
            )
            
        except Exception as e:
            self.tampilkanError(f"Error membaca permintaan bimbingan: {e}")
            return False

        if not row:
            self.tampilkanError("Permintaan bimbingan tidak ditemukan di database")
            return False

        req_id = row["request_id"]
        status = row["status"]

        if status == "DITERIMA":
            return True
        
        if status == "DITOLAK":
            self.tampilkanError("Permintaan ini sudah pernah ditolak.")
            return False

        try:
            self.db.execute_update(
                """
                UPDATE request_bimbingan
                SET status = 'DITERIMA',
                    updated_at = CURRENT_TIMESTAMP
                WHERE request_id = ?
                """,
                (req_id,),
            )
        except Exception as e:
            self.tampilkanError(f"Error mengubah status permintaan: {e}")
            return False

        self.kirimNotifikasi(user_id, "Permintaan bimbingan kamu telah DITERIMA")
        return True

    def prosesTolak(self, user_id: int, request_id: Optional[int]) -> bool:
        if self.current_mentor_id is None:
            return False

        try:
            row = self.db.execute_query(
                """
                SELECT request_id, status
                FROM request_bimbingan
                WHERE user_id = ?
                  AND mentor_id = ?
                ORDER BY created_at DESC
                LIMIT 1
                """,
                (user_id, self.current_mentor_id),
                fetch_one=True,
            )
        except Exception as e:
            self.tampilkanError(f"Error membaca permintaan bimbingan: {e}")
            return False

        if not row:
            self.tampilkanError("Permintaan bimbingan tidak ditemukan di database.")
            return False

        req_id = row ["request_id"]
        status = row ["status"]

        if status == "DITOLAK":
            return True
        
        if status == "DITERIMA":
            self.tampilkanError("Permintaan ini sudah pernah diterima, tidak bisa ditolak.")
            return False

        try:
            self.db.execute_update(
                """
                UPDATE request_bimbingan
                SET status = 'DITOLAK',
                updated_at = CURRENT_TIMESTAMP
                WHERE request_id = ?
                """,
                (req_id,),
            )
        except Exception as e:
            self.tampilkanError(f"Error mengubah status permintaan: {e}")
            return False

        self.kirimNotifikasi(user_id, "Permintaan bimbingan kamu DITOLAK.")
        return True

    def kirimNotifikasi(self, user_id: int, msg: str):
        """ Mengirim notifikasi ke """
        query = """INSERT INTO notifikasi (user_id, pesan) VALUES (?, ?)"""
        try:
            return self.db.execute_insert(query, (user_id, msg))
        except Exception:
            return None

    def tampilkanError(self, msg: str):
        """ Menampilkan pesan Error ke UI """
        QMessageBox.critical(self.UI, "Error", msg)

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI """
        QMessageBox.information(self.UI, "Sukses", msg)
