import secrets
import datetime
from typing import Optional
from PyQt6.QtWidgets import QWidget, QMainWindow, QVBoxLayout, QStackedWidget, QMessageBox
from PyQt6.QtCore import QObject, pyqtSignal, Qt
from database import db_manager
from utils.helpers import trim_string, get_current_timestamp
from utils.validator import ValidationError
from models.user import User
from utils.session_managers import session_manager

class AuthControll(QObject):
    login_success = pyqtSignal()

    def __init__(self, login_ui, register_ui, db=None, session_hours: int = 24):
        super().__init__()
        self.db = db_manager
        self.session_hours = session_hours
        self.login_ui = login_ui
        self.register_ui = register_ui
        self.current_user: Optional[User] = None
        self.current_token: Optional[str] = None

        # Use QMainWindow so the shown window is a proper top-level window
        # and event/focus handling works as expected for child widgets.
        self.main_window = QMainWindow()
        self.stack = QStackedWidget()
        self.stack.addWidget(self.login_ui)
        self.stack.addWidget(self.register_ui)

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stack)
        self.main_window.setCentralWidget(central)

        # Ensure the stack accepts focus and mouse events
        self.stack.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.stack.setMouseTracking(True)

        self.login_ui.switch_to_register.connect(self._register)
        self.register_ui.switch_to_login.connect(self._login)

        # Connect click handlers and debug prints to help diagnose
        try:
            self.login_ui.btn_login.clicked.connect(self.handle_login)
            self.login_ui.btn_login.clicked.connect(lambda: print('DEBUG: btn_login clicked'))
        except Exception:
            print('Warning: login button not connectable')

        try:
            self.register_ui.btn_register.clicked.connect(self.handle_register)
            self.register_ui.btn_register.clicked.connect(lambda: print('DEBUG: btn_register clicked'))
        except Exception:
            print('Warning: register button not connectable')

        self._login()

    def show(self):
        """ Menampilkan UI """
        self.main_window.show()

    def _register(self):
        """Pindah ke halaman register dan reset form."""
        self.clear_register_form()
        self.stack.setCurrentWidget(self.register_ui)

    def _login(self):
        """Pindah ke halaman login dan reset form."""
        self.clear_login_form()
        self.stack.setCurrentWidget(self.login_ui)

    def clear_register_form(self):
        """ Reset input di Register """
        self.register_ui.input_name.clear()
        self.register_ui.input_email.clear() 
        self.register_ui.input_user.clear()
        self.register_ui.input_pass.clear()

    def clear_login_form(self):
        """ Reset input di Login """
        self.login_ui.input_user.clear()
        self.login_ui.input_pass.clear()

    def validateLogin(self, username: str, password: str) -> bool:
        """ Memvalidasi kredensial dengan mengambil user berdasarkan username dan memanggil verifyPassword """
        u = trim_string(username)
        p = trim_string(password)

        if not u or not p:
            print('DEBUG: validateLogin - empty username or password')
            self.tampilkanError("Username / password kosong")
            return False
        print(f'DEBUG: validateLogin - lookup user: {u}')
        user = User().get_by_username(u)
        if user is None:
            self.tampilkanError("Username tidak ditemukan")
            return False

        if not user.verify_password(p):
            self.tampilkanError("Password salah")
            return False

        if not self.createSession(user):
            print('DEBUG: validateLogin - createSession returned False')
            self.tampilkanError("Gagal membuat sesi")
            return False

        self.current_user = user
        self.login_success.emit()  # 🔥 trigger ke app.py
        self.tampilkanSukses("Login berhasil")
        return True

    def createSession(self, user: User) -> bool:
        token = secrets.token_urlsafe(32)
        expires_at = (datetime.datetime.now() + datetime.timedelta(hours=self.session_hours)).isoformat()

        query = """
            INSERT INTO sessions (token, user_id, created_at, expires_at)
            VALUES (?, ?, ?, ?)
        """
        try:
            session_id = self.db.execute_insert(
                query,
                (token, user.user_id, get_current_timestamp(), expires_at)
            )
        except Exception:
            return False

        if session_id and session_id > 0:
            self.current_token = token
            # Start session in session manager (use create_session)
            try:
                user_data = {
                    'user_id': user.user_id,
                    'username': user.username,
                    'nama': user.nama,
                    'role': user.role
                }
                session_manager.create_session(user_data)
                print('DEBUG: createSession - session_manager.create_session called')
            except Exception as e:
                print(f'DEBUG: createSession - failed to start session: {e}')
            return True
        return False

    def registerUser(self, nama: str, username: str, password: str, role: str = "User") -> bool:
        """ Register User """
        nama = trim_string(nama)
        username = trim_string(username)
        password = trim_string(password)

        if not nama or not username or not password:
            self.tampilkanError("Nama / username / password belum lengkap")
            return False

        if User().get_by_username(username):
            self.tampilkanError("Username sudah dipakai")
            return False

        try:
            u = User()
            u.create(username = username, password = password, nama = nama, role = role)
            self.tampilkanSukses("Registrasi berhasil, Silakan login")
            return True
        
        except ValidationError as e:
            self.tampilkanError(str(e))
            return False
        except Exception as e:
            self.tampilkanError(f"Gagal registrasi: {e}")
            return False
        
    def handle_login(self):
        """Handler untuk ke halaman login"""
        u = self.login_ui.input_user.text()
        p = self.login_ui.input_pass.text()

        if self.validateLogin(u, p):
            self.clear_login_form()

    def handle_register(self):
        """Handler untuk ke halaman register"""
        nama = self.register_ui.input_name.text()
        username = self.register_ui.input_user.text()
        password = self.register_ui.input_pass.text()

        if self.registerUser(nama, username, password):
            self.clear_register_form()
            self._login()

            self.login_ui.input_user.setText(username)
            self.login_ui.input_pass.clear()

    def tampilkanError(self, msg: str):
        """ Menampilkan pesan Error ke UI """
        QMessageBox.critical(self.main_window, "Error", msg)

    def tampilkanSukses(self, msg: str):
        """ Menampilkan pesan Sukses ke UI """
        QMessageBox.information(self.main_window, "Sukses", msg)
