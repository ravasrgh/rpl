import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from src.views.bimbingan_ui import BimbinganUI
from src.views.feedback_ui import FeedbackUI
from src.controllers.bimbingan_controller import BimbinganController
from src.database.db_manager import db_manager

def print_table_state(table_name: str):
    print(f"\n===== TABEL: {table_name} =====")
    try:
        rows = db_manager.execute_query(f"SELECT * FROM {table_name}")
    except Exception as e:
        print(f"[WARN] Gagal baca tabel {table_name}: {e}")
        return

    if not rows:
        print("(kosong)")
        return

    for idx, row in enumerate(rows, start=1):
        print(f"{idx}. {row}")

def print_database_state(label: str):
    print("\n" + "=" * 70)
    print(f"   STATE DATABASE {label}")
    print("=" * 70)

    tables = ["users", "mentors", "request_bimbingan", "feedback", "notifikasi"]

    for tbl in tables:
        print_table_state(tbl)

    print("=" * 70 + "\n")

def ensure_user(user_id: int, nama: str, role: str):
    """Pastikan ada row di tabel users dengan user_id tertentu."""
    row = db_manager.execute_query(
        "SELECT user_id FROM users WHERE user_id = ?",
        (user_id,),
        fetch_one=True,
    )
    if row:
        return

    username = f"user{user_id}"
    pwd_hash = "dummy"  

    db_manager.execute_insert(
        """
        INSERT INTO users (user_id, username, password_hash, nama, role)
        VALUES (?, ?, ?, ?, ?)
        """,
        (user_id, username, pwd_hash, nama, role),
    )
    print(f"[TEST] Insert users user_id={user_id}, nama={nama}, role={role}")


def ensure_mentor(mentor_id: int):
    """Pastikan ada row di tabel mentors untuk mentor_id."""
    row = db_manager.execute_query(
        "SELECT mentor_id FROM mentors WHERE mentor_id = ?",
        (mentor_id,),
        fetch_one=True,
    )
    if row:
        return

    db_manager.execute_insert(
        """
        INSERT INTO mentors (mentor_id, spesialisasi, status)
        VALUES (?, ?, ?)
        """,
        (mentor_id, "Fat Loss & Metabolik", "Tersedia"),
    )
    print(f"[TEST] Insert mentors mentor_id={mentor_id}")


def seed_requests_for_testing(mentor_id: int):
    print("\n[TEST] Seeding dummy request_bimbingan...")

    ensure_user(mentor_id, "Mentor Dummy", "Mentor")
    ensure_mentor(mentor_id)
    ensure_user(101, "Budi Santoso", "User")
    ensure_user(102, "Siti Aminah", "User")

    db_manager.execute_update(
        "DELETE FROM request_bimbingan WHERE mentor_id = ? AND user_id IN (101, 102)",
        (mentor_id,),
    )

    req1_id = db_manager.execute_insert(
        """
        INSERT INTO request_bimbingan (user_id, mentor_id, status)
        VALUES (?, ?, 'PENDING')
        """,
        (101, mentor_id),
    )

    req2_id = db_manager.execute_insert(
        """
        INSERT INTO request_bimbingan (user_id, mentor_id, status)
        VALUES (?, ?, 'PENDING')
        """,
        (102, mentor_id),
    )
    print(f"[TEST]  request_bimbingan dibuat: id={req1_id}, id={req2_id}")

class TestMentorWindow(QMainWindow):
    def __init__(self, mentor_id: int):
        super().__init__()
        self.setWindowTitle("Testing Bimbingan Mentor")
        self.resize(1100, 750)
        self.setStyleSheet("background-color: #F5F7FA;")

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.bimbingan_ui = BimbinganUI()   
        self.feedback_ui = FeedbackUI()     

        self.stack.addWidget(self.bimbingan_ui)
        self.stack.addWidget(self.feedback_ui)

        seed_requests_for_testing(mentor_id)
        self.controller = BimbinganController(
            bimbingan_ui=self.bimbingan_ui,
            feedback_ui=self.feedback_ui,
            stacked_widget=self.stack,
            mentor_id=mentor_id,
        )

        self.stack.setCurrentWidget(self.bimbingan_ui)

def main():
    app = QApplication(sys.argv)

    print_database_state("AWAL (mentor)")

    win = TestMentorWindow(mentor_id=1)
    win.show()
    app.aboutToQuit.connect(lambda: print_database_state("AKHIR (mentor)"))

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
