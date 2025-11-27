from typing import Optional, Dict
from PyQt6.QtWidgets import QStackedWidget, QMessageBox
from PyQt6.QtCore import QObject, pyqtSignal
from models.aktivitas import Aktivitas
from models.progress_data import ProgressData
from utils.validator import ValidationError
from utils.helpers import trim_string, safe_int, get_current_date, safe_float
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
        """ Setup QStackedWidget untuk navigasi List dan Form Tambah Aktivitas. """
        main_layout = self.UI.layout()
        if main_layout is None or main_layout.count() < 1:
            print("[AktivitasController] Layout AktivitasUI kosong / tidak sesuai")
            return

        list_page = getattr(self.UI, "scroll_area", None)
        if list_page is None:
            item = main_layout.itemAt(0)
            list_page = item.widget() if item is not None else None

        if list_page is None:
            print("[AktivitasController] Tidak menemukan scroll_area/list_page")
            return

        self.list_page = list_page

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
        if self.form_page is None or user_id is None:
             self.tampilkanError("Form atau User ID tidak valid.")
             return
        
        data = self.form_page.get_data()
        
        if not data:
            self.tampilkanError("Input aktivitas tidak lengkap")
            return

        # Ambil Kategori (Minum, Tidur, Olahraga)
        kategori = trim_string(data.get("category")).lower()
        
        # Inisialisasi
        durasi = 0
        intensitas = None
        kalori_terbakar = 0 # <--- Default kalori 0
        jenis = None

        if kategori == "minum":
            # Ambil dari 'volume_ml', ubah jadi integer
            raw_duration = data.get("volume_ml")
            durasi = safe_int(raw_duration, default=0)
            jenis = "minum" 
            
        elif kategori == "tidur":
            # Ambil dari 'duration_hours' (float), konversi ke menit (int)
            raw_duration = data.get("duration_hours")
            hours = safe_float(raw_duration, default=0.0)
            durasi = int(hours * 60)
            jenis = "tidur" 
            
        elif kategori == "olahraga":
            # Ambil dari 'duration' (menit)
            raw_duration = data.get("duration")
            durasi = safe_int(raw_duration, default=0)
            intensitas = trim_string(data.get("intensity")) or "Sedang"
            jenis = trim_string(data.get("type")).lower()

            # HITUNG KALORI
            kalori_terbakar = Aktivitas.hitung_kalori_olahraga(durasi, intensitas)
        else:
            self.tampilkanError("Kategori aktivitas tidak valid.")
            return

        catatan = trim_string(data.get("note")) or None
        tanggal = get_current_date() 

        # Cek final
        if durasi <= 0:
            self.tampilkanError("Input durasi/volume aktivitas tidak valid.")
            return
        
        # Lanjutkan proses menyimpan aktivitas
        aktivitas = Aktivitas()
        try:
            aktivitas.set_aktivitas(jenis, durasi, tanggal)
            
            # SET KALORI KE MODEL
            if hasattr(aktivitas, "kalori"): 
                aktivitas.kalori = kalori_terbakar 
            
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
                except Exception as e:
                    # Menambahkan print error agar mudah dideteksi
                    print(f"Error sync progress: {e}") 

                try:
                    self.activity_saved.emit(user_id) # Memicu update TargetController
                except Exception:
                    pass

                self.kembaliKeList()
                self.refresh_list()
                self.tampilkanSukses("Aktivitas berhasil dicatat!")
                

        except ValidationError as e:
            self.tampilkanError(str(e))
        except Exception as e:
            self.tampilkanError(f"Terjadi kesalahan saat mencatat aktivitas: {e}")

    def simpanAktivitas(self, user_ID: int, aktivitas: Aktivitas) -> bool:
        """ Menyimpan aktivitas ke database """
        try:
            # Pastikan model Aktivitas punya kolom 'kalori'
            record = {
                "user_id": user_ID,
                "jenis": aktivitas.jenis,
                "durasi": aktivitas.durasi,
                "tanggal": aktivitas.tanggal,
                "intensitas": getattr(aktivitas, "intensitas", None),
                "catatan": getattr(aktivitas, "catatan", None),
                "kalori": getattr(aktivitas, "kalori", 0), # <--- Kirim Kalori ke model/DB
            }
            simpan_aktivitas = aktivitas.create(**record)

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
        # Total kalori yang dilihat di summary ini adalah total kalori dari semua aktivitas
        total_kalori = sum(atr.get("kalori", 0) for atr in data) 

        self.UI.update_summary_data (total_aktivitas, total_durasi, total_kalori)
        self.UI.clear_activity_list ()

        for atr in data:
            # Formatting durasi agar lebih jelas di UI list
            jenis = trim_string(atr.get("jenis", "")).lower()
            durasi = atr.get("durasi", 0)
            
            if jenis == "tidur":
                durasi_str = f"{round(durasi / 60, 1)} jam"
            elif jenis == "minum":
                durasi_str = f"{durasi} ml"
            else:
                durasi_str = f"{durasi} mnt"
            
            self.UI.add_activity_item (
                atr.get("tanggal", ""),
                jenis.title(),
                durasi_str, # Menggunakan string durasi yang sudah diformat
                atr.get("intensitas", "") or "-",
                f"{atr.get('kalori', 0) or 0} kkal", # Menggunakan string kalori yang sudah diformat
                atr.get("catatan", "") or "-"
            )

    def _sync_progress_for_date(self, user_id: int, tanggal: str):
        """
        Hitung agregat aktivitas untuk tanggal tertentu dan simpan ke tabel progress_data.
        Perbaikan: Logika agregasi diperbaiki dan tidak menimpa kolom progress lain.
        """
        if not user_id or not tanggal:
            return

        aktivitas_model = Aktivitas()
        progress_model = ProgressData()

        # Ambil semua aktivitas hari ini
        rows = aktivitas_model.get_by_date_range(user_id, tanggal, tanggal) or []
        
        # 1. Agregasi data
        total_durasi_olga = 0
        total_kalori_terbakar = 0
        
        for r in rows:
            jenis_aktivitas = r.get("jenis", "").lower() 
            durasi = r.get("durasi", 0) or 0 # Menit/Volume
            kalori = r.get("kalori", 0) or 0 # Kkal
            
            # HANYA agregasi Durasi dan Kalori dari aktivitas Olahraga/yang membakar kalori
            # Durasi Minum dan Tidur TIDAK termasuk dalam Durasi Aktif di tabel progress_data
            if kalori > 0 and jenis_aktivitas not in ("minum", "tidur"):
                total_durasi_olga += durasi 
                total_kalori_terbakar += kalori

        data_update = {
            "durasi": total_durasi_olga, 
            "kalori": total_kalori_terbakar
        }
        
        # 2. Update atau Buat record di progress_data
        
        # ** PERBAIKAN DI SINI: Menggunakan find_one_by_fields **
        # Asumsi progress_model.find_one_by_fields tersedia dan mengembalikan dict/None
        existing_record = progress_model.find_one_by_fields(
            user_id=user_id, tanggal=tanggal
        )
        
        if existing_record:
            progress_id = existing_record.get("progress_id") or existing_record.get("id")
            if progress_id:
                # Update hanya field durasi dan kalori
                progress_model.update(progress_id, data_update) 
            
        else:
            # Buat record baru
            progress_model.create(user_id=user_id, tanggal=tanggal, **data_update) 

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