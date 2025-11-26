from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QTextEdit, QLineEdit, QScrollArea)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor


class InfoRow(QFrame):
    """Widget untuk satu baris informasi"""
    def __init__(self, label, value, value_style=""):
        super().__init__()
        self.setup_ui(label, value, value_style)
    
    def setup_ui(self, label, value, value_style):
        self.setStyleSheet("background: transparent; border: none;")
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 8, 0, 8)
        layout.setSpacing(20)
        
        # Label
        label_widget = QLabel(label)
        label_widget.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        label_widget.setStyleSheet("color: #616161;")
        label_widget.setMinimumWidth(120)
        layout.addWidget(label_widget)
        
        # Value
        value_widget = QLabel(value)
        value_widget.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        if value_style:
            value_widget.setStyleSheet(value_style)
        else:
            value_widget.setStyleSheet("color: #212121;")
        layout.addWidget(value_widget, stretch=1)


class BimbinganUI(QWidget):
    """Halaman Bimbingan untuk Mentor (I-02 Bimbingan variant)"""
    ubah_target_clicked = pyqtSignal()
    bimbingan_baru_clicked = pyqtSignal()
    back_clicked = pyqtSignal()
    feedback_submitted = pyqtSignal(str, str)  # isi_feedback, motivasi
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header
        header = QLabel("Bimbingan")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        main_layout.addWidget(header)
        
        # Scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        scroll_content = QWidget()
        content_layout = QVBoxLayout(scroll_content)
        content_layout.setSpacing(25)
        
        # Section: Bimbingan Saya
        bimbingan_section = QFrame()
        bimbingan_section.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 30px;
                border: 2px solid #E0E0E0;
            }
        """)
        bimbingan_layout = QVBoxLayout(bimbingan_section)
        bimbingan_layout.setSpacing(15)
        
        section_title = QLabel("📋 Bimbingan Saya")
        section_title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        section_title.setStyleSheet("color: #212121;")
        bimbingan_layout.addWidget(section_title)
        
        # Info rows
        bimbingan_layout.addWidget(InfoRow("Mentor", "Fayyaz Akmal"))
        bimbingan_layout.addWidget(InfoRow("Target", "Mengurangi body fat sebanyak 5%"))
        bimbingan_layout.addWidget(InfoRow("Status", "Sedang Berjalan", 
                                          "color: #2E7D32; font-weight: bold;"))
        
        content_layout.addWidget(bimbingan_section)
        
        # Section: Feedback
        feedback_section = QFrame()
        feedback_section.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 30px;
                border: 2px solid #E0E0E0;
            }
        """)
        feedback_layout = QVBoxLayout(feedback_section)
        feedback_layout.setSpacing(20)
        
        feedback_title = QLabel("💬 Feedback")
        feedback_title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        feedback_title.setStyleSheet("color: #212121;")
        feedback_layout.addWidget(feedback_title)
        
        # Tanggal
        tanggal_label = QLabel("Tanggal")
        tanggal_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        tanggal_label.setStyleSheet("color: #616161;")
        feedback_layout.addWidget(tanggal_label)
        
        tanggal_value = QLabel("12 November 2025")
        tanggal_value.setFont(QFont("Segoe UI", 12))
        tanggal_value.setStyleSheet("color: #212121;")
        feedback_layout.addWidget(tanggal_value)
        
        # Isi Feedback
        isi_label = QLabel("Isi Feedback")
        isi_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        isi_label.setStyleSheet("color: #616161;")
        feedback_layout.addWidget(isi_label)
        
        isi_value = QLabel("Mengurangi konsumsi tepung")
        isi_value.setFont(QFont("Segoe UI", 12))
        isi_value.setStyleSheet("color: #212121; padding: 10px; background: #F5F5F5; border-radius: 6px;")
        isi_value.setWordWrap(True)
        feedback_layout.addWidget(isi_value)
        
        # Motivasi
        motivasi_label = QLabel("Motivasi")
        motivasi_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        motivasi_label.setStyleSheet("color: #616161;")
        feedback_layout.addWidget(motivasi_label)
        
        motivasi_value = QLabel("Semangat terus")
        motivasi_value.setFont(QFont("Segoe UI", 12))
        motivasi_value.setStyleSheet("color: #212121; padding: 10px; background: #E8F5E9; border-radius: 6px;")
        motivasi_value.setWordWrap(True)
        feedback_layout.addWidget(motivasi_value)
        
        content_layout.addWidget(feedback_section)
        
        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)
        
        # Action Buttons
        button_frame = QFrame()
        button_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 20px;
                border: 2px solid #E0E0E0;
            }
        """)
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(15)
        
        # Ubah Target Button
        ubah_target_btn = QPushButton("✏️  Ubah Target")
        ubah_target_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        ubah_target_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        ubah_target_btn.setFixedHeight(50)
        ubah_target_btn.setStyleSheet("""
            QPushButton {
                background-color: #424242;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 30px;
            }
            QPushButton:hover {
                background-color: #212121;
            }
        """)
        ubah_target_btn.clicked.connect(self.ubah_target_clicked.emit)
        
        # Bimbingan Baru Button
        bimbingan_baru_btn = QPushButton("➕ Bimbingan Baru")
        bimbingan_baru_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        bimbingan_baru_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        bimbingan_baru_btn.setFixedHeight(50)
        bimbingan_baru_btn.setStyleSheet("""
            QPushButton {
                background-color: #424242;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 30px;
            }
            QPushButton:hover {
                background-color: #212121;
            }
        """)
        bimbingan_baru_btn.clicked.connect(self.bimbingan_baru_clicked.emit)
        
        # Back Button
        back_btn = QPushButton("⬅️  Back")
        back_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.setFixedHeight(50)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #F44336;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 30px;
            }
            QPushButton:hover {
                background-color: #D32F2F;
            }
        """)
        back_btn.clicked.connect(self.back_clicked.emit)
        
        button_layout.addWidget(ubah_target_btn)
        button_layout.addWidget(bimbingan_baru_btn)
        button_layout.addStretch()
        button_layout.addWidget(back_btn)
        
        main_layout.addWidget(button_frame)
    
    def load_bimbingan_data(self, data):
        """Load data bimbingan dari controller"""
        # Update UI dengan data baru
        pass