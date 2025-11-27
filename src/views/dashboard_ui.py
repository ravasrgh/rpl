import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, 
                             QHBoxLayout, QScrollArea, QFrame, QGridLayout, QProgressBar)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from views.sidebar_ui import SidebarNavigation


class DashboardUI(QWidget):
    """Dashboard dengan Sidebar Navigation"""
    
    # Signals untuk navigasi (forward ke app.py)
    navigate_to_dashboard = pyqtSignal() 
    navigate_to_profile = pyqtSignal()
    navigate_to_aktivitas = pyqtSignal()
    navigate_to_progress = pyqtSignal()
    navigate_to_target = pyqtSignal()
    navigate_to_rekomendasi = pyqtSignal()
    navigate_to_notifikasi = pyqtSignal()
    navigate_to_settings = pyqtSignal()
    logout_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Dashboard")
        self.resize(1280, 800)
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                color: #000000;
                font-family: 'Segoe UI', sans-serif;
            }
            QScrollBar:vertical {
                border: none;
                background: #F5F5F5;
                width: 10px;
                margin: 0p
            }
            QScrollBar::handle:vertical {
                background: #BDBDBD;
                min-height: 20px;
                border-radius: 5px;
            }
        """)

        # Main Layout (Horizontal: Sidebar + Content)
        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # 1. Setup Sidebar
        self.setup_sidebar()
        
        # 2. Setup Content Area
        self.setup_content_area()
        
    def setup_sidebar(self):
        """Setup sidebar navigation dan connect signals"""
        self.sidebar = SidebarNavigation(show_full_menu=True)
        self.main_layout.addWidget(self.sidebar)
        
        # Connect sidebar signals ke dashboard signals
        self.sidebar.dashboard_clicked.connect(self.navigate_to_dashboard)
        self.sidebar.profile_clicked.connect(self.navigate_to_profile)
        self.sidebar.aktivitas_clicked.connect(self.navigate_to_aktivitas)
        self.sidebar.progress_clicked.connect(self.navigate_to_progress)
        self.sidebar.target_clicked.connect(self.navigate_to_target)
        self.sidebar.rekomendasi_clicked.connect(self.navigate_to_rekomendasi)
        self.sidebar.notification_clicked.connect(self.navigate_to_notifikasi)
        self.sidebar.settings_clicked.connect(self.navigate_to_settings)
        self.sidebar.logout_clicked.connect(self.logout_requested)
        
        # Set dashboard button as active
        self.sidebar.set_active_menu('Dashboard')
        
    def setup_content_area(self):
        """Mengatur area konten utama yang bisa discroll"""
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        # >>> tambahkan ini <<<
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
        """)

        
        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #FAFAFA;") # Sedikit abu-abu agar kartu terlihat menonjol
        
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(40, 40, 40, 40)
        self.content_layout.setSpacing(25)

        # --- A. Header Section ---
        self.lbl_title = QLabel("Dashboard")
        self.lbl_title.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        self.lbl_title.setStyleSheet("color: #212121;")
        self.content_layout.addWidget(self.lbl_title)

        # --- B. Welcome Banner ---
        self.create_welcome_banner()

        # --- C. Section: Target Harian ---
        lbl_target = QLabel("Target Harian")
        lbl_target.setStyleSheet("font-size: 18px; font-weight: bold; margin-top: 10px; color: #424242;")
        self.content_layout.addWidget(lbl_target)

        self.create_daily_target_grid()

        # --- D. Section: Grafik (Placeholder) ---
        self.create_charts_section()

        # --- E. Section: Laporan Mingguan ---
        lbl_report = QLabel("Laporan Mingguan")
        lbl_report.setStyleSheet("font-size: 18px; font-weight: bold; margin-top: 10px; color: #424242;")
        self.content_layout.addWidget(lbl_report)

        self.create_weekly_report_grid()

        self.content_layout.addStretch()

        scroll_area.setWidget(content_widget)
        self.main_layout.addWidget(scroll_area)

    def create_welcome_banner(self):
        banner = QFrame()
        banner.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF; 
                border-radius: 12px;
                border-left: 5px solid #2196F3;
                border-right: 1px solid #E0E0E0;
                border-top: 1px solid #E0E0E0;
                border-bottom: 1px solid #E0E0E0;
            }
        """)
        banner.setFixedHeight(100)
        layout = QVBoxLayout(banner)
        layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        layout.setContentsMargins(25, 20, 20, 20)
        
        self.lbl_welcome_user = QLabel("Selamat datang, User!") 
        self.lbl_welcome_user.setStyleSheet("font-size: 20px; font-weight: bold; color: #000000; border: none;")
        
        lbl_desc = QLabel("Berikut ringkasan kesehatanmu hari ini. Tetap semangat!")
        lbl_desc.setStyleSheet("font-size: 14px; color: #757575; border: none;")
        
        layout.addWidget(self.lbl_welcome_user)
        layout.addWidget(lbl_desc)
        self.content_layout.addWidget(banner)

    def create_daily_target_grid(self):
        grid = QGridLayout()
        grid.setSpacing(20)

        # --- PERUBAHAN DI SINI (Langkah -> Durasi Olahraga) ---
        # Kita ubah variable name dari steps ke duration agar rapi
        card_duration, self.lbl_duration_val, self.pbar_duration = self._make_stat_card(
            "Durasi Olahraga", "0 Menit", "Target: 60 Menit", 0, "#4CAF50"
        )
        
        # 2. Minum (Biru) - Tetap
        card_water, self.lbl_water_val, self.pbar_water = self._make_stat_card(
            "Air Minum", "0 ml", "Target: 2.500 ml", 0, "#2196F3"
        )
        
        # 3. Tidur (Ungu) - Tetap
        card_sleep, self.lbl_sleep_val, self.pbar_sleep = self._make_stat_card(
            "Tidur", "0 Jam", "Target: 8 Jam", 0, "#9C27B0"
        )
        
        # 4. Kalori (Oranye) - Tetap
        card_cal, self.lbl_cal_val, self.pbar_cal = self._make_stat_card(
            "Kalori", "0 kkal", "Target: 2.000 kkal", 0, "#FF9800"
        )

        grid.addWidget(card_duration, 0, 0) # Variable diganti card_duration
        grid.addWidget(card_water, 0, 1)
        grid.addWidget(card_sleep, 0, 2)
        grid.addWidget(card_cal, 0, 3)

        self.content_layout.addLayout(grid)

    def create_charts_section(self):
        layout = QHBoxLayout()
        layout.setSpacing(20)

        # Placeholder Grafik 1
        chart1 = self._make_chart_placeholder("Tren Aktivitas (7 Hari Terakhir)")
        # Placeholder Grafik 2
        chart2 = self._make_chart_placeholder("Kualitas Tidur")

        layout.addWidget(chart1)
        layout.addWidget(chart2)
        self.content_layout.addLayout(layout)

    def create_weekly_report_grid(self):
        grid = QGridLayout()
        grid.setSpacing(20)

        # Simpan label value ke self
        c1, self.lbl_rpt_active = self._make_simple_card("Hari Aktif", "0", "Hari")
        
        # --- PERUBAHAN DI SINI (Total Langkah -> Total Durasi) ---
        c2, self.lbl_rpt_duration = self._make_simple_card("Total Durasi", "0", "Menit")
        
        c3, self.lbl_rpt_sleep = self._make_simple_card("Rata-rata Tidur", "0", "Jam")
        c4, self.lbl_rpt_target = self._make_simple_card("Target Tercapai", "0", "Kali")

        grid.addWidget(c1, 0, 0)
        grid.addWidget(c2, 0, 1)
        grid.addWidget(c3, 0, 2)
        grid.addWidget(c4, 0, 3)

        self.content_layout.addLayout(grid)
    # --- HELPER FUNCTIONS (Internal use) ---
    
    def _make_stat_card(self, title, value, subtext, progress, color):
        """Membuat kartu statistik dengan progress bar.
           Returns: (WidgetCard, LabelValue, ProgressBar)"""
        card = QFrame()
        card.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
        card.setMinimumHeight(130)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        l_title = QLabel(title)
        l_title.setStyleSheet("font-weight: bold; font-size: 13px; color: #616161; border: none;")
        
        # Value (Ini yang akan diupdate)
        l_val = QLabel(value)
        l_val.setStyleSheet("font-weight: 800; font-size: 26px; color: #212121; border: none;")
        
        # Progress Bar
        p_bar = QProgressBar()
        p_bar.setFixedHeight(8)
        p_bar.setTextVisible(False)
        p_bar.setValue(progress)
        p_bar.setStyleSheet(f"""
            QProgressBar {{
                background-color: #EEEEEE; 
                border-radius: 4px;
                border: none;
            }}
            QProgressBar::chunk {{
                background-color: {color}; 
                border-radius: 4px;
            }}
        """)
        
        # Subtext
        l_sub = QLabel(subtext)
        l_sub.setStyleSheet("font-size: 11px; color: #9E9E9E; border: none; margin-top: 5px;")
        
        layout.addWidget(l_title)
        layout.addWidget(l_val)
        layout.addSpacing(5)
        layout.addWidget(p_bar)
        layout.addWidget(l_sub)
        
        return card, l_val, p_bar

    def _make_simple_card(self, title, value, unit):
        """Membuat kartu laporan sederhana.
           Returns: (WidgetCard, LabelValue)"""
        card = QFrame()
        card.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
        card.setMinimumHeight(100)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 15, 20, 15)
        
        l_title = QLabel(title)
        l_title.setStyleSheet("font-size: 12px; font-weight: bold; color: #757575; border: none;")
        
        h_layout = QHBoxLayout()
        # Value Label
        l_val = QLabel(value)
        l_val.setStyleSheet("font-size: 28px; font-weight: 800; color: #212121; border: none;")
        
        l_unit = QLabel(unit)
        l_unit.setStyleSheet("font-size: 14px; color: #9E9E9E; border: none; margin-bottom: 3px;")
        l_unit.setAlignment(Qt.AlignmentFlag.AlignBottom)
        
        h_layout.addWidget(l_val)
        h_layout.addWidget(l_unit)
        h_layout.addStretch()
        
        layout.addWidget(l_title)
        layout.addLayout(h_layout)
        
        return card, l_val

    def _make_chart_placeholder(self, title):
        card = QFrame()
        card.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
        card.setMinimumHeight(250)
        
        layout = QVBoxLayout(card)
        
        l_title = QLabel(title)
        l_title.setStyleSheet("font-weight: bold; font-size: 14px; border: none; color: #424242;")
        layout.addWidget(l_title)
        
        # Placeholder Visual
        content = QLabel("Grafik akan tampil disini")
        content.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content.setStyleSheet("color: #BDBDBD; border: 2px dashed #E0E0E0; border-radius: 8px;")
        
        layout.addWidget(content)
        return card

    # --- PUBLIC METHODS (Untuk dipanggil oleh Controller) ---
    def set_user_name(self, name):
        self.lbl_welcome_user.setText(f"Selamat datang, {name}!")

    def update_duration(self, current, target):
        """Update UI untuk Durasi Olahraga (Input dalam menit)"""
        self.lbl_duration_val.setText(f"{current} Menit")
        
        # Menghitung persentase progress bar
        percent = int((current / target) * 100) if target > 0 else 0
        self.pbar_duration.setValue(min(percent, 100))

    def update_water(self, current, target):
        self.lbl_water_val.setText(f"{current} ml")
        percent = int((current / target) * 100) if target > 0 else 0
        self.pbar_water.setValue(min(percent, 100))

    def update_sleep(self, current, target):
        self.lbl_sleep_val.setText(f"{current} Jam")
        percent = int((current / target) * 100) if target > 0 else 0
        self.pbar_sleep.setValue(min(percent, 100))
        
    def update_calories(self, current, target):
        self.lbl_cal_val.setText(f"{current} kkal")
        percent = int((current / target) * 100) if target > 0 else 0
        self.pbar_cal.setValue(min(percent, 100))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DashboardUI()
    
    # --- Simulasi Controller (Hanya untuk testing tampilan) ---
    window.set_user_name("Fayyaz Akmal")
    window.update_steps(6500, 10000)
    window.update_water(1500, 2500)
    window.update_sleep(6.5, 8)
    window.update_calories(1200, 2000)
    
    window.show()
    sys.exit(app.exec())