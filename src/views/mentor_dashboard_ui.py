import sys
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QHBoxLayout, QScrollArea, QFrame, QGridLayout, 
    QProgressBar, QGraphicsDropShadowEffect, QTabWidget, QButtonGroup, QSizePolicy
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor

# --- DATA DUMMY ---
DUMMY_STUDENTS = {
    "Fayyaz Akmal": {
        "harian": [
            ("Langkah", "8.500", "/ 10K", 85, "Sangat Baik", "#4CAF50"),
            ("Air Minum", "2.5L", "/ 3L", 80, "Kurang Dikit", "#2196F3"),
            ("Tidur", "7.5 Jam", "/ 8J", 90, "Cukup", "#9C27B0"),
            ("Kalori", "400", "kkal", 60, "Bakar Lagi!", "#FF9800")
        ],
        "mingguan": [
            ("Total Langkah", "65K", "Langkah", 90, "Target Tercapai", "#4CAF50"),
            ("Rata-rata Air", "2.2L", "/ Hari", 70, "Perlu Tingkatkan", "#FF9800"),
            ("Rata-rata Tidur", "7 Jam", "/ Hari", 85, "Konsisten", "#9C27B0"),
            ("Total Kalori", "3.5K", "kkal", 80, "Good Job", "#2196F3")
        ]
    },
    "Nathan Gunawan": {
        "harian": [
            ("Langkah", "2.000", "/ 10K", 20, "Ayo Jalan!", "#F44336"),
            ("Air Minum", "1.0L", "/ 3L", 30, "Dehidrasi?", "#F44336"),
            ("Tidur", "5 Jam", "/ 8J", 50, "Kurang Tidur", "#FF9800"),
            ("Kalori", "150", "kkal", 20, "Belum Gerak", "#F44336")
        ],
        "mingguan": [
            ("Total Langkah", "20K", "Langkah", 30, "Jauh dr Target", "#F44336"),
            ("Rata-rata Air", "1.5L", "/ Hari", 50, "Kurang", "#FF9800"),
            ("Rata-rata Tidur", "6 Jam", "/ Hari", 60, "Begadang Terus", "#FF9800"),
            ("Total Kalori", "1.2K", "kkal", 30, "Sedentary", "#F44336")
        ]
    },
    "Rava Khoman": {
        "harian": [
            ("Langkah", "5.000", "/ 10K", 50, "Setengah Jalan", "#FF9800"),
            ("Air Minum", "3.0L", "/ 3L", 100, "Sempurna", "#4CAF50"),
            ("Tidur", "8 Jam", "/ 8J", 100, "Segar", "#4CAF50"),
            ("Kalori", "300", "kkal", 40, "Tambah Lagi", "#FF9800")
        ],
        "mingguan": [
            ("Total Langkah", "40K", "Langkah", 60, "Lumayan", "#FF9800"),
            ("Rata-rata Air", "2.8L", "/ Hari", 95, "Sangat Baik", "#4CAF50"),
            ("Rata-rata Tidur", "8 Jam", "/ Hari", 100, "Konsisten", "#4CAF50"),
            ("Total Kalori", "2.5K", "kkal", 50, "Tingkatkan", "#FF9800")
        ]
    }
}

class MentorDashboardUI(QWidget):
    def __init__(self):
        super().__init__()
        
        # Stylesheet Global
        # PERBAIKAN: Menambahkan 'border: none;' pada QLabel secara global sebagai pengaman
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                color: #212121;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                background-color: transparent;
                border: none; 
            }
            QProgressBar {
                background-color: #F0F2F5;
                border-radius: 4px;
                border: none;
            }
            /* Tab Style yang Clean */
            QTabWidget::pane { border: none; }
            QTabBar::tab {
                background: transparent;
                color: #90A4AE;
                padding: 10px 20px;
                border-bottom: 3px solid transparent;
                font-weight: 600;
                font-size: 14px;
            }
            QTabBar::tab:selected {
                color: #2196F3;
                border-bottom: 3px solid #2196F3;
            }
            QTabBar::tab:hover { color: #546E7A; }
        """)

        self.student_buttons = {}
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.setup_content_area()

    def add_shadow(self, widget, blur=20, y_offset=4, color_alpha=15):
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(blur)
        shadow.setXOffset(0)
        shadow.setYOffset(y_offset)
        shadow.setColor(QColor(0, 0, 0, color_alpha)) 
        widget.setGraphicsEffect(shadow)

    def setup_content_area(self):
        # Scroll Area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        # Scrollbar styling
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
        content_widget.setStyleSheet("background-color: #FAFAFA;") # Abu-abu sangat muda
        
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(40, 40, 40, 60)
        self.content_layout.setSpacing(30) # Spacing antar section

        # 1. Banner & Stats
        self.create_banner()
        self.create_stats_overview()

        # 2. Top Performers Section
        self.content_layout.addWidget(self.create_top_performers())

        # --- 3. DYNAMIC STUDENT REPORT SECTION ---
        self.create_student_report_section()

        self.content_layout.addStretch()
        scroll_area.setWidget(content_widget)
        self.main_layout.addWidget(scroll_area)

    # --- SECTION 1 (Banner & Stats) ---

    def create_banner(self):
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
        layout.setContentsMargins(25, 0, 25, 0)
        
        self.lbl_welcome = QLabel("Selamat datang, Mentor!")
        self.lbl_welcome.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        self.lbl_welcome.setStyleSheet("color: #212121; border: none;")
        
        sub_label = QLabel("Pantau aktivitas dan progres anak didik Anda hari ini.")
        sub_label.setFont(QFont("Segoe UI", 11))
        sub_label.setStyleSheet("color: #757575; border: none;")
        
        layout.addWidget(self.lbl_welcome)
        layout.addWidget(sub_label)
        self.content_layout.addWidget(banner)

    def create_stats_overview(self):
        container = QHBoxLayout()
        container.setSpacing(20)
        
        def create_stat(icon, title, value, color):
            card = QFrame()
            card.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
            
            l = QVBoxLayout(card)
            l.setContentsMargins(20,15,20,15)
            
            h = QHBoxLayout()
            # PERBAIKAN: Menambahkan border: none pada ikon
            icon_lbl = QLabel(icon)
            icon_lbl.setStyleSheet("border: none; font-size: 20px;")
            h.addWidget(icon_lbl)

            tl = QLabel(title)
            tl.setStyleSheet("color: #616161; font-weight: bold; font-size: 13px; border: none;")
            h.addWidget(tl)
            h.addStretch()
            l.addLayout(h)
            
            vl = QLabel(value)
            vl.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
            vl.setStyleSheet(f"color: {color}; border: none;")
            l.addWidget(vl)
            return card

        container.addWidget(create_stat("👥", "Total Siswa", "12", "#4CAF50"))
        container.addWidget(create_stat("👣", "Rata-rata Langkah", "6.2K", "#2196F3"))
        container.addWidget(create_stat("⚠️", "Perlu Perhatian", "2", "#F44336"))
        self.content_layout.addLayout(container)

    # --- SECTION 2 (Top Performers) ---

    def create_top_performers(self):
        container = QFrame()
        container.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
        
        l = QVBoxLayout(container)
        l.setContentsMargins(25, 20, 25, 20)
        l.setSpacing(15)
        
        header = QLabel("🏆 Top Performers Minggu Ini")
        header.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        header.setStyleSheet("color: #424242; border: none;")
        l.addWidget(header)
        
        # List Performers
        performers_layout = QHBoxLayout()
        performers_layout.setSpacing(40)

        def create_performer_item(rank, name, stat):
            item = QWidget()
            h = QHBoxLayout(item)
            h.setContentsMargins(0,0,0,0)
            
            # PERBAIKAN: Menambahkan border: none
            lbl_rank = QLabel(rank)
            lbl_rank.setFont(QFont("Segoe UI Emoji", 20))
            lbl_rank.setStyleSheet("border: none;")
            
            v = QVBoxLayout()
            # PERBAIKAN: Menambahkan border: none
            lbl_name = QLabel(name)
            lbl_name.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            lbl_name.setStyleSheet("color: #212121; border: none;")
            
            # PERBAIKAN: Menambahkan border: none
            lbl_stat = QLabel(stat)
            lbl_stat.setFont(QFont("Segoe UI", 10))
            lbl_stat.setStyleSheet("color: #757575; border: none;")
            
            v.addWidget(lbl_name)
            v.addWidget(lbl_stat)
            
            h.addWidget(lbl_rank)
            h.addLayout(v)
            return item

        performers_layout.addWidget(create_performer_item("🥇", "Fayyaz Akmal", "12.500 Langkah / Hari"))
        performers_layout.addWidget(create_performer_item("🥈", "Siti Aminah", "100% Target Tercapai"))
        performers_layout.addStretch() 

        l.addLayout(performers_layout)
        return container

    # --- SECTION 3: DYNAMIC STUDENT REPORTS ---

    def create_student_report_section(self):
        wrapper = QWidget()
        layout = QVBoxLayout(wrapper)
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(15)

        # Header
        lbl_title = QLabel("Laporan Anak Didik")
        lbl_title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        lbl_title.setStyleSheet("color: #424242; margin-top: 10px; border: none;")
        layout.addWidget(lbl_title)

        # 1. Student Selector (Horizontal Scroll)
        scroll_h = QScrollArea()
        scroll_h.setWidgetResizable(True)
        scroll_h.setFixedHeight(60)
        scroll_h.setFrameShape(QFrame.Shape.NoFrame)
        scroll_h.setStyleSheet("background: transparent; border: none;")
        
        selector_container = QWidget()
        selector_layout = QHBoxLayout(selector_container)
        selector_layout.setContentsMargins(0, 5, 0, 5)
        selector_layout.setSpacing(10)
        selector_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.student_btn_group = QButtonGroup(self)
        
        first_student = None
        for name in DUMMY_STUDENTS.keys():
            btn = QPushButton(name)
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setFixedHeight(40)
            # Style Pill Button
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #FFFFFF; color: #616161; 
                    border: 1px solid #E0E0E0; border-radius: 20px;
                    padding: 0 20px; font-weight: 600; font-family: 'Segoe UI';
                }
                QPushButton:checked {
                    background-color: #2196F3; color: white; border: none;
                }
                QPushButton:hover:!checked {
                    background-color: #F5F5F5;
                }
            """)
            btn.clicked.connect(lambda checked, n=name: self.load_student_view(n))
            selector_layout.addWidget(btn)
            self.student_btn_group.addButton(btn)
            
            if first_student is None: first_student = name

        selector_layout.addStretch()
        scroll_h.setWidget(selector_container)
        layout.addWidget(scroll_h)

        # 2. Container untuk Laporan Dinamis
        self.report_container = QFrame()
        self.report_container.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
        
        self.report_layout = QVBoxLayout(self.report_container)
        self.report_layout.setContentsMargins(0, 0, 0, 0)
        
        layout.addWidget(self.report_container)
        self.content_layout.addWidget(wrapper)

        # Load data siswa pertama saat awal
        if first_student:
            self.student_btn_group.buttons()[0].setChecked(True)
            self.load_student_view(first_student)

    def load_student_view(self, student_name):
        # Hapus widget lama
        if self.report_layout.count():
            child = self.report_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        # Buat Widget Baru
        data = DUMMY_STUDENTS.get(student_name)
        if not data: return

        tab_widget = QTabWidget()
        tab_widget.addTab(self.create_grid_page(data["harian"]), "Harian")
        tab_widget.addTab(self.create_grid_page(data["mingguan"]), "Mingguan")
        
        # Tambahkan Header Nama di dalam box putih
        inner_layout = QVBoxLayout()
        inner_layout.setContentsMargins(25, 20, 25, 25)
        
        lbl_name = QLabel(f"Progres: {student_name}")
        lbl_name.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_name.setStyleSheet("color: #212121; margin-bottom: 10px; border: none;")
        
        inner_layout.addWidget(lbl_name)
        inner_layout.addWidget(tab_widget)
        
        container_w = QWidget()
        container_w.setLayout(inner_layout)
        
        self.report_layout.addWidget(container_w)

    def create_grid_page(self, data_list):
        page = QWidget()
        grid = QGridLayout(page)
        grid.setContentsMargins(0, 15, 0, 0)
        grid.setSpacing(20)

        for i, (title, val, sub, pct, note, color) in enumerate(data_list):
            card = self.create_mini_stat(title, val, sub, pct, note, color)
            row, col = divmod(i, 2)
            grid.addWidget(card, row, col)
            
        # Grafik Placeholder
        chart_ph = QLabel("(Grafik Tren Aktivitas Akan Tampil Disini)")
        chart_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)
        chart_ph.setStyleSheet("""
            QLabel {
                background-color: #FAFAFA; 
                border-radius: 8px; 
                color: #BDBDBD; 
                border: 1px dashed #E0E0E0;
                margin-top: 15px;
            }
        """)
        chart_ph.setFixedHeight(150)
        grid.addWidget(chart_ph, 2, 0, 1, 2)

        return page

    def create_mini_stat(self, title, val, sub, pct, note, color):
        card = QFrame()
        card.setStyleSheet("background-color: #F8F9FA; border-radius: 10px; border: 1px solid #EEEEEE;")
        
        l = QVBoxLayout(card)
        l.setContentsMargins(20, 15, 20, 15)
        l.setSpacing(5)

        title_lbl = QLabel(title)
        title_lbl.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #616161; border: none;")
        l.addWidget(title_lbl)
        
        row = QHBoxLayout()
        v = QLabel(val)
        v.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        v.setStyleSheet(f"color: {color}; border: none;")
        row.addWidget(v)
        
        s = QLabel(sub)
        s.setStyleSheet("color: #9E9E9E; font-size: 11px; border: none;")
        row.addWidget(s)
        row.addStretch()
        l.addLayout(row)

        pbar = QProgressBar()
        pbar.setFixedHeight(6)
        pbar.setTextVisible(False)
        pbar.setValue(pct)
        pbar.setStyleSheet(f"""
            QProgressBar {{
                background-color: #EEEEEE; 
                border-radius: 3px; 
                border: none;
            }}
            QProgressBar::chunk {{
                background-color: {color}; 
                border-radius: 3px;
            }}
        """)
        l.addWidget(pbar)
        
        n = QLabel(note)
        n.setFont(QFont("Segoe UI", 9))
        n.setStyleSheet("color: #757575; margin-top: 5px; border: none;")
        l.addWidget(n)

        return card

    def set_mentor_name(self, name):
        self.lbl_welcome.setText(f"Selamat datang, {name}!")

# --- TESTING ---
if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    window = MentorDashboardUI()
    window.set_mentor_name("Mentor Fayyaz")
    window.resize(1200, 900)
    window.show()
    sys.exit(app.exec())