from typing import Optional, Dict, Any, List
from PyQt6.QtWidgets import QMessageBox, QStackedWidget
from ..models.target import Target
from ..utils.helpers import trim_string, get_current_timestamp, safe_float
from ..database import db_manager

class TargetController:
    def __init__(self, target_ui, edit_target_ui = None, stack: Optional[QStackedWidget] = None):
        self.UI = target_ui
        self.editUI = edit_target_ui
        self.stack = stack
        self.target = Target()
        self.db = db_manager

        self.jenis = {
            "langkah": "langkah",
            "minum": "minum",
            "tidur": "waktu_tidur",
            "kalori_terbakar": "kalori",
        }

        self.current_user_id: Optional[int] = None
        self._connect_UI()

    def _connect_UI(self):
        if hasattr(self.UI, "edit_clicked"):
            self.UI.edit_clicked.connect(self.showEditPage)

        if self.editUI:
            if hasattr(self.editUI, "save_clicked"):
                self.editUI.save_clicked.connect(self._handleSaveFromEditUI)
            if hasattr(self.editUI, "back_clicked"):
                self.editUI.back_clicked.connect(self.showTargetPage)

    def showEditPage(self):
        """ Pindah ke halaman edit target """
        if self.stack and self.editUI:
            self.stack.setCurrentWidget(self.editUI)

    def showTargetPage(self):
        """ Balik ke halaman target utama """
        if self.stack and self.UI:
            self.stack.setCurrentWidget(self.UI)

    def _handleSaveFromEditUI(self, ui_data: Dict[str, Any]):
        """ Handler setelah menekan save di edit """
        if self.current_user_id is None:
            self.tampilkanError("User belum diset untuk controller target")
            return

        ok = self.simpanTargetsDariUI(self.current_user_id, ui_data)
        if ok:
            self.applyTargetsToUI(self.current_user_id, self.UI)
            self.tampilkanSukses("Target berhasil disimpan")
            self.showTargetPage()

    def simpanTargetsDariUI(self, user_id: int, ui_data: Dict[str, Any]) -> bool:
        """ Meyimpan dan update target dari UI """
        self.current_user_id = user_id

        if not ui_data:
            self.tampilkanError("Data target kosong")
            return False

        ok_any = False

        for key, raw_val in ui_data.items():
            jenis_db = self.jenis.get(key, key)
            nilai = safe_float(raw_val, default=None)

            target = Target()
            target.jenis_target = jenis_db
            target.nilai = nilai
            target.dibuat_oleh = "User"

            existing = self.target.get_by_user_and_jenis(user_id, jenis_db)
            if existing:
                ok = self.ubahTarget(str(existing["target_id"]), target)
            else:
                ok_id = self.simpanTarget(user_id, target)
                ok = ok_id is not None

            ok_any = ok_any or ok

        return ok_any

    def applyTargetsToUI(self, user_id: int, target_ui) -> List[Dict[str, Any]]:
        """ Ambil target dari DB dan kirim ke TargetUI.update_target_data() """
        self.current_user_id = user_id

        rows = self.target.get_all_by_user(user_id)
        rows = rows or []

        order = ["langkah", "waktu_tidur", "minum", "kalori"]
        ui_list: List[Dict[str, Any]] = []

        for jenis in order:
            rec = next((r for r in rows if r["jenis_target"] == jenis), None)
            target_val = rec["nilai"] if rec else 0
            ui_list.append({"current": 0, "target": target_val})

        if hasattr(target_ui, "update_target_data"):
            target_ui.update_target_data(ui_list)

        return ui_list

    def simpanTarget(self, user_id: int, data: Target) -> Optional[int]:
        """ Menyimpan Target """
        data.jenis_target = trim_string(data.jenis_target).lower()
        data.nilai = safe_float(data.nilai, default = None)
        data.dibuat_oleh = trim_string(data.dibuat_oleh)

        hasilValid = self.validasiTarget(data)
        if hasilValid["isValid"] is False:
            self.tampilkanError(hasilValid["message"])
            return None
        
        adaDuplikat = self.target.get_by_user_and_jenis(user_id, data.jenis_target)
        if adaDuplikat is not None:
            self.tampilkanError("Target dengan jenis yang sama sudah aktif")
            return None
        
        record = {
            "user_id": user_id,
            "jenis_target": data.jenis_target,
            "nilai": data.nilai,
            "dibuat_oleh": data.dibuat_oleh,
            "created_at": get_current_timestamp(),
        }

        try:
            target_id = self.target.insert(record)
            return target_id
        
        except Exception:
            self.tampilkanError("Gagal menyimpan target")
            return None
        
    def ubahTarget(self, target_id: str, data: Target) -> bool:
        """ Mengubah Target """
        targetLama = self.target.find_by_id(int(target_id))
        if targetLama is None:
            self.tampilkanError("Target tidak ditemukan")
            return False

        data.jenis_target = trim_string(data.jenis_target).lower()
        data.nilai = safe_float(data.nilai, default= None)

        perubahan: Dict[str, Any] = {}
        if data.jenis_target != "":
            perubahan["jenis_target"] = data.jenis_target
        if data.nilai is not None:
            perubahan["nilai"] = data.nilai
        if len(perubahan) == 0:
            self.tampilkanError("Tidak ada perubahan pada target")
            return False

        kandidat_jenis = perubahan.get("jenis_target", targetLama["jenis_target"])
        kandidat_nilai = perubahan.get("nilai", targetLama["nilai"])

        kandidat = Target()
        kandidat.jenis_target = kandidat_jenis
        kandidat.nilai = kandidat_nilai

        hasilValid = self.validasiTarget(kandidat)
        if hasilValid["isValid"] is False:
            self.tampilkanError(hasilValid["message"])
            return False

        if "jenis_target" in perubahan and kandidat_jenis != targetLama["jenis_target"]:
            adaBentrok = self.target.get_by_user_and_jenis(targetLama["user_id"], kandidat.jenis_target)
            if adaBentrok is not None:
                self.tampilkanError("Jenis target bertabrakan dengan target aktif lain")
                return False            
        try:
            perubahan["updated_at"] = get_current_timestamp()
            rows = self.target.update(int(target_id), perubahan)
            if rows > 0:
                return True
            else:
                return False
        
        except Exception:
            self.tampilkanError("Gagal memperbarui target")
            return False

    def validasiTarget(self, data: Target) -> Dict[str, Any]:
        """ Melakukan validasi pada target """
        jenis_target = trim_string(data.jenis_target).lower()

        if jenis_target is None or jenis_target == "":
            return {"isValid": False, "message": "Jenis target wajib diisi"}
        
        if data.nilai is None:
            return {"isValid": False, "message": "Nilai target wajib diisi"}
        
        if safe_float(data.nilai) < 0:
            return {"isValid": False, "message": "Nilai target tidak boleh negatif"}

        jenisValid = {
            "langkah",
            "minum",
            "kalori",
            "durasi_olahraga",
            "berat_badan",
            "jarak",
            "waktu_tidur",
        }

        if jenis_target not in jenisValid:
            return {"isValid": False, "message": "Jenis target tidak didukung"}

        return {"isValid": True, "message": "OK"}

    def tampilkanError(self, msg: str):
        """ Menampilkan pesan Error ke UI """
        QMessageBox.critical(self.UI, "Error", msg)

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI """
        QMessageBox.information(self.UI, "Sukses", msg)