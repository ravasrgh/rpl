import sys
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QTextEdit, QGraphicsDropShadowEffect, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor

class FeedbackUI(QWidget):
    # Signal untuk navigasi kembali dan submit data
    back_clicked = pyqtSignal()
    submit_clicked = pyqtSignal(dict) # Mengirim data feedback {id, feedback, motivasi}

    def __init__(self):
        super().__init__()
        self.student_data = {} 
        self.setup_ui()

    def setup_ui(self):
        # [PENTING] Background Halaman dibuat Abu-abu Soft (#F5F7FA)
        # Ini memberikan kontras dengan Sidebar (Putih) agar tidak terlihat menyatu
        self.setStyleSheet("background-color: #F5F7FA;")

        # Layout Utama (Pusatkan konten secara horizontal)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        # --- CONTAINER PEMBUNGKUS (Agar layout rapi di tengah) ---
        container = QWidget()
        container.setFixedWidth(850) # Lebar ideal agar enak dibaca
        container.setStyleSheet("background-color: transparent;") # Transparan agar ikut warna background utama
        
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(0, 40, 0, 40) # Margin atas bawah lega
        container_layout.setSpacing(20)

        # --- 1. HEADER SECTION ---
        header_frame = QFrame()
        header_frame.setStyleSheet("border: none;")
        header_layout = QVBoxLayout(header_frame)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(5)

        # Breadcrumb
        lbl_breadcrumb = QLabel("Bimbingan  /  Beri Feedback")
        lbl_breadcrumb.setFont(QFont("Segoe UI", 10, QFont.Weight.Medium))
        lbl_breadcrumb.setStyleSheet("color: #78909C;") # Abu-abu medium
        
        # Judul Utama
        self.lbl_title = QLabel("Feedback Progres Siswa")
        self.lbl_title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        self.lbl_title.setStyleSheet("color: #263238;") # Hitam/Biru gelap
        self.lbl_title.setWordWrap(True)

        header_layout.addWidget(lbl_breadcrumb)
        header_layout.addWidget(self.lbl_title)
        container_layout.addWidget(header_frame)

        # --- 2. FORM CARD (Kotak Putih) ---
        self.form_card = QFrame()
        self.form_card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 12px;
                border: 1px solid #E0E0E0; 
            }
        """)
        
        # Efek Bayangan (Shadow) agar card "mengambang"
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 10)) # Shadow halus
        shadow.setOffset(0, 4)
        self.form_card.setGraphicsEffect(shadow)

        form_layout = QVBoxLayout(self.form_card)
        form_layout.setContentsMargins(35, 35, 35, 35) # Padding lega di dalam card
        form_layout.setSpacing(25)

        # Input A: Feedback
        lbl_fb = QLabel("📝 Komentar & Evaluasi")
        lbl_fb.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        lbl_fb.setStyleSheet("color: #37474F; border: none;")
        
        self.input_feedback = QTextEdit()
        self.input_feedback.setPlaceholderText("Tuliskan evaluasi mendalam mengenai pencapaian target kesehatan siswa...")
        self.input_feedback.setMinimumHeight(120)
        self.input_feedback.setStyleSheet(self._get_input_style())

        form_layout.addWidget(lbl_fb)
        form_layout.addWidget(self.input_feedback)

        # Divider halus
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFrameShadow(QFrame.Shadow.Plain)
        divider.setStyleSheet("color: #EEEEEE;")
        form_layout.addWidget(divider)

        # Input B: Motivasi
        lbl_mot = QLabel("🔥 Pesan Motivasi")
        lbl_mot.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        lbl_mot.setStyleSheet("color: #37474F; border: none;")

        self.input_motivasi = QTextEdit()
        self.input_motivasi.setPlaceholderText("Berikan kata-kata penyemangat agar siswa tetap konsisten...")
        self.input_motivasi.setMinimumHeight(100)
        self.input_motivasi.setStyleSheet(self._get_input_style())

        form_layout.addWidget(lbl_mot)
        form_layout.addWidget(self.input_motivasi)

        container_layout.addWidget(self.form_card)

        # --- 3. ACTION BUTTONS (Bawah Kanan) ---
        btn_container = QWidget()
        btn_container.setStyleSheet("background-color: transparent;")
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.setContentsMargins(0, 10, 0, 0)
        btn_layout.setSpacing(15)

        # Tombol Batal (Secondary - Putih/Outline)
        self.btn_back = QPushButton("Batal")
        self.btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_back.setFixedSize(120, 42)
        self.btn_back.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
        self.btn_back.setStyleSheet("""
            QPushButton {
                background-color: #FFFFFF;
                color: #546E7A;
                border: 1px solid #CFD8DC;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #ECEFF1;
                color: #37474F;
                border-color: #B0BEC5;
            }
        """)
        self.btn_back.clicked.connect(self.back_clicked.emit)

        # Tombol Kirim (Primary - Hijau Tegas)
        self.btn_kirim = QPushButton("Kirim Feedback")
        self.btn_kirim.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_kirim.setFixedSize(160, 42)
        self.btn_kirim.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        self.btn_kirim.setStyleSheet("""
            QPushButton {
                background-color: #2196F3; /* Biru Utama */
                color: white;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)
        self.btn_kirim.clicked.connect(self.handle_submit)

        # Atur posisi tombol di kanan
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_back)
        btn_layout.addWidget(self.btn_kirim)

        container_layout.addWidget(btn_container)
        
        # Tambahkan container ke layout utama
        main_layout.addWidget(container)

    def _get_input_style(self):
        """Style untuk Input agar jelas dan terbaca"""
        return """
            QTextEdit {
                background-color: #FAFAFA; /* Sedikit beda dengan putih kartu */
                border: 1px solid #CFD8DC;
                border-radius: 8px;
                padding: 12px;
                font-family: "Segoe UI";
                font-size: 14px; /* Ukuran font nyaman dibaca */
                color: #263238; /* Warna teks gelap */
                line-height: 1.5;
            }
            QTextEdit:focus {
                background-color: #FFFFFF;
                border: 2px solid #2196F3; /* Highlight biru saat diketik */
                color: #000000;
            }
            QTextEdit::placeholder {
                color: #90A4AE;
                font-style: italic;
            }
        """

    def set_student_data(self, data):
        """Dipanggil dari controller untuk mengisi data siswa sebelum halaman ditampilkan"""
        self.student_data = data
        student_name = data.get('nama', 'Siswa')
        # Update judul dengan nama siswa
        self.lbl_title.setText(f"Feedback untuk {student_name}")
        
        # Reset input
        self.input_feedback.clear()
        self.input_motivasi.clear()

    def handle_submit(self):
        """Mengirim data input ke controller"""
        data = {
            "student_id": self.student_data.get('id'),
            "student_name": self.student_data.get('nama'),
            "feedback": self.input_feedback.toPlainText(),
            "motivasi": self.input_motivasi.toPlainText()
        }
        self.submit_clicked.emit(data)

# --- TESTING BLOCK (Untuk melihat hasil tampilan langsung) ---
if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    
    # Set font global
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = FeedbackUI()
    window.resize(1280, 800) # Ukuran layar standar laptop
    window.setWindowTitle("Test Feedback UI")
    
    # Simulasi data siswa
    dummy_student = {"id": 1, "nama": "Fayyaz Akmal"}
    window.set_student_data(dummy_student)
    
    window.show()
    sys.exit(app.exec())