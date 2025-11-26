import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QScrollArea, QFrame, QLineEdit, QPushButton, QSizePolicy,
    QMenu
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from views.sidebar_ui import SidebarNavigation as Sidebar
from views.components import BackButton


class AktivitasUI(QWidget):
    """
    Halaman Aktivitas Healthy Buddy.

    Layout:
    - Header dengan Back button
    - 3 kartu ringkasan
    - Histori Aktivitas + search + Filter + Tambah Aktivitas
    - Tabel histori aktivitas
    """
    
    back_clicked = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Aktivitas")
        self.resize(1280, 800)

        # data & filter
        self.activities = []          # list of dict aktivitas
        self.current_filter = "Semua"

        # lebar kolom tabel
        self.col_widths = [190, 160, 90, 120, 120]

        self.setup_styles()
        self.setup_ui()

    # =================== GLOBAL STYLE ===================

    def setup_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #F8F9FA;
                color: #000000;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                border: none;
            }
            QLineEdit {
                background-color: #FFFFFF;
                border: 1px solid #E0E0E0;
                border-radius: 20px;
                padding: 10px 14px;
                font-size: 13px;
                color: #424242;
            }
            QLineEdit:focus {
                border: 1px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)

    # ======================= ROOT UI =======================

    def setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Konten (scroll)
        self.setup_content_area()
        main_layout.addWidget(self.scroll_area)

    def setup_content_area(self):
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #F8F9FA;
            }
            QScrollBar:vertical {
                width: 10px;
                background: #E0E0E0;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #2196F3;
                border-radius: 5px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #1976D2;
            }
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)

        content_widget = QWidget()
        self.scroll_area.setWidget(content_widget)

        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(45, 40, 45, 40)
        self.content_layout.setSpacing(24)

        # Header
        self.create_header_section()

        # Ringkasan 3 kartu
        self.create_summary_section()

        # Histori + toolbar
        self.create_history_header()
        self.create_toolbar_section()

        # Tabel histori
        self.create_table_section()

        self.content_layout.addStretch()

    # ==================== SECTIONS ====================

    def create_header_section(self):
        header_layout = QHBoxLayout()
        header_layout.setSpacing(20)
        
        back_btn = BackButton()
        back_btn.clicked.connect(self.back_clicked.emit)
        header_layout.addWidget(back_btn)
        
        title = QLabel("Aktivitas")
        title.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        self.content_layout.addLayout(header_layout)

    def create_summary_section(self):
        wrapper = QHBoxLayout()
        wrapper.setSpacing(18)

        # Kartu Total Aktivitas
        card1, self.lbl_total_aktivitas, self.lbl_total_akt_suffix = self._make_summary_card(
            "Total Aktivitas", "0", "Aktivitas"
        )
        # Kartu Total Durasi
        card2, self.lbl_total_durasi, self.lbl_total_dur_suffix = self._make_summary_card(
            "Total Durasi", "0", "Menit"
        )
        # Kartu Kalori Terbakar
        card3, self.lbl_total_kalori, self.lbl_total_kal_suffix = self._make_summary_card(
            "Kalori Terbakar", "0", "kkal"
        )

        wrapper.addWidget(card1)
        wrapper.addWidget(card2)
        wrapper.addWidget(card3)

        self.content_layout.addLayout(wrapper)

    def create_history_header(self):
        lbl = QLabel("Histori Aktivitas")
        lbl.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        lbl.setStyleSheet("color: #424242; margin-top: 10px;")
        self.content_layout.addWidget(lbl)

    def create_toolbar_section(self):
        toolbar = QHBoxLayout()
        toolbar.setSpacing(12)

        # Search icon + input
        search_wrapper = QHBoxLayout()
        search_wrapper.setSpacing(6)

        search_icon = QLabel("🔍")
        search_icon.setFont(QFont("Segoe UI Emoji", 14))
        search_icon.setFixedWidth(24)
        search_icon.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)

        self.inp_search = QLineEdit()
        self.inp_search.setPlaceholderText("Cari Aktivitas...")
        self.inp_search.setFixedWidth(260)
        self.inp_search.textChanged.connect(self.apply_filters)

        search_wrapper.addWidget(search_icon)
        search_wrapper.addWidget(self.inp_search)

        search_container = QWidget()
        search_container.setLayout(search_wrapper)

        toolbar.addWidget(search_container)
        toolbar.addStretch()

        # Tombol Filter (dengan QMenu)
        self.btn_filter = QPushButton("Filter")
        self.btn_filter.setFixedSize(90, 42)
        self.btn_filter.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_filter.setStyleSheet("""
            QPushButton {
                background: white;
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                font-weight: bold;
                color: #616161;
            }
            QPushButton:hover {
                background: #F5F5F5;
                border: 1px solid #BDBDBD;
            }
        """)
        toolbar.addWidget(self.btn_filter)

        # Menu pilihan filter intensitas
        self.filter_menu = QMenu(self)
        for label in ["Semua", "Rendah", "Sedang", "Tinggi"]:
            self.filter_menu.addAction(label)

        self.btn_filter.clicked.connect(
            lambda: self.filter_menu.exec(
                self.btn_filter.mapToGlobal(self.btn_filter.rect().bottomLeft())
            )
        )
        self.filter_menu.triggered.connect(self.on_filter_selected)

        # Tombol Tambah Aktivitas (hijau di kanan)
        self.btn_tambah = QPushButton("+ Tambah Aktivitas")
        self.btn_tambah.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_tambah.setFixedSize(160, 46)
        self.btn_tambah.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.btn_tambah.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border-radius: 23px;
                font-weight: bold;
                border: none;
            }
            QPushButton:hover { background-color: #43A047; }
            QPushButton:pressed { background-color: #388E3C; }
        """)
        toolbar.addWidget(self.btn_tambah)

        self.content_layout.addLayout(toolbar)

    def create_table_section(self):
        table_card = QFrame()
        table_card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 18px;
                border: none;            /* sebelumnya ada border: 1px ... */
            }
        """)
        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(0, 0, 0, 0)
        table_layout.setSpacing(0)

        # Header row
        header = QFrame()
        header.setFixedHeight(48)
        header.setStyleSheet("""
            QFrame {
                background-color: #F5F5F5;
                border-radius: 18px 18px 0 0;
                border: none;
            }
        """)
        h_layout = QHBoxLayout(header)
        h_layout.setContentsMargins(20, 0, 20, 0)

        headers = ["Tanggal", "Tipe Aktivitas", "Durasi", "Intensitas", "Kalori", "Catatan"]
        aligns = [Qt.AlignmentFlag.AlignLeft] * 6

        for i, (text, align) in enumerate(zip(headers, aligns)):
            label = QLabel(text)
            label.setStyleSheet("font-weight: bold; color: #616161;")
            if i < 5:
                label.setFixedWidth(self.col_widths[i])
            label.setAlignment(align | Qt.AlignmentFlag.AlignVCenter)
            h_layout.addWidget(label)

        table_layout.addWidget(header)

        # Container list
        list_container = QWidget()
        self.list_layout = QVBoxLayout(list_container)
        self.list_layout.setContentsMargins(0, 0, 0, 0)
        self.list_layout.setSpacing(0)

        table_layout.addWidget(list_container)

        self.content_layout.addWidget(table_card)

    # ================== SUMMARY CARD HELPER ==================

    def _make_summary_card(self, title, value, suffix):
        """
        Kartu ringkasan yang bersih:
        - tanpa garis kotak yang mengganggu
        """
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 18px;
                border: none;            /* hilangkan garis luar */
            }
        """)
        card.setFixedHeight(120)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 18, 24, 18) 
        layout.setSpacing(10)

        lbl_title = QLabel(title)
        lbl_title.setStyleSheet("""
            font-size: 13px;
            font-weight: bold;
            color: #757575;
        """)

        value_layout = QHBoxLayout()
        value_layout.setSpacing(8)

        lbl_value = QLabel(value)
        lbl_value.setStyleSheet("""
            font-size: 28px;
            font-weight: 800;
            color: #000000;
        """)

        lbl_suffix = QLabel(suffix)
        lbl_suffix.setStyleSheet("""
            background-color: #F3F4F6;
            border-radius: 14px;
            padding: 4px 12px;
            color: #757575;
            font-size: 12px;
        """)

        value_layout.addWidget(lbl_value)
        value_layout.addWidget(lbl_suffix)
        value_layout.addStretch()

        layout.addWidget(lbl_title)
        layout.addLayout(value_layout)

        return card, lbl_value, lbl_suffix

    # ==================== DATA & FILTER ====================

    def clear_activity_list(self):
        """Hapus semua baris dan reset data aktivitas + filter."""
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
        self.activities = []
        self.current_filter = "Semua"
        self.btn_filter.setText("Filter")
        self.inp_search.clear()

    def _clear_only_widgets(self):
        """Hapus semua baris dari layout, tapi tidak mengubah self.activities."""
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def add_activity_item(self, date, act_type, duration, intensity, calories, note):
        """
        Tambahkan satu aktivitas ke data. Controller cukup memanggil fungsi ini
        berulang kali untuk mengisi tabel.
        """
        activity = {
            "date": date,
            "type": act_type,
            "duration": duration,
            "intensity": intensity,
            "calories": calories,
            "note": note,
        }
        self.activities.append(activity)
        self.apply_filters()  # render sesuai filter & search

    def _create_activity_row(self, activity: dict) -> QFrame:
        """Buat 1 baris widget histori aktivitas."""
        date = activity["date"]
        act_type = activity["type"]
        duration = activity["duration"]
        intensity = activity["intensity"]
        calories = activity["calories"]
        note = activity["note"]

        row = QFrame()
        row.setFixedHeight(70)
        row.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 0px;                
                border-top: none;
                border-left: none;
                border-right: none;
                border-bottom: 1px solid #F0F0F0;   
            }
        """)

        layout = QHBoxLayout(row)
        layout.setContentsMargins(20, 0, 20, 0)
        layout.setSpacing(0)

        # 1. Tanggal
        l_date = QLabel(date)
        l_date.setFixedWidth(self.col_widths[0])
        l_date.setStyleSheet("color: #616161;")
        layout.addWidget(l_date)

        # 2. Tipe Aktivitas
        l_type = QLabel(act_type)
        l_type.setFixedWidth(self.col_widths[1])
        l_type.setStyleSheet("font-weight: bold; color: #212121;")
        layout.addWidget(l_type)

        # 3. Durasi (badge biru muda)
        dur_badge = QLabel(f"{duration} m")
        dur_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        dur_badge.setFixedWidth(60)
        dur_badge.setStyleSheet("""
            background-color: #E3F2FD;
            color: #1565C0;
            border-radius: 8px;
            padding: 4px;
            font-weight: bold;
            font-size: 12px;
        """)
        dur_box = QWidget()
        dur_box.setFixedWidth(self.col_widths[2])
        dur_layout = QHBoxLayout(dur_box)
        dur_layout.setContentsMargins(0, 0, 0, 0)
        dur_layout.addWidget(dur_badge)
        dur_layout.addStretch()
        layout.addWidget(dur_box)

        # 4. Intensitas (badge warna)
        color_map = {
            "Rendah": ("#E8F5E9", "#2E7D32"),
            "Sedang": ("#FFF3E0", "#EF6C00"),
            "Tinggi": ("#FFEBEE", "#C62828"),
        }
        bg_col, txt_col = color_map.get(intensity, ("#F5F5F5", "#616161"))

        int_badge = QLabel(intensity)
        int_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        int_badge.setFixedWidth(70)
        int_badge.setStyleSheet(f"""
            background-color: {bg_col};
            color: {txt_col};
            border-radius: 14px;
            padding: 4px 6px;
            font-size: 12px;
        """)
        int_box = QWidget()
        int_box.setFixedWidth(self.col_widths[3])
        int_layout = QHBoxLayout(int_box)
        int_layout.setContentsMargins(0, 0, 0, 0)
        int_layout.addWidget(int_badge)
        int_layout.addStretch()
        layout.addWidget(int_box)

        # 5. Kalori
        l_cal = QLabel(f"{calories} kkal")
        l_cal.setFixedWidth(self.col_widths[4])
        l_cal.setStyleSheet("color: #616161;")
        layout.addWidget(l_cal)

        # 6. Catatan
        l_note = QLabel(note)
        l_note.setStyleSheet("color: #424242; font-style: italic;")
        l_note.setWordWrap(True)
        layout.addWidget(l_note)

        return row

    def on_filter_selected(self, action):
        """Saat user memilih opsi dari menu filter."""
        self.current_filter = action.text()
        if self.current_filter == "Semua":
            self.btn_filter.setText("Filter")
        else:
            self.btn_filter.setText(self.current_filter)
        self.apply_filters()

    def apply_filters(self):
        """Render ulang tabel berdasarkan filter & teks pencarian."""
        self._clear_only_widgets()

        keyword = self.inp_search.text().strip().lower()

        for act in self.activities:
            # filter intensitas
            if self.current_filter != "Semua" and act["intensity"] != self.current_filter:
                continue

            # filter keyword (pencarian di tanggal, tipe, note)
            if keyword:
                join_text = f"{act['date']} {act['type']} {act['note']}".lower()
                if keyword not in join_text:
                    continue

            row_widget = self._create_activity_row(act)
            self.list_layout.addWidget(row_widget)

    # =============== RINGKASAN (UNTUK CONTROLLER) ===============

    def update_summary_data(self, total_akt, total_durasi, total_kalori):
        self.lbl_total_aktivitas.setText(str(total_akt))
        self.lbl_total_durasi.setText(str(total_durasi))
        self.lbl_total_kalori.setText(str(total_kalori))


# ================= DEMO STANDALONE =================

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = AktivitasUI()

    # contoh data
    w.update_summary_data(8, 320, 1500)
    w.add_activity_item("Senin, 20 Nov 2025", "Lari Pagi", 30, "Tinggi", 300, "Latihan cardio pagi")
    w.add_activity_item("Senin, 20 Nov 2025", "Yoga", 45, "Rendah", 120, "Relaksasi dan stretching")
    w.add_activity_item("Selasa, 21 Nov 2025", "Angkat Beban", 60, "Sedang", 250, "Leg day workout")

    w.show()
    sys.exit(app.exec())
