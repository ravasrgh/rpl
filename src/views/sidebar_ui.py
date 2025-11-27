"""
Sidebar Navigation Component untuk Healthy Buddy
Versi dirapikan: spacing lebih konsisten, tampilan lebih elegan,
namun struktur class & signal tetap sama.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QFrame, QHBoxLayout
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from PyQt6.QtGui import QPixmap


class NavigationButton(QPushButton):
    """Custom navigation button dengan icon dan text"""

    def __init__(self, text, icon_text=""):
        super().__init__()
        self.text = text
        self.icon_text = icon_text
        self.is_active = False
        self.setup_ui()

    def setup_ui(self):
        # Text dengan emoji di depan
        self.setText(f"{self.icon_text}  {self.text}")
        self.setFont(QFont("Segoe UI", 10, QFont.Weight.Medium))
        self.setMinimumHeight(38)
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


class SidebarNavigation(QWidget):
    """Sidebar Navigation Component"""

    # Signals untuk navigasi
    dashboard_clicked = pyqtSignal()
    aktivitas_clicked = pyqtSignal()
    progress_clicked = pyqtSignal()
    target_clicked = pyqtSignal()
    rekomendasi_clicked = pyqtSignal()
    mentor_clicked = pyqtSignal()
    settings_clicked = pyqtSignal()
    notification_clicked = pyqtSignal()
    logout_clicked = pyqtSignal()
    profile_clicked = pyqtSignal()

    def __init__(self, parent=None, show_full_menu=True):
        super().__init__(parent)
        self.show_full_menu = show_full_menu
        self.nav_buttons: dict[str, NavigationButton] = {}
        self.setup_ui()

    def setup_ui(self):
        # Lebar sedikit diperkecil supaya terkesan lebih ringkas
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
        if self.show_full_menu:
            profile_section = self.create_profile_section()
            main_layout.addWidget(profile_section)

        # Navigation
        nav_section = self.create_navigation_section()
        main_layout.addWidget(nav_section)

        main_layout.addStretch()

        # Garis pemisah halus sebelum Library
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

    # === Bagian header & profile ===

    def create_header(self):
        """Header dengan gambar logo & nama aplikasi"""
        header = QFrame()
        header.setStyleSheet("border: none;")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(18, 14, 18, 4)
        layout.setSpacing(10)

        logo_label = QLabel()
        pixmap = QPixmap("assets/images/logo_program3.png")
        pixmap = pixmap.scaled(42, 42, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        logo_label.setPixmap(pixmap)

        name_label = QLabel("Healthy Buddy")
        name_label.setFont(QFont("Segoe UI Semibold", 14))
        name_label.setStyleSheet("color: #003366;")   # Biru navy

        layout.addWidget(logo_label)
        layout.addWidget(name_label)
        layout.addStretch()

        return header

    def create_profile_section(self):
        """Profile card kecil dengan foto & tombol (Updated: Symmetrical Center)"""
        profile_frame = QFrame()
        profile_frame.setStyleSheet("""
            QFrame {
                border: none;
                padding: 0;
                background-color: transparent;
            }
        """)
        
        # Gunakan QVBoxLayout
        layout = QVBoxLayout(profile_frame)
        # Set margin kiri/kanan 0 agar alignment center bekerja dari lebar penuh sidebar
        layout.setContentsMargins(0, 10, 0, 15)
        layout.setSpacing(10)
        # Paksa semua item di dalam layout ini untuk rata tengah horizontal
        layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        # --- 1. Foto Bundar ---
        photo_frame = QFrame()
        photo_frame.setFixedSize(70, 70)
        # Perbaikan: border-radius 35px (setengah dari 70) agar benar-benar bulat
        photo_frame.setStyleSheet("""
            QFrame {
                background-color: #E3F2FD;
                border-radius: 35px;
                border: 1px solid #2196F3;
            }
        """)
        
        photo_layout = QVBoxLayout(photo_frame)
        photo_layout.setContentsMargins(0, 0, 0, 0)
        
        icon = QLabel("👤")
        icon.setFont(QFont("Segoe UI Emoji", 30))
        # Icon di dalam lingkaran juga harus rata tengah
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        photo_layout.addWidget(icon)

        # Tambahkan frame foto ke layout utama dengan AlignHCenter
        layout.addWidget(photo_frame, 0, Qt.AlignmentFlag.AlignHCenter)

        # --- 2. Tombol View Profile ---
        view_profile_btn = QPushButton("View Profile")
        view_profile_btn.setFont(QFont("Segoe UI", 9, QFont.Weight.DemiBold))
        view_profile_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        view_profile_btn.setFixedSize(110, 34) # Ukuran tetap
        
        view_profile_btn.setStyleSheet("""
            QPushButton {
                background-color: #212121;
                color: #FFFFFF;
                border: none;
                border-radius: 17px; /* Setengah dari tinggi (34px) agar pill shape sempurna */
                padding: 0px;
            }
            QPushButton:hover {
                background-color: #424242;
            }
            QPushButton:pressed {
                background-color: #000000;
            }
        """)
        view_profile_btn.clicked.connect(self.profile_clicked.emit)
        
        # Tambahkan tombol ke layout utama dengan AlignHCenter
        layout.addWidget(view_profile_btn, 0, Qt.AlignmentFlag.AlignHCenter)

        return profile_frame

    # === Menu utama (Discover) ===

    def create_navigation_section(self):
        nav_frame = QFrame()
        nav_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(nav_frame)
        layout.setContentsMargins(18, 6, 18, 4)
        layout.setSpacing(8)

        section_label = QLabel("Menu")
        section_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        section_label.setStyleSheet("color: #9E9E9E; padding-left: 2px;")
        layout.addWidget(section_label)

        nav_items = [
            ("Dashboard", "🏠", self.dashboard_clicked),
            ("Aktivitas", "🚴", self.aktivitas_clicked),
            ("Progress", "📊", self.progress_clicked),
            ("Target", "🎯", self.target_clicked),
            ("Rekomendasi", "⭐", self.rekomendasi_clicked),
            ("Mentor", "👨‍🏫", self.mentor_clicked),
        ]

        for text, icon, signal in nav_items:
            btn = NavigationButton(text, icon)
            btn.clicked.connect(signal.emit)
            layout.addWidget(btn)
            self.nav_buttons[text] = btn

        return nav_frame

    # === Bagian Library (Settings & Notif) ===

    def create_library_section(self):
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

    # === Logout ===

    def create_logout_button(self):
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

    # === API untuk highlight menu ===

    def set_active_menu(self, menu_name: str):
        """Set menu yang aktif berdasarkan nama tombol"""
        for name, btn in self.nav_buttons.items():
            btn.set_active(name == menu_name)
