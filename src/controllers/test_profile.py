import os
import sys
from PyQt6.QtWidgets import QApplication

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
VIEW_DIR = os.path.join(SRC_DIR, "view")
if VIEW_DIR not in sys.path:
    sys.path.insert(0, VIEW_DIR)

from ..database import db_manager
from ..views.profile_ui import ProfileUI
from .profile_controller import ProfileController


def seed_dummy_user() -> int:
    """
    Seed 1 user dummy buat ngetes Profile.
    Biar repeatable, kita bersihin dulu tabel terkait.
    Kalau kamu gak mau kehapus, tinggal comment 2 baris delete.
    """
    db_manager.execute_update("DELETE FROM profile_kesehatan")
    db_manager.execute_update("DELETE FROM users")

    user_id = db_manager.execute_insert(
        "INSERT INTO users (username, password_hash, nama, role) VALUES (?, ?, ?, ?)",
        ("dummy_profile", "hash_dummy", "Dummy Profile User", "User")
    )
    print(f"[SEED] user_id = {user_id}")
    return user_id


def main():
    user_id = seed_dummy_user()

    app = QApplication(sys.argv)

    ui = ProfileUI()
    controller = ProfileController(ui)

    ui.save_profile.connect(lambda data: controller.simpanDariUI(user_id, data))

    ui.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
