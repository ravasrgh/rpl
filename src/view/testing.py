"""
UI Testing Suite untuk Healthy Buddy Application
Full integrated testing tanpa sidebar testing - UI ditampilkan secara penuh
"""

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QStackedWidget,
                             QMessageBox, QMenuBar, QMenu)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QKeySequence

# Import semua UI components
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
    
    # --- TAMBAHAN: Import Mentor UI ---
    from mentor_dashboard_ui import MentorDashboardUI
    from pantau_user_ui import PantauUserUI

except ImportError as e:
    print(f"Error importing UI modules: {e}")
    print("Pastikan semua file UI berada dalam folder yang sama dengan file testing ini")
    sys.exit(1)


class IntegratedUITester(QMainWindow):
    """Main window untuk testing semua UI dengan integrasi penuh - tanpa sidebar testing"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Testing Mode")
        self.setGeometry(100, 100, 1280, 800)
        
        # State management
        self.current_user = None
        self.is_logged_in = False
        
        # UI indices
        self.UI_INDICES = {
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
            # --- TAMBAHAN: Index Mentor ---
            'mentor_dashboard': 13,
            'pantau_user': 14  # Key sesuai kode teman Anda
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        # Stacked widget sebagai central widget (tanpa styling tambahan)
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # Create menu bar untuk testing navigation
        self.create_menu_bar()
        
        # Initialize all UIs
        self.initialize_uis()
        
        # Set status bar
        self.statusBar().showMessage("Ready - Testing Mode Active")
        self.statusBar().setStyleSheet("""
            QStatusBar {
                background-color: #F5F5F5;
                color: #616161;
                border-top: 1px solid #E0E0E0;
                padding: 5px;
            }
        """)
        
    def create_menu_bar(self):
        """Create menu bar untuk quick navigation saat testing"""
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
                color: #212121;
                padding: 6px 12px;
                font-size: 10pt;
            }
            QMenuBar::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
                border-radius: 4px;
            }
            QMenu {
                background-color: #FFFFFF;
                color: #212121;
                border: 1px solid #E0E0E0;
            }
            QMenu::item {
                padding: 8px 30px;
            }
            QMenu::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
        """)
        
        # Testing Menu
        test_menu = menubar.addMenu("🧪 Testing")
        
        quick_login = QAction("🔑 Quick Login", self)
        quick_login.setShortcut(QKeySequence("Ctrl+L"))
        quick_login.triggered.connect(self.quick_login)
        test_menu.addAction(quick_login)
        
        logout_action = QAction("🚪 Logout", self)
        logout_action.setShortcut(QKeySequence("Ctrl+Q"))
        logout_action.triggered.connect(self.handle_logout)
        test_menu.addAction(logout_action)
        
        test_menu.addSeparator()
        
        about_action = QAction("ℹ️ About Testing", self)
        about_action.triggered.connect(self.show_about)
        test_menu.addAction(about_action)
        
        # Navigate Menu
        nav_menu = menubar.addMenu("📍 Navigate")
        
        nav_items = [
            ("Login", "login", "Ctrl+1"),
            ("Register", "register", "Ctrl+2"),
            ("Dashboard", "dashboard", "Ctrl+3"),
            ("Aktivitas", "aktivitas", "Ctrl+4"),
            ("Progress", "progress", "Ctrl+5"),
            ("Target", "target", "Ctrl+6"),
            ("Rekomendasi", "rekomendasi", "Ctrl+7"),
            ("Mentor", "mentor", "Ctrl+8"),
            ("Profile", "profile", "Ctrl+9"),
            ("Notifikasi", "notifikasi", "Ctrl+0"),
            ("Setelan", "setelan", "Ctrl+Shift+S"),
        ]
        
        for label, ui_key, shortcut in nav_items:
            action = QAction(label, self)
            if shortcut:
                action.setShortcut(QKeySequence(shortcut))
            action.triggered.connect(lambda checked, key=ui_key: self.navigate_to(key))
            nav_menu.addAction(action)

        # --- TAMBAHAN: Menu Khusus Mentor ---
        mentor_menu = menubar.addMenu("👨‍🏫 Mentor")
        mentor_items = [
            ("Mentor Dashboard", "mentor_dashboard", "Ctrl+Shift+1"),
            ("Pantau Anak Didik", "pantau_user", "Ctrl+Shift+2")
        ]
        for label, ui_key, shortcut in mentor_items:
            action = QAction(label, self)
            action.setShortcut(QKeySequence(shortcut))
            action.triggered.connect(lambda checked, key=ui_key: self.navigate_to(key))
            mentor_menu.addAction(action)
        
        # Status Menu
        status_menu = menubar.addMenu("📊 Status")
        self.status_action = QAction("Status: Not Logged In", self)
        self.status_action.setEnabled(False)
        status_menu.addAction(self.status_action)
        
    def initialize_uis(self):
        """Initialize semua UI dan connect signals"""
        
        try:
            # 1. Login UI (no sidebar)
            self.login_ui = LoginUI()
            self.login_ui.btn_login.clicked.connect(self.handle_login)
            self.login_ui.switch_to_register.connect(lambda: self.navigate_to('register'))
            self.stacked_widget.addWidget(self.login_ui)
            
            # 2. Register UI (no sidebar)
            self.register_ui = RegisterUI()
            self.register_ui.btn_register.clicked.connect(self.handle_register)
            self.register_ui.switch_to_login.connect(lambda: self.navigate_to('login'))
            self.stacked_widget.addWidget(self.register_ui)
            
            # 3. Dashboard UI (wrap dengan sidebar)
            dashboard_ui = DashboardUI()
            dashboard_ui.set_user_name("Test User")
            dashboard_ui.update_steps(7500, 10000)
            dashboard_ui.update_water(1800, 2500)
            dashboard_ui.update_sleep(7, 8)
            dashboard_ui.update_calories(450, 600)
            self.dashboard_ui_wrapper = self.create_ui_with_sidebar(dashboard_ui)
            self.dashboard_ui = dashboard_ui
            self.stacked_widget.addWidget(self.dashboard_ui_wrapper)
            
            # 4. Aktivitas UI (wrap dengan sidebar)
            aktivitas_ui = AktivitasUI()
            aktivitas_ui.btn_tambah.clicked.connect(lambda: self.navigate_to('tambah_aktivitas'))
            self.aktivitas_ui_wrapper = self.create_ui_with_sidebar(aktivitas_ui)
            self.aktivitas_ui = aktivitas_ui
            self.setup_aktivitas_data()
            self.stacked_widget.addWidget(self.aktivitas_ui_wrapper)
            
            # 5. Tambah Aktivitas UI (wrap dengan sidebar)
            tambah_aktivitas_ui = TambahAktivitasUI()
            tambah_aktivitas_ui.btn_save.clicked.connect(self.handle_save_activity)
            tambah_aktivitas_ui.btn_back.clicked.connect(lambda: self.navigate_to('aktivitas'))
            self.tambah_aktivitas_ui_wrapper = self.create_ui_with_sidebar(tambah_aktivitas_ui)
            self.tambah_aktivitas_ui = tambah_aktivitas_ui
            self.stacked_widget.addWidget(self.tambah_aktivitas_ui_wrapper)
            
            # 6. Progress UI (wrap dengan sidebar)
            self.progress_ui_wrapper = self.create_ui_with_sidebar(ProgressUI())
            self.progress_ui = self.progress_ui_wrapper.findChild(ProgressUI)
            self.stacked_widget.addWidget(self.progress_ui_wrapper)
            
            # 7. Target UI (wrap dengan sidebar)
            target_ui = TargetUI()
            target_ui.edit_clicked.connect(lambda: self.navigate_to('edit_target'))
            self.target_ui_wrapper = self.create_ui_with_sidebar(target_ui)
            self.target_ui = target_ui
            self.stacked_widget.addWidget(self.target_ui_wrapper)
            
            # 8. Edit Target UI (wrap dengan sidebar)
            edit_target_ui = EditTargetUI()
            edit_target_ui.save_clicked.connect(self.handle_save_target)
            edit_target_ui.back_clicked.connect(lambda: self.navigate_to('target'))
            self.edit_target_ui_wrapper = self.create_ui_with_sidebar(edit_target_ui)
            self.edit_target_ui = edit_target_ui
            self.stacked_widget.addWidget(self.edit_target_ui_wrapper)
            
            # 9. Rekomendasi UI (wrap dengan sidebar)
            self.rekomendasi_ui_wrapper = self.create_ui_with_sidebar(RekomendasiUI())
            self.rekomendasi_ui = self.rekomendasi_ui_wrapper.findChild(RekomendasiUI)
            self.stacked_widget.addWidget(self.rekomendasi_ui_wrapper)
            
            # 10. Daftar Mentor UI (wrap dengan sidebar)
            mentor_ui = DaftarMentorUI()
            mentor_ui.mentor_selected.connect(self.handle_mentor_selection)
            self.mentor_ui_wrapper = self.create_ui_with_sidebar(mentor_ui)
            self.daftar_mentor_ui = mentor_ui
            self.stacked_widget.addWidget(self.mentor_ui_wrapper)
            
            # 11. Profile UI (wrap dengan sidebar)
            profile_ui = ProfileUI()
            profile_ui.btn_save.clicked.connect(self.handle_save_profile)
            self.profile_ui_wrapper = self.create_ui_with_sidebar(profile_ui)
            self.profile_ui = profile_ui
            self.setup_profile_data()
            self.stacked_widget.addWidget(self.profile_ui_wrapper)
            
            # 12. Notifikasi UI (wrap dengan sidebar)
            notifikasi_ui = NotifikasiUI()
            notifikasi_ui.mark_all_read.connect(self.handle_clear_notifications)
            self.notifikasi_ui_wrapper = self.create_ui_with_sidebar(notifikasi_ui)
            self.notifikasi_ui = notifikasi_ui
            self.stacked_widget.addWidget(self.notifikasi_ui_wrapper)
            
            # 13. Setelan UI (wrap dengan sidebar)
            setelan_ui = SetelanUI()
            setelan_ui.save_settings.connect(self.handle_save_settings)
            setelan_ui.reset_settings.connect(self.handle_reset_settings)
            self.setelan_ui_wrapper = self.create_ui_with_sidebar(setelan_ui)
            self.setelan_ui = setelan_ui
            self.stacked_widget.addWidget(self.setelan_ui_wrapper)

            # --- TAMBAHAN: Inisialisasi UI Mentor ---
            
            # 14. Mentor Dashboard
            self.mentor_dashboard_ui = MentorDashboardUI()
            self.mentor_dashboard_ui.set_mentor_name("Azzam")
            # Hubungkan sidebar mentor
            self.setup_mentor_sidebar_connections(self.mentor_dashboard_ui)
            self.stacked_widget.addWidget(self.mentor_dashboard_ui)
            
            # 15. Pantau Anak Didik (PantauUserUI)
            self.pantau_user_ui = PantauUserUI()
            # Hubungkan sidebar mentor
            self.setup_mentor_sidebar_connections(self.pantau_user_ui)
            self.stacked_widget.addWidget(self.pantau_user_ui)
            
            # Start with login page
            self.navigate_to('login')
            
            print("✅ Semua UI berhasil diinisialisasi dengan integrasi penuh")
            
        except Exception as e:
            print(f"❌ Error saat inisialisasi UI: {e}")
            import traceback
            traceback.print_exc()

    
    def create_ui_with_sidebar(self, content_widget):
        """Wrapper untuk menambahkan sidebar ke UI yang tidak memilikinya"""
        from PyQt6.QtWidgets import QHBoxLayout
        from sidebar_ui import SidebarNavigation as Sidebar
        
        wrapper = QWidget()
        wrapper.setStyleSheet("background-color: #FFFFFF;")
        
        layout = QHBoxLayout(wrapper)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Add sidebar
        sidebar = Sidebar()
        self.setup_sidebar_connections_direct(sidebar)
        layout.addWidget(sidebar)
        
        # Store sidebar reference untuk update nanti
        wrapper.sidebar = sidebar
        
        # Add content
        layout.addWidget(content_widget)
        
        return wrapper
    
    def setup_sidebar_connections_direct(self, sidebar):
        """Setup koneksi untuk sidebar yang dibuat manual"""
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
    
    def setup_sidebar_connections(self, ui_widget):
        """Setup koneksi navigasi untuk UI yang memiliki sidebar"""
        if not hasattr(ui_widget, 'sidebar'):
            return
            
        sidebar = ui_widget.sidebar
        
        # Connect all sidebar navigation signals
        if hasattr(sidebar, 'dashboard_clicked'):
            sidebar.dashboard_clicked.connect(lambda: self.navigate_to('dashboard'))
        if hasattr(sidebar, 'aktivitas_clicked'):
            sidebar.aktivitas_clicked.connect(lambda: self.navigate_to('aktivitas'))
        if hasattr(sidebar, 'progress_clicked'):
            sidebar.progress_clicked.connect(lambda: self.navigate_to('progress'))
        if hasattr(sidebar, 'target_clicked'):
            sidebar.target_clicked.connect(lambda: self.navigate_to('target'))
        if hasattr(sidebar, 'rekomendasi_clicked'):
            sidebar.rekomendasi_clicked.connect(lambda: self.navigate_to('rekomendasi'))
        if hasattr(sidebar, 'mentor_clicked'):
            sidebar.mentor_clicked.connect(lambda: self.navigate_to('mentor'))
        if hasattr(sidebar, 'settings_clicked'):
            sidebar.settings_clicked.connect(lambda: self.navigate_to('setelan'))
        if hasattr(sidebar, 'notification_clicked'):
            sidebar.notification_clicked.connect(lambda: self.navigate_to('notifikasi'))
        if hasattr(sidebar, 'profile_clicked'):
            sidebar.profile_clicked.connect(lambda: self.navigate_to('profile'))
        if hasattr(sidebar, 'logout_clicked'):
            sidebar.logout_clicked.connect(self.handle_logout)

    # --- TAMBAHAN: Setup Sidebar Khusus Mentor ---
    def setup_mentor_sidebar_connections(self, ui_widget):
        """Menghubungkan sidebar mentor ke navigasi yang benar"""
        if not hasattr(ui_widget, 'sidebar'):
            return
            
        sidebar = ui_widget.sidebar
        
        # 1. Navigasi Menu Khusus Mentor
        sidebar.dashboard_clicked.connect(lambda: self.navigate_to('mentor_dashboard'))
        # Key 'pantau_user' sesuai dengan definisi di UI_INDICES teman Anda
        sidebar.pantau_clicked.connect(lambda: self.navigate_to('pantau_user'))
        
        # 2. Navigasi Menu Umum (Settings, Notif, Logout)
        sidebar.settings_clicked.connect(lambda: self.navigate_to('setelan'))
        sidebar.notification_clicked.connect(lambda: self.navigate_to('notifikasi'))
        sidebar.logout_clicked.connect(self.handle_logout)
    
    def setup_aktivitas_data(self):
        """Setup data dummy untuk aktivitas"""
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
        """Setup data dummy untuk profile"""
        dummy_profile = {
            "name": "Test User",
            "nickname": "Tester",
            "bio": "Testing the Healthy Buddy application",
            "gender": "L",
            "age": 25,
            "height": 170,
            "weight": 65,
            "history": "Tidak ada riwayat penyakit serius",
            "alergi": "Tidak ada alergi"
        }
        self.profile_ui.set_profile_data(dummy_profile)
    
    def navigate_to(self, ui_name):
        """Navigate to specific UI"""
        if ui_name in self.UI_INDICES:
            index = self.UI_INDICES[ui_name]
            self.stacked_widget.setCurrentIndex(index)
            self.statusBar().showMessage(f"Current Page: {ui_name.replace('_', ' ').title()}")
            
            # Update sidebar highlight untuk UI yang aktif
            self.update_sidebar_highlight(ui_name)
            
            print(f"📍 Navigated to: {ui_name}")
    
    def update_sidebar_highlight(self, ui_name):
            """Update highlight pada sidebar sesuai halaman aktif"""
            # Mapping nama UI ke nama menu di sidebar USER
            user_menu_mapping = {
                'dashboard': 'Dashboard',
                'aktivitas': 'Aktivitas',
                'tambah_aktivitas': 'Aktivitas',  # Masih di context Aktivitas
                'progress': 'Progress',
                'target': 'Target',
                'edit_target': 'Target',  # Masih di context Target
                'rekomendasi': 'Rekomendasi',
                'mentor': 'Mentor',
                'profile': 'Profile',
                'notifikasi': 'Notifikasi',
                'setelan': 'Pengaturan'
            }

            # Mapping nama UI ke nama menu di sidebar MENTOR
            mentor_menu_mapping = {
                'mentor_dashboard': 'Dashboard',
                'pantau_user': 'Pantau Anak Didik' # Sesuai dengan label di sidebar mentor
            }
            
            # Logika Update Sidebar User
            if ui_name in user_menu_mapping:
                menu_name = user_menu_mapping[ui_name]
                
                # Update sidebar untuk UI yang memiliki sidebar built-in
                if ui_name == 'dashboard':
                    if hasattr(self.dashboard_ui, 'sidebar'):
                        self.dashboard_ui.sidebar.set_active_menu(menu_name)
                elif ui_name == 'aktivitas':
                    if hasattr(self.aktivitas_ui, 'sidebar'):
                        self.aktivitas_ui.sidebar.set_active_menu(menu_name)
                elif ui_name == 'tambah_aktivitas':
                    if hasattr(self.tambah_aktivitas_ui, 'sidebar'):
                        self.tambah_aktivitas_ui.sidebar.set_active_menu(menu_name)
                elif ui_name == 'profile':
                    if hasattr(self.profile_ui, 'sidebar'):
                        self.profile_ui.sidebar.set_active_menu(menu_name)
                
                # Update sidebar untuk UI dengan wrapper
                elif ui_name == 'progress':
                    if hasattr(self.progress_ui_wrapper, 'sidebar'):
                        self.progress_ui_wrapper.sidebar.set_active_menu(menu_name)
                elif ui_name == 'target':
                    if hasattr(self.target_ui_wrapper, 'sidebar'):
                        self.target_ui_wrapper.sidebar.set_active_menu(menu_name)
                elif ui_name == 'edit_target':
                    if hasattr(self.edit_target_ui_wrapper, 'sidebar'):
                        self.edit_target_ui_wrapper.sidebar.set_active_menu(menu_name)
                elif ui_name == 'rekomendasi':
                    if hasattr(self.rekomendasi_ui_wrapper, 'sidebar'):
                        self.rekomendasi_ui_wrapper.sidebar.set_active_menu(menu_name)
                elif ui_name == 'mentor':
                    if hasattr(self.mentor_ui_wrapper, 'sidebar'):
                        self.mentor_ui_wrapper.sidebar.set_active_menu(menu_name)
                elif ui_name == 'notifikasi':
                    if hasattr(self.notifikasi_ui_wrapper, 'sidebar'):
                        self.notifikasi_ui_wrapper.sidebar.set_active_menu(menu_name)
                elif ui_name == 'setelan':
                    if hasattr(self.setelan_ui_wrapper, 'sidebar'):
                        self.setelan_ui_wrapper.sidebar.set_active_menu(menu_name)

            # Logika Update Sidebar Mentor
            elif ui_name in mentor_menu_mapping:
                menu_name = mentor_menu_mapping[ui_name]
                
                if hasattr(self.mentor_dashboard_ui, 'sidebar'):
                    self.mentor_dashboard_ui.sidebar.set_active_menu(menu_name)
                
                if hasattr(self.pantau_user_ui, 'sidebar'):
                    self.pantau_user_ui.sidebar.set_active_menu(menu_name)
    
    def quick_login(self):
        """Quick login untuk testing"""
        self.current_user = "Test User"
        self.is_logged_in = True
        self.update_login_status()
        self.navigate_to('dashboard')
        self.show_notification("✅ Quick Login Successful", "Logged in as Test User")
    
    def handle_login(self):
        """Handle login button click"""
        username = self.login_ui.input_user.text()
        password = self.login_ui.input_pass.text()
        
        if not username or not password:
            self.show_notification("⚠️ Login Failed", "Please enter username and password")
            return
        
        # Simulate successful login
        self.current_user = username
        self.is_logged_in = True
        self.update_login_status()
        
        # --- LOGIKA LOGIN SEDERHANA UNTUK TESTING ROLE ---
        if "mentor" in username.lower():
            self.navigate_to('mentor_dashboard')
            self.show_notification("✅ Login Successful", f"Welcome Mentor {username}!")
        else:
            self.navigate_to('dashboard')
            self.show_notification("✅ Login Successful", f"Welcome back, {username}!")
        
        # Update dashboard with user data
        self.dashboard_ui.set_user_name(username)
    
    def handle_register(self):
        """Handle register button click"""
        name = self.register_ui.input_name.text()
        email = self.register_ui.input_email.text()
        username = self.register_ui.input_user.text()
        password = self.register_ui.input_pass.text()
        
        if not all([name, email, username, password]):
            self.show_notification("⚠️ Registration Failed", "Please fill all fields")
            return
        
        self.show_notification("✅ Registration Successful", f"Account created for {username}!")
        self.navigate_to('login')
        
        # Pre-fill login form
        self.login_ui.input_user.setText(username)
    
    def handle_logout(self):
        """Handle logout"""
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
            self.is_logged_in = False
            self.update_login_status()
            self.navigate_to('login')
            self.show_notification("👋 Logged Out", "See you next time!")
    
    def handle_save_activity(self):
        """Handle save activity"""
        data = self.tambah_aktivitas_ui.get_activity_data()
        
        if not data['type'] or not data['duration']:
            self.show_notification("⚠️ Validation Error", "Please fill activity type and duration")
            return
        
        self.show_notification("✅ Activity Saved", f"Activity '{data['type']}' has been saved!")
        self.tambah_aktivitas_ui.clear_form()
        self.navigate_to('aktivitas')
    
    def handle_save_target(self, data):
        """Handle save target"""
        self.show_notification("✅ Target Updated", "Your daily targets have been updated!")
        self.navigate_to('target')
    
    def handle_save_profile(self):
        """Handle save profile"""
        data = self.profile_ui.get_profile_data()
        self.show_notification("✅ Profile Saved", "Your profile has been updated!")
        print(f"Profile data: {data}")
    
    def handle_mentor_selection(self, mentor_ids):
        """Handle mentor selection"""
        self.show_notification("✅ Mentors Selected", f"You have selected {len(mentor_ids)} mentor(s)")
    
    def handle_clear_notifications(self):
        """Handle clear all notifications"""
        reply = QMessageBox.question(
            self,
            "Clear Notifications",
            "Are you sure you want to clear all notifications?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.notifikasi_ui.clear_all_notifications()
            self.show_notification("✅ Cleared", "All notifications have been cleared")
    
    def handle_save_settings(self, settings):
        """Handle save settings"""
        print(f"Settings saved: {settings}")
    
    def handle_reset_settings(self):
        """Handle reset settings"""
        print("Settings reset to default")
    
    def update_login_status(self):
        """Update login status display"""
        if self.is_logged_in:
            self.status_action.setText(f"Status: Logged In as {self.current_user}")
        else:
            self.status_action.setText("Status: Not Logged In")
    
    def show_notification(self, title, message):
        """Show notification message"""
        msg = QMessageBox(self)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QMessageBox QLabel {
                color: #212121;
                font-size: 12pt;
            }
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
        """)
        msg.exec()
        print(f"📢 {title}: {message}")
    
    def show_about(self):
        """Show about testing dialog"""
        about_text = """
        <h2>🧪 Healthy Buddy Testing Suite</h2>
        <p><b>Version:</b> 1.0.0</p>
        <p><b>Mode:</b> Integrated Testing</p>
        
        <h3>🎯 Features:</h3>
        <ul>
            <li>Full UI integration</li>
            <li>Working navigation between pages</li>
            <li>Interactive buttons and forms</li>
            <li>Login/Logout system</li>
            <li>Data flow between UIs</li>
        </ul>
        
        <h3>⌨️ Keyboard Shortcuts:</h3>
        <ul>
            <li><b>Ctrl+L</b> - Quick Login</li>
            <li><b>Ctrl+Q</b> - Logout</li>
            <li><b>Ctrl+1-9,0</b> - Navigate to UIs</li>
        </ul>
        
        <p style="margin-top: 20px;"><i>Use the menu bar for quick navigation during testing.</i></p>
        """
        
        msg = QMessageBox(self)
        msg.setWindowTitle("About Testing Suite")
        msg.setText(about_text)
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()


def main():
    """Main function untuk menjalankan Integrated UI Testing Suite"""
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle("Fusion")
    
    # Create and show main window
    window = IntegratedUITester()
    window.show()
    
    print("=" * 70)
    print("🧪 INTEGRATED UI TESTING SUITE - HEALTHY BUDDY")
    print("=" * 70)
    print("✅ Application started successfully")
    print("🔗 All UIs are fully integrated")
    print("")
    print("💡 Quick Commands:")
    print("   • Press Ctrl+L for Quick Login")
    print("   • Use Menu Bar for navigation")
    print("   • All buttons and forms are interactive")
    print("   • Sidebar navigation works in all pages")
    print("=" * 70)
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()