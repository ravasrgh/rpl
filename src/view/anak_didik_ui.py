from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QScrollArea, QButtonGroup)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor


class AnakDidikCard(QFrame):
    """Card untuk satu anak didik di daftar"""
    def __init__(self, nama):
        super().__init__()
        self.nama = nama
        self.setup_ui()
    
    def setup_ui(self):
        self.setStyleSheet("""
            QFrame {
                background-color: #F5F5F5;
                border: 2px solid #E0E0E0;
                border-radius: 10px;
                padding: 15px 20px;
            }
            QFrame:hover {
                background-color: #E3F2FD;
                border: 2px solid #2196F3;
            }
        """)
        self.setFixedHeight(60)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)
        
        # Nama
        nama_label = QLabel(self.nama)
        nama_label.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        nama_label.setStyleSheet("color: #212121; background: transparent; border: none;")
        layout.addWidget(nama_label)
        
        layout.addStretch()


class PenerimaanRow(QFrame):
    """Row untuk satu request penerimaan anak didik"""
    terima_clicked = pyqtSignal(str)  # Emit nama
    tolak_clicked = pyqtSignal(str)  # Emit nama
    
    def __init__(self, nama, status="Ditolak"):
        super().__init__()
        self.nama = nama
        self.status = status
        self.setup_ui()
    
    def setup_ui(self):
        self.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding: 15px 20px;
            }
        """)
        
        layout = QHBoxLayout(self)
        layout.setSpacing(20)
        
        # Nama
        nama_label = QLabel(self.nama)
        nama_label.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        nama_label.setStyleSheet("color: #212121;")
        nama_label.setMinimumWidth(250)
        layout.addWidget(nama_label)
        
        # Status
        status_label = QLabel(self.status)
        status_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        if self.status == "Diterima":
            status_label.setStyleSheet("color: #2E7D32;")
        else:
            status_label.setStyleSheet("color: #C62828;")
        status_label.setMinimumWidth(100)
        status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(status_label)
        
        layout.addStretch()
        
        # Terima Button
        terima_btn = QPushButton("Diterima")
        terima_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        terima_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        terima_btn.setFixedSize(100, 38)
        terima_btn.setStyleSheet("""
            QPushButton {
                background-color: #616161;
                color: white;
                border: none;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #424242;
            }
        """)
        terima_btn.clicked.connect(lambda: self.terima_clicked.emit(self.nama))
        layout.addWidget(terima_btn)


class AnakDidikUI(QWidget):
    """Halaman Anak Didik untuk Mentor (I-14)"""
    save_clicked = pyqtSignal(dict)  # Emit acceptance data
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.acceptance_data = {}
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header
        header = QLabel("Anak Didik")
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
        
        # Section 1: Nama Anak Bimbingan
        nama_section = QFrame()
        nama_section.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 30px;
                border: 2px solid #E0E0E0;
            }
        """)
        nama_layout = QVBoxLayout(nama_section)
        nama_layout.setSpacing(15)
        
        nama_title = QLabel("👥 Nama Anak Bimbingan")
        nama_title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        nama_title.setStyleSheet("color: #212121;")
        nama_layout.addWidget(nama_title)
        
        # List anak didik
        anak_didik_list = ["Fayyaz Akmal", "Fawwaz Azzam", "Nathan", "Akmal Lauda"]
        
        for nama in anak_didik_list:
            card = AnakDidikCard(nama)
            nama_layout.addWidget(card)
        
        content_layout.addWidget(nama_section)
        
        # Section 2: Penerimaan Anak Didik
        penerimaan_section = QFrame()
        penerimaan_section.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 30px;
                border: 2px solid #E0E0E0;
            }
        """)
        penerimaan_layout = QVBoxLayout(penerimaan_section)
        penerimaan_layout.setSpacing(20)
        
        # Header with menu icon
        penerimaan_header = QHBoxLayout()
        
        penerimaan_title = QLabel("📋 Penerimaan Anak Didik")
        penerimaan_title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        penerimaan_title.setStyleSheet("color: #212121;")
        penerimaan_header.addWidget(penerimaan_title)
        
        penerimaan_header.addStretch()
        
        menu_btn = QPushButton("⋮")
        menu_btn.setFont(QFont("Arial", 20))
        menu_btn.setFixedSize(35, 35)
        menu_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        menu_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: 2px solid #BDBDBD;
                border-radius: 17px;
                color: #616161;
            }
            QPushButton:hover {
                background-color: #E3F2FD;
                border: 2px solid #2196F3;
                color: #2196F3;
            }
        """)
        penerimaan_header.addWidget(menu_btn)
        
        penerimaan_layout.addLayout(penerimaan_header)
        
        # Table Headers
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background-color: #F5F5F5;
                border-radius: 8px;
                padding: 12px 20px;
                border: 1px solid #E0E0E0;
            }
        """)
        header_layout = QHBoxLayout(header_frame)
        header_layout.setSpacing(20)
        
        nama_header = QLabel("Nama")
        nama_header.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        nama_header.setStyleSheet("color: #616161; background: transparent; border: none;")
        nama_header.setMinimumWidth(250)
        header_layout.addWidget(nama_header)
        
        status_header = QLabel("Status Penerimaan")
        status_header.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        status_header.setStyleSheet("color: #616161; background: transparent; border: none;")
        status_header.setMinimumWidth(100)
        status_header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(status_header)
        
        header_layout.addStretch()
        
        # Spacer for button
        header_layout.addSpacing(100)
        
        penerimaan_layout.addWidget(header_frame)
        
        # Request rows
        self.request_layout = QVBoxLayout()
        self.request_layout.setSpacing(12)
        
        requests = [
            {"nama": "Nathanael Gunawan", "status": "Ditolak"},
            {"nama": "Alfada Dharma", "status": "Ditolak"},
            {"nama": "Rava Khoman", "status": "Ditolak"},
            {"nama": "Rafif Farras", "status": "Ditolak"},
        ]
        
        for req in requests:
            row = PenerimaanRow(req["nama"], req["status"])
            row.terima_clicked.connect(self.on_terima_clicked)
            self.request_layout.addWidget(row)
        
        penerimaan_layout.addLayout(self.request_layout)
        
        content_layout.addWidget(penerimaan_section)
        
        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)
        
        # Save Button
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
        
        button_layout.addStretch()
        
        save_btn = QPushButton("💾 Save")
        save_btn.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.setFixedHeight(55)
        save_btn.setFixedWidth(180)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #388E3C;
            }
        """)
        save_btn.clicked.connect(self.on_save)
        button_layout.addWidget(save_btn)
        
        main_layout.addWidget(button_frame)
    
    def on_terima_clicked(self, nama):
        """Handle terima button click"""
        self.acceptance_data[nama] = True
        print(f"✅ Diterima: {nama}")
        
        # Show confirmation
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.information(
            self,
            "Request Diterima",
            f"✅ Anda telah menerima {nama} sebagai anak didik.\n\n"
            "Klik 'Save' untuk menyimpan perubahan."
        )
    
    def on_save(self):
        """Save all acceptance data"""
        if not self.acceptance_data:
            from PyQt6.QtWidgets import QMessageBox
            QMessageBox.warning(
                self,
                "Tidak Ada Perubahan",
                "Tidak ada perubahan untuk disimpan.\n\n"
                "Klik 'Diterima' pada anak didik yang ingin Anda terima."
            )
            return
        
        self.save_clicked.emit(self.acceptance_data)
        
        from PyQt6.QtWidgets import QMessageBox
        accepted_count = len(self.acceptance_data)
        accepted_names = ", ".join(self.acceptance_data.keys())
        
        QMessageBox.information(
            self,
            "✅ Data Disimpan",
            f"Berhasil menerima {accepted_count} anak didik:\n\n"
            f"{accepted_names}\n\n"
            "Mereka sekarang dapat Anda bimbing."
        )
        
        # Clear acceptance data after save
        self.acceptance_data.clear()