import secrets
import datetime
from ..database import db_manager
from typing import Optional
from ..utils.helpers import trim_string, get_current_timestamp
from ..models.user import User

class AuthControl():
    def __init__(self, login_ui):
        self.db = db_manager
        self.UI = login_ui
        self.user = User()
        self.session = 24

        self.current_user: Optional[User] = None
        self.current_token: Optional[str] = None

    def validateLogin(self, username: str, password: str):
        """ 
            Memvalidasi kredensial dengan mengambil user berdasarkan
            username dan memanggil verify password
        """
        u = trim_string(username)
        p = trim_string(password)

        if u is None or u == "" or p is None or p == "":
            self.tampilkanError("Username / password kosong")
            return False
        
        user = self.user.get_by_username(u)
        if user is None:
            self.tampilkanError("Username tidak ditemukan")
            return False
        
        if self.user.verify_password(p) is False:
            self.tampilkanError("Password salah")
            return False
        
        ok = self.createSession(user)
        if ok is False:
            self.tampilkanError("Gagal membuat sesi")
            return False
        
        self.tampilkanSukses("Login berhasil")
        self.current_user = user
        return True      

    def createSession(self, user: User):
        """ Membuat sesi login user """
        token = secrets.token_urlsafe(32) 
        expires_at = (datetime.datetime.now() + datetime.timedelta(hours = self.session)).isoformat

        query = """ INSERT INTO sessions (token, user_id, created_at, expires_at)
                    VALUES (?, ?, ?, ?)
                """
        try:
            session_id = self.db.execute_insert(query, (token, user.user_id, get_current_timestamp(), expires_at))
        except Exception:
            return False
        
        if session_id and session_id > 0:
            self.current_token = token
            return True

        return False

    def tampilkanError(self, msg: str):
        """
        Menampilkan pesan error ke UI.
        """
        self.UI.tampilkanError(msg)

    def tampilkanSukses(self, msg: str):
        """
        Menampilkan pesan sukses ke UI.
        """
        self.UI.tampilkanSukses(msg)
