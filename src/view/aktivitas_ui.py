import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, 
                             QHBoxLayout, QScrollArea, QFrame, QLineEdit, QPushButton, QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt
from sidebar_ui import SidebarNavigation as Sidebar

class AktivitasUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Aktivitas")
        self.resize(1280, 800)
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                color: #000000;
                font-family: 'Segoe UI', sans-serif;
                border: none;
            };
            QLabel {
                color: #000000;
                border: none;
            }
            QLineEdit {
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding-left: 10px;
                background: #FAFAFA;
                height: 40px;
            }
            QLineEdit:focus {
                border: 1px solid #2196F3;
                background: #FFFFFF;
            }
        """)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. Sidebar
        self.sidebar = Sidebar()
        self.sidebar.set_active_menu("Aktivitas")
        main_layout.addWidget(self.sidebar)

        # 2. Content
        self.setup_content_area()
        main_layout.addWidget(self.scroll_area)
        
    def setup_content_area(self):
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("border: none; background-color: #FAFAFA;")
        
        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #FAFAFA;")
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(40, 40, 40, 40)
        self.content_layout.setSpacing(20)

        # --- Header ---
        lbl_title = QLabel("Aktivitas")
        lbl_title.setStyleSheet("font-size: 24px; font-weight: bold; color: #212121;")
        self.content_layout.addWidget(lbl_title)

        # --- Top Summary Cards ---
        self.create_summary_section()

        self.content_layout.addSpacing(10)

        # --- Histori Section ---
        lbl_hist = QLabel("Histori Aktivitas")
        lbl_hist.setStyleSheet("font-size: 18px; font-weight: bold; color: #424242;")
        self.content_layout.addWidget(lbl_hist)

        # --- Toolbar (Search, Filter, Add Button) ---
        self.create_toolbar_section()

        # --- List Header (Judul Kolom) ---
        self.create_list_header()
        
        # --- List Items Container (Wadah Dinamis) ---
        self.list_layout = QVBoxLayout()
        self.list_layout.setSpacing(0)
        self.list_layout.setContentsMargins(0, 0, 0, 0)
        
        self.content_layout.addLayout(self.list_layout)
        self.content_layout.addStretch()

        self.scroll_area.setWidget(content_widget)

    def create_summary_section(self):
        summary_layout = QHBoxLayout()
        summary_layout.setSpacing(20)

        # Simpan label nilai ke self agar bisa diupdate controller
        c1, self.lbl_total_act = self._make_summary_card("Total Aktivitas", "0", "Aktivitas")
        c2, self.lbl_total_dur = self._make_summary_card("Total Durasi", "0", "Menit")
        c3, self.lbl_total_cal = self._make_summary_card("Kalori Terbakar", "0", "kkal")
        
        summary_layout.addWidget(c1)
        summary_layout.addWidget(c2)
        summary_layout.addWidget(c3)
        
        self.content_layout.addLayout(summary_layout)

    def create_toolbar_section(self):
        toolbar = QHBoxLayout()
        
        # Search Bar
        self.inp_search = QLineEdit()
        self.inp_search.setPlaceholderText("🔍 Cari Aktivitas...")
        self.inp_search.setFixedWidth(300)
        toolbar.addWidget(self.inp_search)

        # Filter Button (Optional)
        self.btn_filter = QPushButton(" Filter")
        self.btn_filter.setFixedSize(90, 42)
        self.btn_filter.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_filter.setStyleSheet("""
            QPushButton { background: white; border: 1px solid #E0E0E0; border-radius: 8px; font-weight: bold; color: #616161; }
            QPushButton:hover { background: #F5F5F5; border: 1px solid #BDBDBD; }
        """)
        toolbar.addWidget(self.btn_filter)

        toolbar.addStretch()

        # Add Button
        self.btn_add = QPushButton("+ Tambah Aktivitas")
        self.btn_add.setFixedSize(160, 42)
        self.btn_add.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_add.setStyleSheet("""
            QPushButton { background-color: #4CAF50; color: white; font-weight: bold; border-radius: 21px; font-size: 13px; }
            QPushButton:hover { background-color: #43A047; }
        """)
        toolbar.addWidget(self.btn_add)
        
        self.content_layout.addLayout(toolbar)

    def create_list_header(self):
        header_frame = QFrame()
        header_frame.setStyleSheet("background-color: #F5F5F5; border-radius: 5px;")
        header_frame.setFixedHeight(40)
        
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(20, 0, 20, 0)
        
        def style_h(text, width):
            l = QLabel(text)
            l.setFixedWidth(width)
            l.setStyleSheet("font-weight: bold; color: #757575; font-size: 13px;")
            return l

        self.col_widths = [180, 180, 100, 100, 100] 

        header_layout.addWidget(style_h("Tanggal", self.col_widths[0]))
        header_layout.addWidget(style_h("Tipe Aktivitas", self.col_widths[1]))
        header_layout.addWidget(style_h("Durasi", self.col_widths[2]))
        header_layout.addWidget(style_h("Intensitas", self.col_widths[3]))
        header_layout.addWidget(style_h("Kalori", self.col_widths[4]))
        
        # Kolom Catatan (Flexible width)
        l_note = QLabel("Catatan")
        l_note.setStyleSheet("font-weight: bold; color: #757575; font-size: 13px;")
        header_layout.addWidget(l_note)

        self.content_layout.addWidget(header_frame)

    # --- HELPER PRIVATE METHODS ---

    def _make_summary_card(self, title, value, unit):
        card = QFrame()
        card.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
        card.setFixedHeight(100)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 15, 20, 15)
        
        l_title = QLabel(title)
        l_title.setStyleSheet("font-size: 12px; font-weight: bold; color: #757575;")
        layout.addWidget(l_title)
        
        val_row = QHBoxLayout()
        
        l_val = QLabel(value)
        l_val.setStyleSheet("font-size: 28px; font-weight: 800; color: #212121;")
        
        l_unit = QLabel(unit)
        l_unit.setStyleSheet("font-size: 14px; color: #9E9E9E; margin-bottom: 5px;")
        l_unit.setAlignment(Qt.AlignmentFlag.AlignBottom)
        
        val_row.addWidget(l_val)
        val_row.addWidget(l_unit)
        val_row.addStretch()
        
        layout.addLayout(val_row)
        return card, l_val

    # --- PUBLIC METHODS (CONTROLLER API) ---

    def update_summary_data(self, total_act, total_dur, total_cal):
        """Update angka pada kartu ringkasan di atas"""
        self.lbl_total_act.setText(str(total_act))
        self.lbl_total_dur.setText(str(total_dur))
        self.lbl_total_cal.setText(str(total_cal))

    def clear_activity_list(self):
        """Menghapus semua item di list (berguna sebelum refresh data)"""
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def add_activity_item(self, date, act_type, duration, intensity, calories, note):
        """Menambahkan satu baris aktivitas ke dalam list"""
        row_widget = QFrame()
        row_widget.setStyleSheet("background-color: white; border-bottom: 1px solid #EEEEEE;")
        row_widget.setFixedHeight(70)
        
        layout = QHBoxLayout(row_widget)
        layout.setContentsMargins(20, 0, 20, 0)
        
        # 1. Tanggal
        l_date = QLabel(date)
        l_date.setFixedWidth(self.col_widths[0])
        l_date.setStyleSheet("color: #616161;")
        layout.addWidget(l_date)
        
        # 2. Tipe
        l_type = QLabel(act_type)
        l_type.setFixedWidth(self.col_widths[1])
        l_type.setStyleSheet("font-weight: bold; color: #212121;")
        layout.addWidget(l_type)
        
        # 3. Durasi (Badge Style)
        l_dur = QLabel(f"{duration} m")
        l_dur.setFixedWidth(60)
        l_dur.setAlignment(Qt.AlignmentFlag.AlignCenter)
        l_dur.setStyleSheet("""
            background-color: #E3F2FD; color: #1565C0; 
            border-radius: 6px; padding: 4px; font-weight: bold; font-size: 12px;
        """)
        
        # Wadah durasi
        dur_container = QWidget()
        dur_container.setFixedWidth(self.col_widths[2])
        dur_layout = QHBoxLayout(dur_container)
        dur_layout.setContentsMargins(0,0,0,0)
        dur_layout.addWidget(l_dur)
        dur_layout.addStretch()
        layout.addWidget(dur_container)
        
        # 4. Intensitas (Badge Style)
        # Warna badge berdasarkan intensitas
        color_map = {
            "Rendah": ("#E8F5E9", "#2E7D32"), # Hijau
            "Sedang": ("#FFF3E0", "#EF6C00"), # Orange
            "Tinggi": ("#FFEBEE", "#C62828")  # Merah
        }
        bg_col, txt_col = color_map.get(intensity, ("#F5F5F5", "#616161"))
        
        l_int = QLabel(intensity)
        l_int.setFixedWidth(70)
        l_int.setAlignment(Qt.AlignmentFlag.AlignCenter)
        l_int.setStyleSheet(f"""
            background-color: {bg_col}; color: {txt_col};
            border-radius: 12px; padding: 4px; font-size: 12px;
        """)
        
        int_container = QWidget()
        int_container.setFixedWidth(self.col_widths[3])
        int_layout = QHBoxLayout(int_container)
        int_layout.setContentsMargins(0,0,0,0)
        int_layout.addWidget(l_int)
        int_layout.addStretch()
        layout.addWidget(int_container)
        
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
        
        self.list_layout.addWidget(row_widget)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AktivitasUI()
    
    # --- SIMULASI CONTROLLER ---
    
    # 1. Update Summary
    window.update_summary_data(12, 450, 2100)
    
    # 2. Populate List (Simulasi data dari database)
    data_dummy = [
        ("Senin, 20 Nov 2025", "Lari Pagi", 30, "Tinggi", 300, "Keliling komplek 2x"),
        ("Senin, 20 Nov 2025", "Yoga", 45, "Rendah", 120, "Fokus pernapasan"),
        ("Selasa, 21 Nov 2025", "Angkat Beban", 60, "Sedang", 250, "Leg day, cukup melelahkan"),
        ("Rabu, 22 Nov 2025", "Bersepeda", 40, "Sedang", 200, "Ke taman kota"),
    ]
    
    window.clear_activity_list()
    
    for item in data_dummy:
        window.add_activity_item(*item)
        
    window.show()
    sys.exit(app.exec())