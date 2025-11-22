from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QFrame)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPainter, QColor
from PyQt6.QtCharts import QChart, QChartView, QLineSeries, QValueAxis, QDateTimeAxis
from PyQt6.QtCore import QDateTime
from datetime import datetime, timedelta


class ProgressUI(QWidget):
    """Halaman Progress - Laporan Progres Kesehatan (I-07) - Diperbaiki"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header dengan styling lebih baik
        header_frame = QFrame()
        header_frame.setStyleSheet("background: transparent;")
        header_layout = QVBoxLayout(header_frame)
        header_layout.setSpacing(8)
        
        header = QLabel("Progress")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        header_layout.addWidget(header)
        
        subheader = QLabel("Laporan Progres Kesehatan")
        subheader.setFont(QFont("Segoe UI", 14))
        subheader.setStyleSheet("color: #616161;")
        header_layout.addWidget(subheader)
        
        main_layout.addWidget(header_frame)
        
        # Table Section dengan header yang lebih jelas
        table_header_layout = QHBoxLayout()
        
        table_label = QLabel("📊 Tabel Laporan")
        table_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        table_label.setStyleSheet("color: #212121;")
        
        table_header_layout.addWidget(table_label)
        table_header_layout.addStretch()
        
        main_layout.addLayout(table_header_layout)
        
        # Tabel dengan styling yang sangat terbaca
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Tanggal", "Durasi", "Kalori", "Perubahan (%)"])
        
        # Style table - SATU WARNA, SANGAT TERBACA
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
        
        # Configure columns untuk keterbacaan optimal
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        
        self.table.setAlternatingRowColors(False)  # Disable alternating colors
        self.table.verticalHeader().setVisible(False)
        self.table.setMinimumHeight(300)
        
        # Row height untuk keterbacaan
        self.table.verticalHeader().setDefaultSectionSize(65)
        
        # Load sample data
        self.load_sample_data()
        
        main_layout.addWidget(self.table)
        
        # Chart Section dengan styling lebih baik
        chart_header_layout = QHBoxLayout()
        
        chart_label = QLabel("📈 Grafik Progres Kesehatan")
        chart_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        chart_label.setStyleSheet("color: #212121;")
        
        chart_header_layout.addWidget(chart_label)
        chart_header_layout.addStretch()
        
        main_layout.addLayout(chart_header_layout)
        
        # Chart dengan frame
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
        
        main_layout.addWidget(chart_frame)
    
    def load_sample_data(self):
        """Load sample data dengan format yang sangat terbaca - SATU WARNA"""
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
                
                # Font yang lebih besar untuk keterbacaan
                font = QFont("Segoe UI", 12)
                
                # Color code untuk Perubahan dengan warna yang jelas
                if col == 3:
                    font.setBold(True)
                    if "+" in value:
                        item.setForeground(QColor("#2E7D32"))  # Hijau gelap
                    elif "-" in value:
                        item.setForeground(QColor("#C62828"))  # Merah gelap
                else:
                    item.setForeground(QColor("#212121"))
                
                item.setFont(font)
                item.setBackground(QColor("#FFFFFF"))  # Semua putih
                
                self.table.setItem(row, col, item)
    
    def create_chart(self):
        """Create line chart dengan styling yang lebih baik"""
        series = QLineSeries()
        series.setName("Kalori Terbakar")
        
        # Sample data points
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
        
        # Styling chart
        chart.setBackgroundBrush(QColor("#FFFFFF"))
        chart.setTitleBrush(QColor("#212121"))
        
        # X axis (Date)
        axis_x = QDateTimeAxis()
        axis_x.setFormat("d Nov")
        axis_x.setTitleText("Tanggal")
        axis_x.setTitleFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        axis_x.setLabelsFont(QFont("Segoe UI", 10))
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)
        
        # Y axis (Value)
        axis_y = QValueAxis()
        axis_y.setLabelFormat("%d")
        axis_y.setTitleText("Kalori (kkal)")
        axis_y.setTitleFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        axis_y.setLabelsFont(QFont("Segoe UI", 10))
        axis_y.setRange(0, 350)
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)
        
        # Legend
        chart.legend().setVisible(True)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        chart.legend().setFont(QFont("Segoe UI", 10))
        
        # Create chart view
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        chart_view.setMinimumHeight(350)
        
        return chart_view
    
    def update_progress_data(self, data_list):
        """Update table dengan data dari controller - SATU WARNA"""
        self.table.setRowCount(len(data_list))
        
        for row, data in enumerate(data_list):
            # Tanggal
            tanggal_item = QTableWidgetItem(data.get("tanggal", ""))
            tanggal_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            tanggal_item.setFont(QFont("Segoe UI", 12))
            tanggal_item.setForeground(QColor("#212121"))
            tanggal_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 0, tanggal_item)
            
            # Durasi
            durasi_item = QTableWidgetItem(data.get("durasi", ""))
            durasi_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            durasi_item.setFont(QFont("Segoe UI", 12))
            durasi_item.setForeground(QColor("#212121"))
            durasi_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 1, durasi_item)
            
            # Kalori
            kalori_item = QTableWidgetItem(f"{data.get('kalori', 0)} kkal")
            kalori_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            kalori_item.setFont(QFont("Segoe UI", 12))
            kalori_item.setForeground(QColor("#212121"))
            kalori_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 2, kalori_item)
            
            # Perubahan
            perubahan = data.get("perubahan", "0")
            perubahan_item = QTableWidgetItem(f"{perubahan}%")
            perubahan_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            
            font = QFont("Segoe UI", 12, QFont.Weight.Bold)
            perubahan_item.setFont(font)
            
            # Color code yang jelas
            try:
                val = float(str(perubahan).replace("+", "").replace("%", ""))
                if val > 0:
                    perubahan_item.setForeground(QColor("#2E7D32"))  # Hijau gelap
                elif val < 0:
                    perubahan_item.setForeground(QColor("#C62828"))  # Merah gelap
                else:
                    perubahan_item.setForeground(QColor("#424242"))
            except:
                perubahan_item.setForeground(QColor("#424242"))
            
            perubahan_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 3, perubahan_item)
    
    def update_chart_data(self, data_points):
        """Update chart dengan data baru"""
        # Remove existing series
        self.chart_view.chart().removeAllSeries()
        
        # Create new series
        series = QLineSeries()
        series.setName("Kalori Terbakar")
        
        for point in data_points:
            date = point.get("date")
            value = point.get("value", 0)
            if isinstance(date, datetime):
                timestamp = int(date.timestamp() * 1000)
                series.append(timestamp, value)
        
        self.chart_view.chart().addSeries(series)
        
        # Reattach axes
        for axis in self.chart_view.chart().axes():
            series.attachAxis(axis)