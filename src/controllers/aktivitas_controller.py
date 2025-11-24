from typing import Optional
from PyQt6.QtWidgets import QStackedWidget, QMessageBox
from ..models.aktivitas import Aktivitas
from ..utils.validator import ValidationError
from ..utils.helpers import trim_string, safe_int, get_current_date
from ..view.tambah_aktivitas_ui import TambahAktivitasUI

class AktivitasController:
    def __init__(self, aktivitas_UI):
        self.UI = aktivitas_UI
        self.user_id: Optional[int] = None
        self.stack: Optional[QStackedWidget] = None
        self.list_page = None
        self.form_page: Optional[TambahAktivitasUI] = None
        self._setup_stack()

    def _setup_stack(self):
        root_layout = self.UI.layout()  
        self.list_page = root_layout.itemAt(1).widget()
        self.stack = QStackedWidget()
        self.stack.addWidget(self.list_page)
        self.form_page = TambahAktivitasUI()

        if hasattr(self.form_page, "sidebar"):
            self.form_page.sidebar.setVisible(False)

        self.stack.addWidget(self.form_page)

        root_layout.removeWidget(self.list_page)
        root_layout.addWidget(self.stack)

        if hasattr(self.UI, "btn_add"):
            self.UI.btn_add.clicked.connect(self.bukaFormTambah)

        if hasattr(self.form_page, "btn_save"):
            self.form_page.btn_save.clicked.connect( lambda: self.catatAktivitas(self.user_id))

        if hasattr(self.form_page, "btn_back"):
            self.form_page.btn_back.clicked.connect(self.kembaliKeList)

        self.stack.setCurrentIndex(0)

    def set_user(self, user_id: int):
        self.user_id = user_id
        self.refresh_list()

    def bukaFormTambah(self):
        if self.stack:
            self.stack.setCurrentIndex(1)

    def kembaliKeList(self):
        if self.stack:
            self.stack.setCurrentIndex(0)

    def catatAktivitas(self, user_id: int):
        """ Mencatat aktivitas baru berdasarkan input dari UI form """
        if not user_id:
            self.tampilkanError("User belum diset!")
            return

        if self.form_page and hasattr(self.form_page, "get_activity_data"):
            data = self.form_page.get_activity_data()
        else:
            data = None

        if not data:
            self.tampilkanError("Input aktivitas tidak lengkap")
            return

        jenis = trim_string(data.get("type")).title() 
        durasi = safe_int(data.get("duration"), default= 0)
        intensitas = trim_string(data.get("intensity")) or "Sedang"
        catatan = trim_string(data.get("note")) or None
        tanggal = get_current_date() 

        if jenis == "" or durasi == 0:
            self.tampilkanError("Input aktivitas tidak lengkap")
            return

        aktivitas = Aktivitas()
        try:
            aktivitas.set_aktivitas(jenis, durasi, tanggal)
            if hasattr(aktivitas, "intensitas"):
                aktivitas.intensitas = intensitas
            if hasattr(aktivitas, "catatan"):
                aktivitas.catatan = catatan

            if self.simpanAktivitas(user_id, aktivitas):
                if self.form_page:
                    self.form_page.clear_form()

                self.kembaliKeList()
                self.refresh_list()

        except ValidationError as e:
            self.tampilkanError(str(e))
        except Exception as e:
            self.tampilkanError(f"Terjadi kesalahan saat mencatat aktivitas: {e}")

    def simpanAktivitas(self, user_ID: int, aktivitas: Aktivitas) -> bool:
        """ Menyimpan aktivitas ke database """
        try:
            simpan_aktivitas = aktivitas.create(
                user_id = user_ID,
                jenis = aktivitas.jenis,
                durasi = aktivitas.durasi,
                tanggal = aktivitas.tanggal,
                intensitas = getattr(aktivitas, "intensitas", None),
                catatan = getattr(aktivitas, "catatan", None),
            )

            return simpan_aktivitas is not None

        except ValidationError as e:
            self.tampilkanError(str(e))
            return False
        except Exception as e:
            self.tampilkanError(f"Gagal menyimpan aktivitas: {e}")
            return False

    def batalkanAktivitas(self):
        """ Membatalkan proses pencatatan aktivitas """
        if self.form_page:
            self.form_page.clear_form()
        self.kembaliKeList()
        self.tampilkanSukses("Pencatatan aktivitas dibatalkan")

    def refresh_list(self):
        """Ambil data aktivitas dari DB dan isi ke AktivitasUI."""
        if not self.user_id:
            return

        model = Aktivitas()
        data = model.find_by_user_id(self.user_id) 

        total_aktivitas = len(data)
        total_durasi = sum(atr.get("durasi", 0) for atr in data)
        total_kalori = sum(atr.get("kalori", 0) for atr in data) 

        self.UI.update_summary_data (total_aktivitas, total_durasi, total_kalori)
        self.UI.clear_activity_list ()

        for atr in data:
            self.UI.add_activity_item (
                atr.get("tanggal", ""),
                trim_string(atr.get("jenis", "")).title(),
                atr.get("durasi", 0),
                atr.get("intensitas", "") or "-",
                atr.get("kalori", 0) or 0,
                atr.get("catatan", "") or "-"
            )

    def tampilkanError(self, msg: str):
        """ Menampilkan pesan error ke UI """
        if hasattr(self.UI, "tampilkanError"):
            self.UI.tampilkanError(msg)
        else:
            QMessageBox.critical(self.UI, "Error", msg)

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI """
        if hasattr(self.UI, "tampilkanSukses"):
            self.UI.tampilkanSukses(msg)
        else:
            QMessageBox.information(self.UI, "Berhasil", msg)