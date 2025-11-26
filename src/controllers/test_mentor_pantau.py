import sys
from datetime import datetime, timedelta
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtGui import QFont
from src.views.pantau_ui import PantauUI  
from src.controllers.mentor_controller import MentorController
from src.database.db_manager import db_manager

def ensure_mentor_for_pantau() -> int:
    row = db_manager.execute_query(
        "SELECT m.mentor_id FROM mentors m JOIN users u ON u.user_id = m.mentor_id WHERE u.username = ?",
        ("mentor_pantau",),
        fetch_one=True,
    )
    if row:
        return row["mentor_id"]

    mentor_user_id = db_manager.execute_insert(
        """
        INSERT INTO users (username, password_hash, nama, role)
        VALUES (?, ?, ?, 'Mentor')
        """,
        ("mentor_pantau", "dummy_hash", "Mentor Pantau"),
    )
    db_manager.execute_insert(
        """
        INSERT INTO mentors (mentor_id, spesialisasi, status)
        VALUES (?, ?, ?)
        """,
        (mentor_user_id, "General Coaching", "Tersedia"),
    )
    print(f"[SEED] Mentor Pantau dibuat: mentor_id={mentor_user_id}")
    return mentor_user_id

def get_or_create_user_by_name(nama: str, username_prefix: str = "user_") -> int:
    row = db_manager.execute_query(
        "SELECT user_id FROM users WHERE nama = ?",
        (nama,),
        fetch_one=True,
    )
    if row:
        return row["user_id"]

    uname = username_prefix + nama.lower()
    user_id = db_manager.execute_insert(
        """
        INSERT INTO users (username, password_hash, nama, role)
        VALUES (?, ?, ?, 'User')
        """,
        (uname, "dummy_hash", nama),
    )
    print(f"[SEED] User '{nama}' dibuat: user_id={user_id}")
    return user_id

def ensure_requests_and_progress(mentor_id: int):
    student_names = ["Fayyaz", "Akmal", "Budi", "Siti"]

    now = datetime.now()
    for name in student_names:
        uid = get_or_create_user_by_name(name)
        rows = db_manager.execute_query(
            """
            SELECT request_id FROM request_bimbingan
            WHERE user_id = ? AND mentor_id = ? AND status = 'DITERIMA'
            """,
            (uid, mentor_id),
        )
        if not rows:
            db_manager.execute_insert(
                """
                INSERT INTO request_bimbingan (user_id, mentor_id, status)
                VALUES (?, ?, 'DITERIMA')
                """,
                (uid, mentor_id),
            )

        prog_rows = db_manager.execute_query(
            "SELECT progress_id FROM progress_data WHERE user_id = ?",
            (uid,),
        )

        if prog_rows:
            continue

        print(f"[SEED] Membuat progress demo untuk {name} (user_id={uid})")
        for i in range(7):
            day = now - timedelta(days=i)
            db_manager.execute_insert(
                """
                INSERT INTO progress_data (user_id, tanggal, durasi, kalori, catatan)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    uid,
                    day.date().isoformat(),
                    30 + i * 5,         
                    300 + i * 40,       
                    f"Sesi ke-{i+1} untuk {name}",
                ),
            )

class TestPantauWindow(QMainWindow):
    def __init__(self, mentor_id: int):
        super().__init__()
        self.setWindowTitle("Testing PantauUI + MentorController")
        self.resize(1200, 800)

        self.pantau_ui = PantauUI()
        self.setCentralWidget(self.pantau_ui)
        self.setStyleSheet("QMainWindow { background-color: #F8F9FA; }")

        self.controller = MentorController(
            mentor_ui = self.pantau_ui,
            mentor_id = mentor_id,
        )

        anak = self.controller.ambilDataUser()
        print(f"[TEST] Anak didik dari DB untuk mentor_id={mentor_id}:")
        for a in anak:
            print(a)
        print("===================================")

def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))

    mentor_id = ensure_mentor_for_pantau()
    ensure_requests_and_progress(mentor_id)

    win = TestPantauWindow(mentor_id=mentor_id)
    win.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
