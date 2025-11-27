import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from src.views.bimbingan_user_ui import BimbinganUserUI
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

    tables = ["notifikasi"]  

    for tbl in tables:
        print_table_state(tbl)

    print("=" * 70 + "\n")

class TestUserWindow(QMainWindow):
    def __init__(self, user_id: int, mentor_id: int):
        super().__init__()
        self.setWindowTitle("Testing Bimbingan User")
        self.resize(900, 700)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.user_ui = BimbinganUserUI()
        self.stack.addWidget(self.user_ui)

        self.controller = BimbinganController(
            bimbingan_ui=self.user_ui,  
            feedback_ui=None,
            stacked_widget=self.stack,
            mentor_id=mentor_id,
            user_id=user_id,
        )

        self.stack.setCurrentWidget(self.user_ui)

def main():
    app = QApplication(sys.argv)

    print_database_state("AWAL (user)")

    win = TestUserWindow(user_id=10, mentor_id=1)
    win.show()

    app.aboutToQuit.connect(
        lambda: print_database_state("AKHIR (user)")
    )

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
