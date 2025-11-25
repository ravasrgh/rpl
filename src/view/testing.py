"""
UI Testing Suite untuk Healthy Buddy Application
Versi Integrasi: Menghubungkan Dashboard Mentor Baru, Bimbingan User, dan Alur Seleksi Mentor.
"""

import sys
# PERBAIKAN: Menambahkan QHBoxLayout ke import
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QStackedWidget,
                             QMessageBox, QMenuBar, QHBoxLayout) 
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QKeySequence, QFont

# --- IMPORT UI COMPONENTS ---
try:
    # Shared
    from login_ui import LoginUI
    from register_ui import RegisterUI
    from sidebar_ui import SidebarNavigation
    
    # Pengguna (User) UIs
    from dashboard_ui import DashboardUI
    from aktivitas_ui import AktivitasUI
    from tambah_aktivitas_ui import TambahAktivitasUI
    from progress_ui import ProgressUI
    from target_ui import TargetUI
    from edit_target_ui import EditTargetUI
    from rekomendasi_ui import RekomendasiUI
    from profile_ui import ProfileUI
    from notifikasi_ui import NotifikasiUI
    from setelan_ui import SetelanUI
    
    # Fitur Mentor untuk Pengguna
    from daftar_mentor_ui import DaftarMentorUI
    from bimbingan_user_ui import BimbinganUserUI  
    
    # Mentor (Aktor) UIs
    from mentor_dashboard_ui import MentorDashboardUI 
    from mentor_sidebar_ui import MentorSidebarNavigation
    from pantau_ui import PantauUI
    from anak_didik_ui import AnakDidikUI
    from bimbingan_ui import BimbinganUI 
    from feedback_ui import FeedbackUI

except ImportError as e:
    print(f"❌ Error importing UI modules: {e}")
    # print("Pastikan semua file UI berada dalam folder yang sama.")
    pass


class MultiActorTester(QMainWindow):
    """Main window untuk testing dengan support multi-aktor dan navigasi terintegrasi"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Integrated Testing System")
        self.setGeometry(100, 100, 1280, 850)
        
        # State management
        self.current_user = None
        self.current_role = None  
        self.is_logged_in = False
        self.has_active_mentor = False 
        
        # --- INDEKS HALAMAN (STACKED WIDGET) ---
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
            'mentor_list': 9,      
            'bimbingan_user': 10,  
            'profile': 11,
            'notifikasi': 12,
            'setelan': 13
        }
        
        # Mentor indices mulai dari 100 untuk memisahkan ruang
        self.MENTOR_INDICES = {
            'login': 0,
            'register': 1,
            'dashboard_mentor': 100,
            'pantau': 101,
            'anak_didik': 102,
            'bimbingan_mentor': 103, 
            'feedback': 104,         
            'profile': 105,
            'notifikasi': 106,
            'setelan': 107
        }
        
        # Mapping tombol sidebar ke nama UI
        self.SIDEBAR_MAPPING = {
            # Pengguna
            'dashboard': 'Dashboard',
            'aktivitas': 'Aktivitas',
            'tambah_aktivitas': 'Aktivitas',
            'progress': 'Progress',
            'target': 'Target',
            'edit_target': 'Target',
            'rekomendasi': 'Rekomendasi',
            'mentor_list': 'Mentor',
            'bimbingan_user': 'Mentor', 
            'notifikasi': 'Notifikasi',
            'setelan': 'Pengaturan',
            'profile': 'View Profile', # Mapping profile button
            
            # Mentor
            'dashboard_mentor': 'Dashboard',
            'pantau': 'Pantau Anak Didik',
            'anak_didik': 'Anak Didik',
            'bimbingan_mentor': 'Daftar Bimbingan',
            'feedback': 'Daftar Bimbingan'
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        self.create_menu_bar()
        self.initialize_uis()
        self.statusBar().showMessage("Ready")
        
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
        test_menu = menubar.addMenu("🧪 Simulation")
        
        quick_pengguna = QAction("👤 Login: Pengguna (Belum Punya Mentor)", self)
        quick_pengguna.triggered.connect(lambda: self.quick_login('pengguna', has_mentor=False))
        test_menu.addAction(quick_pengguna)

        quick_mentee = QAction("🎓 Login: Pengguna (Sudah Punya Mentor)", self)
        quick_mentee.triggered.connect(lambda: self.quick_login('pengguna', has_mentor=True))
        test_menu.addAction(quick_mentee)
        
        test_menu.addSeparator()

        quick_mentor = QAction("👨‍🏫 Login: Mentor", self)
        quick_mentor.triggered.connect(lambda: self.quick_login('mentor'))
        test_menu.addAction(quick_mentor)
        
        test_menu.addSeparator()
        
        logout_action = QAction("🚪 Logout", self)
        logout_action.setShortcut(QKeySequence("Ctrl+Q"))
        logout_action.triggered.connect(self.handle_logout)
        test_menu.addAction(logout_action)

        # === BAGIAN YANG HILANG SEBELUMNYA (TAMBAHKAN INI) ===
        # Status Menu
        status_menu = menubar.addMenu("📊 Status")
        self.status_action = QAction("Status: Not Logged In", self)
        self.status_action.setEnabled(False)
        status_menu.addAction(self.status_action)
        
    def initialize_uis(self):
        try:
            # --- COMMON ---
            self.login_ui = LoginUI()
            self.login_ui.btn_login.clicked.connect(self.handle_login_manual)
            self.login_ui.switch_to_register.connect(lambda: self.navigate_to('register'))
            self.stacked_widget.addWidget(self.login_ui) # Index 0
            
            self.register_ui = RegisterUI()
            self.register_ui.switch_to_login.connect(lambda: self.navigate_to('login'))
            self.stacked_widget.addWidget(self.register_ui) # Index 1
            
            # --- PENGGUNA ---
            self.init_pengguna_uis()
            
            # --- MENTOR ---
            self.init_mentor_uis()
            
            self.navigate_to('login')
            
        except Exception as e:
            print(f"Error initializing UIs: {e}")
            import traceback
            traceback.print_exc()

    # ================= PENGGUNA UI SETUP =================
    def init_pengguna_uis(self):
        # Dashboard (2)
        self.dashboard_ui = DashboardUI()
        
        # --- PERBAIKAN: Set Data Dummy untuk Dashboard ---
        self.dashboard_ui.set_user_name("Fayyaz Akmal")
        self.dashboard_ui.update_steps(6500, 10000)
        self.dashboard_ui.update_water(1500, 2500)
        self.dashboard_ui.update_sleep(7.5, 8)
        self.dashboard_ui.update_calories(450, 600)
        # -------------------------------------------------
        
        self.add_user_page(self.dashboard_ui, 'dashboard')
        
        # Aktivitas (3)
        self.aktivitas_ui = AktivitasUI()
        self.aktivitas_ui.btn_tambah.clicked.connect(lambda: self.navigate_to('tambah_aktivitas'))
        self.add_user_page(self.aktivitas_ui, 'aktivitas')
        self.setup_aktivitas_data() # Load dummy data aktivitas
        
        # Tambah Aktivitas (4)
        self.tambah_aktivitas_ui = TambahAktivitasUI()
        self.tambah_aktivitas_ui.back_clicked.connect(lambda: self.navigate_to('aktivitas'))
        self.add_user_page(self.tambah_aktivitas_ui, 'tambah_aktivitas')
        
        # Progress (5)
        self.add_user_page(ProgressUI(), 'progress')
        
        # Target (6)
        self.target_ui = TargetUI()
        self.target_ui.edit_clicked.connect(lambda: self.navigate_to('edit_target'))
        self.add_user_page(self.target_ui, 'target')
        
        # Edit Target (7)
        self.edit_target_ui = EditTargetUI()
        self.edit_target_ui.save_clicked.connect(self.handle_save_target)
        self.edit_target_ui.back_clicked.connect(lambda: self.navigate_to('target'))
        self.add_user_page(self.edit_target_ui, 'edit_target')
        
        # Rekomendasi (8)
        self.add_user_page(RekomendasiUI(), 'rekomendasi')
        
        # Mentor List (9) - Jika belum punya mentor
        self.daftar_mentor_ui = DaftarMentorUI()
        self.daftar_mentor_ui.mentor_selected.connect(self.handle_user_select_mentor)
        self.add_user_page(self.daftar_mentor_ui, 'mentor_list')
        
        # Bimbingan User (10) - Jika sudah punya mentor
        self.bimbingan_user_ui = BimbinganUserUI()
        self.bimbingan_user_ui.back_clicked.connect(lambda: self.navigate_to('dashboard'))
        self.add_user_page(self.bimbingan_user_ui, 'bimbingan_user')
        
        # Profile (11)
        self.profile_ui = ProfileUI()
        self.profile_ui.btn_save.clicked.connect(self.handle_save_profile)
        self.setup_profile_data()
        self.add_user_page(self.profile_ui, 'profile')
        
        # Notifikasi (12)
        self.notifikasi_ui = NotifikasiUI()
        self.notifikasi_ui.mark_all_read.connect(self.handle_clear_notifications)
        self.add_user_page(self.notifikasi_ui, 'notifikasi')
        
        # Setelan (13)
        setelan_ui = SetelanUI()
        setelan_ui.save_settings.connect(self.handle_save_settings)
        setelan_ui.reset_settings.connect(self.handle_reset_settings)
        self.add_user_page(setelan_ui, 'setelan')

    # ================= MENTOR UI SETUP =================
    def init_mentor_uis(self):
        # Padding sampai index 100
        while self.stacked_widget.count() < 100:
            self.stacked_widget.addWidget(QWidget())
            
        # Dashboard Mentor (100)
        self.mentor_dash = MentorDashboardUI()
        self.mentor_dash.set_mentor_name("Fayyaz")
        self.add_mentor_page(self.mentor_dash, 'dashboard_mentor')
        
        # Pantau (101)
        self.pantau_ui = PantauUI()
        self.pantau_ui.anak_didik_selected.connect(self.handle_pantau_selection)
        self.add_mentor_page(self.pantau_ui, 'pantau')
        
        # Anak Didik (102)
        self.anak_didik_ui = AnakDidikUI()
        self.anak_didik_ui.save_clicked.connect(self.handle_anak_didik_save)
        self.add_mentor_page(self.anak_didik_ui, 'anak_didik')
        
        # Bimbingan Mentor (103)
        self.bimbingan_mentor_ui = BimbinganUI()
        self.bimbingan_mentor_ui.open_feedback_page.connect(self.handle_mentor_open_feedback)
        self.add_mentor_page(self.bimbingan_mentor_ui, 'bimbingan_mentor')
        
        # Feedback (104)
        self.feedback_ui = FeedbackUI()
        self.feedback_ui.back_clicked.connect(lambda: self.navigate_to('bimbingan_mentor'))
        self.feedback_ui.submit_clicked.connect(self.handle_mentor_submit_feedback)
        self.add_mentor_page(self.feedback_ui, 'feedback')
        
        # Profile Mentor (105)
        self.mentor_profile = ProfileUI()
        self.mentor_profile.btn_save.clicked.connect(self.handle_save_profile)
        self.setup_mentor_profile_data(self.mentor_profile)
        self.add_mentor_page(self.mentor_profile, 'profile')
        
        # Notifikasi (106)
        notifikasi_mentor = NotifikasiUI()
        notifikasi_mentor.mark_all_read.connect(self.handle_clear_notifications)
        self.add_mentor_page(notifikasi_mentor, 'notifikasi')
        
        # Setelan (107)
        setelan_mentor = SetelanUI()
        setelan_mentor.save_settings.connect(self.handle_save_settings)
        setelan_mentor.reset_settings.connect(self.handle_reset_settings)
        self.add_mentor_page(setelan_mentor, 'setelan')

    # ================= HELPERS =================
    def add_user_page(self, widget, name):
        wrapper = self.create_ui_with_sidebar(widget, 'pengguna')
        self.stacked_widget.addWidget(wrapper)
        
    def add_mentor_page(self, widget, name):
        wrapper = self.create_ui_with_sidebar(widget, 'mentor')
        self.stacked_widget.addWidget(wrapper)

    def create_ui_with_sidebar(self, content, role):
        # PERBAIKAN UTAMA DI SINI: QHBoxLayout sudah diimport
        wrapper = QWidget()
        wrapper.setStyleSheet("background-color: #F8F9FA;")
        
        layout = QHBoxLayout(wrapper) # Ini yang sebelumnya error
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(0)
        
        if role == 'mentor':
            sidebar = MentorSidebarNavigation()
            # Koneksi sinyal sidebar mentor
            sidebar.dashboard_clicked.connect(lambda: self.navigate_to('dashboard_mentor'))
            sidebar.pantau_clicked.connect(lambda: self.navigate_to('pantau'))
            sidebar.anak_didik_clicked.connect(lambda: self.navigate_to('anak_didik'))
            sidebar.bimbingan_clicked.connect(lambda: self.navigate_to('bimbingan_mentor'))
            sidebar.profile_clicked.connect(lambda: self.navigate_to('profile'))
            sidebar.notification_clicked.connect(lambda: self.navigate_to('notifikasi'))
            sidebar.settings_clicked.connect(lambda: self.navigate_to('setelan'))
            sidebar.logout_clicked.connect(self.handle_logout)
        else:
            sidebar = SidebarNavigation()
            # Koneksi sinyal sidebar pengguna
            sidebar.dashboard_clicked.connect(lambda: self.navigate_to('dashboard'))
            sidebar.aktivitas_clicked.connect(lambda: self.navigate_to('aktivitas'))
            sidebar.progress_clicked.connect(lambda: self.navigate_to('progress'))
            sidebar.target_clicked.connect(lambda: self.navigate_to('target'))
            sidebar.rekomendasi_clicked.connect(lambda: self.navigate_to('rekomendasi'))
            
            # LOGIKA PENTING: Tombol 'Mentor' berbeda tergantung state
            sidebar.mentor_clicked.connect(self.handle_user_mentor_click)
            
            sidebar.profile_clicked.connect(lambda: self.navigate_to('profile'))
            sidebar.notification_clicked.connect(lambda: self.navigate_to('notifikasi'))
            sidebar.settings_clicked.connect(lambda: self.navigate_to('setelan'))
            sidebar.logout_clicked.connect(self.handle_logout)
            
        layout.addWidget(sidebar)
        layout.addWidget(content)
        
        # Simpan referensi untuk highlight
        wrapper.sidebar = sidebar
        return wrapper

    # ================= DATA SETUP HELPERS =================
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

    # ================= NAVIGATION LOGIC =================
    def navigate_to(self, ui_name):
        if not self.is_logged_in and ui_name not in ['login', 'register']:
            return

        indices = self.MENTOR_INDICES if self.current_role == 'mentor' else self.PENGGUNA_INDICES
        
        if ui_name in indices:
            self.stacked_widget.setCurrentIndex(indices[ui_name])
            
            # Highlight Logic
            current_widget = self.stacked_widget.currentWidget()
            if hasattr(current_widget, 'sidebar'):
                btn_name = self.SIDEBAR_MAPPING.get(ui_name)
                if btn_name:
                    current_widget.sidebar.set_active_menu(btn_name)
                else:
                    current_widget.sidebar.set_active_menu("")

    def handle_user_mentor_click(self):
        """Menentukan halaman mentor mana yang dibuka oleh user"""
        if self.has_active_mentor:
            self.navigate_to('bimbingan_user')
        else:
            self.navigate_to('mentor_list')

    # ================= BUSINESS LOGIC HANDLERS =================
    
    # --- USER HANDLERS ---
    def handle_user_select_mentor(self, mentor_ids):
        """Simulasi user memilih mentor dari daftar"""
        QMessageBox.information(self, "Permintaan Terkirim", 
                              "Permintaan bimbingan telah dikirim ke Mentor. \nMenunggu persetujuan...")
        # Simulasi langsung diterima untuk testing
        self.has_active_mentor = True 
        self.navigate_to('bimbingan_user')

    def handle_save_target(self, data):
        QMessageBox.information(self, "Sukses", "Target berhasil disimpan!")
        self.navigate_to('target')

    def handle_save_profile(self):
        QMessageBox.information(self, "Sukses", "Profil berhasil diperbarui!")

    def handle_clear_notifications(self):
        QMessageBox.information(self, "Sukses", "Semua notifikasi dihapus.")

    def handle_save_settings(self, settings):
        QMessageBox.information(self, "Sukses", "Pengaturan disimpan.")

    def handle_reset_settings(self):
        QMessageBox.information(self, "Info", "Pengaturan dikembalikan ke default.")

    # --- MENTOR HANDLERS ---
    def handle_mentor_open_feedback(self, student_data):
        """Buka form feedback dengan data siswa"""
        self.feedback_ui.set_student_data(student_data)
        self.navigate_to('feedback')

    def handle_mentor_submit_feedback(self, data):
        QMessageBox.information(self, "Terkirim", f"Feedback untuk {data['student_name']} berhasil dikirim!")
        self.navigate_to('bimbingan_mentor')

    def handle_pantau_selection(self, nama):
        pass # Logic monitoring realtime

    def handle_mentor_selection(self, ids):
        pass 

    def handle_anak_didik_save(self, data):
        QMessageBox.information(self, "Sukses", f"{len(data)} perubahan disimpan.")

    # --- AUTH HANDLERS ---
    def quick_login(self, role, has_mentor=False):
        self.current_role = role
        self.is_logged_in = True
        
        if role == 'pengguna':
            self.current_user = "User Test"
            self.has_active_mentor = has_mentor
            self.navigate_to('dashboard')
        else:
            self.current_user = "Mentor Test"
            self.navigate_to('dashboard_mentor')
            
        self.update_login_status()
            
    def handle_login_manual(self):
        # Logika dummy login
        user = self.login_ui.input_user.text()
        if "mentor" in user.lower():
            self.quick_login('mentor')
        else:
            self.quick_login('pengguna')

    def handle_register(self):
        QMessageBox.information(self, "Sukses", "Registrasi Berhasil!")
        self.navigate_to('login')

    def handle_logout(self):
        self.is_logged_in = False
        self.current_role = None
        self.navigate_to('login')
        self.update_login_status()

    def update_login_status(self):
        if self.is_logged_in:
            self.status_action.setText(f"Logged in as: {self.current_user}")
        else:
            self.status_action.setText("Not Logged In")

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    # Set Font Global Aplikasi agar konsisten
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = MultiActorTester()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()