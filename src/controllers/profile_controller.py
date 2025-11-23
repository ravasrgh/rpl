""" Implementation of AuthController from DPPL2 """
""" Temporary, testing kalau UI and model udah jadi """

from ..database import db_manager
from ..utils.helpers import trim_string, get_current_timestamp
from ..utils.validator import validator, ValidationError


class ProfileController():
    def __init__(self):
        pass

    def simpanProfile(self, user_id: int):
        pass

    def updateProfile(self, user_id: int):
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