import sys, os
from PyQt6.QtWidgets import QApplication

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "src", "view"))

from src.database import db_manager
from src.views.aktivitas_ui import AktivitasUI
from src.controllers.aktivitas_controller import AktivitasController

def seed_dummy():
    db_manager.execute_update("DELETE FROM aktivitas WHERE user_id IN (201,202)")
    for u in [
        (201, "u201", "hash", "User Test 201", "User"),
        (202, "u202", "hash", "User Test 202", "User"),
    ]:
        exists = db_manager.execute_query(
            "SELECT user_id FROM users WHERE user_id=?",
            (u[0],),
            fetch_one=True
        )
        if not exists:
            db_manager.execute_insert(
                "INSERT INTO users (user_id, username, password_hash, nama, role) VALUES (?,?,?,?,?)",
                u
            )

    aktivitas_201 = [
        (201, "Lari", 20, "2025-11-20", "Tinggi", "lari keliling komplek"),
        (201, "Yoga", 45, "2025-11-21", "Rendah", "stretching"),
    ]
    aktivitas_202 = [
        (202, "Bersepeda", 40, "2025-11-24", "Sedang", "ke taman"),
        (202, "Berenang", 30, "2025-11-25", "Sedang", "latihan teknik"),
        (202, "Jalan", 15, "2025-11-26", "Rendah", "jalan sore"),
    ]

    for a in aktivitas_201 + aktivitas_202:
        db_manager.execute_insert(
            """
            INSERT INTO aktivitas (user_id, jenis, durasi, tanggal, intensitas, catatan)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            a
        )

    print("✅ Seed dummy selesai")

def main(user_id=201):
    seed_dummy()

    app = QApplication(sys.argv)
    view = AktivitasUI()
    controller = AktivitasController(view)
    controller.set_user(user_id)

    view.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main(user_id=201)
