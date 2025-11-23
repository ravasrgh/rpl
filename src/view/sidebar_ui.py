"""
Sidebar Navigation Component untuk Healthy Buddy
Komponen sidebar yang dapat digunakan di semua halaman
Diperbaiki: Keterbacaan teks, konsistensi warna, dan responsivitas
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QPushButton, 
                             QFrame, QHBoxLayout)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QPixmap


class NavigationButton(QPushButton):
    """Custom navigation button dengan icon dan text - Sangat Terbaca"""
    def __init__(self, text, icon_text=""):
        super().__init__()
        self.text = text
        self.icon_text = icon_text
        self.is_active = False
        self.setup_ui()
    
    def setup_ui(self):
        # Gunakan setText langsung untuk kesederhanaan
        self.setText(f"{self.icon_text}  {self.text}")
        self.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        self.setMinimumHeight(50)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.update_style(False)
    
    def set_active(self, active):
        self.is_active = active
        self.update_style(active)
    
    def update_style(self, active):
        if active:
            self.setStyleSheet("""
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-weight: bold;
                    font-size: 12pt;
                }
            """)
        else:
            self.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: #212121;
                    border: none;
                    border-radius: 10px;
                    text-align: left;
                    padding-left: 20px;
                    font-weight: 600;
                    font-size: 12pt;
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
        self.nav_buttons = {}
        self.setup_ui()
    
    def setup_ui(self):
        self.setFixedWidth(260)
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                border-right: 2px solid #E0E0E0;
            }
        """)
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Header with logo
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Profile section
        if self.show_full_menu:
            profile_section = self.create_profile_section()
            main_layout.addWidget(profile_section)
        
        # Spacer
        main_layout.addSpacing(15)
        
        # Navigation section
        nav_section = self.create_navigation_section()
        main_layout.addWidget(nav_section)
        
        main_layout.addStretch()
        
        # Library section (Settings & Notification)
        library_section = self.create_library_section()
        main_layout.addWidget(library_section)
        
        # Logout button
        logout_btn = self.create_logout_button()
        main_layout.addWidget(logout_btn)
        main_layout.addSpacing(20)
    
    def create_header(self):
        """Create header dengan logo dan nama aplikasi"""
        header = QFrame()
        header.setStyleSheet("border: none; padding: 20px;")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(20, 25, 20, 15)
        
        # Logo icon
        logo_path = r'img\logo.jpeg'
        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pixmap = QPixmap(logo_path)
        scaled_pixmap = pixmap.scaled(10, 10, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)

        if not pixmap.isNull():
            target_width = 70
            target_height = 70
            
            scaled_pixmap = pixmap.scaled(
                target_width, 
                target_height, 
                Qt.AspectRatioMode.KeepAspectRatio, 
                Qt.TransformationMode.SmoothTransformation
            )
            logo_label.setPixmap(scaled_pixmap)
        else:
            # Fallback text if image path is wrong
            logo_label.setText("Logo")
            logo_label.setStyleSheet("color: red; font-weight: bold;")

        layout.addStretch()
        layout.addWidget(logo_label)
        layout.addStretch()
        
        return header
    
    def create_profile_section(self):
        """Create profile section dengan foto dan tombol view profile"""
        profile_frame = QFrame()
        profile_frame.setStyleSheet("border: none; padding: 15px;")
        layout = QVBoxLayout(profile_frame)
        layout.setContentsMargins(20, 10, 20, 15)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Profile photo placeholder
        photo_frame = QFrame()
        photo_frame.setFixedSize(90, 90)
        photo_frame.setStyleSheet("""
            QFrame {
                background-color: #E3F2FD;
                border-radius: 45px;
                border: 3px solid #2196F3;
            }
        """)
        photo_layout = QVBoxLayout(photo_frame)
        photo_icon = QLabel("👤")
        photo_icon.setFont(QFont("Segoe UI Emoji", 36))
        photo_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        photo_layout.addWidget(photo_icon)
        
        layout.addWidget(photo_frame)
        layout.addSpacing(12)
        
        # View Profile button
        view_profile_btn = QPushButton("View Profile")
        view_profile_btn.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        view_profile_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        view_profile_btn.setStyleSheet("""
            QPushButton {
                background-color: #212121;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 24px;
            }
            QPushButton:hover {
                background-color: #424242;
            }
            QPushButton:pressed {
                background-color: #000000;
            }
        """)
        view_profile_btn.clicked.connect(self.profile_clicked.emit)
        
        layout.addWidget(view_profile_btn)
        
        return profile_frame
    
    def create_navigation_section(self):
        """Create navigation menu"""
        nav_frame = QFrame()
        nav_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(nav_frame)
        layout.setContentsMargins(18, 10, 18, 10)
        layout.setSpacing(6)
        
        # Section label
        section_label = QLabel("Discover")
        section_label.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        section_label.setStyleSheet("color: #757575; padding-left: 15px; padding-bottom: 5px;")
        layout.addWidget(section_label)
        
        # Navigation buttons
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
    
    def create_library_section(self):
        """Create library section (Settings & Notification)"""
        library_frame = QFrame()
        library_frame.setStyleSheet("border: none;")
        layout = QVBoxLayout(library_frame)
        layout.setContentsMargins(18, 10, 18, 10)
        layout.setSpacing(6)
        
        # Section label
        section_label = QLabel("Library")
        section_label.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        section_label.setStyleSheet("color: #757575; padding-left: 15px; padding-bottom: 5px;")
        layout.addWidget(section_label)
        
        # Settings button
        settings_btn = NavigationButton("Pengaturan", "⚙️")
        settings_btn.clicked.connect(self.settings_clicked.emit)
        layout.addWidget(settings_btn)
        
        # Notification button
        notif_btn = NavigationButton("Notifikasi", "🔔")
        notif_btn.clicked.connect(self.notification_clicked.emit)
        layout.addWidget(notif_btn)
        
        self.nav_buttons["Pengaturan"] = settings_btn
        self.nav_buttons["Notifikasi"] = notif_btn
        
        return library_frame
    
    def create_logout_button(self):
        """Create logout button"""
        logout_btn = QPushButton("⚡ Logout")
        logout_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.setFixedHeight(48)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #212121;
                color: white;
                border: none;
                border-radius: 10px;
                margin: 0px 18px;
                text-align: center;
            }
            QPushButton:hover {
                background-color: #424242;
            }
            QPushButton:pressed {
                background-color: #000000;
            }
        """)
        logout_btn.clicked.connect(self.logout_clicked.emit)
        
        return logout_btn
    
    def set_active_menu(self, menu_name):
        """Set menu yang aktif"""
        for name, btn in self.nav_buttons.items():
            btn.set_active(name == menu_name)