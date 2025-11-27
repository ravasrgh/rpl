"""
Application Manager - Koordinator utama aplikasi Healthy Buddy
Mengelola inisialisasi, navigasi views, dan koordinasi komponen
"""
import sys
import os
from typing import Optional
from config import settings
from database.db_manager import DatabaseManager
from database.init_db import init_database
from utils.session_managers import session_manager
from utils.logger import logger
from PyQt6.QtWidgets import QApplication, QMessageBox, QStackedWidget
from PyQt6.QtCore import QTimer

from config import settings
from database.db_manager import DatabaseManager
from database.init_db import init_database
from utils.session_managers import session_manager
from utils.logger import logger

from controllers.mentor_controller import MentorController
from controllers.bimbingan_controller import BimbinganController
from controllers.progress_controller import ProgressController
from controllers.aktivitas_controller import AktivitasController
from controllers.profile_controller import ProfileController
from controllers.rekomendasi_controller import RekomendasiController
from controllers.target_controller import TargetController
from controllers.progress_controller import ProgressController
from controllers.mentor_controller import MentorController

from views.profile_ui import ProfileUI
from views.rekomendasi_ui import RekomendasiUI
from views.target_ui import TargetUI
from views.edit_target_ui import EditTargetUI 
from views.progress_ui import ProgressUI  
from views.daftar_mentor_ui import DaftarMentorUI

class HealthyBuddyApp:
    """
    Main Application Class
    - Handles initialization of database, UI, controllers
    - Manages view navigation and routing
    - Coordinates session management
    - Handles error logging and user feedback
    """

    def __init__(self):
        self.qt_app: Optional[QApplication] = None
        self.current_view = None
        self.current_controller = None
        self.db_manager: Optional[DatabaseManager] = None
        self.logger = logger
        self.navigation_history = []  # Stack untuk navigasi back
        self.current_route = None  # Track rute saat ini
        # optional refs to refresh views when aktivitas changes
        self._progress_controller_ref = None
        self._progress_view_ref = None
        self._target_controller_ref = None
        self._target_view_ref = None

    # ================================
    # INITIALIZATION
    # ================================
    def initialize(self):
        self.logger.info("=" * 60)
        self.logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
        self.logger.info("=" * 60)

        try:
            # Init DB manager
            self.logger.info("Initializing database manager...")
            self.db_manager = DatabaseManager()

            # Init schema
            self.logger.info("Initializing database schema...")
            if not init_database():
                self.logger.error("Failed to initialize DB schema")
                return False

            # ==============================
            # SEED SAMPLE DATA (SAFE)
            # ==============================
            try:
                # Import lokal biar tidak circular di level modul
                from database.seed_data import seed_all

                if self._is_db_empty():   # gunakan helper di bawah
                    self.logger.info("[SEED] Database empty -> seeding...")
                    seed_all()
                else:
                    self.logger.info("[SEED] Database already has data -> skip")

            except Exception as seed_err:
                self.logger.warning(f"[SEED] Failed or skipped: {seed_err}")

            self.logger.info("[OK] Database Ready")
            return True

        except Exception as e:
            self.logger.error(f"Initialization failed: {e}", exc_info=True)
            return False
        

    def _is_db_empty(self) -> bool:
        """
        DB dianggap kosong kalau tabel users tidak punya entri.
        Aman, ringan, tidak circular import
        """
        conn = self.db_manager.get_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM users")
        count = cur.fetchone()[0]
        return count == 0


    # ================================
    # VIEW MANAGEMENT
    # ================================
    def load_view(self, view, controller=None, route_name=None):
        """
        Load view baru, cleanup view/controller lama,
        simpan history, dan tampilkan UI.
        """
        try:
            # ========== 1. HISTORY NAVIGATION ==========
            if route_name and self.current_route != route_name:
                if self.current_route not in (None, "login"):
                    self.navigation_history.append(self.current_route)
                self.current_route = route_name

            # ========== 2. CLOSE VIEW LAMA ==========
            if self.current_view:
                try:
                    self.current_view.close()
                except Exception:
                    pass

            # ========== 3. CLEANUP CONTROLLER LAMA ==========
            if self.current_controller and hasattr(self.current_controller, "cleanup"):
                try:
                    self.current_controller.cleanup()
                except Exception:
                    pass

            # ========== 4. SET VIEW BARU ==========
            self.current_view = view
            self.current_controller = controller

            # ========== 5. TAMPILKAN UI ==========
            view.show()
            self.logger.info(f"[NAVIGATION] -> {route_name or view.__class__.__name__}")

        except Exception as e:
            self.logger.error(f"Error loading view: {e}", exc_info=True)
            self.show_error("Gagal memuat tampilan.")

    # ================================
    # LOGIN & AUTHENTICATION VIEWS
    # ================================
    def show_login(self):
        """
        Tampilkan halaman login/register
        """
        try:
            self.logger.info("Loading login view...")
            
            from views.login_ui import LoginUI
            from views.register_ui import RegisterUI
            from controllers.auth_controller import AuthControll

            login_view = LoginUI()
            register_view = RegisterUI()
            controller = AuthControll(login_view, register_view)

            # Connect signal untuk sukses login
            controller.login_success.connect(self.on_login_success)
            
            # Load view
            self.load_view(controller.main_window, controller)
            self.logger.info("Login view loaded successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to show login view: {e}", exc_info=True)
            self.show_error("Gagal membuka halaman login")

    def on_login_success(self):
        """
        Callback saat login berhasil
        """
        self.logger.info(f"Login success for user: {session_manager.get_current_user()['username']}")
        self.show_dashboard()

    # ================================
    # DASHBOARD VIEWS
    # ================================
    def show_dashboard(self):
        """
        Tampilkan dashboard sesuai role user
        - Mentor Dashboard untuk mentor
        - User Dashboard untuk regular user
        """
        try:
            # Cek apakah user masih login
            if not session_manager.is_logged_in():
                self.logger.warning("User not logged in, redirecting to login")
                self.show_login()
                return

            user_data = session_manager.get_current_user()
            self.logger.info(f"Loading dashboard for {user_data['role']}: {user_data['username']}")

            # Tentukan dashboard berdasarkan role
            if session_manager.is_mentor():
                from views.mentor_dashboard_ui import MentorDashboardUI
                dashboard = MentorDashboardUI()
                dashboard_name = "Mentor Dashboard"
            else:
                from views.dashboard_ui import DashboardUI
                dashboard = DashboardUI()
                dashboard_name = "User Dashboard"
                
                # Connect dashboard navigation signals ke app methods
                dashboard.navigate_to_profile.connect(self.navigate_to_profile)
                dashboard.navigate_to_aktivitas.connect(self.navigate_to_aktivitas)
                dashboard.navigate_to_progress.connect(self.navigate_to_progress)
                dashboard.navigate_to_target.connect(self.navigate_to_target)
                dashboard.navigate_to_rekomendasi.connect(self.navigate_to_rekomendasi)
                dashboard.navigate_to_notifikasi.connect(self.navigate_to_notifikasi)
                dashboard.navigate_to_settings.connect(self.navigate_to_settings)
                dashboard.sidebar.mentor_clicked.connect(self.navigate_to_mentor)
                dashboard.logout_requested.connect(self.logout)
                # set user name on dashboard
                try:
                    name = user_data.get('nama') or user_data.get('username')
                    dashboard.set_user_name(name)
                except Exception:
                    pass

                # Integrate targets -> populate dashboard cards with real values
                try:
                    tgt_ctrl = TargetController(target_ui=dashboard, edit_target_ui=None, stack=None)
                    ui_list = tgt_ctrl.applyTargetsToUI(user_data['user_id'], None)
                    # ui_list entries have jenis: langkah, waktu_tidur, minum, kalori
                    for entry in ui_list:
                        jenis = entry.get('jenis')
                        cur = entry.get('current', 0) or 0
                        tgt = entry.get('target', 0) or 0
                        if jenis == 'langkah':
                            try:
                                dashboard.update_steps(int(cur), int(tgt))
                            except Exception:
                                pass
                        elif jenis == 'minum':
                            try:
                                # cur is already in liters from target controller, convert to ml for display
                                dashboard.update_water(int(cur * 1000), int(tgt * 1000))
                            except Exception:
                                pass
                        elif jenis == 'waktu_tidur':
                            # cur is already in hours from target controller, no conversion needed
                            try:
                                dashboard.update_sleep(round(cur, 1), round(tgt, 1) if tgt else 0)
                            except Exception:
                                pass
                        elif jenis == 'kalori':
                            try:
                                dashboard.update_calories(int(cur), int(tgt))
                            except Exception:
                                pass
                except Exception:
                    pass

            self.load_view(dashboard, route_name="dashboard")
            self.logger.info(f"{dashboard_name} loaded successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to show dashboard: {e}", exc_info=True)
            self.show_error("Gagal membuka dashboard")

    # ================================
    # NAVIGATION METHODS
    # ================================
    def navigate_to_profile(self):
        """ Navigate ke halaman profil user """
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            user = session_manager.get_current_user()
            if not user:
                return self.show_login()

            user_id = user["user_id"]

            view = ProfileUI()
            controller = ProfileController(view)
            controller.uploadDataUI(user_id)
            view.back_clicked.connect(self.go_back)
            
            def handle_save_profile(data, c=controller, uid=user_id):
                c.simpanDariUI(uid, data)

            view.save_profile.connect(handle_save_profile)
            view.profile_image_changed.connect(lambda path: self.logger.info(f"Profile image changed: {path}"))

            self.load_view(view, controller, route_name="profile")
            self.logger.info("Navigated to profile view")

        except Exception as e:
            self.logger.error(f"Error navigating to profile: {e}", exc_info = True)
            self.show_error("Gagal membuka profil")

    def navigate_to_aktivitas(self):
        """Navigate ke halaman aktivitas (pakai AktivitasController + DB)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()
            
            from views.aktivitas_ui import AktivitasUI
            
            user = session_manager.get_current_user()
            if not user:
                return self.show_login()
            
            user_id = user["user_id"]
            view = AktivitasUI()
            controller = AktivitasController(view, user_id=user_id)
            # listen to activity_saved events to refresh progress/targets
            try:
                controller.activity_saved.connect(self._on_activity_saved)
            except Exception:
                pass
            
            if hasattr(view, "back_clicked"):
                view.back_clicked.connect(self.go_back)
            
            self.load_view(view, controller, route_name="aktivitas")
            self.logger.info("Navigated to aktivitas view (with controller)")
        
        except Exception as e:
            self.logger.error(f"Error navigating to aktivitas: {e}", exc_info=True)
            self.show_error("Gagal membuka aktivitas")

    def navigate_to_progress(self):
        """ Navigate ke halaman progress """
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            user = session_manager.get_current_user()
            if not user:
                return self.show_login()

            user_id = user["user_id"]

            view = ProgressUI()
            controller = ProgressController(view)
            # cache refs so aktivitas events can refresh this view
            self._progress_controller_ref = controller
            self._progress_view_ref = view
            controller.applyProgressToUI(user_id)

            view.back_clicked.connect(self.go_back)
            self.load_view(view, controller, route_name = "progress")
            self.logger.info("Navigated to progress view (with controller)")

        except Exception as e:
            self.logger.error(f"Error navigating to progress: {e}", exc_info=True)
            self.show_error("Gagal membuka progress")

    def navigate_to_target(self):
        """ Navigate ke halaman target """
        try:
            if not session_manager.is_logged_in():
                self.show_login()
                return

            user = session_manager.get_current_user()
            if not user:
                self.show_login()
                return

            user_id = user["user_id"]

            target_view = TargetUI()
            edit_view = EditTargetUI()

            stack = QStackedWidget()
            stack.addWidget(target_view)   
            stack.addWidget(edit_view)     
            stack.setCurrentWidget(target_view)

            controller = TargetController(target_ui = target_view, edit_target_ui = edit_view, stack = stack)
            # cache refs so aktivitas events can refresh targets
            self._target_controller_ref = controller
            self._target_view_ref = target_view
            controller.applyTargetsToUI(user_id, target_view)

            target_view.back_clicked.connect(self.go_back)
            self.load_view(stack, controller, route_name = "target")
            self.logger.info("Navigated to target view ")

        except Exception as e:
            self.logger.error(f"Error navigating to target: {e}", exc_info=True)
            self.show_error("Gagal membuka target")

    def navigate_to_rekomendasi(self):
        """Navigate ke halaman rekomendasi (pakai RekomendasiController)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            user = session_manager.get_current_user()
            if not user:
                return self.show_login()

            user_id = user["user_id"]

            view = RekomendasiUI()
            controller = RekomendasiController(view)
            view.back_clicked.connect(self.go_back)

            controller.applyRekomendasiToUI(user_id)
            view.filter_changed.connect(lambda cat: self.logger.info(f"Filter rekomendasi: {cat}"))

            self.load_view(view, controller, route_name="rekomendasi")
            self.logger.info("Navigated to rekomendasi view (with controller)")

        except Exception as e:
            self.logger.error(f"Error navigating to rekomendasi: {e}", exc_info=True)
            self.show_error("Gagal membuka rekomendasi")

    def navigate_to_notifikasi(self):
        """Navigate ke halaman notifikasi"""
        try:
            if not session_manager.is_logged_in():
                self.show_login()
                return
            
            from views.notifikasi_ui import NotifikasiUI
            notifikasi_view = NotifikasiUI()
            notifikasi_view.back_clicked.connect(self.go_back)
            self.load_view(notifikasi_view, route_name="notifikasi")
            self.logger.info("Navigated to notifikasi view")
            
        except Exception as e:
            self.logger.error(f"Error navigating to notifikasi: {e}", exc_info=True)
            self.show_error("Gagal membuka notifikasi")

    def navigate_to_settings(self):
        """Navigate ke halaman settings"""
        try:
            if not session_manager.is_logged_in():
                self.show_login()
                return
            
            from views.setelan_ui import SetelanUI
            settings_view = SetelanUI()
            settings_view.back_clicked.connect(self.go_back)
            self.load_view(settings_view, route_name="settings")
            self.logger.info("Navigated to settings view")
            
        except Exception as e:
            self.logger.error(f"Error navigating to settings: {e}", exc_info=True)
            self.show_error("Gagal membuka pengaturan")

    def navigate_to_mentor(self):
        """ Navigate ke daftar mentor """
        if not session_manager.is_logged_in():
            return self.show_login()

        user = session_manager.get_current_user()
        if not user:
            return self.show_login()

        user_id = user["user_id"]
        view = DaftarMentorUI()
        controller = MentorController(view, user_id = user_id)

        controller.applyDataToUI()
        self.load_view(view, controller, route_name ="mentor")

    # ================================
    # NAVIGATION - GO BACK
    # ================================
    def go_back(self):
        """
        Kembali ke halaman sebelumnya
        """
        try:
            if self.navigation_history:
                previous_route = self.navigation_history.pop()
                self.logger.info(f"Going back to: {previous_route}")
                
                # Navigate berdasarkan route yang disimpan
                route_map = {
                    'dashboard': self.show_dashboard,
                    'profile': self.navigate_to_profile,
                    'aktivitas': self.navigate_to_aktivitas,
                    'progress': self.navigate_to_progress,
                    'target': self.navigate_to_target,
                    'rekomendasi': self.navigate_to_rekomendasi,
                    'notifikasi': self.navigate_to_notifikasi,
                    'settings': self.navigate_to_settings,
                }
                
                if previous_route in route_map:
                    # Reset route sebelum navigasi untuk hindari duplikat history
                    self.current_route = None
                    route_map[previous_route]()
                else:
                    # Default ke dashboard jika route tidak diketahui
                    self.current_route = None
                    self.show_dashboard()
            else:
                # Jika tidak ada history, kembali ke dashboard
                self.logger.info("No back history, returning to dashboard")
                self.current_route = None
                self.show_dashboard()
                
        except Exception as e:
            self.logger.error(f"Error going back: {e}", exc_info=True)
            self.show_dashboard()

    def _on_activity_saved(self, user_id: int):
        """Called when AktivitasController signals that an activity was saved.
        Refreshes progress and target views if they are open/registered.
        """
        try:
            if hasattr(self, '_progress_controller_ref') and self._progress_controller_ref:
                try:
                    self._progress_controller_ref.applyProgressToUI(user_id)
                except Exception:
                    pass

            if hasattr(self, '_target_controller_ref') and self._target_controller_ref and hasattr(self, '_target_view_ref'):
                try:
                    self._target_controller_ref.applyTargetsToUI(user_id, self._target_view_ref)
                except Exception:
                    pass
        except Exception:
            pass

    # ================================
    # LOGOUT
    # ================================
    def logout(self):
        """
        Logout user dan kembali ke login
        """
        try:
            user_data = session_manager.get_current_user()
            if user_data:
                self.logger.info(f"Logging out user: {user_data['username']}")
            
            # Reset navigation history
            self.navigation_history = []
            self.current_route = None
            
            session_manager.destroy_session()
            self.show_login()
            
        except Exception as e:
            self.logger.error(f"Error during logout: {e}", exc_info=True)
            self.show_error("Gagal logout")

    # ================================
    # ERROR HANDLING & USER FEEDBACK
    # ================================
    def show_error(self, message: str, title: str = "Error"):
        """
        Tampilkan error dialog ke user
        
        Args:
            message: Pesan error
            title: Judul dialog
        """
        try:
            if self.current_view:
                QMessageBox.critical(self.current_view, title, message)
            self.logger.warning(f"Error shown to user: {message}")
        except Exception as e:
            self.logger.error(f"Failed to show error dialog: {e}")

    def show_success(self, message: str, title: str = "Sukses"):
        """
        Tampilkan success dialog ke user
        
        Args:
            message: Pesan sukses
            title: Judul dialog
        """
        try:
            if self.current_view:
                QMessageBox.information(self.current_view, title, message)
            self.logger.info(f"Success shown to user: {message}")
        except Exception as e:
            self.logger.error(f"Failed to show success dialog: {e}")

    def show_warning(self, message: str, title: str = "Peringatan"):
        """
        Tampilkan warning dialog ke user
        
        Args:
            message: Pesan warning
            title: Judul dialog
        """
        try:
            if self.current_view:
                QMessageBox.warning(self.current_view, title, message)
            self.logger.warning(f"Warning shown to user: {message}")
        except Exception as e:
            self.logger.error(f"Failed to show warning dialog: {e}")

    # ================================
    # CLEANUP & SHUTDOWN
    # ================================
    def cleanup(self):
        """
        Cleanup dan shutdown aplikasi dengan baik
        """
        try:
            self.logger.info("=" * 60)
            self.logger.info("Shutting down Healthy Buddy...")
            
            # 1. Close current view
            if self.current_view is not None:
                try:
                    self.current_view.close()
                except:
                    pass
            
            # 2. Cleanup controller
            if self.current_controller is not None:
                try:
                    if hasattr(self.current_controller, 'cleanup'):
                        self.current_controller.cleanup()
                except:
                    pass
            
            # 3. Destroy session
            if session_manager.is_logged_in():
                session_manager.destroy_session()
            
            # 4. Close database
            if self.db_manager is not None:
                try:
                    self.db_manager.close()
                    self.logger.info("[OK] Database connection closed")
                except:
                    pass
            
            self.logger.info("[OK] Healthy Buddy shutdown successfully")
            self.logger.info("=" * 60)
            
        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}", exc_info=True)


# Global application instance
app = HealthyBuddyApp()