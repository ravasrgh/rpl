import sys
from datetime import datetime, timedelta
from PyQt6.QtWidgets import QApplication
from ..views.progress_ui import ProgressUI   
from ..controllers.progress_controller import ProgressController  

if __name__ == "__main__":
    app = QApplication(sys.argv)

    base_date = datetime.now() - timedelta(days=6)

    dummy_rows = [
        {"tanggal": (base_date + timedelta(days=0)).date().isoformat(), "durasi": 12, "kalori": 95,  "catatan": "hari 1"},
        {"tanggal": (base_date + timedelta(days=1)).date().isoformat(), "durasi": 28, "kalori": 140, "catatan": "hari 2"},
        {"tanggal": (base_date + timedelta(days=2)).date().isoformat(), "durasi": 18, "kalori": 130, "catatan": "hari 3"},
        {"tanggal": (base_date + timedelta(days=3)).date().isoformat(), "durasi": 35, "kalori": 210, "catatan": "hari 4"},
        {"tanggal": (base_date + timedelta(days=4)).date().isoformat(), "durasi": 22, "kalori": 170, "catatan": "hari 5"},
        {"tanggal": (base_date + timedelta(days=5)).date().isoformat(), "durasi": 50, "kalori": 260, "catatan": "hari 6"},
        {"tanggal": (base_date + timedelta(days=6)).date().isoformat(), "durasi": 30, "kalori": 190, "catatan": "hari 7"},
    ]

    ui = ProgressUI()
    controller = ProgressController(ui)
    controller.applyProgressToUI(user_id=1, data_list=dummy_rows)

    ui.setWindowTitle("TEST ProgressUI")
    ui.resize(1200, 800)
    ui.show()

    sys.exit(app.exec())
