from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem, QHeaderView, QFrame,
    QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QPainter, QColor
from PyQt6.QtCharts import QChart, QChartView, QLineSeries,  QDateTimeAxis, QValueAxis
from datetime import datetime, timedelta
from views.components import BackButton


class ProgressUI(QWidget):
    """Halaman Progress - Laporan Progres Kesehatan (I-07)
       Versi: halaman bisa di-scroll, tabel tampil penuh tanpa scrollbar internal.
    """
    
    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        # ========= ROOT LAYOUT + SCROLLAREA =========
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        # samakan style scrollbar dengan halaman UI lain
        scroll.setStyleSheet("""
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

        root_layout.addWidget(scroll)

        # Widget isi yang akan di-scroll
        content = QWidget()
        scroll.setWidget(content)

        main_layout = QVBoxLayout(content)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(24)

        self.setStyleSheet("background-color: #F8F9FA;")

        # ================= HEADER =================
        header_frame = QFrame()
        header_frame.setStyleSheet("background: transparent;")
        header_layout = QHBoxLayout(header_frame)
        header_layout.setSpacing(20)
        header_layout.setContentsMargins(0, 0, 0, 0)

        back_btn = BackButton()
        back_btn.clicked.connect(self.back_clicked.emit)
        header_layout.addWidget(back_btn)
        
        header = QLabel("Progress")
        header.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        header_layout.addWidget(header)
        header_layout.addStretch()

        main_layout.addWidget(header_frame)

        subheader = QLabel("Laporan Progres Kesehatan")
        subheader.setFont(QFont("Segoe UI", 14))
        subheader.setStyleSheet("color: #616161;")
        main_layout.addWidget(subheader)

        # ================= TABEL (CARD) =================
        table_frame = QFrame()
        table_frame.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 12px;
                border: 1px solid #E0E0E0;
            }
        """)
        table_main_layout = QVBoxLayout(table_frame)
        table_main_layout.setContentsMargins(20, 18, 20, 20)
        table_main_layout.setSpacing(16)

        table_header_layout = QHBoxLayout()
        table_header_layout.setContentsMargins(0, 0, 0, 0)
        table_header_layout.setSpacing(0)

        table_label = QLabel("📊 Tabel Laporan")
        table_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        table_label.setStyleSheet("color: #212121;")

        table_header_layout.addWidget(table_label)
        table_header_layout.addStretch()
        table_main_layout.addLayout(table_header_layout)

        # Tabel utama
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Tanggal", "Durasi", "Kalori", "Perubahan (%)"])

        # Styling tabel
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
                color: #212121;
                padding: 18px 12px;
                border: none;
                border-bottom: 2px solid #1976D2;
                font-weight: bold;
                font-size: 13pt;
                text-align: center;
            }
        """)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)

        self.table.setAlternatingRowColors(False)
        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(56)

        # Matikan scrollbar internal, biar scroll di level halaman saja
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.load_sample_data()      # isi contoh + sesuaikan tinggi tabel

        table_main_layout.addWidget(self.table)
        main_layout.addWidget(table_frame)

        # ================= GRAFIK (CARD) =================
        chart_frame = QFrame()
        chart_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #E0E0E0;
            }
        """)
        chart_layout = QVBoxLayout(chart_frame)
        chart_layout.setContentsMargins(20, 18, 20, 20)
        chart_layout.setSpacing(16)

        chart_header_layout = QHBoxLayout()
        chart_header_layout.setContentsMargins(0, 0, 0, 0)
        chart_header_layout.setSpacing(0)

        chart_label = QLabel("📈 Grafik Progres Kesehatan")
        chart_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        chart_label.setStyleSheet("color: #212121;")

        chart_header_layout.addWidget(chart_label)
        chart_header_layout.addStretch()
        chart_layout.addLayout(chart_header_layout)

        self.chart_view = self.create_chart()
        chart_layout.addWidget(self.chart_view)

        main_layout.addWidget(chart_frame)
        main_layout.addStretch()

    # =============== DATA TABEL ===============

    def load_sample_data(self):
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

                font = QFont("Segoe UI", 12)

                if col == 3:  # kolom perubahan
                    font.setBold(True)
                    if "+" in value:
                        item.setForeground(QColor("#2E7D32"))
                    elif "-" in value:
                        item.setForeground(QColor("#C62828"))
                else:
                    item.setForeground(QColor("#212121"))

                item.setFont(font)
                item.setBackground(QColor("#FFFFFF"))
                self.table.setItem(row, col, item)

        # Sesuaikan tinggi tabel agar semua baris terlihat
        self.adjust_table_height()

    def adjust_table_height(self):
        """Set tinggi tabel = tinggi header + semua baris (tanpa scrollbar internal)."""
        vh = self.table.verticalHeader()
        hh = self.table.horizontalHeader()
        total_height = vh.length() + hh.height() + 6   # + margin kecil

        # Supaya tabel selalu menyesuaikan isi (dan tidak diskroll di dalam)
        self.table.setMinimumHeight(total_height)
        self.table.setMaximumHeight(total_height)

    # =============== DATA GRAFIK ===============

    def create_chart(self):
        series = QLineSeries()
        series.setName("Kalori Terbakar")

        base_date = datetime.now() - timedelta(days=6)
        data_points = [100, 120, 180, 150, 200, 220, 280]

        for i, value in enumerate(data_points):
            date = base_date + timedelta(days=i)
            timestamp = int(date.timestamp() * 1000)
            series.append(timestamp, value)

        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("Tren Kalori Mingguan")
        chart.setTitleFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)

        chart.setBackgroundBrush(QColor("#FFFFFF"))
        chart.setTitleBrush(QColor("#212121"))

        axis_x = QDateTimeAxis()
        axis_x.setFormat("d MMM")
        axis_x.setTitleText("Tanggal")
        axis_x.setTitleFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        axis_x.setLabelsFont(QFont("Segoe UI", 10))
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)

        axis_y = QValueAxis()
        axis_y.setLabelFormat("%d")
        axis_y.setTitleText("Kalori (kkal)")
        axis_y.setTitleFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        axis_y.setLabelsFont(QFont("Segoe UI", 10))
        axis_y.setRange(0, 350)
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)

        chart.legend().setVisible(True)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        chart.legend().setFont(QFont("Segoe UI", 10))

        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        chart_view.setMinimumHeight(360)  # tinggi cukup agar grafik kelihatan penuh

        return chart_view

    # =============== UPDATE DARI CONTROLLER ===============

    def update_progress_data(self, data_list):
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
            except Exception:
                perubahan_item.setForeground(QColor("#424242"))

            perubahan_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 3, perubahan_item)

        # setiap kali data berubah, sesuaikan lagi tinggi tabel
        self.adjust_table_height()

    def update_chart_data(self, data_points):
        self.chart_view.chart().removeAllSeries()

        series = QLineSeries()
        series.setName("Kalori Terbakar")

        for point in data_points:
            date = point.get("date")
            value = point.get("value", 0)
            if isinstance(date, datetime):
                timestamp = int(date.timestamp() * 1000)
                series.append(timestamp, value)

        chart = self.chart_view.chart()
        chart.addSeries(series)

        for axis in chart.axes():
            series.attachAxis(axis)
