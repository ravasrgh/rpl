"""
UI Testing Suite untuk Healthy Buddy Application
Versi Updated: Dengan fitur Sidebar Highlight Otomatis
"""

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QStackedWidget,
                             QMessageBox, QMenuBar, QMenu)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QKeySequence
from PyQt6.QtGui import QFont

# Import UI components untuk Pengguna
try:
    from login_ui import LoginUI
    from register_ui import RegisterUI
    from dashboard_ui import DashboardUI
    from aktivitas_ui import AktivitasUI
    from tambah_aktivitas_ui import TambahAktivitasUI
    from progress_ui import ProgressUI
    from daftar_mentor_ui import DaftarMentorUI
    from target_ui import TargetUI
    from edit_target_ui import EditTargetUI
    from rekomendasi_ui import RekomendasiUI
    from profile_ui import ProfileUI
    from notifikasi_ui import NotifikasiUI
    from setelan_ui import SetelanUI
    from bimbingan_ui import BimbinganUI
    
    # Import UI components untuk Mentor
    from pantau_ui import PantauUI
    from anak_didik_ui import AnakDidikUI
    from feedback_ui import FeedbackUI
    
except ImportError as e:
    print(f"Error importing UI modules: {e}")
    # Untuk keperluan demonstrasi jika file lain tidak ada, script tidak langsung crash
    pass


class MultiActorTester(QMainWindow):
    """Main window untuk testing dengan support multi-aktor"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Multi-Actor Testing Mode")
        self.setGeometry(100, 100, 1280, 800)
        
        # State management
        self.current_user = None
        self.current_role = None  # 'pengguna' atau 'mentor'
        self.is_logged_in = False
        
        # UI indices untuk Pengguna
        self.PENGGUNA_INDICES = {
            'login': 0,
            'register': 1,
            'dashboard': 2,
            'aktivitas': 3,
            'tambah_aktivitas': 4,
            'progress': 5,
            'target': 6,
            'edit_target': 7,
            'rekomendasi': 8,
            'mentor': 9,
            'profile': 10,
            'notifikasi': 11,
            'setelan': 12,
            'bimbingan': 13
        }
        
        # UI indices untuk Mentor (offset by 100)
        self.MENTOR_INDICES = {
            'login': 0,
            'register': 1,
            'dashboard_mentor': 100,
            'pantau': 101,
            'anak_didik': 102,
            'profile': 103,
            'notifikasi': 104,
            'setelan': 105,
            'bimbingan': 106,
            'feedback': 107
        }
        
        # === MAPPING NAVIGATION KEY KE TEXT TOMBOL SIDEBAR ===
        # Format: 'ui_key': 'Text di Tombol Sidebar'
        self.SIDEBAR_MAPPING = {
            # --- Pengguna ---
            'dashboard': 'Dashboard',
            'aktivitas': 'Aktivitas',
            'tambah_aktivitas': 'Aktivitas',  # Sub-menu tetap highlight parent
            'progress': 'Progress',
            'target': 'Target',
            'edit_target': 'Target',          # Sub-menu tetap highlight parent
            'rekomendasi': 'Rekomendasi',
            'mentor': 'Mentor',
            'setelan': 'Pengaturan',
            'notifikasi': 'Notifikasi',
            
            # --- Mentor ---
            'dashboard_mentor': 'Dashboard',
            'pantau': 'Pantau Anak Didik',
            'anak_didik': 'Anak Didik',
            'bimbingan': 'Daftar Bimbingan', # Sesuaikan dengan text di mentor_sidebar_ui
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        self.create_menu_bar()
        self.initialize_uis()
        
        self.statusBar().showMessage("Ready - Multi-Actor Testing Mode")
        self.statusBar().setStyleSheet("""
            QStatusBar {
                background-color: #F5F5F5;
                color: #616161;
                border-top: 1px solid #E0E0E0;
                padding: 5px;
            }
        """)
        
    def create_menu_bar(self):
        menubar = self.menuBar()
        menubar.setStyleSheet("""
            QMenuBar {
                background-color: #FFFFFF;
                color: #212121;
                padding: 4px;
                border-bottom: 1px solid #E0E0E0;
            }
            QMenuBar::item {
                background-color: transparent;
                padding: 6px 12px;
            }
            QMenuBar::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
        """)
        
        # Testing Menu
        test_menu = menubar.addMenu("🧪 Testing")
        
        quick_pengguna = QAction("👤 Quick Login as Pengguna", self)
        quick_pengguna.setShortcut(QKeySequence("Ctrl+U"))
        quick_pengguna.triggered.connect(lambda: self.quick_login('pengguna'))
        test_menu.addAction(quick_pengguna)
        
        quick_mentor = QAction("👨‍🏫 Quick Login as Mentor", self)
        quick_mentor.setShortcut(QKeySequence("Ctrl+M"))
        quick_mentor.triggered.connect(lambda: self.quick_login('mentor'))
        test_menu.addAction(quick_mentor)
        
        test_menu.addSeparator()
        
        logout_action = QAction("🚪 Logout", self)
        logout_action.setShortcut(QKeySequence("Ctrl+Q"))
        logout_action.triggered.connect(self.handle_logout)
        test_menu.addAction(logout_action)
        
        # Navigate Menu - Dynamic based on role
        self.nav_menu = menubar.addMenu("📍 Navigate")
        self.update_nav_menu()
        
        # Status Menu
        status_menu = menubar.addMenu("📊 Status")
        self.status_action = QAction("Status: Not Logged In", self)
        self.status_action.setEnabled(False)
        status_menu.addAction(self.status_action)
        
    def update_nav_menu(self):
        """Update navigation menu based on current role"""
        self.nav_menu.clear()
        
        if self.current_role == 'pengguna':
            nav_items = [
                ("Dashboard", "dashboard", "Ctrl+1"),
                ("Aktivitas", "aktivitas", "Ctrl+2"),
                ("Progress", "progress", "Ctrl+3"),
                ("Target", "target", "Ctrl+4"),
                ("Rekomendasi", "rekomendasi", "Ctrl+5"),
                ("Daftar Mentor", "mentor", "Ctrl+6"),
                ("Bimbingan", "bimbingan", "Ctrl+7"),
                ("Profile", "profile", "Ctrl+8"),
                ("Notifikasi", "notifikasi", "Ctrl+9"),
                ("Setelan", "setelan", "Ctrl+0"),
            ]
        elif self.current_role == 'mentor':
            nav_items = [
                ("Dashboard Mentor", "dashboard_mentor", "Ctrl+1"),
                ("Pantau Anak Didik", "pantau", "Ctrl+2"),
                ("Anak Didik", "anak_didik", "Ctrl+3"),
                ("Bimbingan", "bimbingan", "Ctrl+4"),
                ("Profile", "profile", "Ctrl+5"),
                ("Notifikasi", "notifikasi", "Ctrl+6"),
                ("Setelan", "setelan", "Ctrl+7"),
            ]
        else:
            nav_items = [
                ("Login", "login", "Ctrl+L"),
                ("Register", "register", "Ctrl+R"),
            ]
        
        for label, ui_key, shortcut in nav_items:
            action = QAction(label, self)
            if shortcut:
                action.setShortcut(QKeySequence(shortcut))
            action.triggered.connect(lambda checked, key=ui_key: self.navigate_to(key))
            self.nav_menu.addAction(action)
    
    def initialize_uis(self):
        """Initialize all UIs for both actors"""
        try:
            # === SHARED UIs (Login & Register) ===
            self.login_ui = LoginUI()
            self.login_ui.btn_login.clicked.connect(self.handle_login)
            self.login_ui.switch_to_register.connect(lambda: self.navigate_to('register'))
            self.stacked_widget.addWidget(self.login_ui)
            
            self.register_ui = RegisterUI()
            self.register_ui.btn_register.clicked.connect(self.handle_register)
            self.register_ui.switch_to_login.connect(lambda: self.navigate_to('login'))
            self.stacked_widget.addWidget(self.register_ui)
            
            # === PENGGUNA UIs ===
            self.init_pengguna_uis()
            
            # === MENTOR UIs ===
            self.init_mentor_uis()
            
            # Start with login
            self.navigate_to('login')
            
            print("✅ Semua UI berhasil diinisialisasi (Pengguna & Mentor)")
            
        except Exception as e:
            print(f"❌ Error saat inisialisasi UI: {e}")
            import traceback
            traceback.print_exc()
    
    def init_pengguna_uis(self):
        """Initialize UIs for Pengguna role"""
        
        # Dashboard (index 2)
        dashboard_ui = DashboardUI()
        self.dashboard_ui_wrapper = self.create_ui_with_sidebar(dashboard_ui, role='pengguna')
        self.dashboard_ui = dashboard_ui
        self.dashboard_ui.set_user_name("Test Pengguna")
        self.dashboard_ui.update_steps(7500, 10000)
        self.dashboard_ui.update_water(1800, 2500)
        self.dashboard_ui.update_sleep(7, 8)
        self.dashboard_ui.update_calories(450, 600)
        self.stacked_widget.addWidget(self.dashboard_ui_wrapper)
        
        # Aktivitas (index 3)
        aktivitas_ui = AktivitasUI()
        aktivitas_ui.btn_tambah.clicked.connect(lambda: self.navigate_to('tambah_aktivitas'))
        self.aktivitas_ui_wrapper = self.create_ui_with_sidebar(aktivitas_ui, role='pengguna')
        self.aktivitas_ui = aktivitas_ui
        self.setup_aktivitas_data()
        self.stacked_widget.addWidget(self.aktivitas_ui_wrapper)
        
        # Tambah Aktivitas (index 4)
        tambah_aktivitas_ui = TambahAktivitasUI()
        self.tambah_aktivitas_ui_wrapper = self.create_ui_with_sidebar(tambah_aktivitas_ui, role='pengguna')
        self.stacked_widget.addWidget(self.tambah_aktivitas_ui_wrapper)
        
        # Progress (index 5)
        self.progress_ui_wrapper = self.create_ui_with_sidebar(ProgressUI(), role='pengguna')
        self.stacked_widget.addWidget(self.progress_ui_wrapper)
        
        # Target (index 6)
        target_ui = TargetUI()
        target_ui.edit_clicked.connect(lambda: self.navigate_to('edit_target'))
        self.target_ui_wrapper = self.create_ui_with_sidebar(target_ui, role='pengguna')
        self.stacked_widget.addWidget(self.target_ui_wrapper)
        
        # Edit Target (index 7)
        edit_target_ui = EditTargetUI()
        edit_target_ui.save_clicked.connect(self.handle_save_target)
        edit_target_ui.back_clicked.connect(lambda: self.navigate_to('target'))
        self.edit_target_ui_wrapper = self.create_ui_with_sidebar(edit_target_ui, role='pengguna')
        self.stacked_widget.addWidget(self.edit_target_ui_wrapper)
        
        # Rekomendasi (index 8)
        self.rekomendasi_ui_wrapper = self.create_ui_with_sidebar(RekomendasiUI(), role='pengguna')
        self.stacked_widget.addWidget(self.rekomendasi_ui_wrapper)
        
        # Daftar Mentor (index 9)
        mentor_ui = DaftarMentorUI()
        mentor_ui.mentor_selected.connect(self.handle_mentor_selection)
        self.daftar_mentor_ui_wrapper = self.create_ui_with_sidebar(mentor_ui, role='pengguna')
        self.stacked_widget.addWidget(self.daftar_mentor_ui_wrapper)
        
        # Profile (index 10)
        profile_ui = ProfileUI()
        profile_ui.btn_save.clicked.connect(self.handle_save_profile)
        self.profile_ui_wrapper = self.create_ui_with_sidebar(profile_ui, role='pengguna')
        self.profile_ui = profile_ui
        self.setup_profile_data()
        self.stacked_widget.addWidget(self.profile_ui_wrapper)
        
        # Notifikasi (index 11)
        notifikasi_ui = NotifikasiUI()
        notifikasi_ui.mark_all_read.connect(self.handle_clear_notifications)
        self.notifikasi_ui_wrapper = self.create_ui_with_sidebar(notifikasi_ui, role='pengguna')
        self.stacked_widget.addWidget(self.notifikasi_ui_wrapper)
        
        # Setelan (index 12)
        setelan_ui = SetelanUI()
        setelan_ui.save_settings.connect(self.handle_save_settings)
        setelan_ui.reset_settings.connect(self.handle_reset_settings)
        self.setelan_ui_wrapper = self.create_ui_with_sidebar(setelan_ui, role='pengguna')
        self.stacked_widget.addWidget(self.setelan_ui_wrapper)
        
        # Bimbingan (index 13)
        bimbingan_ui = BimbinganUI()
        self.bimbingan_ui_wrapper = self.create_ui_with_sidebar(bimbingan_ui, role='pengguna')
        self.stacked_widget.addWidget(self.bimbingan_ui_wrapper)
    
    def init_mentor_uis(self):
        """Initialize UIs for Mentor role"""
        
        # Dashboard Mentor (index 100)
        dashboard_mentor_placeholder = QWidget()
        from PyQt6.QtWidgets import QVBoxLayout, QLabel
        layout = QVBoxLayout(dashboard_mentor_placeholder)
        label = QLabel("Dashboard Mentor\n\n(Akan diimplementasikan oleh teman Anda)")
        label.setFont(QFont("Segoe UI", 16))
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)
        self.dashboard_mentor_wrapper = self.create_ui_with_sidebar(dashboard_mentor_placeholder, role='mentor')
        
        # Add padding to reach index 100
        while self.stacked_widget.count() < 100:
            self.stacked_widget.addWidget(QWidget())
        
        self.stacked_widget.addWidget(self.dashboard_mentor_wrapper)
        
        # Pantau Anak Didik (index 101)
        pantau_ui = PantauUI()
        pantau_ui.anak_didik_selected.connect(self.handle_pantau_selection)
        self.pantau_ui_wrapper = self.create_ui_with_sidebar(pantau_ui, role='mentor')
        self.stacked_widget.addWidget(self.pantau_ui_wrapper)
        
        # Anak Didik (index 102)
        anak_didik_ui = AnakDidikUI()
        anak_didik_ui.save_clicked.connect(self.handle_anak_didik_save)
        self.anak_didik_ui_wrapper = self.create_ui_with_sidebar(anak_didik_ui, role='mentor')
        self.stacked_widget.addWidget(self.anak_didik_ui_wrapper)
        
        # Profile Mentor (index 103)
        profile_mentor_ui = ProfileUI()
        profile_mentor_ui.btn_save.clicked.connect(self.handle_save_profile)
        self.profile_mentor_ui_wrapper = self.create_ui_with_sidebar(profile_mentor_ui, role='mentor')
        self.setup_mentor_profile_data(profile_mentor_ui)
        self.stacked_widget.addWidget(self.profile_mentor_ui_wrapper)
        
        # Notifikasi Mentor (index 104)
        notifikasi_mentor_ui = NotifikasiUI()
        notifikasi_mentor_ui.mark_all_read.connect(self.handle_clear_notifications)
        self.notifikasi_mentor_ui_wrapper = self.create_ui_with_sidebar(notifikasi_mentor_ui, role='mentor')
        self.stacked_widget.addWidget(self.notifikasi_mentor_ui_wrapper)
        
        # Setelan Mentor (index 105)
        setelan_mentor_ui = SetelanUI()
        setelan_mentor_ui.save_settings.connect(self.handle_save_settings)
        setelan_mentor_ui.reset_settings.connect(self.handle_reset_settings)
        self.setelan_mentor_ui_wrapper = self.create_ui_with_sidebar(setelan_mentor_ui, role='mentor')
        self.stacked_widget.addWidget(self.setelan_mentor_ui_wrapper)
        
        # Bimbingan Mentor (index 106)
        bimbingan_mentor_ui = BimbinganUI()
        # HUBUNGKAN SINYAL NAVIGASI KE FEEDBACK
        bimbingan_mentor_ui.open_feedback_page.connect(self.handle_open_feedback)

        self.bimbingan_mentor_ui_wrapper = self.create_ui_with_sidebar(bimbingan_mentor_ui, role='mentor')
        self.stacked_widget.addWidget(self.bimbingan_mentor_ui_wrapper)

        # Feedback UI (index 107) -> Tambahkan ini
        self.feedback_ui = FeedbackUI()
        self.feedback_ui.back_clicked.connect(lambda: self.navigate_to('bimbingan'))
        self.feedback_ui.submit_clicked.connect(self.handle_submit_feedback)

        # Feedback UI juga butuh sidebar agar konsisten
        self.feedback_ui_wrapper = self.create_ui_with_sidebar(self.feedback_ui, role='mentor')
        self.stacked_widget.addWidget(self.feedback_ui_wrapper)
    
    def create_ui_with_sidebar(self, content_widget, role='pengguna'):
        """Create UI with appropriate sidebar based on role"""
        from PyQt6.QtWidgets import QHBoxLayout
        
        wrapper = QWidget()
        wrapper.setStyleSheet("background-color: #FFFFFF;")
        
        layout = QHBoxLayout(wrapper)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Create appropriate sidebar based on role
        if role == 'mentor':
            try:
                from mentor_sidebar_ui import MentorSidebarNavigation
                sidebar = MentorSidebarNavigation()
                self.setup_mentor_sidebar_connections(sidebar)
            except ImportError:
                from sidebar_ui import SidebarNavigation
                sidebar = SidebarNavigation()
                self.setup_mentor_sidebar_connections(sidebar)
        else:
            from sidebar_ui import SidebarNavigation
            sidebar = SidebarNavigation()
            self.setup_pengguna_sidebar_connections(sidebar)
        
        layout.addWidget(sidebar)
        layout.addWidget(content_widget)
        
        # PENTING: Simpan referensi sidebar di wrapper agar bisa diakses navigate_to
        wrapper.sidebar = sidebar
        wrapper.role = role
        
        return wrapper
    
    def setup_pengguna_sidebar_connections(self, sidebar):
        sidebar.dashboard_clicked.connect(lambda: self.navigate_to('dashboard'))
        sidebar.aktivitas_clicked.connect(lambda: self.navigate_to('aktivitas'))
        sidebar.progress_clicked.connect(lambda: self.navigate_to('progress'))
        sidebar.target_clicked.connect(lambda: self.navigate_to('target'))
        sidebar.rekomendasi_clicked.connect(lambda: self.navigate_to('rekomendasi'))
        sidebar.mentor_clicked.connect(lambda: self.navigate_to('mentor'))
        sidebar.settings_clicked.connect(lambda: self.navigate_to('setelan'))
        sidebar.notification_clicked.connect(lambda: self.navigate_to('notifikasi'))
        sidebar.profile_clicked.connect(lambda: self.navigate_to('profile'))
        sidebar.logout_clicked.connect(self.handle_logout)
    
    def setup_mentor_sidebar_connections(self, sidebar):
        sidebar.dashboard_clicked.connect(lambda: self.navigate_to('dashboard_mentor'))
        sidebar.profile_clicked.connect(lambda: self.navigate_to('profile'))
        
        # Check signals existence to avoid crashes if UI is outdated
        if hasattr(sidebar, 'pantau_clicked'):
            sidebar.pantau_clicked.connect(lambda: self.navigate_to('pantau'))
        if hasattr(sidebar, 'anak_didik_clicked'):
            sidebar.anak_didik_clicked.connect(lambda: self.navigate_to('anak_didik'))
        if hasattr(sidebar, 'bimbingan_clicked'):
            sidebar.bimbingan_clicked.connect(lambda: self.navigate_to('bimbingan'))
        
        sidebar.settings_clicked.connect(lambda: self.navigate_to('setelan'))
        sidebar.notification_clicked.connect(lambda: self.navigate_to('notifikasi'))
        sidebar.logout_clicked.connect(self.handle_logout)
    
    def setup_aktivitas_data(self):
        self.aktivitas_ui.update_summary_data(8, 320, 1500)
        dummy_activities = [
            ("Senin, 20 Nov 2025", "Lari Pagi", 30, "Tinggi", 300, "Latihan cardio pagi"),
            ("Senin, 20 Nov 2025", "Yoga", 45, "Rendah", 120, "Relaksasi dan stretching"),
            ("Selasa, 21 Nov 2025", "Angkat Beban", 60, "Sedang", 250, "Leg day workout"),
        ]
        self.aktivitas_ui.clear_activity_list()
        for activity in dummy_activities:
            self.aktivitas_ui.add_activity_item(*activity)
    
    def setup_profile_data(self):
        dummy_profile = {
            "name": "Test Pengguna",
            "nickname": "Tester",
            "bio": "Testing Healthy Buddy as Pengguna",
            "gender": "L",
            "age": 25,
            "height": 170,
            "weight": 65,
            "history": "Tidak ada riwayat penyakit",
            "alergi": "Tidak ada alergi"
        }
        self.profile_ui.set_profile_data(dummy_profile)
    
    def setup_mentor_profile_data(self, profile_ui):
        dummy_profile = {
            "name": "Mentor Fayyaz",
            "nickname": "Fayyaz",
            "bio": "Mentor kesehatan berpengalaman 5 tahun",
            "gender": "L",
            "age": 30,
            "height": 175,
            "weight": 70,
            "history": "Tidak ada riwayat penyakit",
            "alergi": "Tidak ada alergi"
        }
        profile_ui.set_profile_data(dummy_profile)
    
    def navigate_to(self, ui_name):
        """Navigate to specific UI and Update Sidebar Highlight"""
        if not self.is_logged_in and ui_name not in ['login', 'register']:
            self.show_notification("⚠️ Access Denied", "Please login first")
            return
        
        indices = self.MENTOR_INDICES if self.current_role == 'mentor' else self.PENGGUNA_INDICES
        
        if ui_name in indices:
            index = indices[ui_name]
            self.stacked_widget.setCurrentIndex(index)
            
            # === LOGIKA HIGHLIGHT SIDEBAR ===
            # Ambil widget yang sedang ditampilkan
            current_widget = self.stacked_widget.currentWidget()
            
            # Cek apakah widget memiliki referensi sidebar (diset di create_ui_with_sidebar)
            if hasattr(current_widget, 'sidebar'):
                # Cari nama tombol berdasarkan ui_name di SIDEBAR_MAPPING
                button_name = self.SIDEBAR_MAPPING.get(ui_name)
                
                # Jika ada mappingnya, aktifkan tombol tersebut
                if button_name:
                    current_widget.sidebar.set_active_menu(button_name)
                else:
                    # Jika tidak ada di mapping (misal profile), matikan semua highlight
                    current_widget.sidebar.set_active_menu("")
            
            self.statusBar().showMessage(f"Current: {ui_name.replace('_', ' ').title()} ({self.current_role or 'guest'})")
            print(f"📍 Navigated to: {ui_name} (role: {self.current_role})")
    
    def quick_login(self, role):
        self.current_role = role
        if role == 'mentor':
            self.current_user = "Mentor Fayyaz"
            dashboard = 'dashboard_mentor'
        else:
            self.current_user = "Test Pengguna"
            dashboard = 'dashboard'
        
        self.is_logged_in = True
        self.update_login_status()
        self.update_nav_menu()
        self.navigate_to(dashboard)
        self.show_notification("✅ Quick Login", f"Logged in as {role}: {self.current_user}")
    
    def handle_login(self):
        username = self.login_ui.input_user.text()
        password = self.login_ui.input_pass.text()
        
        if not username or not password:
            self.show_notification("⚠️ Login Failed", "Please enter username and password")
            return
        
        if "mentor" in username.lower():
            self.current_role = 'mentor'
            dashboard = 'dashboard_mentor'
        else:
            self.current_role = 'pengguna'
            dashboard = 'dashboard'
        
        self.current_user = username
        self.is_logged_in = True
        self.update_login_status()
        self.update_nav_menu()
        self.navigate_to(dashboard)
        self.show_notification("✅ Login Successful", f"Welcome {username} ({self.current_role})!")
    
    def handle_register(self):
        name = self.register_ui.input_name.text()
        if not name:
            self.show_notification("⚠️ Registration Failed", "Please fill all fields")
            return
        
        self.show_notification("✅ Registration Successful", f"Account created for {name}!")
        self.navigate_to('login')
    
    def handle_logout(self):
        if not self.is_logged_in:
            self.show_notification("ℹ️ Info", "You are not logged in")
            return
        
        reply = QMessageBox.question(
            self,
            "Confirm Logout",
            "Are you sure you want to logout?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.current_user = None
            self.current_role = None
            self.is_logged_in = False
            self.update_login_status()
            self.update_nav_menu()
            self.navigate_to('login')
            self.show_notification("👋 Logged Out", "See you next time!")
    
    def handle_save_target(self, data):
        self.show_notification("✅ Target Updated", "Your targets have been saved!")
        self.navigate_to('target')
    
    def handle_save_profile(self):
        self.show_notification("✅ Profile Saved", "Your profile has been updated!")
    
    def handle_mentor_selection(self, mentor_ids):
        self.show_notification("✅ Mentors Selected", f"Selected {len(mentor_ids)} mentor(s)")
    
    def handle_clear_notifications(self):
        self.show_notification("✅ Cleared", "All notifications cleared")
    
    def handle_save_settings(self, settings):
        self.show_notification("✅ Settings Saved", "Settings updated successfully")
    
    def handle_reset_settings(self):
        self.show_notification("🔄 Settings Reset", "Settings restored to default")
    
    def handle_pantau_selection(self, nama):
        self.show_notification("👤 Monitoring", f"Now monitoring: {nama}")
    
    def handle_anak_didik_save(self, data):
        accepted_count = len(data)
        self.show_notification("✅ Saved", f"Accepted {accepted_count} student(s)")
    
    def update_login_status(self):
        if self.is_logged_in:
            self.status_action.setText(f"Status: {self.current_user} ({self.current_role})")
        else:
            self.status_action.setText("Status: Not Logged In")
    
    def show_notification(self, title, message):
        msg = QMessageBox(self)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
        print(f"📢 {title}: {message}")

    def handle_open_feedback(self, student_data):
        """Dipanggil saat tombol 'Beri Feedback' di BimbinganUI diklik"""
        # Set data siswa ke halaman Feedback
        self.feedback_ui.set_student_data(student_data)
        # Pindah halaman
        self.navigate_to('feedback')

    def handle_submit_feedback(self, data):
        """Dipanggil saat tombol Kirim di FeedbackUI diklik"""
        self.show_notification("✅ Feedback Terkirim", 
                            f"Feedback untuk {data['student_name']} berhasil disimpan!")
        print("Data Feedback:", data) # Untuk debug

        # Kembali ke halaman daftar bimbingan
        self.navigate_to('bimbingan')


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    window = MultiActorTester()
    window.show()
    
    print("=" * 70)
    print("🧪 MULTI-ACTOR TESTING SUITE - HEALTHY BUDDY")
    print("=" * 70)
    print("✅ Application started successfully")
    print("👥 Actors: Pengguna & Mentor")
    print("")
    print("💡 Quick Commands:")
    print("   • Ctrl+U: Quick Login as Pengguna")
    print("   • Ctrl+M: Quick Login as Mentor")
    print("   • Ctrl+Q: Logout")
    print("=" * 70)
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()