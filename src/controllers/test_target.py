import sys
from PyQt6.QtWidgets import QApplication, QStackedWidget
from ..views.target_ui import TargetUI
from ..views.edit_target_ui import EditTargetUI
from ..controllers.target_controller import TargetController


def seed_dummy(controller: TargetController, user_id: int):
    """
    Seed dummy target pake controller biar alur sama.
    """
    dummy_data = {
        "langkah": 12000,
        "minum": 2500,
        "tidur": 8,
        "kalori_terbakar": 600,
    }

    controller.simpanTargetsDariUI(user_id, dummy_data)
    controller.applyTargetsToUI(user_id, controller.UI)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    stack = QStackedWidget()

    target_page = TargetUI()
    edit_page = EditTargetUI()

    stack.addWidget(target_page)
    stack.addWidget(edit_page)
    stack.setCurrentWidget(target_page)

    controller = TargetController(target_page, edit_page, stack)

    USER_ID = 1
    controller.current_user_id = USER_ID

    seed_dummy(controller, USER_ID)

    stack.resize(1280, 800)
    stack.show()
    sys.exit(app.exec())
