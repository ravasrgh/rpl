import sys
from datetime import datetime, timedelta
import random

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QScrollArea, QTableWidget, QTableWidgetItem,
    QHeaderView, QGraphicsDropShadowEffect, QSizePolicy, QAbstractItemView
)
from PyQt6.QtCore import Qt, pyqtSignal, QMargins, QSize
from PyQt6.QtGui import QFont, QColor, QPainter
from PyQt6.QtCharts import (QChart, QChartView, QSplineSeries, 
                            QValueAxis, QDateTimeAxis)

# --- Komponen Tombol Anak Didik (Pill Shape) ---
class StudentTabButton(QPushButton):
    """Tombol Tab Horizontal berbentuk Kapsul (Pill)"""
    def __init__(self, nama, parent=None):
        super().__init__(parent)
        self.nama = nama
        self.setText(nama)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(45) # Sedikit lebih tinggi agar nyaman disentuh/klik
        self.setMinimumWidth(130)
        self.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
        self.is_active = False
        self.update_style()

        # Efek bayangan halus pada tombol
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(10)
        shadow.setColor(QColor(0, 0, 0, 20))
        shadow.setOffset(0, 2)
        self.setGraphicsEffect(shadow)

    def set_active(self, active):
        self.is_active = active
        self.update_style()

    def update_style(self):
        if self.is_active:
            # Style Aktif: Biru Solid
            self.setStyleSheet("""
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border-radius: 22px; 
                    border: none;
                    font-weight: bold;
                }
            """)
        else:
            # Style Tidak Aktif: Putih bersih, teks abu tua
            self.setStyleSheet("""
                QPushButton {
                    background-color: #FFFFFF;
                    color: #607D8B;
                    border-radius: 22px;
                    border: 1px solid #ECEFF1;
                }
                QPushButton:hover {
                    background-color: #F5F7FA;
                    color: #2196F3;
                    border: 1px solid #2196F3;
                }
            """)

# --- Halaman Utama Pantau ---
class PantauUI(QWidget):
    anak_didik_selected = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_student = "Fayyaz" 
        self.student_buttons = {}
        self.setup_ui()
        
        # Load data awal
        self.load_student_data(self.current_student)

    def setup_ui(self):
        # Background keseluruhan halaman (abu-abu sangat muda agar konten putih menonjol)
        self.setStyleSheet("background-color: #F8F9FA;") 

        # Layout Root (Hanya berisi Scroll Area)
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # --- 1. Global Scroll Area ---
        # Membungkus seluruh halaman agar bisa discroll ke bawah
        self.global_scroll = QScrollArea()
        self.global_scroll.setWidgetResizable(True)
        self.global_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.global_scroll.setStyleSheet("""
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

        # Container Utama di dalam Scroll Area
        self.main_container = QWidget()
        self.main_container.setStyleSheet("background-color: transparent;")
        self.main_layout = QVBoxLayout(self.main_container)
        self.main_layout.setContentsMargins(40, 40, 40, 60) # Margin lega kiri-kanan-atas-bawah
        self.main_layout.setSpacing(30)

        # --- A. Header Title ---
        self.create_header_section()

        # --- B. Student Selector (Horizontal Scroll) ---
        self.create_student_selector_section()

        # --- C. Content Section (Tabel & Chart) ---
        self.create_table_section()
        self.create_chart_section()

        # Set widget ke scroll area
        self.global_scroll.setWidget(self.main_container)
        root_layout.addWidget(self.global_scroll)

    def create_header_section(self):
        header_container = QWidget()
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(8)

        self.lbl_title = QLabel(f"Progress Report {self.current_student}")
        self.lbl_title.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        self.lbl_title.setStyleSheet("color: #2c3e50;") # Dark Blue-Grey
        
        lbl_subtitle = QLabel("Pantau perkembangan kesehatan dan aktivitas mingguan anak didik Anda secara detail.")
        lbl_subtitle.setFont(QFont("Segoe UI", 12))
        lbl_subtitle.setStyleSheet("color: #7f8c8d;") # Grey

        header_layout.addWidget(self.lbl_title)
        header_layout.addWidget(lbl_subtitle)
        self.main_layout.addWidget(header_container)

    def create_student_selector_section(self):
        """Area pilih siswa dengan Horizontal Scroll"""
        selector_wrapper = QWidget()
        wrapper_layout = QVBoxLayout(selector_wrapper)
        wrapper_layout.setContentsMargins(0, 10, 0, 10)
        wrapper_layout.setSpacing(15)

        # Label kecil
        lbl_pilih = QLabel("Pilih Anak Didik:")
        lbl_pilih.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        lbl_pilih.setStyleSheet("color: #34495e;")
        wrapper_layout.addWidget(lbl_pilih)

        # Scroll Area Horizontal
        scroll_h = QScrollArea()
        scroll_h.setWidgetResizable(True)
        scroll_h.setFixedHeight(70) # Tinggi pas untuk tombol + shadow
        scroll_h.setFrameShape(QFrame.Shape.NoFrame)
        scroll_h.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_h.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        # Styling Scrollbar horizontal (tipis dan modern)
        scroll_h.setStyleSheet("""
            QScrollArea { background: transparent; }
            QScrollBar:horizontal { height: 6px; background: transparent; }
            QScrollBar::handle:horizontal { background: #CFD8DC; border-radius: 3px; }
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { background: none; }
        """)

        buttons_container = QWidget()
        buttons_layout = QHBoxLayout(buttons_container)
        buttons_layout.setContentsMargins(5, 5, 5, 15) # Padding bawah untuk shadow tombol
        buttons_layout.setSpacing(15)
        buttons_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        # Data Dummy Siswa
        students = ["Fayyaz", "Akmal", "Rafif", "Farras", "Nathan", "Azzam", "Budi", "Siti", "Dewi"]
        
        for name in students:
            btn = StudentTabButton(name)
            btn.clicked.connect(lambda checked, n=name: self.handle_student_change(n))
            buttons_layout.addWidget(btn)
            self.student_buttons[name] = btn

        buttons_layout.addStretch() # Dorong tombol ke kiri
        scroll_h.setWidget(buttons_container)
        
        wrapper_layout.addWidget(scroll_h)
        self.main_layout.addWidget(selector_wrapper)

    def create_table_section(self):
        # Card Frame (Container Putih)
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 15px;
                border: 1px solid #E0E0E0;
            }
        """)
        # Shadow Effect
        self.add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Header Tabel (Judul + Tombol Aksi)
        header_row = QHBoxLayout()
        lbl_section = QLabel("📊 Laporan Mingguan")
        lbl_section.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_section.setStyleSheet("color: #2c3e50; border: none;")
        
        btn_export = QPushButton("⬇ Export CSV")
        btn_export.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_export.setFixedHeight(32)
        btn_export.setStyleSheet("""
            QPushButton {
                background-color: #F5F7FA; 
                color: #546E7A; 
                border: 1px solid #CFD8DC; 
                padding: 0 15px; 
                border-radius: 6px; 
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover { background-color: #ECEFF1; color: #37474F; border-color: #B0BEC5; }
        """)

        header_row.addWidget(lbl_section)
        header_row.addStretch()
        header_row.addWidget(btn_export)
        layout.addLayout(header_row)

        # Tabel Setup
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["TANGGAL", "DURASI", "KALORI", "PERUBAHAN (%)"])
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False) # Grid dimatikan agar bersih
        self.table.setAlternatingRowColors(False) # Matikan warna selang-seling sesuai request
        self.table.setMinimumHeight(350)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setFocusPolicy(Qt.FocusPolicy.NoFocus) # Hilangkan outline biru saat klik
        
        # Styling Tabel (Clean, Single Color, Readable)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #FFFFFF;
                border: none;
                gridline-color: #F0F0F0;
            }
            QHeaderView::section {
                background-color: #FFFFFF; /* Header Putih */
                color: #95a5a6; /* Text Header Abu Soft */
                padding: 15px 10px;
                border: none;
                border-bottom: 2px solid #F5F5F5;
                font-family: "Segoe UI";
                font-weight: bold;
                font-size: 11px;
                letter-spacing: 1px;
            }
            QTableWidget::item {
                padding: 15px 10px;
                border-bottom: 1px solid #F9F9F9; /* Garis pemisah sangat tipis */
                color: #2c3e50; /* Text Isi Gelap agar terbaca */
                font-family: "Segoe UI";
                font-size: 14px;
            }
            QTableWidget::item:selected {
                background-color: #F5F7FA; /* Highlight sangat soft saat dipilih */
                color: #2c3e50;
            }
        """)
        
        # Resize Columns
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)

        layout.addWidget(self.table)
        self.main_layout.addWidget(card)

    def create_chart_section(self):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 15px;
                border: 1px solid #E0E0E0;
            }
        """)
        self.add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(10)

        lbl_section = QLabel("📈 Grafik Tren Kalori")
        lbl_section.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_section.setStyleSheet("color: #2c3e50; border: none;")
        layout.addWidget(lbl_section)

        # Chart Container
        self.chart_view = QChartView()
        self.chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.chart_view.setMinimumHeight(400)
        
        layout.addWidget(self.chart_view)
        self.main_layout.addWidget(card)

    def add_shadow(self, widget):
        """Helper untuk menambahkan efek bayangan"""
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 0, 0, 15)) # Hitam transparan (soft)
        shadow.setOffset(0, 5)
        widget.setGraphicsEffect(shadow)

    def handle_student_change(self, name):
        self.current_student = name
        self.lbl_title.setText(f"Progress Report {name}")
        self.anak_didik_selected.emit(name)
        
        for btn_name, btn in self.student_buttons.items():
            btn.set_active(btn_name == name)
            
        self.load_student_data(name)

    def load_student_data(self, name):
        random.seed(len(name) + 5) 
        
        # --- 1. Update Table Data ---
        row_count = 6
        self.table.setRowCount(row_count)
        base_date = datetime.now()
        
        for i in range(row_count):
            date = base_date - timedelta(days=i*2) # Selang 2 hari
            date_str = date.strftime("%A, %d %b %Y")
            
            durasi = random.randint(45, 150)
            durasi_str = f"{durasi // 60} Jam {durasi % 60} Menit"
            
            kalori = random.randint(300, 900)
            
            change = random.randint(-10, 30)
            change_str = f"+{change}%" if change >= 0 else f"{change}%"
            
            # Create Items
            item_date = QTableWidgetItem(date_str)
            item_date.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
            
            item_durasi = QTableWidgetItem(durasi_str)
            item_durasi.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            
            item_kalori = QTableWidgetItem(f"{kalori} kkal")
            item_kalori.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item_kalori.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
            
            item_change = QTableWidgetItem(change_str)
            item_change.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item_change.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
            
            # Warna Teks Perubahan (Masih dibutuhkan untuk konteks data, meski tabel clean)
            if change >= 0:
                item_change.setForeground(QColor("#27ae60")) # Green
            else:
                item_change.setForeground(QColor("#e74c3c")) # Red
            
            self.table.setItem(i, 0, item_date)
            self.table.setItem(i, 1, item_durasi)
            self.table.setItem(i, 2, item_kalori)
            self.table.setItem(i, 3, item_change)

        # --- 2. Update Chart Data ---
        self.update_chart(name)

    def update_chart(self, name):
        chart = QChart()
        chart.setTitle("") # Title sudah di handle oleh Label section
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.legend().setVisible(False)
        chart.setBackgroundRoundness(0)
        chart.setMargins(QMargins(0, 0, 0, 0))
        chart.setBackgroundVisible(False) # Transparan background chart

        # Series
        series = QSplineSeries()
        pen = series.pen()
        pen.setWidth(4)
        pen.setColor(QColor("#2196F3"))
        series.setPen(pen)

        random.seed(len(name) + 100)
        max_val = 0
        now = datetime.now()
        
        for i in range(7): 
            day = now - timedelta(days=6-i)
            ts = day.timestamp() * 1000 
            val = random.randint(300, 1000)
            if val > max_val: max_val = val
            series.append(ts, val)

        chart.addSeries(series)

        # Axis X
        axis_x = QDateTimeAxis()
        axis_x.setTickCount(7)
        axis_x.setFormat("dd MMM")
        axis_x.setLabelsColor(QColor("#7f8c8d"))
        axis_x.setGridLineColor(QColor("#F0F0F0"))
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)

        # Axis Y
        axis_y = QValueAxis()
        axis_y.setRange(0, max_val + 100)
        axis_y.setLabelFormat("%d")
        axis_y.setLabelsColor(QColor("#7f8c8d"))
        axis_y.setGridLineColor(QColor("#F0F0F0")) # Grid tipis
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)

        self.chart_view.setChart(chart)

# --- Test Block ---
if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    
    # Set font global
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = PantauUI()
    window.setWindowTitle("Pantau UI (Elegant Scroll)")
    window.resize(1200, 800)
    window.show()
    
    sys.exit(app.exec())