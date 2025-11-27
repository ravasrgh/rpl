from typing import Optional
from PyQt6.QtWidgets import QStackedWidget, QMessageBox
from PyQt6.QtCore import QObject, pyqtSignal
from models.aktivitas import Aktivitas
from models.progress_data import ProgressData
from utils.validator import ValidationError
from utils.helpers import trim_string, safe_int, get_current_date
from views.tambah_aktivitas_ui import TambahAktivitasUI

class AktivitasController(QObject):
    activity_saved = pyqtSignal(int)

    def __init__(self, aktivitas_UI, user_id=None):
        super().__init__()
        self.UI = aktivitas_UI
        self.user_id: Optional[int] = user_id
        self.stack: Optional[QStackedWidget] = None
        self.list_page = None
        self.form_page: Optional[TambahAktivitasUI] = None
        self._setup_stack()

        if self.user_id is not None:
            self.refresh_list()

    def _setup_stack(self):
        """
        Untuk AktivitasUI sekarang:
        - layout root: [scroll_area]
        - scroll_area berisi seluruh konten list (header, summary, tabel)
        - kita bungkus scroll_area + TambahAktivitasUI di QStackedWidget
        """
        main_layout = self.UI.layout()
        if main_layout is None or main_layout.count() < 1:
            print("[AktivitasController] Layout AktivitasUI kosong / tidak sesuai")
            return

        # scroll_area didefinisikan di AktivitasUI.setup_content_area()
        list_page = getattr(self.UI, "scroll_area", None)
        if list_page is None:
            # fallback: ambil widget pertama di layout
            item = main_layout.itemAt(0)
            list_page = item.widget() if item is not None else None

        if list_page is None:
            print("[AktivitasController] Tidak menemukan scroll_area/list_page")
            return

        self.list_page = list_page

        # Buat stack: [0] list, [1] form tambah
        self.stack = QStackedWidget()
        main_layout.removeWidget(self.list_page)
        self.stack.addWidget(self.list_page)

        self.form_page = TambahAktivitasUI()
        self.stack.addWidget(self.form_page)

        main_layout.addWidget(self.stack)

        # ====== KONEKSI TOMBOL DI HALAMAN LIST ======
        tambah_btn = getattr(self.UI, "btn_tambah", None) or getattr(self.UI, "btn_add", None)
        if tambah_btn is not None:
            tambah_btn.clicked.connect(self.bukaFormTambah)

        # ====== KONEKSI TOMBOL DI HALAMAN FORM ======
        self.form_page.btn_save.clicked.connect(self._on_save_clicked)
        self.form_page.btn_back.clicked.connect(self.kembaliKeList)
        # TambahAktivitasUI juga punya sinyal back_clicked, tapi ga wajib dipakai di sini

        self.stack.setCurrentIndex(0)

    def _on_save_clicked(self):
        """Handler tombol 'Simpan Aktivitas' di form."""
        if self.user_id is None:
            self.tampilkanError("User belum diset, tidak bisa menyimpan aktivitas.")
            return
        self.catatAktivitas(self.user_id)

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
        # ... (error check user_id dan form_page)
        
        data = self.form_page.get_data() # Ganti get_activity_data() jadi get_data()
        
        if not data:
            self.tampilkanError("Input aktivitas tidak lengkap")
            return

        # Ambil Kategori (Minum, Tidur, Olahraga)
        kategori = trim_string(data.get("category")).lower() # <--- GANTI 'type' jadi 'category'
        
        # Inisialisasi Durasi dan Intensitas
        durasi = 0
        intensitas = None
        
        if kategori == "minum":
            # Ambil dari 'volume_ml', ubah jadi integer
            raw_duration = data.get("volume_ml")
            durasi = safe_int(raw_duration, default=0)
            jenis = "minum" # Set jenis untuk model Aktivitas
            
        elif kategori == "tidur":
            # Ambil dari 'duration_hours' (float), konversi ke menit (int)
            from utils.helpers import safe_float
            raw_duration = data.get("duration_hours")
            hours = safe_float(raw_duration, default=0.0)
            durasi = int(hours * 60)
            jenis = "tidur" # Set jenis untuk model Aktivitas
            
        elif kategori == "olahraga":
            # Ambil dari 'duration' (menit)
            raw_duration = data.get("duration")
            durasi = safe_int(raw_duration, default=0)
            intensitas = trim_string(data.get("intensity")) or "Sedang"
            jenis = trim_string(data.get("type")).lower() # Ambil jenis olahraga (lari, gym, dll)
        
        else:
            self.tampilkanError("Kategori aktivitas tidak valid.")
            return

        catatan = trim_string(data.get("note")) or None
        tanggal = get_current_date() 

        # Cek final
        if durasi <= 0: # Cukup cek durasi harus > 0 (misal: air 250ml, tidur 480 menit)
            self.tampilkanError("Input durasi/volume aktivitas tidak valid.")
            return
        
        # Lanjutkan proses menyimpan aktivitas
        aktivitas = Aktivitas()
        # ... (sisa kode seperti di kode asli kamu)
        try:
            aktivitas.set_aktivitas(jenis, durasi, tanggal)
            if hasattr(aktivitas, "intensitas"):
                aktivitas.intensitas = intensitas
            if hasattr(aktivitas, "catatan"):
                aktivitas.catatan = catatan

            if self.simpanAktivitas(user_id, aktivitas):
                if self.form_page:
                    try:
                        self.form_page.clear_form()
                    except Exception:
                        pass

                # sync aggregated progress for the date and notify listeners
                try:
                    self._sync_progress_for_date(user_id, tanggal)
                except Exception:
                    pass

                try:
                    self.activity_saved.emit(user_id)
                except Exception:
                    pass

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
        """ Ambil data aktivitas dari DB dan isi ke AktivitasUI """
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

    def _sync_progress_for_date(self, user_id: int, tanggal: str):
        """Hitung agregat aktivitas untuk tanggal tertentu dan simpan ke tabel progress_data."""
        if not user_id or not tanggal:
            return

        aktivitas_model = Aktivitas()
        progress_model = ProgressData()

        rows = aktivitas_model.get_by_date_range(user_id, tanggal, tanggal) or []
        # ONLY aggregate durasi for olahraga (exercise), NOT tidur/minum
        total_durasi = sum(r.get("durasi", 0) for r in rows if r.get("kategori") == "olahraga")
        total_kalori = sum(r.get("kalori", 0) for r in rows if r.get("kalori") is not None and r.get("kategori") == "olahraga")

        # check existing progress record
        conn = progress_model.db.get_connection()
        cur = conn.cursor()
        cur.execute("SELECT progress_id FROM progress_data WHERE user_id = ? AND tanggal = ?", (user_id, tanggal))
        existing = cur.fetchone()
        if existing:
            progress_id = existing[0]
            try:
                progress_model.update(progress_id, {"durasi": total_durasi, "kalori": total_kalori})
            except Exception:
                pass
        else:
            try:
                progress_model.create(user_id=user_id, tanggal=tanggal, durasi=total_durasi, kalori=total_kalori)
            except Exception:
                pass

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