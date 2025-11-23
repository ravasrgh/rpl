""" Implementation of AuthController from DPPL2 """
""" Temporary, testing kalau UI and model udah jadi """

from ..database import db_manager
from ..utils.helpers import trim_string, get_current_timestamp
from ..utils.validator import validator, ValidationError

class AuthControl():
    def __init__(self):
        pass

    def validateLogin(self):
        pass

    def createSession(self):
        pass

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