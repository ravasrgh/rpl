"""
Testing Runner untuk Healthy Buddy UI Components
Jalankan file ini untuk melihat preview semua UI yang telah dibuat

Cara menjalankan:
    python testing.py

Requirements:
    pip install PyQt6 PyQt6-Charts
"""

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QStackedWidget, QMessageBox, QFrame, 
                             QPushButton, QLabel, QScrollArea, QComboBox)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

# Import semua UI yang sudah dibuat
try:
    from target_ui import TargetUI
    from edit_target_ui import EditTargetUI
    from progress_ui import ProgressUI
    from daftar_mentor_ui import DaftarMentorUI
    from rekomendasi_ui import RekomendasiUI
    from notifikasi_ui import NotifikasiUI
    from setelan_ui import SetelanUI
    from pantau_ui import PantauUI
    from bimbingan_ui import BimbinganUI
    from anak_didik_ui import AnakDidikUI
    IMPORTS_OK = True
except ImportError as e:
    print(f"❌ Error importing UI modules: {e}")
    print("\n🔍 Pastikan file-file berikut ada di folder yang sama:")
    print("   - target_ui.py")
    print("   - edit_target_ui.py")
    print("   - progress_ui.py")
    print("   - daftar_mentor_ui.py")
    print("   - rekomendasi_ui.py")
    print("   - notifikasi_ui.py")
    print("   - setelan_ui.py")
    print("   - pantau_ui.py")
    print("   - bimbingan_ui.py")
    print("   - anak_didik_ui.py")
    IMPORTS_OK = False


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


class CustomSidebar(QWidget):
    """Custom Sidebar dengan mode Pengguna dan Mentor"""
    
    # Signals
    dashboard_clicked = pyqtSignal()
    aktivitas_clicked = pyqtSignal()
    progress_clicked = pyqtSignal()
    target_clicked = pyqtSignal()
    rekomendasi_clicked = pyqtSignal()
    mentor_clicked = pyqtSignal()
    
    # Mentor signals
    pantau_clicked = pyqtSignal()
    bimbingan_clicked = pyqtSignal()
    anak_didik_clicked = pyqtSignal()
    daftar_bimbingan_clicked = pyqtSignal()
    
    # Library signals
    settings_clicked = pyqtSignal()
    notification_clicked = pyqtSignal()
    logout_clicked = pyqtSignal()
    profile_clicked = pyqtSignal()
    
    def __init__(self, is_mentor=False, parent=None):
        super().__init__(parent)
        self.is_mentor = is_mentor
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
        profile_section = self.create_profile_section()
        main_layout.addWidget(profile_section)
        
        main_layout.addSpacing(15)
        
        # Navigation section
        nav_section = self.create_navigation_section()
        main_layout.addWidget(nav_section)
        
        main_layout.addStretch()
        
        # Library section
        library_section = self.create_library_section()
        main_layout.addWidget(library_section)
        
        # Logout button
        logout_btn = self.create_logout_button()
        main_layout.addWidget(logout_btn)
        main_layout.addSpacing(20)
    
    def create_header(self):
        header = QFrame()
        header.setStyleSheet("border: none; padding: 20px;")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(20, 25, 20, 15)
        
        logo_label = QLabel("🏃")
        logo_label.setFont(QFont("Segoe UI Emoji", 24))
        
        name_label = QLabel("Healthy Buddy")
        name_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        name_label.setStyleSheet("color: #00BCD4;")
        
        layout.addWidget(logo_label)
        layout.addWidget(name_label)
        layout.addStretch()
        
        return header
    
    def create_profile_section(self):
        profile_frame = QFrame()
        profile_frame.setStyleSheet("border: none; padding: 15px;")
        layout = QVBoxLayout(profile_frame)
        layout.setContentsMargins(20, 10, 20, 15)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Profile photo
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
        
        # Role label
        role_label = QLabel("Mentor" if self.is_mentor else "Pengguna")
        role_label.setFont(QFont("Segoe UI", 10))
        role_label.setStyleSheet("color: #757575;")
        role_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(role_label)
        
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
        """)
        view_profile_btn.clicked.connect(self.profile_clicked.emit)
        layout.addWidget(view_profile_btn)
        
        return profile_frame
    
    def create_navigation_section(self):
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
        
        # Navigation items based on role
        if self.is_mentor:
            # Mentor navigation
            nav_items = [
                ("Dashboard", "🏠", self.dashboard_clicked),
                ("Daftar Bimbingan", "💬", self.daftar_bimbingan_clicked),
                ("Anak Didik", "📋", self.anak_didik_clicked),
                ("Pantau Anak Didik", "👁️", self.pantau_clicked),
            ]
        else:
            # User navigation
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
        """)
        logout_btn.clicked.connect(self.logout_clicked.emit)
        return logout_btn
    
    def set_active_menu(self, menu_name):
        for name, btn in self.nav_buttons.items():
            btn.set_active(name == menu_name)


class UITestRunner(QMainWindow):
    """Main window untuk testing semua UI components"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - UI Testing Runner")
        
        # Set window size responsive to screen
        screen = QApplication.primaryScreen().geometry()
        width = min(int(screen.width() * 0.85), 1600)
        height = min(int(screen.height() * 0.85), 950)
        self.setGeometry(
            (screen.width() - width) // 2,
            (screen.height() - height) // 2,
            width,
            height
        )
        
        # Initial role
        self.current_role = "user"  # "user" or "mentor"
        
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        self.main_layout = QHBoxLayout(central)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Create sidebar (will be recreated when switching roles)
        self.sidebar = None
        self.create_sidebar()
        
        # Content area with scroll if needed
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #F8F9FA;
            }
        """)
        
        # Stacked widget inside scroll area
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.setStyleSheet("background-color: #F8F9FA;")
        scroll_area.setWidget(self.stacked_widget)
        
        self.main_layout.addWidget(scroll_area, stretch=1)
        
        # Setup pages
        self.setup_pages()
        self.connect_signals()
        
        # Set default page
        self.show_page(0)
    
    def create_sidebar(self):
        """Create or recreate sidebar based on current role"""
        # Remove old sidebar if exists
        if self.sidebar:
            self.main_layout.removeWidget(self.sidebar)
            self.sidebar.deleteLater()
        
        # Create new sidebar
        is_mentor = (self.current_role == "mentor")
        self.sidebar = CustomSidebar(is_mentor=is_mentor)
        self.main_layout.insertWidget(0, self.sidebar)
        
        # Connect signals
        self.connect_sidebar_signals()
    
    def connect_sidebar_signals(self):
        """Connect sidebar signals"""
        # Common signals
        self.sidebar.dashboard_clicked.connect(lambda: self.show_page(0))
        self.sidebar.settings_clicked.connect(lambda: self.show_page(6))
        self.sidebar.notification_clicked.connect(lambda: self.show_page(5))
        self.sidebar.logout_clicked.connect(self.on_logout)
        self.sidebar.profile_clicked.connect(self.on_profile_clicked)
        
        if self.current_role == "user":
            # User-specific signals
            self.sidebar.aktivitas_clicked.connect(lambda: self.show_page_with_message(10, "Aktivitas", "Halaman Aktivitas belum diimplementasikan"))
            self.sidebar.progress_clicked.connect(lambda: self.show_page(2))
            self.sidebar.target_clicked.connect(lambda: self.show_page(1))
            self.sidebar.rekomendasi_clicked.connect(lambda: self.show_page(4))
            self.sidebar.mentor_clicked.connect(lambda: self.show_page(3))
        else:
            # Mentor-specific signals
            self.sidebar.daftar_bimbingan_clicked.connect(lambda: self.show_page(8))
            self.sidebar.anak_didik_clicked.connect(lambda: self.show_page(9))
            self.sidebar.pantau_clicked.connect(lambda: self.show_page(7))
    
    def setup_pages(self):
        """Setup semua halaman UI"""
        
        # 0. Dashboard placeholder (akan ditampilkan pesan)
        dashboard_page = self.create_placeholder_page("Dashboard", 
            "Halaman Dashboard belum diimplementasikan dalam testing ini.\n\n"
            "Fitur yang akan ada:\n"
            "• Ringkasan aktivitas harian\n"
            "• Grafik progres mingguan\n"
            "• Target yang perlu dicapai")
        self.stacked_widget.addWidget(dashboard_page)
        
        # 1. Target UI
        self.target_page = TargetUI()
        self.stacked_widget.addWidget(self.target_page)
        
        # 2. Progress UI
        self.progress_page = ProgressUI()
        self.stacked_widget.addWidget(self.progress_page)
        
        # 3. Daftar Mentor UI
        self.mentor_page = DaftarMentorUI()
        self.stacked_widget.addWidget(self.mentor_page)
        
        # 4. Rekomendasi UI
        self.rekomendasi_page = RekomendasiUI()
        self.stacked_widget.addWidget(self.rekomendasi_page)
        
        # 5. Notifikasi UI
        self.notifikasi_page = NotifikasiUI()
        self.stacked_widget.addWidget(self.notifikasi_page)
        
        # 6. Setelan UI
        self.setelan_page = SetelanUI()
        self.stacked_widget.addWidget(self.setelan_page)
        
        # 7. Pantau UI (Mentor)
        self.pantau_page = PantauUI()
        self.stacked_widget.addWidget(self.pantau_page)
        
        # 8. Bimbingan UI (Mentor)
        self.bimbingan_page = BimbinganUI()
        self.stacked_widget.addWidget(self.bimbingan_page)
        
        # 9. Anak Didik UI (Mentor)
        self.anak_didik_page = AnakDidikUI()
        self.stacked_widget.addWidget(self.anak_didik_page)
        
        # 10. Edit Target UI
        self.edit_target_page = EditTargetUI()
        self.stacked_widget.addWidget(self.edit_target_page)
    
    def create_placeholder_page(self, title, message):
        """Create a placeholder page with message"""
        page = QWidget()
        page.setStyleSheet("background-color: #F8F9FA;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(45, 45, 45, 45)
        
        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #212121;")
        layout.addWidget(title_label)
        
        # Message card
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 40px;
                border: 2px solid #E0E0E0;
            }
        """)
        card_layout = QVBoxLayout(card)
        
        msg_label = QLabel(message)
        msg_label.setFont(QFont("Segoe UI", 13))
        msg_label.setStyleSheet("color: #424242; line-height: 1.8;")
        msg_label.setWordWrap(True)
        card_layout.addWidget(msg_label)
        
        # Role switcher
        switcher_layout = QHBoxLayout()
        switcher_layout.addStretch()
        
        switch_label = QLabel("Switch Mode:")
        switch_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        switcher_layout.addWidget(switch_label)
        
        self.role_combo = QComboBox()
        self.role_combo.addItems(["👤 Pengguna", "👨‍🏫 Mentor"])
        self.role_combo.setFont(QFont("Segoe UI", 11))
        self.role_combo.setFixedHeight(40)
        self.role_combo.setStyleSheet("""
            QComboBox {
                padding: 8px 15px;
                border: 2px solid #2196F3;
                border-radius: 8px;
                background-color: white;
                min-width: 150px;
            }
            QComboBox:hover {
                border: 2px solid #1976D2;
            }
        """)
        self.role_combo.currentIndexChanged.connect(self.on_role_changed)
        switcher_layout.addWidget(self.role_combo)
        
        card_layout.addSpacing(30)
        card_layout.addLayout(switcher_layout)
        
        layout.addWidget(card)
        layout.addStretch()
        
        return page
    
    def connect_signals(self):
        """Connect all signals"""
        
        # Target page signals
        self.target_page.edit_clicked.connect(self.on_edit_target_clicked)
        
        # Edit Target page signals
        self.edit_target_page.save_clicked.connect(self.on_save_target)
        self.edit_target_page.back_clicked.connect(self.on_back_from_edit)
        
        # Mentor page signals
        self.mentor_page.mentor_selected.connect(self.on_mentor_selected)
        
        # Rekomendasi page signals
        self.rekomendasi_page.filter_changed.connect(self.on_rekomendasi_filter_changed)
        
        # Notifikasi page signals
        self.notifikasi_page.mark_all_read.connect(self.on_clear_notifications)
        self.notifikasi_page.notif_clicked.connect(self.on_notif_clicked)
        
        # Setelan page signals
        self.setelan_page.save_settings.connect(self.on_save_settings)
        self.setelan_page.reset_settings.connect(self.on_reset_settings)
        
        # Pantau page signals
        self.pantau_page.anak_didik_selected.connect(self.on_pantau_anak_didik)
        
        # Bimbingan page signals
        self.bimbingan_page.ubah_target_clicked.connect(lambda: self.show_page(1))
        self.bimbingan_page.back_clicked.connect(lambda: self.show_page(7))
        
        # Anak Didik page signals
        self.anak_didik_page.save_clicked.connect(self.on_save_anak_didik)
    
    def on_role_changed(self, index):
        """Handle role change"""
        new_role = "user" if index == 0 else "mentor"
        if new_role != self.current_role:
            self.current_role = new_role
            self.create_sidebar()
            print(f"🔄 Mode berganti ke: {'Mentor' if new_role == 'mentor' else 'Pengguna'}")
            self.show_page(0)
    
    def show_page(self, index):
        """Show page by index and update sidebar"""
        self.stacked_widget.setCurrentIndex(index)
        
        # Update sidebar active menu
        if self.current_role == "user":
            menu_map = {
                0: "Dashboard",
                1: "Target",
                2: "Progress",
                3: "Mentor",
                4: "Rekomendasi",
                5: "Notifikasi",
                6: "Pengaturan",
                10: "Target"  # Edit Target
            }
        else:
            menu_map = {
                0: "Dashboard",
                5: "Notifikasi",
                6: "Pengaturan",
                7: "Pantau Anak Didik",
                8: "Daftar Bimbingan",
                9: "Anak Didik"
            }
        
        if index in menu_map:
            self.sidebar.set_active_menu(menu_map[index])
        
        # Print navigation info
        page_names = [
            "Dashboard", "Target", "Progress", "Daftar Mentor", 
            "Rekomendasi", "Notifikasi", "Pengaturan",
            "Pantau Anak Didik", "Bimbingan", "Anak Didik", "Edit Target"
        ]
        if index < len(page_names):
            role_text = "Mentor" if self.current_role == "mentor" else "Pengguna"
            print(f"📄 [{role_text}] Navigasi ke: {page_names[index]}")
    
    def show_page_with_message(self, index, title, message):
        """Show page and display info message"""
        self.show_page(index)
        QMessageBox.information(self, title, message)
    
    # ========== Event Handlers ==========
    
    def on_edit_target_clicked(self):
        """Handler untuk tombol Edit Target"""
        print("✏️ Membuka halaman Edit Target")
        self.show_page(10)
        
        QMessageBox.information(
            self,
            "Edit Target",
            "Anda sekarang di halaman Edit Target.\n\n"
            "✨ Fitur yang dapat ditest:\n"
            "• Ubah nilai dengan input field\n"
            "• Gunakan slider untuk menyesuaikan nilai\n"
            "• Klik 'Save Changes' untuk menyimpan\n"
            "• Klik 'Back' untuk kembali"
        )
    
    def on_save_target(self, data):
        """Handler untuk tombol Save di Edit Target"""
        print("💾 Menyimpan data target:")
        for key, value in data.items():
            print(f"   - {key}: {value}")
        
        data_str = "\n".join([f"• {k.replace('_', ' ').title()}: {v}" for k, v in data.items()])
        
        QMessageBox.information(
            self,
            "✅ Target Berhasil Disimpan",
            f"Target kesehatan Anda telah diperbarui!\n\n{data_str}\n\n"
            "Data ini akan dikirim ke TargetController untuk disimpan ke database.\n"
            "Kembali ke halaman Target..."
        )
        
        # Update target page dengan data baru
        target_list = [
            {"current": data.get('langkah', 10000) * 0.85, "target": data.get('langkah', 10000)},
            {"current": data.get('minum', 2000) * 0.25, "target": data.get('minum', 2000)},
            {"current": data.get('tidur', 8) * 0.9, "target": data.get('tidur', 8)},
            {"current": data.get('kalori_terbakar', 600) * 0.67, "target": data.get('kalori_terbakar', 600)},
        ]
        self.target_page.update_target_data(target_list)
        
        self.show_page(1)
    
    def on_back_from_edit(self):
        """Handler untuk tombol Back"""
        print("⬅️ Kembali ke halaman Target")
        self.show_page(1)
    
    def on_mentor_selected(self, mentor_ids):
        """Handler untuk pemilihan mentor"""
        print(f"👨‍🏫 Mentor dipilih: {mentor_ids}")
        
        QMessageBox.information(
            self,
            "✅ Mentor Dipilih",
            f"Anda telah memilih {len(mentor_ids)} mentor.\n\n"
            f"🆔 ID Mentor: {', '.join(map(str, mentor_ids))}\n\n"
            "Dalam implementasi sebenarnya:\n"
            "• Request bimbingan akan dikirim ke BimbinganController\n"
            "• Mentor akan menerima notifikasi\n"
            "• Status request akan diupdate di database"
        )
    
    def on_rekomendasi_filter_changed(self, category):
        """Handler untuk perubahan filter rekomendasi"""
        print(f"🔍 Filter rekomendasi: {category}")
    
    def on_clear_notifications(self):
        """Handler untuk hapus semua notifikasi"""
        reply = QMessageBox.question(
            self,
            "Hapus Semua Notifikasi",
            "Apakah Anda yakin ingin menghapus semua notifikasi?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.notifikasi_page.clear_all_notifications()
            print("🗑️ Semua notifikasi dihapus")
            QMessageBox.information(self, "Berhasil", "Semua notifikasi telah dihapus!")
    
    def on_notif_clicked(self, notif_id):
        """Handler untuk klik detail notifikasi"""
        print(f"🔔 Notifikasi #{notif_id} dibuka")
    
    def on_save_settings(self, settings):
        """Handler untuk save settings"""
        print("💾 Settings disimpan:")
        for key, value in settings.items():
            print(f"   - {key}: {value}")
    
    def on_reset_settings(self):
        """Handler untuk reset settings"""
        print("🔄 Settings direset ke default")
    
    def on_pantau_anak_didik(self, nama):
        """Handler untuk memantau anak didik"""
        print(f"👁️ Memantau progres: {nama}")
    
    def on_save_anak_didik(self, acceptance_data):
        """Handler untuk save penerimaan anak didik"""
        print("💾 Penerimaan anak didik disimpan:")
        for nama, accepted in acceptance_data.items():
            print(f"   - {nama}: {'✅ Diterima' if accepted else '❌ Ditolak'}")
    
    def on_logout(self):
        """Handler untuk logout"""
        reply = QMessageBox.question(
            self,
            "Logout",
            "Apakah Anda yakin ingin keluar dari aplikasi?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            print("👋 Logout - Menutup aplikasi")
            QApplication.quit()
    
    def on_profile_clicked(self):
        """Handler untuk tombol View Profile"""
        QMessageBox.information(
            self,
            "Profile",
            "Halaman Profile belum diimplementasikan dalam testing ini.\n\n"
            "Fitur yang akan ada:\n"
            "• Edit profil kesehatan\n"
            "• Update foto profil\n"
            "• Lihat statistik personal"
        )


def main():
    """Main function untuk menjalankan aplikasi"""
    
    if not IMPORTS_OK:
        print("\n❌ Tidak dapat menjalankan aplikasi karena import error.")
        print("💡 Pastikan semua file UI ada di folder yang sama dengan testing.py")
        return
    
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Set font default
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Create and show main window
    window = UITestRunner()
    window.show()
    
    # Print welcome message
    print("=" * 80)
    print("🚀 HEALTHY BUDDY - UI TESTING RUNNER")
    print("=" * 80)
    print("\n📱 MODE:")
    print("   • Mode default: PENGGUNA (User)")
    print("   • Switch mode di Dashboard menggunakan dropdown")
    print("   • Mode MENTOR: Fitur khusus untuk mentor")
    print("\n✅ FITUR PENGGUNA:")
    print("   1. 🏠 Dashboard - Ringkasan aktivitas dan progres")
    print("   2. 🚴 Aktivitas - Catat aktivitas harian (placeholder)")
    print("   3. 📊 Progress - Lihat laporan dan grafik progres")
    print("   4. 🎯 Target - Kelola target kesehatan harian")
    print("   5. ⭐ Rekomendasi - Saran kesehatan personal")
    print("   6. 👨‍🏫 Mentor - Cari dan pilih mentor")
    print("\n✅ FITUR MENTOR:")
    print("   1. 🏠 Dashboard - Dashboard khusus mentor")
    print("   2. 💬 Daftar Bimbingan - Kelola sesi bimbingan")
    print("   3. 📋 Anak Didik - Terima/tolak request anak didik")
    print("   4. 👁️  Pantau Anak Didik - Pantau progres anak didik")
    print("\n✅ FITUR UMUM:")
    print("   • ⚙️  Pengaturan - Atur preferensi aplikasi")
    print("   • 🔔 Notifikasi - Lihat dan kelola notifikasi")
    print("\n💡 TIPS PENGGUNAAN:")
    print("   • Gunakan sidebar kiri untuk navigasi utama")
    print("   • Switch antara mode Pengguna dan Mentor di Dashboard")
    print("   • Sidebar akan berubah sesuai role yang dipilih")
    print("   • Klik 'Edit Target' untuk mengubah nilai target")
    print("   • Gunakan slider atau ketik langsung di input field")
    print("\n🎨 FITUR DESAIN:")
    print("   • Sidebar dinamis berdasarkan role (User/Mentor)")
    print("   • Teks sangat terbaca dengan kontras tinggi")
    print("   • Tabel dengan satu warna untuk keterbacaan maksimal")
    print("   • Hover effects pada tombol dan card")
    print("   • Color coding untuk status")
    print("\n" + "=" * 80)
    print("✨ Aplikasi siap digunakan! Selamat testing!")
    print("=" * 80 + "\n")
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()