import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QFrame, QHBoxLayout, QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QCursor, QFont
from PyQt6.QtGui import QPixmap

class LoginUI(QWidget):
    # Signal to switch to Register page (to be connected in main controller)
    switch_to_register = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Healthy Buddy - Login")
        self.resize(1024, 768)
        self.setStyleSheet("background-color: #FFFFFF;")

        # Main Layout (Centered)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Spacer to push card to center vertically
        main_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        # Center Card Container
        center_layout = QHBoxLayout()
        center_layout.addItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))

        # --- The Login Card ---
        self.card = QFrame()
        self.card.setFixedWidth(400)
        self.card.setStyleSheet("""
            QFrame {
                background-color: #F8F9FA;
                border-radius: 20px;
                border: 1px solid #E0E0E0;
            }
        """)
        
        card_layout = QVBoxLayout(self.card)
        card_layout.setSpacing(15)
        card_layout.setContentsMargins(40, 40, 40, 40)

        # 1. Logo & Title
        image_path = r"IF2150-2025-K02-G08-Healthy-Buddy\img\dreamina-2025-11-11-1500-Logo for a desktop application, _Healthy....jpeg"
        
        # Create a QLabel to hold the image
        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # Remove border from the label so it looks clean
        logo_label.setStyleSheet("border: none; margin-bottom: 1px;")

        # Load the image into a QPixmap
        pixmap = QPixmap(image_path)

        # Check if image loaded successfully
        if not pixmap.isNull():
            # Optional: Scale image to fit (e.g., 100x100) so it doesn't break the layout
            scaled_pixmap = pixmap.scaled(150, 150, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            logo_label.setPixmap(scaled_pixmap)
        else:
            # Fallback text if image path is wrong
            logo_label.setText("Logo Not Found")
            logo_label.setStyleSheet("color: red; font-weight: bold;")
        
        # Title Label
        subtitle_label = QLabel("Masuk untuk memulai hidup sehatmu!")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet("font-size: 12px; color: #666666; margin-bottom: 10px; border: none;")

        # Add the LABEL (not the pixmap) to the layout
        card_layout.addWidget(logo_label)
        card_layout.addWidget(subtitle_label)

        # 2. Form Inputs
        # Username
        lbl_user = QLabel("Username")
        lbl_user.setStyleSheet("font-weight: bold; font-size: 14px; color: #000000; border: none;")
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("")
        self.input_user.setFixedHeight(40)
        self.input_user.setStyleSheet("""
            QLineEdit {
                border: 1px solid #DDDDDD;
                border-radius: 5px;
                padding: 0 10px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 1px solid #5CB85C;
            }
        """)

        # Password
        lbl_pass = QLabel("Password")
        lbl_pass.setStyleSheet("font-weight: bold; font-size: 14px; color: #000000; border: none;")
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.input_pass.setFixedHeight(40)
        self.input_pass.setStyleSheet("""
            QLineEdit {
                border: 1px solid #DDDDDD;
                border-radius: 5px;
                padding: 0 10px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 1px solid #5CB85C;
            }
        """)

        card_layout.addWidget(lbl_user)
        card_layout.addWidget(self.input_user)
        card_layout.addWidget(lbl_pass)
        card_layout.addWidget(self.input_pass)

        # 3. Button
        self.btn_login = QPushButton("Masuk")
        self.btn_login.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_login.setFixedHeight(40)
        self.btn_login.setStyleSheet("""
            QPushButton {
                background-color: #6FCF57;
                color: white;
                font-weight: bold;
                border-radius: 5px;
                border: none;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #5CB85C;
            }
            QPushButton:pressed {
                background-color: #4CAE4C;
            }
        """)
        card_layout.addWidget(self.btn_login)

        # 4. Footer Link
        footer_layout = QHBoxLayout()
        lbl_footer = QLabel("Belum punya akun?")
        lbl_footer.setStyleSheet("color: #333333; border: none;")
        
        self.btn_link_register = QPushButton("Daftar sekarang")
        self.btn_link_register.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_link_register.setStyleSheet("""
            QPushButton {
                color: #6A5ACD;
                font-weight: bold;
                border: none;
                background: transparent;
                text-align: left;
            }
            QPushButton:hover {
                text-decoration: underline;
            }
        """)
        self.btn_link_register.clicked.connect(self.switch_to_register.emit)

        footer_layout.addStretch()
        footer_layout.addWidget(lbl_footer)
        footer_layout.addWidget(self.btn_link_register)
        footer_layout.addStretch()
        
        card_layout.addLayout(footer_layout)

        # Add Card to Center Layout
        center_layout.addWidget(self.card)
        center_layout.addItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        main_layout.addLayout(center_layout)
        main_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

# For testing purposes
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginUI()
    window.show()
    sys.exit(app.exec())