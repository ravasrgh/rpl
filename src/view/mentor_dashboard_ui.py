import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, 
    QHBoxLayout, QScrollArea, QFrame, QGridLayout, 
    QProgressBar, QSizePolicy
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor

# Handling import sidebar secara aman
try:
    from sidebar_mentor_ui import MentorSidebar 
except ImportError:
    try:
        from .sidebar_mentor_ui import MentorSidebar
    except ImportError:
        print("Error: sidebar_mentor_ui.py tidak ditemukan.")
        sys.exit(1)

class MentorDashboardUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Mentor Dashboard")
        self.resize(1280, 900)
        
        # Updated Stylesheet for better visibility
        self.setStyleSheet("""
            QWidget {
                background-color: #F8F9FA;
                color: #000000;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                border: none;
                color: #000000;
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

        # --- DATA STORAGE FOR CONTROLLER ACCESS ---
        # Struktur: self.student_widgets['NamaSiswa']['NamaStatistik'] = {object widget}
        self.student_widgets = {} 

        # Main Layout (Horizontal)
        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # 1. Sidebar Mentor
        self.sidebar = MentorSidebar()
        self.sidebar.set_active_menu("Dashboard") 
        self.main_layout.addWidget(self.sidebar)

        # 2. Area Konten (Scrollable)
        self.setup_content_area()

    def setup_content_area(self):
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        
        # Style Scrollbar diperbarui agar konsisten dengan halaman lain
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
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
            /* horizontal scrollbar disembunyikan */
            QScrollBar:horizontal {
                height: 0;
            }
        """)
        
        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #F9FAFB;")
        
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(40, 40, 40, 40)
        self.content_layout.setSpacing(24)

        # --- A. Header Banner ---
        self.create_banner()

        # --- B. Split Layout (Fayyaz vs Nathan) ---
        split_layout = QHBoxLayout()
        split_layout.setSpacing(24)

        # Kolom Kiri: Fayyaz (Detailed Stats)
        left_column = self.create_student_column(
            student_name="Fayyaz", 
            stats_type="detailed", 
            chart_title="Tren Langkah",
            chart_color="#4CAF50",
            # Definisi data awal (Placeholder)
            initial_data=[
                ("Langkah", "0", "/ 10.000", 0, "Menunggu data...", "#4CAF50"),
                ("Minum", "0", "/ 10.000 ml", 0, "Menunggu data...", "#2196F3"),
                ("Tidur", "0", "/ 8 jam", 0, "Menunggu data...", "#9C27B0"),
                ("Kalori", "0", "/ 600 kkal", 0, "Menunggu data...", "#FF9800")
            ]
        )
        
        # Kolom Kanan: Nathan (Simple Stats)
        right_column = self.create_student_column(
            student_name="Nathan", 
            stats_type="simple",   
            chart_title="Tren Tidur",
            chart_color="#7986CB",
            initial_data=[
                ("Hari Aktif", "0", "Hari"),
                ("Total Langkah", "0", "Langkah"),
                ("Rata-rata Tidur", "0", "Jam"),
                ("Target Terpenuhi", "0", "Terpenuhi")
            ]
        )

        split_layout.addLayout(left_column, stretch=1)
        split_layout.addLayout(right_column, stretch=1)

        self.content_layout.addLayout(split_layout)
        self.content_layout.addStretch()

        scroll_area.setWidget(content_widget)
        self.main_layout.addWidget(scroll_area)

    def create_banner(self):
        """Banner Selamat Datang"""
        banner = QFrame()
        banner.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 16px;
            }
        """)
        banner.setFixedHeight(140)
        layout = QVBoxLayout(banner)
        layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        layout.setContentsMargins(32, 0, 32, 0)
        layout.setSpacing(4)
        
        # Disimpan ke self agar bisa diubah nama mentornya
        self.lbl_welcome = QLabel("Selamat datang, Mentor!")
        self.lbl_welcome.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        self.lbl_welcome.setStyleSheet("color: #212121;")
        
        lbl_desc = QLabel("Berikut Progress Anak bimbingan kamu hari ini.")
        lbl_desc.setFont(QFont("Segoe UI", 11))
        lbl_desc.setStyleSheet("color: #757575;")
        
        layout.addWidget(self.lbl_welcome)
        layout.addWidget(lbl_desc)
        
        self.content_layout.addWidget(banner)

    def create_student_column(self, student_name, stats_type, chart_title, chart_color, initial_data):
        """Membuat kolom layout untuk satu siswa dan meregistrasikan widgetnya"""
        
        # Inisialisasi storage untuk siswa ini
        self.student_widgets[student_name] = {}

        layout = QVBoxLayout()
        layout.setSpacing(16)

        # Label Header Kolom
        lbl_name = QLabel(f"Progress Report {student_name}")
        lbl_name.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        lbl_name.setStyleSheet("color: #424242; margin-bottom: 8px;")
        lbl_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(lbl_name)

        # Grid Statistik
        grid = QGridLayout()
        grid.setSpacing(16)

        if stats_type == "detailed":
            # Loop data awal untuk membuat kartu dan menyimpannya
            # initial_data structure: (Title, Val, Sub, Pct, Foot, Color)
            for i, data in enumerate(initial_data):
                title, val, sub, pct, foot, col = data
                
                # Buat Kartu & Ambil Referensi Widget
                card, widgets = self.card_progress(title, val, sub, pct, foot, col)
                
                # Simpan referensi widget ke dictionary utama
                self.student_widgets[student_name][title] = widgets
                
                # Tambahkan ke grid (2 kolom)
                row, col_pos = divmod(i, 2)
                grid.addWidget(card, row, col_pos)
        
        else:
            # Nathan (Simple Stat)
            # initial_data structure: (Title, Val, Unit)
            for i, data in enumerate(initial_data):
                title, val, unit = data
                
                # Buat Kartu & Ambil Referensi Widget
                card, widgets = self.card_simple(title, val, unit)
                
                # Simpan referensi widget
                self.student_widgets[student_name][title] = widgets
                
                row, col_pos = divmod(i, 2)
                grid.addWidget(card, row, col_pos)

        layout.addLayout(grid)

        # Chart Card (Placeholder untuk sekarang)
        layout.addWidget(self.card_chart(chart_title, chart_color))

        return layout

    # --- Helper: Komponen UI Kartu (Modified to Return Widgets) ---

    def card_progress(self, title, val_main, val_sub, percent, footer_text, color_hex):
        """
        Kartu statistik dengan progress bar.
        Returns: (QFrame_Card, Dictionary_of_Widgets)
        """
        card = QFrame()
        card.setStyleSheet("background-color: #FFFFFF; border-radius: 12px; border: 1px solid #EEEEEE;")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(8)

        # Title
        lbl_title = QLabel(title)
        lbl_title.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        lbl_title.setStyleSheet("color: #212121;")
        layout.addWidget(lbl_title)

        # Value Row
        row_val = QHBoxLayout()
        row_val.setSpacing(4)
        
        l_big = QLabel(val_main)
        l_big.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        
        l_small = QLabel(val_sub)
        l_small.setFont(QFont("Segoe UI", 10))
        l_small.setStyleSheet("color: #757575; padding-top: 8px;")
        
        row_val.addWidget(l_big)
        row_val.addWidget(l_small)
        row_val.addStretch()
        layout.addLayout(row_val)

        # Progress Bar
        pbar = QProgressBar()
        pbar.setFixedHeight(6)
        pbar.setTextVisible(False)
        pbar.setValue(percent)
        pbar.setStyleSheet(f"""
            QProgressBar {{
                background-color: #F5F5F5;
                border-radius: 3px;
                border: none;
            }}
            QProgressBar::chunk {{
                background-color: {color_hex};
                border-radius: 3px;
            }}
        """)
        layout.addWidget(pbar)

        # Footer Text
        l_foot = QLabel(footer_text)
        l_foot.setFont(QFont("Segoe UI", 9))
        l_foot.setStyleSheet("color: #9E9E9E;")
        layout.addWidget(l_foot)

        # Return Tuple: (Widget Fisik, Widget Logik)
        widgets_ref = {
            "val": l_big,
            "sub": l_small,
            "pbar": pbar,
            "footer": l_foot
        }
        return card, widgets_ref

    def card_simple(self, title, val_main, unit):
        """
        Kartu statistik angka besar.
        Returns: (QFrame_Card, Dictionary_of_Widgets)
        """
        card = QFrame()
        card.setStyleSheet("background-color: #FFFFFF; border-radius: 12px; border: 1px solid #EEEEEE;")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        lbl_title = QLabel(title)
        lbl_title.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        layout.addWidget(lbl_title)
        
        # Value Row
        layout.addSpacing(10)
        row = QHBoxLayout()
        
        l_big = QLabel(val_main)
        l_big.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        
        l_unit = QLabel(unit)
        l_unit.setFont(QFont("Segoe UI", 11))
        l_unit.setStyleSheet("color: #616161; margin-left: 4px; padding-top: 8px;")
        
        row.addWidget(l_big)
        row.addWidget(l_unit)
        row.addStretch()
        
        layout.addLayout(row)
        layout.addStretch()
        
        widgets_ref = {
            "val": l_big,
            "unit": l_unit
        }
        return card, widgets_ref

    def card_chart(self, title, line_color):
        """Kartu placeholder grafik (Statis untuk saat ini)"""
        card = QFrame()
        card.setStyleSheet("background-color: #FFFFFF; border-radius: 12px; border: 1px solid #EEEEEE;")
        card.setMinimumHeight(240)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl_title = QLabel(title)
        lbl_title.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        layout.addWidget(lbl_title)
        
        chart_container = QFrame()
        chart_container.setStyleSheet("border: none;")
        v_chart = QVBoxLayout(chart_container)
        
        chart_frame = QFrame()
        chart_frame.setStyleSheet(f"""
            border-left: 2px solid #E0E0E0;
            border-bottom: 2px solid #E0E0E0;
            margin: 20px;
        """)
        chart_frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        
        lbl_ph = QLabel("Grafik Visualisasi")
        lbl_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_ph.setStyleSheet(f"color: {line_color}; font-weight: bold;")
        
        frame_layout = QVBoxLayout(chart_frame)
        frame_layout.addWidget(lbl_ph)
        
        v_chart.addWidget(chart_frame)
        layout.addWidget(chart_container)
        
        lbl_legend = QLabel("Update Terakhir: Baru saja")
        lbl_legend.setFont(QFont("Segoe UI", 9))
        lbl_legend.setStyleSheet("color: #9E9E9E; margin-left: 20px;")
        layout.addWidget(lbl_legend)
        
        return card

    # --- PUBLIC API METHODS (Untuk Controller) ---

    def set_mentor_name(self, name):
        self.lbl_welcome.setText(f"Selamat datang, Mentor {name}!")

    def update_progress_stat(self, student_name, stat_title, main_val, sub_val, progress, footer=""):
        """Mengupdate data pada kartu tipe Detailed (Progress Bar)"""
        try:
            widgets = self.student_widgets[student_name][stat_title]
            widgets['val'].setText(str(main_val))
            widgets['sub'].setText(str(sub_val))
            widgets['pbar'].setValue(int(progress))
            if footer:
                widgets['footer'].setText(footer)
        except KeyError:
            print(f"Error: Widget '{stat_title}' untuk siswa '{student_name}' tidak ditemukan.")

    def update_simple_stat(self, student_name, stat_title, main_val, unit=""):
        """Mengupdate data pada kartu tipe Simple"""
        try:
            widgets = self.student_widgets[student_name][stat_title]
            widgets['val'].setText(str(main_val))
            if unit:
                widgets['unit'].setText(unit)
        except KeyError:
            print(f"Error: Widget '{stat_title}' untuk siswa '{student_name}' tidak ditemukan.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Setup font global
    font = QFont("Segoe UI")
    font.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
    app.setFont(font)
    
    window = MentorDashboardUI()
    
    # --- SIMULASI CONTROLLER ---
    # 1. Ubah Nama Mentor
    window.set_mentor_name("Azzam")
    
    # 2. Update Data Fayyaz (Langkah & Minum)
    window.update_progress_stat("Fayyaz", "Langkah", "8.500", "/ 10.000", 85, "+20% dari minggu lalu")
    window.update_progress_stat("Fayyaz", "Minum", "2.500", "/ 3.000 ml", 80)
    
    # 3. Update Data Nathan (Total Langkah)
    window.update_simple_stat("Nathan", "Total Langkah", "72.000", "Langkah")
    window.update_simple_stat("Nathan", "Target Terpenuhi", "8", "Goals")
    
    window.show()
    sys.exit(app.exec())