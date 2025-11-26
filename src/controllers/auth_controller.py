import secrets
import datetime
from typing import Optional
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QStackedWidget, QMessageBox
from ..database import db_manager
from ..utils.helpers import trim_string, get_current_timestamp
from ..utils.validator import ValidationError
from ..models.user import User

class AuthControll:
    def __init__(self, login_ui, register_ui, db=None, session_hours: int = 24):
        self.db = db_manager
        self.session_hours = session_hours
        self.login_ui = login_ui
        self.register_ui = register_ui
        self.current_user: Optional[User] = None
        self.current_token: Optional[str] = None

        self.main_window = QWidget()
        self.stack = QStackedWidget()
        self.stack.addWidget(self.login_ui)
        self.stack.addWidget(self.register_ui)

        layout = QVBoxLayout(self.main_window)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stack)

        self.login_ui.switch_to_register.connect(self._register)
        self.register_ui.switch_to_login.connect(self._login)
        self.login_ui.btn_login.clicked.connect(self.handle_login)
        self.register_ui.btn_register.clicked.connect(self.handle_register)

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
            self.tampilkanError("Username / password kosong")
            return False

        user = User().get_by_username(u)
        if user is None:
            self.tampilkanError("Username tidak ditemukan")
            return False

        if not user.verify_password(p):
            self.tampilkanError("Password salah")
            return False

        if not self.createSession(user):
            self.tampilkanError("Gagal membuat sesi")
            return False

        self.current_user = user
        self.tampilkanSukses("Login berhasil")
        return True

    def createSession(self, user: User) -> bool:
        """ Membuat sesi login user """
        token = secrets.token_urlsafe(32)
        expires_at = (datetime.datetime.now() + datetime.timedelta(hours=self.session_hours)).isoformat()
        query = """ INSERT INTO sessions (token, user_id, created_at, expires_at)
                    VALUES (?, ?, ?, ?)
                """
        try:
            session_id = self.db.execute_insert (query, (token, user.user_id, get_current_timestamp(), expires_at))
        except Exception:
            return False

        if session_id and session_id > 0:
            self.current_token = token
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
