import sys
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QTabWidget, QGraphicsDropShadowEffect, QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor

# UI UTAMA DAFTAR BIMBINGAN
class BimbinganUI(QWidget):
    # Sinyal baru untuk navigasi ke halaman FeedbackUI
    # Mengirim dictionary data siswa (id, nama, target)
    open_feedback_page = pyqtSignal(dict) 

    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_dummy_data()

    def setup_ui(self):
        self.setStyleSheet("background-color: #F8F9FA;")

        # Layout Utama
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 30, 40, 40)
        main_layout.setSpacing(20)

        # Header
        header_lbl = QLabel("Daftar Bimbingan")
        header_lbl.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        header_lbl.setStyleSheet("color: #263238;")
        main_layout.addWidget(header_lbl)

        subtitle = QLabel("Kelola permintaan masuk dan berikan feedback kepada anak didik Anda.")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #78909C; margin-bottom: 10px;")
        main_layout.addWidget(subtitle)

        # --- 1. DEFINISIKAN STYLE SCROLLBAR DI SINI (Agar bisa dipakai berulang) ---
        scroll_style = """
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
        """

        # Tab Widget
        self.tabs = QTabWidget()
        self.tabs.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        self.tabs.setStyleSheet("""
            QTabWidget::pane { border: none; background: transparent; }
            QTabBar::tab {
                background: transparent; color: #78909C; padding: 12px 20px;
                border-bottom: 3px solid transparent; margin-right: 10px;
            }
            QTabBar::tab:selected { color: #2196F3; border-bottom: 3px solid #2196F3; }
            QTabBar::tab:hover { color: #455A64; background: #EEEEEE; border-radius: 5px;}
        """)

        # Tab 1: Bimbingan Aktif (Ongoing)
        self.tab_active = QWidget()
        self.layout_active = QVBoxLayout(self.tab_active)
        self.layout_active.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.layout_active.setSpacing(15)

        # Scroll Area untuk Tab Active
        scroll_active = QScrollArea()
        scroll_active.setWidgetResizable(True)
        scroll_active.setFrameShape(QFrame.Shape.NoFrame)
        
        # --- 2. TERAPKAN STYLE KE SCROLL_ACTIVE ---
        scroll_active.setStyleSheet(scroll_style) 
        
        scroll_active.setWidget(self.tab_active)

        # Tab 2: Permintaan Masuk (Requests)
        self.tab_requests = QWidget()
        self.layout_requests = QVBoxLayout(self.tab_requests)
        self.layout_requests.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.layout_requests.setSpacing(15)

        scroll_requests = QScrollArea()
        scroll_requests.setWidgetResizable(True)
        scroll_requests.setFrameShape(QFrame.Shape.NoFrame)
        
        # --- 3. TERAPKAN STYLE KE SCROLL_REQUESTS ---
        scroll_requests.setStyleSheet(scroll_style)
        
        scroll_requests.setWidget(self.tab_requests)

        self.tabs.addTab(scroll_active, "Sedang Berjalan")
        self.tabs.addTab(scroll_requests, "Permintaan Masuk")
        
        main_layout.addWidget(self.tabs)

    def load_dummy_data(self):
        # Data Dummy: Bimbingan Aktif
        self.active_data = [
            {"id": 1, "nama": "Fayyaz Akmal", "target": "Turun berat badan 5kg dalam 2 bulan", "last_fb": "2 hari lalu", "status": "On Track"},
            {"id": 2, "nama": "Nathan Gunawan", "target": "Menambah massa otot (Bulking)", "last_fb": "Belum ada", "status": "Perlu Perhatian"},
            {"id": 3, "nama": "Rava Khoman", "target": "Persiapan Marathon 10K", "last_fb": "Kemarin", "status": "On Track"},
        ]

        # Data Dummy: Permintaan
        self.request_data = [
            {"id": 101, "nama": "Budi Santoso", "target": "Ingin memperbaiki pola tidur dan diet", "date": "12 Nov 2025"},
            {"id": 102, "nama": "Siti Aminah", "target": "Pemula yoga, ingin fleksibilitas", "date": "13 Nov 2025"},
        ]

        self.refresh_ui()

    def refresh_ui(self):
        # Clear layouts
        self._clear_layout(self.layout_active)
        self._clear_layout(self.layout_requests)

        # Render Active
        if not self.active_data:
            self.layout_active.addWidget(QLabel("Belum ada bimbingan aktif."))
        else:
            for item in self.active_data:
                self.layout_active.addWidget(self.create_active_card(item))

        # Render Requests
        if not self.request_data:
            self.layout_requests.addWidget(QLabel("Tidak ada permintaan baru."))
        else:
            for item in self.request_data:
                self.layout_requests.addWidget(self.create_request_card(item))

    def _clear_layout(self, layout):
        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

    # --- CARD COMPONENTS ---

    def create_active_card(self, data):
        card = QFrame()
        card.setStyleSheet("""
            QFrame { background-color: white; border-radius: 12px; border: 1px solid #E0E0E0; }
            QFrame:hover { border: 1px solid #2196F3; }
        """)
        self._add_shadow(card)
        
        layout = QHBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # Avatar
        lbl_icon = QLabel("👨‍🎓")
        lbl_icon.setFont(QFont("Segoe UI Emoji", 30))
        lbl_icon.setStyleSheet("border: none; background: transparent;")
        layout.addWidget(lbl_icon)

        # Info
        info_layout = QVBoxLayout()
        name = QLabel(data['nama'])
        name.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        name.setStyleSheet("border: none; color: #263238;")
        
        target = QLabel(f"🎯 Target: {data['target']}")
        target.setFont(QFont("Segoe UI", 10))
        target.setStyleSheet("border: none; color: #546E7A;")
        target.setWordWrap(True)

        status_color = "#4CAF50" if data['status'] == "On Track" else "#FF9800"
        status = QLabel(f"Status: {data['status']}  •  Terakhir feedback: {data['last_fb']}")
        status.setFont(QFont("Segoe UI", 9, QFont.Weight.DemiBold))
        status.setStyleSheet(f"border: none; color: {status_color}; margin-top: 5px;")

        info_layout.addWidget(name)
        info_layout.addWidget(target)
        info_layout.addWidget(status)
        layout.addLayout(info_layout, stretch=1)

        # Action Button
        btn_feedback = QPushButton("Beri Feedback")
        btn_feedback.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_feedback.setFixedSize(130, 38)
        btn_feedback.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        btn_feedback.setStyleSheet("""
            QPushButton { background-color: #E3F2FD; color: #1976D2; border: none; border-radius: 6px; }
            QPushButton:hover { background-color: #BBDEFB; }
        """)
        # CONNECT SIGNAL HERE: Kirim data siswa ke Main Window
        btn_feedback.clicked.connect(lambda: self.open_feedback_page.emit(data))
        
        layout.addWidget(btn_feedback)

        return card

    def create_request_card(self, data):
        card = QFrame()
        card.setStyleSheet("background-color: white; border-radius: 12px; border: 1px solid #E0E0E0;")
        self._add_shadow(card)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # Avatar
        lbl_icon = QLabel("👋")
        lbl_icon.setFont(QFont("Segoe UI Emoji", 30))
        lbl_icon.setStyleSheet("border: none; background: transparent;")
        layout.addWidget(lbl_icon)

        # Info
        info_layout = QVBoxLayout()
        name = QLabel(data['nama'])
        name.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        name.setStyleSheet("border: none; color: #263238;")
        
        target = QLabel(f"📝 Mengajukan target: \"{data['target']}\"")
        target.setFont(QFont("Segoe UI", 10))
        target.setStyleSheet("border: none; color: #546E7A;")
        target.setWordWrap(True)

        date = QLabel(f"Diajukan pada: {data['date']}")
        date.setFont(QFont("Segoe UI", 9))
        date.setStyleSheet("border: none; color: #90A4AE; margin-top: 5px;")

        info_layout.addWidget(name)
        info_layout.addWidget(target)
        info_layout.addWidget(date)
        layout.addLayout(info_layout, stretch=1)

        # Actions
        btn_layout = QVBoxLayout()
        btn_accept = QPushButton("Terima")
        btn_accept.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_accept.setFixedSize(100, 32)
        btn_accept.setStyleSheet("""
            QPushButton { background-color: #4CAF50; color: white; border-radius: 6px; font-weight: bold; }
            QPushButton:hover { background-color: #43A047; }
        """)
        btn_accept.clicked.connect(lambda: self.handle_request(data['id'], True))

        btn_reject = QPushButton("Tolak")
        btn_reject.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_reject.setFixedSize(100, 32)
        btn_reject.setStyleSheet("""
            QPushButton { background-color: white; color: #F44336; border: 1px solid #F44336; border-radius: 6px; font-weight: bold; }
            QPushButton:hover { background-color: #FFEBEE; }
        """)
        btn_reject.clicked.connect(lambda: self.handle_request(data['id'], False))

        btn_layout.addWidget(btn_accept)
        btn_layout.addWidget(btn_reject)
        layout.addLayout(btn_layout)

        return card

    def _add_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 15))
        shadow.setOffset(0, 3)
        widget.setGraphicsEffect(shadow)

    # --- LOGIC ---

    def handle_request(self, req_id, accepted):
        # Logic untuk menerima/menolak request tetap di sini
        self.request_data = [req for req in self.request_data if req['id'] != req_id]
        
        if accepted:
            QMessageBox.information(self, "Berhasil", "Permintaan bimbingan diterima.")
            self.active_data.append({"id": 99, "nama": "Anak Baru", "target": "Target Baru", "last_fb": "Baru saja", "status": "On Track"})
        else:
            QMessageBox.information(self, "Info", "Permintaan bimbingan ditolak.")
            
        self.refresh_ui()