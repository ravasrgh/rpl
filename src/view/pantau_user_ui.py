import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, 
    QHBoxLayout, QScrollArea, QFrame, QTableWidget, 
    QTableWidgetItem, QPushButton, QHeaderView, QButtonGroup, QSizePolicy
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor, QBrush

# Handling import sidebar secara aman
try:
    from sidebar_mentor_ui import MentorSidebar 
except ImportError:
    try:
        from .sidebar_mentor_ui import MentorSidebar
    except ImportError:
        print("Error: sidebar_mentor_ui.py tidak ditemukan.")
        sys.exit(1)

class PantauUserUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Pantau Anak Didik")
        self.resize(1280, 900)
        
        # Global Stylesheet consistent with MentorDashboardUI
        self.setStyleSheet("""
            QWidget {
                background-color: #F8F9FA;
                color: #212121;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                border: none;
                color: #212121;
            }
            QFrame {
                background-color: #FFFFFF;
            }
            /* Table Styles - Clean Look */
            QTableWidget {
                background-color: transparent;
                font-family: 'Segoe UI';
                font-size: 13px;
                color: #424242;
                border: none;
                gridline-color: transparent;
            }
            QHeaderView::section {
                background-color: transparent;
                color: #9E9E9E;
                font-weight: bold;
                border: none;
                font-size: 12px;
                text-align: left;
                padding-bottom: 10px;
                border-bottom: 1px solid #EEEEEE;
            }
            QTableWidget::item {
                padding: 15px 0;
                border-bottom: 1px solid #F5F5F5;
            }
            QTableWidget::item:selected {
                background-color: transparent;
                color: #212121;
            }
        """)

        # --- 1. DATA DUMMY ---
        self.students_data = {
            "fayyaz": {
                "name": "Fayyaz",
                "full_name": "Fayyaz Akmal",
                "history": [
                    ("Rabu, 12 Nov 2025", "10 Menit", "40 kkal", "+84%"),
                    ("Rabu, 12 Nov 2025", "30 Menit", "100 kkal", "-8%"),
                    ("Selasa, 11 Nov 2025", "40 Menit", "150 kkal", "+2%"),
                    ("Selasa, 11 Nov 2025", "1 Jam 30 M", "95 kkal", "+33%"),
                    ("Senin, 10 Nov 2025", "2 Jam", "400 kkal", "+30%"),
                ],
                "chart_trend": "Naik" 
            },
            "akmal": {
                "name": "Akmal",
                "full_name": "Akmal Lauda",
                "history": [
                    ("Sabtu, 15 Nov 2025", "1 Jam", "500 kkal", "+10%"),
                    ("Jumat, 14 Nov 2025", "20 Menit", "80 kkal", "-5%"),
                ],
                "chart_trend": "Stabil"
            },
            "rafif": {
                "name": "Rafif",
                "full_name": "Rafif Farras",
                "history": [
                    ("Minggu, 16 Nov 2025", "45 Menit", "300 kkal", "+50%"),
                ],
                "chart_trend": "Turun"
            },
            "farras": {
                "name": "Farras",
                "full_name": "Farras Rava",
                "history": [],
                "chart_trend": "Kosong"
            }
        }

        # Main Layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 2. Sidebar
        self.sidebar = MentorSidebar()
        self.sidebar.set_active_menu("Pantau Anak Didik")
        main_layout.addWidget(self.sidebar)

        # 3. Content Area
        self.setup_content_area(main_layout)

        # Load Default Data
        self.load_student("fayyaz")

    def setup_content_area(self, main_layout):
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        
        # Custom Scrollbar Style (Sama dengan Dashboard)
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
            QScrollBar:horizontal {
                height: 0;
            }
        """)

        content_wrapper = QWidget()
        content_wrapper.setStyleSheet("background-color: #F9FAFB;")
        
        content_layout = QHBoxLayout(content_wrapper)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(24) 

        # --- BAGIAN TENGAH ---
        self.middle_area = QVBoxLayout()
        self.middle_area.setSpacing(24)
        self.setup_middle_content()
        content_layout.addLayout(self.middle_area, stretch=3)

        # --- BAGIAN KANAN ---
        self.right_area = QVBoxLayout()
        self.setup_right_sidebar()
        content_layout.addLayout(self.right_area, stretch=1)

        scroll_area.setWidget(content_wrapper)
        main_layout.addWidget(scroll_area)

    def setup_middle_content(self):
        # Header Title
        self.lbl_page_title = QLabel("Progress Report ...")
        self.lbl_page_title.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        self.lbl_page_title.setStyleSheet("color: #212121; margin-bottom: 10px;")
        self.middle_area.addWidget(self.lbl_page_title)

        # --- Card 1: Tabel Laporan ---
        card_table = QFrame()
        # Clean look: White bg, no border, rounded corners
        card_table.setStyleSheet("background-color: #FFFFFF; border-radius: 16px; border: none;")
        table_layout = QVBoxLayout(card_table)
        table_layout.setContentsMargins(30, 30, 30, 30)

        lbl_table_title = QLabel("Laporan Progres Kesehatan")
        lbl_table_title.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        table_layout.addWidget(lbl_table_title)
        
        table_layout.addSpacing(15)

        # Widget Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Tanggal", "Durasi", "Kalori", "Perubahan(%)"])
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setShowGrid(False)
        self.table.setFrameShape(QFrame.Shape.NoFrame)
        self.table.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.table.setMinimumHeight(250)
        
        table_layout.addWidget(self.table)
        self.middle_area.addWidget(card_table)

        # --- Card 2: Grafik ---
        card_chart = QFrame()
        card_chart.setStyleSheet("background-color: #FFFFFF; border-radius: 16px; border: none;")
        card_chart.setMinimumHeight(350)
        chart_layout = QVBoxLayout(card_chart)
        chart_layout.setContentsMargins(30, 30, 30, 30)

        lbl_chart_title = QLabel("Grafik Progres Kesehatan")
        lbl_chart_title.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        chart_layout.addWidget(lbl_chart_title)

        # Area Visual Grafik (Placeholder)
        self.chart_canvas = QFrame()
        # Sumbu halus tanpa border kotak penuh
        self.chart_canvas.setStyleSheet("""
            background-color: transparent;
            border-left: 2px solid #F5F5F5;
            border-bottom: 2px solid #F5F5F5;
            margin-top: 20px;
            margin-bottom: 20px;
        """)
        self.chart_canvas.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        
        self.lbl_chart_status = QLabel("Memuat Data...")
        self.lbl_chart_status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        chart_canvas_layout = QVBoxLayout(self.chart_canvas)
        chart_canvas_layout.addWidget(self.lbl_chart_status)

        chart_layout.addWidget(self.chart_canvas)
        self.middle_area.addWidget(card_chart)

    def setup_right_sidebar(self):
        """Membuat panel kanan daftar siswa dengan style kartu"""
        container = QFrame()
        # Menjadikan panel kanan sebagai kartu putih juga
        container.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF; 
                border-radius: 16px;
                border: none;
            }
        """)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(20, 25, 20, 25)
        layout.setSpacing(12)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        lbl_title = QLabel("Daftar Anak Didik")
        lbl_title.setAlignment(Qt.AlignmentFlag.AlignLeft)
        lbl_title.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        lbl_title.setStyleSheet("color: #212121; margin-bottom: 10px;")
        layout.addWidget(lbl_title)

        self.btn_group = QButtonGroup()
        self.btn_group.setExclusive(True)

        def create_student_btn(id_name, display_name):
            btn = QPushButton(f"  {display_name}")
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setFixedHeight(50)
            # Modern styling: Abu-abu muda inactive, Hitam active
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #F5F5F5;
                    color: #616161;
                    border: none;
                    border-radius: 10px;
                    font-weight: 600;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 13px;
                }
                QPushButton:checked {
                    background-color: #212121;
                    color: white;
                }
                QPushButton:hover:!checked {
                    background-color: #EEEEEE;
                    color: #212121;
                }
            """)
            btn.clicked.connect(lambda: self.load_student(id_name))
            return btn

        for key, data in self.students_data.items():
            btn = create_student_btn(key, data["name"])
            layout.addWidget(btn)
            self.btn_group.addButton(btn)
            
            if key == "fayyaz":
                self.btn_fayyaz = btn

        layout.addStretch()
        self.right_area.addWidget(container)

    def load_student(self, student_id):
        data = self.students_data.get(student_id)
        if not data: return

        # Update Header
        self.lbl_page_title.setText(f"Progress Report {data['name']}")

        # Update Table
        history = data["history"]
        self.table.setRowCount(len(history))
        
        for row_idx, row_data in enumerate(history):
            # Tanggal
            self.table.setItem(row_idx, 0, QTableWidgetItem(row_data[0]))
            # Durasi (Bold)
            item_durasi = QTableWidgetItem(row_data[1])
            item_durasi.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
            self.table.setItem(row_idx, 1, item_durasi)
            # Kalori
            self.table.setItem(row_idx, 2, QTableWidgetItem(row_data[2]))
            # Perubahan
            item_change = QTableWidgetItem(row_data[3])
            item_change.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            
            # Warna indikator
            if "+" in row_data[3]:
                item_change.setForeground(QBrush(QColor("#4CAF50"))) # Hijau
            else:
                item_change.setForeground(QBrush(QColor("#F44336"))) # Merah
            self.table.setItem(row_idx, 3, item_change)

        # Update Chart Visual
        trend = data["chart_trend"]
        color = "#212121"
        if trend == "Naik": color = "#4CAF50"
        elif trend == "Turun": color = "#F44336"
        
        self.lbl_chart_status.setText(f"Grafik Trend: {trend}\n(Visualisasi {data['name']})")
        self.lbl_chart_status.setStyleSheet(f"color: {color}; font-weight: bold; font-size: 16px;")

        # Set Checked Button
        for btn in self.btn_group.buttons():
            if data["name"] in btn.text():
                btn.setChecked(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    font = QFont("Segoe UI")
    font.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
    app.setFont(font)
    
    window = PantauUserUI()
    window.show()
    sys.exit(app.exec())