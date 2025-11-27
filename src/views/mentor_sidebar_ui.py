"""
Sidebar Navigation untuk Mentor
Memiliki menu yang berbeda dari pengguna biasa
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QFrame, QHBoxLayout
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QPixmap


class NavigationButton(QPushButton):
    """Custom navigation button dengan icon dan text"""

    def __init__(self, text, icon_text=""):
        super().__init__()
        self.text = text
        self.icon_text = icon_text
        self.is_active = False
        self.setup_ui()

    def setup_ui(self):
        self.setText(f"{self.icon_text}  {self.text}")
        self.setFont(QFont("Segoe UI", 10, QFont.Weight.Medium))
        self.setMinimumHeight(38)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setStyleSheet("text-align: left; padding-left: 18px;")
        self.update_style(False)

    def set_active(self, active: bool):
        self.is_active = active
        self.update_style(active)

    def update_style(self, active: bool):
        if active:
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


class MentorSidebarNavigation(QWidget):
    """Sidebar Navigation khusus untuk Mentor"""

    # Signals untuk navigasi mentor
    dashboard_clicked = pyqtSignal()
    pantau_clicked = pyqtSignal()
    anak_didik_clicked = pyqtSignal()
    bimbingan_clicked = pyqtSignal()
    settings_clicked = pyqtSignal()
    notification_clicked = pyqtSignal()
    profile_clicked = pyqtSignal()
    logout_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.nav_buttons: dict[str, NavigationButton] = {}
        self.setup_ui()

    def setup_ui(self):
        self.setFixedWidth(250)
        self.setStyleSheet("""
            QWidget#SidebarRoot {
                background-color: #FFFFFF;
                border-right: 1px solid #E0E0E0;
            }
        """)
        self.setObjectName("SidebarRoot")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = self.create_header()
        main_layout.addWidget(header)

        # Profile section
        profile_section = self.create_profile_section()
        main_layout.addWidget(profile_section)

        # Navigation - MENU MENTOR
        nav_section = self.create_mentor_navigation()
        main_layout.addWidget(nav_section)

        main_layout.addStretch()

        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFrameShadow(QFrame.Shadow.Plain)
        divider.setStyleSheet("color: #EEEEEE;")
        main_layout.addWidget(divider)

        # Library section
        library_section = self.create_library_section()
        main_layout.addWidget(library_section)

        # Logout
        logout_container = QFrame()
        logout_layout = QVBoxLayout(logout_container)
        logout_layout.setContentsMargins(18, 8, 18, 12)
        logout_btn = self.create_logout_button()
        logout_layout.addWidget(logout_btn)
        main_layout.addWidget(logout_container)

    def create_header(self):
        """Header dengan logo"""
        header = QFrame()
        header.setStyleSheet("border: none;")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(18, 14, 18, 4)
        layout.setSpacing(10)

        logo_label = QLabel()
        pixmap = QPixmap("assets/images/logo_program3.png")
        pixmap = pixmap.scaled(42, 42, Qt.AspectRatioMode.KeepAspectRatio, 
                              Qt.TransformationMode.SmoothTransformation)
        logo_label.setPixmap(pixmap)

        name_label = QLabel("Healthy Buddy")
        name_label.setFont(QFont("Segoe UI Semibold", 14))
        name_label.setStyleSheet("color: #003366;")

        layout.addWidget(logo_label)
        layout.addWidget(name_label)
        layout.addStretch()

        return header

    def create_profile_section(self):
        """Profile section untuk mentor"""
        profile_frame = QFrame()
        profile_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(profile_frame)
        layout.setContentsMargins(0, 4, 0, 10)
        layout.setSpacing(10)
        layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        # Photo
        photo_frame = QFrame()
        photo_frame.setFixedSize(70, 70)
        photo_frame.setStyleSheet("""
            QFrame {
                background-color: #FFF3E0;
                border-radius: 35px;
                border: 2px solid #FF9800;
            }
        """)
        photo_layout = QVBoxLayout(photo_frame)
        photo_layout.setContentsMargins(0, 0, 0, 0)
        
        icon = QLabel("👨‍🏫")
        icon.setFont(QFont("Segoe UI Emoji", 28))
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        photo_layout.addWidget(icon)

        layout.addWidget(photo_frame, 0, Qt.AlignmentFlag.AlignHCenter)

        # Badge Mentor
        badge = QLabel("MENTOR")
        badge.setFont(QFont("Segoe UI", 8, QFont.Weight.Bold))
        badge.setStyleSheet("""
            QLabel {
                background-color: #FF9800;
                color: white;
                padding: 3px 12px;
                border-radius: 10px;
            }
        """)
        layout.addWidget(badge, 0, Qt.AlignmentFlag.AlignHCenter)

        # View Profile Button
        view_profile_btn = QPushButton("View Profile")
        view_profile_btn.setFont(QFont("Segoe UI", 9, QFont.Weight.DemiBold))
        view_profile_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        view_profile_btn.setFixedHeight(32)
        view_profile_btn.setFixedWidth(110)
        view_profile_btn.setStyleSheet("""
            QPushButton {
                background-color: #212121;
                color: #FFFFFF;
                border: none;
                border-radius: 14px;
                padding: 4px 0px;
            }
            QPushButton:hover {
                background-color: #424242;
            }
        """)
        view_profile_btn.clicked.connect(self.profile_clicked.emit)
        layout.addWidget(view_profile_btn, 0, Qt.AlignmentFlag.AlignHCenter)

        return profile_frame

    def create_mentor_navigation(self):
        """Navigation menu khusus untuk Mentor"""
        nav_frame = QFrame()
        nav_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(nav_frame)
        layout.setContentsMargins(18, 6, 18, 4)
        layout.setSpacing(8)

        section_label = QLabel("Menu")
        section_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        section_label.setStyleSheet("color: #9E9E9E; padding-left: 2px;")
        layout.addWidget(section_label)

        # Menu items untuk Mentor
        nav_items = [
            ("Dashboard", "🏠", self.dashboard_clicked),
            ("Daftar Bimbingan", "📋", self.bimbingan_clicked),
            ("Anak Didik", "👥", self.anak_didik_clicked),
            ("Pantau Anak Didik", "📊", self.pantau_clicked),
        ]

        for text, icon, signal in nav_items:
            btn = NavigationButton(text, icon)
            btn.clicked.connect(signal.emit)
            layout.addWidget(btn)
            self.nav_buttons[text] = btn

        return nav_frame

    def create_library_section(self):
        """Library section (sama seperti pengguna)"""
        library_frame = QFrame()
        library_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(library_frame)
        layout.setContentsMargins(18, 6, 18, 4)
        layout.setSpacing(6)

        section_label = QLabel("Lainnya")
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

    def create_logout_button(self):
        """Logout button"""
        logout_btn = QPushButton("⚡ Logout")
        logout_btn.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.setFixedHeight(34)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF7043;
                color: #FFFFFF;
                border: none;
                border-radius: 12px;
            }
            QPushButton:hover {
                background-color: #F4511E;
            }
            QPushButton:pressed {
                background-color: #E64A19;
            }
        """)
        logout_btn.clicked.connect(self.logout_clicked.emit)
        return logout_btn

    def set_active_menu(self, menu_name: str):
        """Set menu yang aktif"""
        for name, btn in self.nav_buttons.items():
            btn.set_active(name == menu_name)