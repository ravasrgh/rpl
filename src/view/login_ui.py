import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QFrame, QHBoxLayout,
    QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QCursor, QFont, QPixmap


class LoginUI(QWidget):
    """
    Halaman Login Healthy Buddy
    - Tetap menggunakan signal switch_to_register
    - Memiliki input username & password
    - Tombol login dan link ke register
    """

    # Signal to switch to Register page (to be connected in main controller)
    switch_to_register = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        # --- Window basic setup ---
        self.setWindowTitle("Healthy Buddy - Login")
        self.resize(1024, 768)

        # Global style (dark background, modern font)
        self.setStyleSheet("""
            QWidget {
                background-color: #18191C;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                color: #FFFFFF;
            }
        """)

        # ========= ROOT LAYOUT (full window) =========
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Atas kosong (untuk center vertikal)
        root_layout.addItem(QSpacerItem(
            20, 40,
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Expanding
        ))

        # ========= CENTER AREA (card di tengah) =========
        center_row = QHBoxLayout()
        center_row.setContentsMargins(0, 0, 0, 0)
        center_row.setSpacing(0)

        # Spacer kiri-kanan untuk center horizontal
        center_row.addItem(QSpacerItem(
            40, 20,
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Minimum
        ))

        # ---------- LOGIN CARD ----------
        self.card = QFrame()
        self.card.setFixedWidth(430)
        self.card.setStyleSheet("""
            QFrame {
                background-color: #FAFAFA;
                border-radius: 26px;
                border: none;
            }
        """)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(40, 32, 40, 32)
        card_layout.setSpacing(18)

        # ===== 1. Logo & Subtitle =====
        image_path = r"img\logo.jpeg"   # sesuaikan path dengan project-mu

        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setStyleSheet("border: none;")

        pixmap = QPixmap(image_path)
        if not pixmap.isNull():
            scaled_pixmap = pixmap.scaled(
                170, 170,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            logo_label.setPixmap(scaled_pixmap)
        else:
            logo_label.setText("Healthy Buddy")
            logo_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
            logo_label.setStyleSheet("color: #00ACC1; border: none;")

        subtitle_label = QLabel("Masuk untuk memulai hidup sehatmu!")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet("""
            QLabel {
                font-size: 12px;
                color: #6B7280;
                border: none;
                margin-top: 4px;
                margin-bottom: 6px;
            }
        """)

        card_layout.addWidget(logo_label)
        card_layout.addWidget(subtitle_label)

        # ===== 2. Form Login =====
        # Username label
        lbl_user = QLabel("Username")
        lbl_user.setStyleSheet("""
            QLabel {
                font-weight: 600;
                font-size: 14px;
                color: #111827;
                border: none;
                margin-top: 8px;
            }
        """)
        card_layout.addWidget(lbl_user)

        # Username input
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Masukkan username")
        self.input_user.setFixedHeight(42)
        self.input_user.setStyleSheet("""
            QLineEdit {
                border: 2px solid #E5E7EB;
                border-radius: 10px;
                padding: 0 12px;
                font-size: 13px;
                background-color: #FFFFFF;
                color: #111827;
            }
            QLineEdit:focus {
                border: 2px solid #3B82F6;
                background-color: #FFFFFF;
            }
        """)
        card_layout.addWidget(self.input_user)

        # Password label
        lbl_pass = QLabel("Password")
        lbl_pass.setStyleSheet("""
            QLabel {
                font-weight: 600;
                font-size: 14px;
                color: #111827;
                border: none;
                margin-top: 10px;
            }
        """)
        card_layout.addWidget(lbl_pass)

        # Password input
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.input_pass.setPlaceholderText("Masukkan password")
        self.input_pass.setFixedHeight(42)
        self.input_pass.setStyleSheet("""
            QLineEdit {
                border: 2px solid #E5E7EB;
                border-radius: 10px;
                padding: 0 12px;
                font-size: 13px;
                background-color: #FFFFFF;
                color: #111827;
            }
            QLineEdit:focus {
                border: 2px solid #3B82F6;
                background-color: #FFFFFF;
            }
        """)
        card_layout.addWidget(self.input_pass)

        # ===== 3. Tombol Login =====
        self.btn_login = QPushButton("Masuk")
        self.btn_login.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_login.setFixedHeight(44)
        self.btn_login.setStyleSheet("""
            QPushButton {
                background-color: #22C55E;
                color: #FFFFFF;
                font-weight: 600;
                font-size: 15px;
                border-radius: 999px;
                border: none;
                margin-top: 18px;
            }
            QPushButton:hover {
                background-color: #16A34A;
            }
            QPushButton:pressed {
                background-color: #15803D;
            }
        """)
        card_layout.addWidget(self.btn_login)

        # ===== 4. Footer: link ke register =====
        footer_layout = QHBoxLayout()
        footer_layout.setContentsMargins(0, 10, 0, 0)
        footer_layout.setSpacing(4)

        lbl_footer = QLabel("Belum punya akun?")
        lbl_footer.setStyleSheet("""
            QLabel {
                color: #4B5563;
                font-size: 13px;
                border: none;
            }
        """)

        self.btn_link_register = QPushButton("Daftar sekarang")
        self.btn_link_register.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_link_register.setStyleSheet("""
            QPushButton {
                color: #4F46E5;
                font-size: 13px;
                font-weight: 600;
                border: none;
                background: transparent;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        # tetap memancarkan signal yang sama
        self.btn_link_register.clicked.connect(self.switch_to_register.emit)

        footer_layout.addStretch()
        footer_layout.addWidget(lbl_footer)
        footer_layout.addWidget(self.btn_link_register)
        footer_layout.addStretch()

        card_layout.addLayout(footer_layout)

        # Tambahkan sedikit spacer di bawah card agar nafas
        card_layout.addItem(QSpacerItem(
            20, 10,
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Expanding
        ))

        center_row.addWidget(self.card)

        # Spacer kanan
        center_row.addItem(QSpacerItem(
            40, 20,
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Minimum
        ))

        root_layout.addLayout(center_row)

        # Spacer bawah
        root_layout.addItem(QSpacerItem(
            20, 40,
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Expanding
        ))


# For testing purposes
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginUI()
    window.show()
    sys.exit(app.exec())
