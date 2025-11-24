from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QTableWidget, QTableWidgetItem,
                             QHeaderView, QScrollArea)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtCharts import QChart, QChartView, QLineSeries, QValueAxis, QDateTimeAxis
from datetime import datetime, timedelta


class AnakDidikButton(QPushButton):
    """Button untuk memilih anak didik"""
    def __init__(self, nama, is_active=False):
        super().__init__(nama)
        self.nama = nama
        self.is_active = is_active
        self.setup_ui()
    
    def setup_ui(self):
        self.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(45)
        self.update_style()
    
    def set_active(self, active):
        self.is_active = active
        self.update_style()
    
    def update_style(self):
        if self.is_active:
            self.setStyleSheet("""
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 0px 20px;
                    text-align: left;
                }
            """)
        else:
            self.setStyleSheet("""
                QPushButton {
                    background-color: #F5F5F5;
                    color: #424242;
                    border: 2px solid #E0E0E0;
                    border-radius: 8px;
                    padding: 0px 20px;
                    text-align: left;
                }
                QPushButton:hover {
                    background-color: #E3F2FD;
                    border: 2px solid #2196F3;
                    color: #1976D2;
                }
            """)


class PantauUI(QWidget):
    """Halaman Pantau Anak Didik untuk Mentor (I-12)"""
    anak_didik_selected = pyqtSignal(str)  # Emit nama anak didik
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_anak_didik = None
        self.anak_didik_buttons = {}
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left sidebar - Daftar Anak Didik
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar)
        
        # Right content - Progress Report
        content = self.create_content()
        main_layout.addWidget(content)
    
    def create_sidebar(self):
        """Create sidebar dengan daftar anak didik"""
        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #FAFAFA;
                border-right: 2px solid #E0E0E0;
            }
        """)
        
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 30, 20, 30)
        layout.setSpacing(20)
        
        # Header
        header = QLabel("Anak Didik")
        header.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        layout.addWidget(header)
        
        # List anak didik
        anak_didik_list = ["Fayyaz", "Akmal", "Rafif", "Farras"]
        
        for nama in anak_didik_list:
            btn = AnakDidikButton(f"👤  {nama}", nama == "Fayyaz")
            btn.clicked.connect(lambda checked, n=nama: self.on_anak_didik_selected(n))
            layout.addWidget(btn)
            self.anak_didik_buttons[nama] = btn
        
        layout.addStretch()
        
        return sidebar
    
    def create_content(self):
        """Create main content area"""
        content = QWidget()
        content.setStyleSheet("background-color: #F8F9FA;")
        
        layout = QVBoxLayout(content)
        layout.setContentsMargins(45, 45, 45, 45)
        layout.setSpacing(30)
        
        # Header with title
        header_layout = QHBoxLayout()
        
        title_container = QVBoxLayout()
        title_container.setSpacing(5)
        
        # Title with name
        self.title_label = QLabel("Progress Report Fayyaz")
        self.title_label.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        self.title_label.setStyleSheet("color: #212121;")
        title_container.addWidget(self.title_label)
        
        subtitle = QLabel("Laporan progres kesehatan anak didik Anda")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #616161;")
        title_container.addWidget(subtitle)
        
        header_layout.addLayout(title_container)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
        
        # Table Section
        table_header = QLabel("📊 Tabel Laporan")
        table_header.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        table_header.setStyleSheet("color: #212121;")
        layout.addWidget(table_header)
        
        # Progress Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Tanggal", "Durasi", "Kalori", "Perubahan (%)"])
        
        # Style table - SATU WARNA
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 2px solid #BDBDBD;
                border-radius: 8px;
                gridline-color: #E0E0E0;
                font-size: 12pt;
            }
            QTableWidget::item {
                padding: 18px 12px;
                color: #212121;
                background-color: white;
                border-bottom: 1px solid #E0E0E0;
            }
            QTableWidget::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
            QHeaderView::section {
                background-color: #2196F3;
                color: white;
                padding: 18px 12px;
                border: none;
                border-bottom: 2px solid #1976D2;
                font-weight: bold;
                font-size: 13pt;
                text-align: center;
            }
        """)
        
        # Configure columns
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        
        self.table.setAlternatingRowColors(False)
        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(65)
        self.table.setMinimumHeight(300)
        
        # Load sample data
        self.load_sample_data()
        
        layout.addWidget(self.table)
        
        # Chart Section
        chart_header = QLabel("📈 Grafik Progres Kesehatan")
        chart_header.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        chart_header.setStyleSheet("color: #212121;")
        layout.addWidget(chart_header)
        
        # Chart Frame
        chart_frame = QFrame()
        chart_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                border: 2px solid #E0E0E0;
                padding: 15px;
            }
        """)
        chart_layout = QVBoxLayout(chart_frame)
        
        self.chart_view = self.create_chart()
        chart_layout.addWidget(self.chart_view)
        
        layout.addWidget(chart_frame)
        
        return content
    
    def load_sample_data(self):
        """Load sample progress data"""
        sample_data = [
            ["Rabu, 12 November 2025", "10 Menit", "40 kkal", "+84%"],
            ["Rabu, 12 November 2025", "30 Menit", "100 kkal", "-8%"],
            ["Selasa, 11 November 2025", "40 Menit", "150 kkal", "+2%"],
            ["Selasa, 11 November 2025", "1 Jam 30 Menit", "95 kkal", "+33%"],
            ["Senin, 10 November 2025", "2 Jam", "400 kkal", "+30%"],
        ]
        
        self.table.setRowCount(len(sample_data))
        
        for row, data in enumerate(sample_data):
            for col, value in enumerate(data):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                item.setFont(QFont("Segoe UI", 12))
                
                # Color code untuk Perubahan
                if col == 3:
                    font = QFont("Segoe UI", 12, QFont.Weight.Bold)
                    item.setFont(font)
                    if "+" in value:
                        item.setForeground(QColor("#2E7D32"))
                    elif "-" in value:
                        item.setForeground(QColor("#C62828"))
                else:
                    item.setForeground(QColor("#212121"))
                
                item.setBackground(QColor("#FFFFFF"))
                self.table.setItem(row, col, item)
    
    def create_chart(self):
        """Create line chart"""
        series = QLineSeries()
        series.setName("Kalori Terbakar")
        
        # Sample data
        base_date = datetime.now() - timedelta(days=6)
        data_points = [100, 120, 180, 150, 200, 220, 280]
        
        for i, value in enumerate(data_points):
            date = base_date + timedelta(days=i)
            timestamp = int(date.timestamp() * 1000)
            series.append(timestamp, value)
        
        # Create chart
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("Tren Kalori Mingguan")
        chart.setTitleFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.setBackgroundBrush(QColor("#FFFFFF"))
        
        # X axis
        axis_x = QDateTimeAxis()
        axis_x.setFormat("d Nov")
        axis_x.setTitleText("Tanggal")
        axis_x.setTitleFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)
        
        # Y axis
        axis_y = QValueAxis()
        axis_y.setLabelFormat("%d")
        axis_y.setTitleText("Kalori (kkal)")
        axis_y.setTitleFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        axis_y.setRange(0, 350)
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)
        
        chart.legend().setVisible(True)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        
        # Chart view
        chart_view = QChartView(chart)
        chart_view.setRenderHint(chart_view.renderHints())
        chart_view.setMinimumHeight(350)
        
        return chart_view
    
    def on_anak_didik_selected(self, nama):
        """Handle anak didik selection"""
        self.current_anak_didik = nama
        
        # Update button states
        for btn_nama, btn in self.anak_didik_buttons.items():
            btn.set_active(btn_nama == nama)
        
        # Update title
        self.title_label.setText(f"Progress Report {nama}")
        
        # Emit signal
        self.anak_didik_selected.emit(nama)
        
        print(f"👤 Memantau progres: {nama}")
    
    def update_progress_data(self, data_list):
        """Update table dengan data dari controller"""
        self.table.setRowCount(len(data_list))
        
        for row, data in enumerate(data_list):
            tanggal_item = QTableWidgetItem(data.get("tanggal", ""))
            tanggal_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            tanggal_item.setFont(QFont("Segoe UI", 12))
            tanggal_item.setForeground(QColor("#212121"))
            tanggal_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 0, tanggal_item)
            
            durasi_item = QTableWidgetItem(data.get("durasi", ""))
            durasi_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            durasi_item.setFont(QFont("Segoe UI", 12))
            durasi_item.setForeground(QColor("#212121"))
            durasi_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 1, durasi_item)
            
            kalori_item = QTableWidgetItem(f"{data.get('kalori', 0)} kkal")
            kalori_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            kalori_item.setFont(QFont("Segoe UI", 12))
            kalori_item.setForeground(QColor("#212121"))
            kalori_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 2, kalori_item)
            
            perubahan = data.get("perubahan", "0")
            perubahan_item = QTableWidgetItem(f"{perubahan}%")
            perubahan_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            font = QFont("Segoe UI", 12, QFont.Weight.Bold)
            perubahan_item.setFont(font)
            
            try:
                val = float(str(perubahan).replace("+", "").replace("%", ""))
                if val > 0:
                    perubahan_item.setForeground(QColor("#2E7D32"))
                elif val < 0:
                    perubahan_item.setForeground(QColor("#C62828"))
                else:
                    perubahan_item.setForeground(QColor("#424242"))
            except:
                perubahan_item.setForeground(QColor("#424242"))
            
            perubahan_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 3, perubahan_item)