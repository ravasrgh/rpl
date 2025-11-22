import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel,
                             QLineEdit, QPushButton, QFrame, QHBoxLayout, QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QCursor
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt 

class RegisterUI(QWidget):
    # Signal to switch to Login page
    switch_to_login = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Healthy Buddy - Register")
        self.resize(1024, 768)
        self.setStyleSheet("background-color: #FFFFFF;")

        # Main Layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        main_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        center_layout = QHBoxLayout()
        center_layout.addItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))

        # --- The Register Card ---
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
        card_layout.setSpacing(10) # Slightly tighter spacing because more fields
        card_layout.setContentsMargins(40, 40, 40, 40)

       # 1. Header
        logo_label = QLabel() # Text is not needed when using an image
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        image_path = r"IF2150-2025-K02-G08-Healthy-Buddy\img\dreamina-2025-11-11-1500-Logo for a desktop application, _Healthy....jpeg"
        pixmap = QPixmap(image_path)
        # 2. (Optional) Resize the image if it is too big
        # This scales it to 100x100 pixels while keeping the aspect ratio
        if not pixmap.isNull():
            pixmap = pixmap.scaled(200, 200, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            logo_label.setPixmap(pixmap)
        else:
            # Fallback text if image fails to load
            logo_label.setText("Logo Not Found")

        logo_label.setStyleSheet("margin-bottom: 1px; border: none;")
        
        subtitle_label = QLabel("Daftar sekarang untuk memulai hidup sehatmu!")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet("font-size: 12px; color: #666666; margin-bottom: 10px; border: none;")

        card_layout.addWidget(logo_label)
        card_layout.addWidget(subtitle_label)

        # 2. Form Inputs (Helper function to create inputs to reduce code repetition)
        def create_input(label_text, is_password=False):
            lbl = QLabel(label_text)
            lbl.setStyleSheet("font-weight: bold; font-size: 14px; color: #000000; border: none; margin-top: 5px;")
            inp = QLineEdit()
            inp.setFixedHeight(35)
            if is_password:
                inp.setEchoMode(QLineEdit.EchoMode.Password)
            inp.setStyleSheet("""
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
            return lbl, inp

        # Nama
        self.lbl_name, self.input_name = create_input("Nama")
        card_layout.addWidget(self.lbl_name)
        card_layout.addWidget(self.input_name)

        # Email
        self.lbl_email, self.input_email = create_input("Email")
        card_layout.addWidget(self.lbl_email)
        card_layout.addWidget(self.input_email)

        # Username
        self.lbl_user, self.input_user = create_input("Username")
        card_layout.addWidget(self.lbl_user)
        card_layout.addWidget(self.input_user)

        # Password
        self.lbl_pass, self.input_pass = create_input("Password", is_password=True)
        card_layout.addWidget(self.lbl_pass)
        card_layout.addWidget(self.input_pass)

        # 3. Button
        self.btn_register = QPushButton("Daftar")
        self.btn_register.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_register.setFixedHeight(40)
        self.btn_register.setStyleSheet("""
            QPushButton {
                background-color: #6FCF57;
                color: white;
                font-weight: bold;
                border-radius: 5px;
                border: none;
                margin-top: 15px;
            }
            QPushButton:hover {
                background-color: #5CB85C;
            }
            QPushButton:pressed {
                background-color: #4CAE4C;
            }
        """)
        card_layout.addWidget(self.btn_register)

        # 4. Footer
        footer_layout = QHBoxLayout()
        lbl_footer = QLabel("Sudah punya akun?")
        lbl_footer.setStyleSheet("color: #333333; border: none;")
        
        self.btn_link_login = QPushButton("Masuk sekarang")
        self.btn_link_login.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_link_login.setStyleSheet("""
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
        self.btn_link_login.clicked.connect(self.switch_to_login.emit)

        footer_layout.addStretch()
        footer_layout.addWidget(lbl_footer)
        footer_layout.addWidget(self.btn_link_login)
        footer_layout.addStretch()
        
        card_layout.addLayout(footer_layout)

        center_layout.addWidget(self.card)
        center_layout.addItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        
        main_layout.addLayout(center_layout)
        main_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RegisterUI()
    window.show()
    sys.exit(app.exec())