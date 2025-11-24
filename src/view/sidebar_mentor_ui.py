"""
Mentor Sidebar Navigation Component untuk Healthy Buddy
Style: Sama dengan Sidebar User (konsisten), namun dengan menu khusus Mentor.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QFrame, QHBoxLayout
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QPixmap


class NavigationButton(QPushButton):
    """Custom navigation button dengan icon dan text (Reusable)"""

    def __init__(self, text, icon_text=""):
        super().__init__()
        self.text = text
        self.icon_text = icon_text
        self.is_active = False
        self.setup_ui()

    def setup_ui(self):
        # Text dengan emoji di depan
        self.setText(f"{self.icon_text}  {self.text}")
        self.setFont(QFont("Segoe UI", 11, QFont.Weight.Medium))
        self.setMinimumHeight(44)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        # Supaya teks tidak menempel ke tepi
        self.setStyleSheet("text-align: left; padding-left: 18px;")
        self.update_style(False)

    def set_active(self, active: bool):
        self.is_active = active
        self.update_style(active)

    def update_style(self, active: bool):
        if active:
            # “Pill” biru lembut untuk menu aktif
            self.setStyleSheet("""
                QPushButton {
                    background-color: #2196F3;
                    color: #FFFFFF;
                    border: none;
                    border-radius: 12px;
                    text-align: left;
                    padding-left: 18px;
                    font-weight: 600;
                }
                QPushButton:hover {
                    background-color: #1E88E5;
                }
            """)
        else:
            self.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: #263238;
                    border: none;
                    border-radius: 12px;
                    text-align: left;
                    padding-left: 18px;
                    font-weight: 500;
                }
                QPushButton:hover {
                    background-color: #E3F2FD;
                    color: #1976D2;
                }
            """)


class MentorSidebar(QWidget):
    """
    Sidebar Khusus Mentor.
    Layout sama dengan User, tapi menu berbeda.
    """

    # Signals khusus navigasi Mentor
    dashboard_clicked = pyqtSignal()
    daftar_bimbingan_clicked = pyqtSignal()  # Menu Khusus Mentor
    anak_didik_clicked = pyqtSignal()        # Menu Khusus Mentor
    pantau_clicked = pyqtSignal()            # Menu Khusus Mentor
    
    # Signals umum
    settings_clicked = pyqtSignal()
    notification_clicked = pyqtSignal()
    logout_clicked = pyqtSignal()
    profile_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.nav_buttons: dict[str, NavigationButton] = {}
        self.setup_ui()

    def setup_ui(self):
        self.setFixedWidth(250)
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                border-right: 1px solid #E0E0E0;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. Header
        header = self.create_header()
        main_layout.addWidget(header)

        # 2. Profile section (Ada label 'Mentor')
        profile_section = self.create_profile_section()
        main_layout.addWidget(profile_section)

        # 3. Navigation (Menu Khusus Mentor)
        nav_section = self.create_navigation_section()
        main_layout.addWidget(nav_section)

        main_layout.addStretch()

        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFrameShadow(QFrame.Shadow.Plain)
        divider.setStyleSheet("color: #EEEEEE;")
        main_layout.addWidget(divider)

        # 4. Library section
        library_section = self.create_library_section()
        main_layout.addWidget(library_section)

        # 5. Logout
        logout_container = QFrame()
        logout_layout = QVBoxLayout(logout_container)
        logout_layout.setContentsMargins(18, 12, 18, 18)
        logout_btn = self.create_logout_button()
        logout_layout.addWidget(logout_btn)
        main_layout.addWidget(logout_container)

    # === Bagian header & profile ===

    def create_header(self):
        header = QFrame()
        header.setStyleSheet("border: none;")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(18, 20, 18, 8)
        layout.setSpacing(10)

        logo_label = QLabel()
        # Pastikan path gambar sesuai dengan struktur folder Anda
        # Jika error gambar tidak muncul, ganti sementara dengan teks atau emoji
        try:
            pixmap = QPixmap("img/logo_program.png")
            if not pixmap.isNull():
                pixmap = pixmap.scaled(42, 42, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
                logo_label.setPixmap(pixmap)
            else:
                logo_label.setText("♾️") 
                logo_label.setFont(QFont("Segoe UI", 24))
        except:
            logo_label.setText("♾️")

        name_label = QLabel("Healthy Buddy")
        name_label.setFont(QFont("Segoe UI Semibold", 16))
        name_label.setStyleSheet("color: #003366;")

        layout.addWidget(logo_label)
        layout.addWidget(name_label)
        layout.addStretch()

        return header

    def create_profile_section(self):
        profile_frame = QFrame()
        profile_frame.setStyleSheet("border: none; padding: 0;")
        layout = QVBoxLayout(profile_frame)
        layout.setContentsMargins(18, 8, 18, 16)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Foto bundar
        photo_frame = QFrame()
        photo_frame.setFixedSize(80, 80)
        photo_frame.setStyleSheet("""
            QFrame {
                background-color: #E8F5E9; /* Sedikit kehijauan untuk membedakan mentor */
                border-radius: 40px;
                border: 2px solid #4CAF50; /* Border hijau untuk Mentor */
            }
        """)
        photo_layout = QVBoxLayout(photo_frame)
        photo_layout.setContentsMargins(0, 0, 0, 0)
        icon = QLabel("👨‍🏫") # Icon guru/mentor
        icon.setFont(QFont("Segoe UI Emoji", 32))
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        photo_layout.addWidget(icon)

        layout.addWidget(photo_frame)

        view_profile_btn = QPushButton("View Profile")
        view_profile_btn.setFont(QFont("Segoe UI", 9, QFont.Weight.DemiBold))
        view_profile_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        view_profile_btn.setFixedHeight(30)
        view_profile_btn.setStyleSheet("""
            QPushButton {
                background-color: #212121;
                color: #FFFFFF;
                border: none;
                border-radius: 14px;
                padding: 4px 18px;
            }
            QPushButton:hover { background-color: #424242; }
        """)
        view_profile_btn.clicked.connect(self.profile_clicked.emit)
        layout.addWidget(view_profile_btn)

        # Label Role Khusus Mentor
        role_label = QLabel("MENTOR")
        role_label.setFont(QFont("Segoe UI", 8, QFont.Weight.Bold))
        role_label.setStyleSheet("color: #4CAF50; letter-spacing: 1px; margin-top: 2px;")
        role_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(role_label)

        return profile_frame

    # === Menu Utama (Mentor Specific) ===

    def create_navigation_section(self):
        nav_frame = QFrame()
        nav_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(nav_frame)
        layout.setContentsMargins(18, 6, 18, 4)
        layout.setSpacing(8)

        section_label = QLabel("Menu Mentor")
        section_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        section_label.setStyleSheet("color: #9E9E9E; padding-left: 2px;")
        layout.addWidget(section_label)

        # DAFTAR MENU KHUSUS MENTOR
        nav_items = [
            ("Dashboard", "🏠", self.dashboard_clicked),
            ("Daftar Bimbingan", "📝", self.daftar_bimbingan_clicked),
            ("Anak Didik", "🎓", self.anak_didik_clicked),
            ("Pantau Anak Didik", "👁️", self.pantau_clicked),
        ]

        for text, icon, signal in nav_items:
            btn = NavigationButton(text, icon)
            btn.clicked.connect(signal.emit)
            layout.addWidget(btn)
            self.nav_buttons[text] = btn

        return nav_frame

    # === Library ===

    def create_library_section(self):
        library_frame = QFrame()
        library_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(library_frame)
        layout.setContentsMargins(18, 12, 18, 4)
        layout.setSpacing(8)

        section_label = QLabel("Library")
        section_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        section_label.setStyleSheet("color: #9E9E9E; padding-left: 2px;")
        layout.addWidget(section_label)

        settings_btn = NavigationButton("Pengaturan", "⚙️")
        settings_btn.clicked.connect(self.settings_clicked.emit)
        layout.addWidget(settings_btn)

        notif_btn = NavigationButton("Notifikasi", "🔔")
        notif_btn.clicked.connect(self.notification_clicked.emit)
        layout.addWidget(notif_btn)

        self.nav_buttons["Pengaturan"] = settings_btn
        self.nav_buttons["Notifikasi"] = notif_btn

        return library_frame

    # === Logout ===

    def create_logout_button(self):
        logout_btn = QPushButton("⚡ Logout")
        logout_btn.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.setFixedHeight(40)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF7043;
                color: #FFFFFF;
                border: none;
                border-radius: 12px;
            }
            QPushButton:hover { background-color: #F4511E; }
            QPushButton:pressed { background-color: #E64A19; }
        """)
        logout_btn.clicked.connect(self.logout_clicked.emit)
        return logout_btn

    # === API Highlight ===

    def set_active_menu(self, menu_name: str):
        """Set menu yang aktif"""
        for name, btn in self.nav_buttons.items():
            btn.set_active(name == menu_name)