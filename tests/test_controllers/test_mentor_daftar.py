import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from src.views.daftar_mentor_ui import DaftarMentorUI
from src.controllers.mentor_controller import MentorController

class DaftarMentorWindow(QMainWindow):
    def __init__(self, user_id: int):
        super().__init__()
        self.setWindowTitle("Testing Daftar Mentor")
        self.resize(1100, 750)

        self.ui = DaftarMentorUI()
        self.setCentralWidget(self.ui)

        self.controller = MentorController(
            mentor_ui=self.ui,
            user_id=user_id,
        )

        mentors = self.controller.ambilDataMentor()
        if mentors:
            self.ui.display_mentors(mentors)
        else:
            self.ui.load_sample_mentors()

def main():
    app = QApplication(sys.argv)
    window = DaftarMentorWindow(user_id=3)
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
