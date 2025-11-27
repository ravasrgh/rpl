"""
Application Manager - Koordinator utama aplikasi Healthy Buddy
Mengelola inisialisasi, navigasi views, dan koordinasi komponen
"""
import sys
import os
from typing import Optional

from PyQt6.QtWidgets import (
    QApplication,
    QMessageBox,
    QStackedWidget,
    QWidget,
    QVBoxLayout,
    QHBoxLayout
)
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QPalette, QColor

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

from views.profile_ui import ProfileUI
from views.rekomendasi_ui import RekomendasiUI
from views.target_ui import TargetUI
from views.edit_target_ui import EditTargetUI
from views.progress_ui import ProgressUI
from views.daftar_mentor_ui import DaftarMentorUI
from views.pantau_ui import PantauUI   # <<< PANTAU UI DIPAKAI DI SINI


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

        # navigation
        self.navigation_history = []      # Stack untuk navigasi back
        self.current_route = None         # Track rute saat ini

        # dashboard shell (user)
        self.dashboard_shell = None       # instance DashboardUI (punya sidebar)
        self.dashboard_page = None        # widget halaman dashboard asli
        self.dashboard_current_widget = None  # widget yang lagi tampil di content area

        # dashboard shell (mentor)
        self.mentor_shell = None          # wrapper [sidebar + mentor content]
        self.mentor_sidebar = None        # instance MentorSidebarNavigation
        self.mentor_dashboard = None      # instance MentorDashboardUI (halaman utama mentor)
        self.mentor_stack: Optional[QStackedWidget] = None  # content area mentor (kanan)

        # refs untuk auto refresh setelah aktivitas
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
                from database.seed_data import seed_all

                if self._is_db_empty():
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
        """DB dianggap kosong kalau tabel users tidak punya entri."""
        conn = self.db_manager.get_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM users")
        count = cur.fetchone()[0]
        return count == 0

    # ================================
    # HELPER: DASHBOARD SHELL (USER)
    # ================================
    def _ensure_dashboard_shell(self):
        """
        Pastikan kita punya 1 instance DashboardUI sebagai shell utama
        (yang punya sidebar). Kalau belum ada, bikin dan wiring semua sinyal.
        """
        if self.dashboard_shell is not None:
            return

        from views.dashboard_ui import DashboardUI

        dashboard = DashboardUI()
        self.dashboard_shell = dashboard

        # ===============================
        # KONEKSI TOMBOL DASHBOARD / BERANDA (USER)
        # ===============================
        try:
            # kalau DashboardUI punya sinyal langsung
            if hasattr(dashboard, "navigate_to_dashboard"):
                dashboard.navigate_to_dashboard.connect(self.show_dashboard)
            elif hasattr(dashboard, "navigate_to_home"):
                dashboard.navigate_to_home.connect(self.show_dashboard)

            # kalau sinyalnya ada di sidebar (paling umum)
            if hasattr(dashboard, "sidebar"):
                if hasattr(dashboard.sidebar, "dashboard_clicked"):
                    dashboard.sidebar.dashboard_clicked.connect(self.show_dashboard)
                elif hasattr(dashboard.sidebar, "home_clicked"):
                    dashboard.sidebar.home_clicked.connect(self.show_dashboard)
        except Exception as e:
            self.logger.warning(f"Gagal menghubungkan tombol dashboard user: {e}")

        # Connect sidebar ke method navigasi lain
        dashboard.navigate_to_profile.connect(self.navigate_to_profile)
        dashboard.navigate_to_aktivitas.connect(self.navigate_to_aktivitas)
        dashboard.navigate_to_progress.connect(self.navigate_to_progress)
        dashboard.navigate_to_target.connect(self.navigate_to_target)
        dashboard.navigate_to_rekomendasi.connect(self.navigate_to_rekomendasi)
        dashboard.navigate_to_notifikasi.connect(self.navigate_to_notifikasi)
        dashboard.navigate_to_settings.connect(self.navigate_to_settings)

        # tombol "Mentor" di sidebar user
        dashboard.sidebar.mentor_clicked.connect(self.navigate_to_mentor)
        dashboard.logout_requested.connect(self.logout)

        # Set user name on dashboard (kalau ada)
        user_data = session_manager.get_current_user()
        if user_data and hasattr(dashboard, "set_user_name"):
            try:
                name = user_data.get("nama") or user_data.get("username")
                dashboard.set_user_name(name)
            except Exception:
                pass

        self._wrap_dashboard_content()

    def _wrap_dashboard_content(self):
        """
        Ambil semua isi content_layout Dashboard (judul, banner, kartu2, dll)
        dan masukkan ke dalam satu QWidget (dashboard_page) supaya
        mudah diganti-ganti sama halaman lain.
        """
        if not self.dashboard_shell or self.dashboard_page is not None:
            return

        layout = self.dashboard_shell.content_layout
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.setSpacing(layout.spacing())

        while layout.count():
            item = layout.takeAt(0)
            w = item.widget()
            sublayout = item.layout()
            if w is not None:
                w.setParent(page)
                page_layout.addWidget(w)
            elif sublayout is not None:
                page_layout.addLayout(sublayout)

        layout.addWidget(page)
        self.dashboard_page = page
        self.dashboard_current_widget = page

    def _show_in_dashboard(self, widget: QWidget):
        """
        Ganti isi bagian kanan (content_layout) dengan widget yang diberikan,
        sidebar tetap.
        """
        if not self.dashboard_shell:
            return

        self._wrap_dashboard_content()
        layout = self.dashboard_shell.content_layout

        if self.dashboard_current_widget is not None:
            layout.removeWidget(self.dashboard_current_widget)
            self.dashboard_current_widget.setParent(None)

        layout.addWidget(widget)
        widget.show()
        self.dashboard_current_widget = widget

    def _set_sidebar_active(self, menu_name: str):
        """Set menu aktif di sidebar tanpa menyentuh kode UI."""
        if self.dashboard_shell and hasattr(self.dashboard_shell, "sidebar"):
            try:
                self.dashboard_shell.sidebar.set_active_menu(menu_name)
            except Exception as e:
                self.logger.warning(f"Gagal set active menu sidebar: {e}")

    # ================================
    # HELPER: DASHBOARD SHELL (MENTOR)
    # ================================
    def _ensure_mentor_shell(self):
        """
        Bungkus MentorDashboardUI dengan MentorSidebarNavigation
        dan sediakan stack di sisi kanan untuk halaman mentor (bimbingan, anak didik, pantau).
        Dibikin full white theme (bukan dark) supaya match BimbinganUI / AnakDidikUI / PantauUI.
        """
        if self.mentor_shell is not None:
            return

        from views.mentor_dashboard_ui import MentorDashboardUI
        from views.mentor_sidebar_ui import MentorSidebarNavigation

        container = QWidget()
        container.setObjectName("MentorShellRoot")

        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        sidebar = MentorSidebarNavigation()
        sidebar.setObjectName("MentorSidebarRoot")

        dashboard = MentorDashboardUI()

        # Stack untuk area konten mentor di kanan
        mentor_stack = QStackedWidget()
        mentor_stack.addWidget(dashboard)

        layout.addWidget(sidebar)
        layout.addWidget(mentor_stack, 1)

        self.mentor_shell = container
        self.mentor_sidebar = sidebar
        self.mentor_dashboard = dashboard
        self.mentor_stack = mentor_stack

        sidebar.setStyleSheet("")
        dashboard.setStyleSheet("")
        mentor_stack.setStyleSheet("")
        container.setStyleSheet("")

        container.setStyleSheet("""
            QWidget#MentorShellRoot,
            QWidget#MentorShellRoot QWidget {
                background-color: #FFFFFF;
                color: #263238;
            }
        """)

        for w in (container, mentor_stack, dashboard, sidebar):
            pal = w.palette()
            pal.setColor(QPalette.ColorRole.Window, QColor("#FFFFFF"))
            w.setPalette(pal)
            w.setAutoFillBackground(True)

        try:
            if hasattr(sidebar, "dashboard_clicked"):
                sidebar.dashboard_clicked.connect(self.show_dashboard)
            elif hasattr(sidebar, "home_clicked"):
                sidebar.home_clicked.connect(self.show_dashboard)
        except Exception as e:
            self.logger.warning(f"Gagal menghubungkan tombol dashboard mentor: {e}")

        sidebar.logout_clicked.connect(self.logout)
        sidebar.bimbingan_clicked.connect(self.show_mentor_bimbingan)
        sidebar.anak_didik_clicked.connect(self.show_mentor_anak_didik)
        if hasattr(sidebar, "pantau_clicked"):
            sidebar.pantau_clicked.connect(self.show_mentor_pantau)

    def _show_in_mentor_shell(self, widget: QWidget):
        """
        Ganti isi panel kanan mentor (di dalam self.mentor_stack) dengan widget yang diberikan.
        Sidebar tetap.
        """
        if not self.mentor_shell or not self.mentor_stack:
            return

        if self.mentor_stack.indexOf(widget) == -1:
            self.mentor_stack.addWidget(widget)

        self.mentor_stack.setCurrentWidget(widget)
        widget.show()

    # ================================
    # HELPER: UPDATE DASHBOARD USER
    # ================================
    def _update_dashboard_cards(self):
        """Update dashboard cards dengan data target dari database"""
        if not self.dashboard_shell:
            return

        user_data = session_manager.get_current_user()
        if not user_data:
            return

        try:
            user_id = user_data["user_id"]
            tgt_ctrl = TargetController(
                target_ui=self.dashboard_shell, edit_target_ui=None, stack=None
            )
            ui_list = tgt_ctrl.applyTargetsToUI(user_id, None)

            for entry in ui_list:
                jenis = entry.get("jenis")
                cur = entry.get("current", 0) or 0
                tgt = entry.get("target", 0) or 0

                if jenis == "langkah":
                    try:
                        self.dashboard_shell.update_steps(int(cur), int(tgt))
                    except Exception:
                        pass
                elif jenis == "minum":
                    try:
                        self.dashboard_shell.update_water(
                            int(cur * 1000), int(tgt * 1000)
                        )
                    except Exception:
                        pass
                elif jenis == "waktu_tidur":
                    try:
                        self.dashboard_shell.update_sleep(
                            round(cur, 1), round(tgt, 1) if tgt else 0
                        )
                    except Exception:
                        pass
                elif jenis == "kalori":
                    try:
                        self.dashboard_shell.update_calories(int(cur), int(tgt))
                    except Exception:
                        pass
        except Exception as e:
            self.logger.error(f"Error updating dashboard cards: {e}")

    # ================================
    # VIEW MANAGEMENT
    # ================================
    def load_view(self, view, controller=None, route_name=None):
        """
        Load view baru, cleanup view/controller lama, simpan history, dan tampilkan UI.
        NOTE: kalau view-nya sama (misal dashboard shell), jangan di-close supaya
        window nggak kedip.
        """
        try:
            # 1. HISTORY NAVIGATION
            if route_name and self.current_route != route_name:
                if self.current_route not in (None, "login"):
                    self.navigation_history.append(self.current_route)
                self.current_route = route_name

            # 2. CLOSE VIEW LAMA (kalau beda instance)
            if self.current_view and self.current_view is not view:
                try:
                    self.current_view.close()
                except Exception:
                    pass

            # 3. CLEANUP CONTROLLER LAMA
            if self.current_controller and hasattr(
                self.current_controller, "cleanup"
            ):
                try:
                    self.current_controller.cleanup()
                except Exception:
                    pass

            # 4. SET VIEW BARU
            self.current_view = view
            self.current_controller = controller

            # 5. TAMPILKAN UI
            view.show()
            self.logger.info(
                f"[NAVIGATION] -> {route_name or view.__class__.__name__}"
            )

        except Exception as e:
            self.logger.error(f"Error loading view: {e}", exc_info=True)
            self.show_error("Gagal memuat tampilan.")

    # ================================
    # LOGIN & AUTHENTICATION VIEWS
    # ================================
    def show_login(self):
        """Tampilkan halaman login/register"""
        try:
            self.logger.info("Loading login view...")

            from views.login_ui import LoginUI
            from views.register_ui import RegisterUI
            from controllers.auth_controller import AuthControll

            login_view = LoginUI()
            register_view = RegisterUI()
            controller = AuthControll(login_view, register_view)

            controller.login_success.connect(self.on_login_success)

            self.load_view(controller.main_window, controller, route_name="login")
            self.logger.info("Login view loaded successfully")

        except Exception as e:
            self.logger.error(f"Failed to show login view: {e}", exc_info=True)
            self.show_error("Gagal membuka halaman login")

    def on_login_success(self):
        """Callback saat login berhasil"""
        self.logger.info(
            f"Login success for user: {session_manager.get_current_user()['username']}"
        )
        self.show_dashboard()

    # ================================
    # HELPER: SIDEBAR HIGHLIGHT
    # ================================

    def _update_sidebar(self, active_page: str | None):
        """
        Update highlight sidebar berdasarkan nama route.
        active_page: 'dashboard', 'aktivitas', 'progress', 'target',
                    'rekomendasi', 'mentor', 'settings', 'notifikasi', atau None
        """
        if not self.dashboard_shell or not hasattr(self.dashboard_shell, 'sidebar'):
            return

        sidebar = self.dashboard_shell.sidebar

        # Mapping nama route -> label menu di sidebar
        route_to_label = {
            "dashboard": "Dashboard",
            "aktivitas": "Aktivitas",
            "progress": "Progress",
            "target": "Target",
            "rekomendasi": "Rekomendasi",
            "mentor": "Mentor",
            "settings": "Pengaturan",
            "notifikasi": "Notifikasi",
        }

        label = route_to_label.get(active_page)
        try:
            if label:
                sidebar.set_active_menu(label)
            # kalau None, biarkan highlight terakhir (misal saat buka Profile)
        except AttributeError:
            # jaga-jaga kalau SidebarNavigation belum punya set_active_menu
            pass

    # ================================
    # DASHBOARD VIEWS
    # ================================
    def show_dashboard(self):
        """
        Tampilkan dashboard sesuai role user
        - Mentor Dashboard untuk mentor
        - User Dashboard (dengan sidebar shell) untuk regular user
        """
        try:
            if not session_manager.is_logged_in():
                self.logger.warning("User not logged in, redirecting to login")
                self.show_login()
                return

            user_data = session_manager.get_current_user()
            role = str(user_data.get("role", "")).lower()
            self.logger.info(
                f"Loading dashboard for {user_data['role']}: {user_data['username']}"
            )

            # ========== DASHBOARD MENTOR ==========
            if session_manager.is_mentor():
                self._ensure_mentor_shell()
                dashboard_name = "Mentor Dashboard"
                self.load_view(self.mentor_shell, route_name="dashboard_mentor")
                self.logger.info(f"{dashboard_name} loaded successfully")
                return

            # ========== DASHBOARD USER ==========
            self._ensure_dashboard_shell()
            dashboard = self.dashboard_shell
            dashboard_name = "User Dashboard"

            # Update dashboard cards dengan data real
            self._update_dashboard_cards()

            # tampilkan halaman dashboard asli di content area
            if self.dashboard_page is not None:
                self._show_in_dashboard(self.dashboard_page)

            self.load_view(dashboard, route_name="dashboard")
            self.logger.info(f"{dashboard_name} loaded successfully")

        except Exception as e:
            self.logger.error(f"Failed to show dashboard: {e}", exc_info=True)
            self.show_error("Gagal membuka dashboard")

    # ================================
    # NAVIGATION METHODS (USER)
    # ================================
    def navigate_to_profile(self):
        """Navigate ke halaman profil user (dalam shell sidebar)."""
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

            view.back_clicked.connect(self.show_dashboard)

            def handle_save_profile(data, c=controller, uid=user_id):
                c.simpanDariUI(uid, data)

            if hasattr(view, "save_profile"):
                view.save_profile.connect(handle_save_profile)
            if hasattr(view, "profile_image_changed"):
                view.profile_image_changed.connect(
                    lambda path: self.logger.info(f"Profile image changed: {path}")
                )

            if self.dashboard_shell:
                self._show_in_dashboard(view)
                self.load_view(self.dashboard_shell, controller, route_name="profile")
            else:
                self.load_view(view, controller, route_name="profile")

            self.logger.info("Navigated to profile view")

        except Exception as e:
            self.logger.error(f"Error navigating to profile: {e}", exc_info=True)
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

            # activity_saved -> refresh progress & target
            try:
                controller.activity_saved.connect(self._on_activity_saved)
            except Exception:
                pass

            if hasattr(view, "back_clicked"):
                view.back_clicked.connect(self.show_dashboard)

            if self.dashboard_shell:
                self._show_in_dashboard(view)
                self._update_sidebar("aktivitas")
                self.load_view(self.dashboard_shell, controller, route_name="aktivitas")
            else:
                self.load_view(view, controller, route_name="aktivitas")

            self.logger.info("Navigated to aktivitas view (with controller)")

        except Exception as e:
            self.logger.error(f"Error navigating to aktivitas: {e}", exc_info=True)
            self.show_error("Gagal membuka aktivitas")

    def navigate_to_progress(self):
        """Navigate ke halaman progress (dalam shell)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            user = session_manager.get_current_user()
            if not user:
                return self.show_login()

            user_id = user["user_id"]

            view = ProgressUI()
            controller = ProgressController(view)

            # cache refs supaya bisa di-refresh saat aktivitas disimpan
            self._progress_controller_ref = controller
            self._progress_view_ref = view
            controller.applyProgressToUI(user_id)

            view.back_clicked.connect(self.show_dashboard)

            if self.dashboard_shell:
                self._show_in_dashboard(view)
                self._update_sidebar("progress")
                self.load_view(self.dashboard_shell, controller, route_name="progress")
            else:
                self.load_view(view, controller, route_name="progress")

            self.logger.info("Navigated to progress view (with controller)")

        except Exception as e:
            self.logger.error(f"Error navigating to progress: {e}", exc_info=True)
            self.show_error("Gagal membuka progress")

    def navigate_to_target(self):
        """Navigate ke halaman target (stack Target + Edit) di dalam shell."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            user = session_manager.get_current_user()
            if not user:
                return self.show_login()

            user_id = user["user_id"]

            target_view = TargetUI()
            edit_view = EditTargetUI()

            stack = QStackedWidget()
            stack.addWidget(target_view)
            stack.addWidget(edit_view)
            stack.setCurrentWidget(target_view)

            controller = TargetController(
                target_ui=target_view, edit_target_ui=edit_view, stack=stack
            )

            # cache refs supaya bisa di-refresh dari aktivitas
            self._target_controller_ref = controller
            self._target_view_ref = target_view

            controller.applyTargetsToUI(user_id, target_view)
            if hasattr(target_view, "back_clicked"):
                target_view.back_clicked.connect(self.show_dashboard)

            if self.dashboard_shell:
                self._show_in_dashboard(stack)
                self.load_view(self.dashboard_shell, controller, route_name="target")
            else:
                self.load_view(stack, controller, route_name="target")

            self.logger.info("Navigated to target view")

        except Exception as e:
            self.logger.error(f"Error navigating to target: {e}", exc_info=True)
            self.show_error("Gagal membuka target")

    def navigate_to_rekomendasi(self):
        """Navigate ke halaman rekomendasi (pakai shell)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            user = session_manager.get_current_user()
            if not user:
                return self.show_login()

            user_id = user["user_id"]

            view = RekomendasiUI()
            controller = RekomendasiController(view)

            if hasattr(view, "back_clicked"):
                view.back_clicked.connect(self.show_dashboard)
            controller.applyRekomendasiToUI(user_id)

            if hasattr(view, "filter_changed"):
                view.filter_changed.connect(
                    lambda cat: self.logger.info(f"Filter rekomendasi: {cat}")
                )

            if self.dashboard_shell:
                self._show_in_dashboard(view)
                self._update_sidebar("rekomendasi")
                self.load_view(self.dashboard_shell, controller, route_name="rekomendasi")
            else:
                self.load_view(view, controller, route_name="rekomendasi")

            self.logger.info("Navigated to rekomendasi view (with controller)")

        except Exception as e:
            self.logger.error(f"Error navigating to rekomendasi: {e}", exc_info=True)
            self.show_error("Gagal membuka rekomendasi")

    def navigate_to_notifikasi(self):
        """Navigate ke halaman notifikasi (pakai shell)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            from views.notifikasi_ui import NotifikasiUI

            notifikasi_view = NotifikasiUI()
            if hasattr(notifikasi_view, "back_clicked"):
                notifikasi_view.back_clicked.connect(self.show_dashboard)

            if self.dashboard_shell:
                self._show_in_dashboard(notifikasi_view)
                self._update_sidebar("notifikasi")
                self.load_view(self.dashboard_shell, route_name="notifikasi", controller=None)
            else:
                self.load_view(notifikasi_view, route_name="notifikasi")

            self.logger.info("Navigated to notifikasi view")

        except Exception as e:
            self.logger.error(f"Error navigating to notifikasi: {e}", exc_info=True)
            self.show_error("Gagal membuka notifikasi")

    def navigate_to_settings(self):
        """Navigate ke halaman settings (pakai shell)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            from views.setelan_ui import SetelanUI

            settings_view = SetelanUI()
            if hasattr(settings_view, "back_clicked"):
                settings_view.back_clicked.connect(self.show_dashboard)

            if self.dashboard_shell:
                self._show_in_dashboard(settings_view)
                self.load_view(self.dashboard_shell, route_name="settings")
            else:
                self.load_view(settings_view, route_name="settings")

            self.logger.info("Navigated to settings view")

        except Exception as e:
            self.logger.error(f"Error navigating to settings: {e}", exc_info=True)
            self.show_error("Gagal membuka pengaturan")

    def navigate_to_mentor(self):
        """Navigate ke daftar mentor (pakai shell)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            user = session_manager.get_current_user()
            if not user:
                return self.show_login()

            user_id = user["user_id"]
            view = DaftarMentorUI()
            controller = MentorController(view, user_id=user_id)
            controller.applyDataToUI()

            if self.dashboard_shell:
                self._show_in_dashboard(view)
                self.load_view(self.dashboard_shell, controller, route_name="mentor")
            else:
                self.load_view(view, controller, route_name="mentor")

        except Exception as e:
            self.logger.error(f"Error navigating to mentor: {e}", exc_info=True)
            self.show_error("Gagal membuka daftar mentor")

    # ================================
    # NAVIGATION METHODS (MENTOR)
    # ================================
    def show_mentor_bimbingan(self):
        """Halaman mentor: daftar bimbingan (BimbinganUI + BimbinganController)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            if not session_manager.is_mentor():
                self.logger.warning("Non-mentor mencoba akses halaman bimbingan mentor")
                return self.show_dashboard()

            self._ensure_mentor_shell()

            mentor = session_manager.get_current_user()
            mentor_id = mentor["user_id"]

            from views.bimbingan_ui import BimbinganUI
            from views.feedback_ui import FeedbackUI

            bimbingan_view = BimbinganUI()
            feedback_view = FeedbackUI()

            # stack lokal untuk switch Bimbingan <-> Feedback
            local_stack = QStackedWidget()
            local_stack.addWidget(bimbingan_view)
            local_stack.addWidget(feedback_view)
            local_stack.setCurrentWidget(bimbingan_view)

            controller = BimbinganController(
                bimbingan_ui=bimbingan_view,
                feedback_ui=feedback_view,
                stacked_widget=local_stack,
                mentor_id=mentor_id,
            )

            if self.mentor_shell and self.mentor_stack:
                self._show_in_mentor_shell(local_stack)
                self.load_view(self.mentor_shell, controller, route_name="mentor_bimbingan")
            else:
                self.load_view(local_stack, controller, route_name="mentor_bimbingan")

            self.logger.info("Navigated to mentor bimbingan view")

        except Exception as e:
            self.logger.error(f"Failed to show mentor bimbingan: {e}", exc_info=True)
            self.show_error("Gagal membuka halaman bimbingan mentor")

    def show_mentor_anak_didik(self):
        """Halaman mentor: daftar anak didik (AnakDidikUI, saat ini masih UI-only)."""
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            if not session_manager.is_mentor():
                self.logger.warning("Non-mentor mencoba akses halaman anak didik mentor")
                return self.show_dashboard()

            self._ensure_mentor_shell()

            from views.anak_didik_ui import AnakDidikUI

            view = AnakDidikUI()

            # sekarang cuma log data yang bakal disimpan
            if hasattr(view, "save_clicked"):
                view.save_clicked.connect(
                    lambda data: self.logger.info(f"Perubahan anak didik (UI): {data}")
                )

            if self.mentor_shell and self.mentor_stack:
                self._show_in_mentor_shell(view)
                self.load_view(self.mentor_shell, controller=None, route_name="mentor_anak_didik")
            else:
                self.load_view(view, controller=None, route_name="mentor_anak_didik")

            self.logger.info("Navigated to mentor anak didik view")

        except Exception as e:
            self.logger.error(f"Failed to show mentor anak didik: {e}", exc_info=True)
            self.show_error("Gagal membuka halaman anak didik mentor")

    def show_mentor_pantau(self):
        """
        Halaman mentor: Pantau progress anak didik (PantauUI).
        DI SINI cuma pakai UI yang sudah ada.
        Untuk menunjukkan koneksi DB, waktu anak didik dipilih:
        - Cari user_id berdasarkan nama
        - Ambil 1 progress terbaru dari progress_data
        - Tampilkan info singkat via QMessageBox + log
        """
        try:
            if not session_manager.is_logged_in():
                return self.show_login()

            if not session_manager.is_mentor():
                self.logger.warning("Non-mentor mencoba akses halaman pantau mentor")
                return self.show_dashboard()

            self._ensure_mentor_shell()

            pantau_view = PantauUI()

            # Hubungkan ke DB lewat handler di main
            if hasattr(pantau_view, "anak_didik_selected") and self.db_manager is not None:

                def handle_selected(name: str):
                    try:
                        conn = self.db_manager.get_connection()
                        cur = conn.cursor()
                        # cari user berdasarkan nama
                        cur.execute(
                            "SELECT user_id FROM users WHERE nama = ? LIMIT 1",
                            (name,),
                        )
                        row = cur.fetchone()
                        if not row:
                            self.logger.info(f"[Pantau] Anak didik '{name}' tidak ditemukan di DB.")
                            return

                        user_id = row[0]
                        # ambil progress terakhir
                        cur.execute(
                            """
                            SELECT tanggal, durasi, kalori, catatan
                            FROM progress_data
                            WHERE user_id = ?
                            ORDER BY tanggal DESC
                            LIMIT 1
                            """,
                            (user_id,),
                        )
                        prog = cur.fetchone()
                        if not prog:
                            self.logger.info(f"[Pantau] Belum ada progress untuk user_id={user_id}")
                            return

                        tanggal, durasi, kalori, catatan = prog
                        msg = (
                            f"Data terakhir untuk {name}:\n"
                            f"- Tanggal : {tanggal}\n"
                            f"- Durasi  : {durasi} menit\n"
                            f"- Kalori  : {kalori} kkal\n"
                            f"- Catatan : {catatan or '-'}"
                        )
                        QMessageBox.information(pantau_view, "Progress Terbaru", msg)
                        self.logger.info(f"[Pantau] Loaded latest progress for {name} (user_id={user_id})")

                    except Exception as e:
                        self.logger.error(f"Error membaca progress di Pantau: {e}", exc_info=True)

                pantau_view.anak_didik_selected.connect(handle_selected)

            if self.mentor_shell and self.mentor_stack:
                self._show_in_mentor_shell(pantau_view)
                self.load_view(self.mentor_shell, controller=None, route_name="mentor_pantau")
            else:
                self.load_view(pantau_view, controller=None, route_name="mentor_pantau")

            self.logger.info("Navigated to mentor pantau view")

        except Exception as e:
            self.logger.error(f"Failed to show mentor pantau: {e}", exc_info=True)
            self.show_error("Gagal membuka halaman pantau mentor")

    # ================================
    # NAVIGATION - GO BACK
    # ================================
    def go_back(self):
        """Kembali ke halaman sebelumnya (berbasis nama route)."""
        try:
            if self.navigation_history:
                previous_route = self.navigation_history.pop()
                self.logger.info(f"Going back to: {previous_route}")

                route_map = {
                    "dashboard": self.show_dashboard,
                    "dashboard_mentor": self.show_dashboard,
                    "profile": self.navigate_to_profile,
                    "aktivitas": self.navigate_to_aktivitas,
                    "progress": self.navigate_to_progress,
                    "target": self.navigate_to_target,
                    "rekomendasi": self.navigate_to_rekomendasi,
                    "notifikasi": self.navigate_to_notifikasi,
                    "settings": self.navigate_to_settings,
                    "mentor": self.navigate_to_mentor,
                    "mentor_bimbingan": self.show_mentor_bimbingan,
                    "mentor_anak_didik": self.show_mentor_anak_didik,
                    "mentor_pantau": self.show_mentor_pantau,   # <<< BACK SUPPORT
                }

                self.current_route = None
                if previous_route in route_map:
                    route_map[previous_route]()
                else:
                    self.show_dashboard()
            else:
                self.logger.info("No back history, returning to dashboard")
                self.current_route = None
                self.show_dashboard()

        except Exception as e:
            self.logger.error(f"Error going back: {e}", exc_info=True)
            self.show_dashboard()

    # ================================
    # CALLBACK DARI AKTIVITAS
    # ================================
    def _on_activity_saved(self, user_id: int):
        """
        Dipanggil saat AktivitasController memberi sinyal activity_saved.
        Refresh progress dan target view kalau lagi terbuka.
        """
        try:
            if self._progress_controller_ref:
                try:
                    self._progress_controller_ref.applyProgressToUI(user_id)
                except Exception:
                    pass

            if self._target_controller_ref and self._target_view_ref:
                try:
                    self._target_controller_ref.applyTargetsToUI(
                        user_id, self._target_view_ref
                    )
                except Exception:
                    pass

            # Update juga kartu di dashboard user
            self._update_dashboard_cards()
        except Exception:
            pass

    # ================================
    # LOGOUT
    # ================================
    def logout(self):
        """Logout user dan kembali ke login"""
        try:
            user_data = session_manager.get_current_user()
            if user_data:
                self.logger.info(f"Logging out user: {user_data['username']}")

            # Reset navigation & shell
            self.navigation_history = []
            self.current_route = None

            # reset shell user & mentor
            self.dashboard_shell = None
            self.dashboard_page = None
            self.dashboard_current_widget = None

            self.mentor_shell = None
            self.mentor_sidebar = None
            self.mentor_dashboard = None
            self.mentor_stack = None

            session_manager.destroy_session()
            self.show_login()

        except Exception as e:
            self.logger.error(f"Error during logout: {e}", exc_info=True)
            self.show_error("Gagal logout")

    # ================================
    # ERROR HANDLING & USER FEEDBACK
    # ================================
    def show_error(self, message: str, title: str = "Error"):
        try:
            if self.current_view:
                QMessageBox.critical(self.current_view, title, message)
            self.logger.warning(f"Error shown to user: {message}")
        except Exception as e:
            self.logger.error(f"Failed to show error dialog: {e}")

    def show_success(self, message: str, title: str = "Sukses"):
        try:
            if self.current_view:
                QMessageBox.information(self.current_view, title, message)
            self.logger.info(f"Success shown to user: {message}")
        except Exception as e:
            self.logger.error(f"Failed to show success dialog: {e}")

    def show_warning(self, message: str, title: str = "Peringatan"):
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
        """Cleanup dan shutdown aplikasi dengan baik"""
        try:
            self.logger.info("=" * 60)
            self.logger.info("Shutting down Healthy Buddy...")

            if self.current_view is not None:
                try:
                    self.current_view.close()
                except Exception:
                    pass

            if self.current_controller is not None:
                try:
                    if hasattr(self.current_controller, "cleanup"):
                        self.current_controller.cleanup()
                except Exception:
                    pass

            if session_manager.is_logged_in():
                session_manager.destroy_session()

            if self.db_manager is not None:
                try:
                    self.db_manager.close()
                    self.logger.info("[OK] Database connection closed")
                except Exception:
                    pass

            self.logger.info("[OK] Healthy Buddy shutdown successfully")
            self.logger.info("=" * 60)

        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}", exc_info=True)


# Global application instance
app = HealthyBuddyApp()
