import sys
from PyQt6.QtWidgets import QApplication

from ..database import db_manager
from ..controllers.rekomendasi_controller import RekomendasiController
from ..views.rekomendasi_ui import RekomendasiUI

class FakeRekomendasiEngine:
    def generate_rekomendasi(self, user_id: int):
        return [
            "Minum air 8 gelas per hari biar hidrasi tetap oke.",
            "Coba HIIT 2x seminggu buat ningkatin stamina.",
            "Progress kecil juga penting, keep going ya!"
        ]

def seed_dummy(user_id: int = 1):
    db_manager.execute_update("DELETE FROM profile_kesehatan WHERE user_id = ?", (user_id,))
    db_manager.execute_update("DELETE FROM users WHERE user_id = ?", (user_id,))

    db_manager.execute_insert(
        "INSERT INTO users (user_id, username, password_hash, nama, role) VALUES (?, ?, ?, ?, ?)",
        (user_id, "dummyuser", "hash", "Dummy User", "User")
    )

    db_manager.execute_insert(
        """INSERT INTO profile_kesehatan
           (user_id, usia, tinggi_badan, berat_badan, jenis_kelamin)
           VALUES (?, ?, ?, ?, ?)""",
        (user_id, 20, 170, 65, "L")
    )

def main():
    app = QApplication(sys.argv)
    seed_dummy(1)

    ui = RekomendasiUI()
    controller = RekomendasiController(ui, engine=FakeRekomendasiEngine())

    controller.applyRekomendasiToUI(1)

    ui.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
