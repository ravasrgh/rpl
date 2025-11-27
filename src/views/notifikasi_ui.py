from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from views.components import BackButton


class NotifikasiRow(QFrame):
    """Widget untuk satu baris notifikasi yang bisa di-expand."""
    detail_clicked = pyqtSignal(int)  # Emit notif ID

    def __init__(self, notif_id, tanggal, waktu, informasi, detail="", is_read=False):
        super().__init__()
        self.notif_id = notif_id
        self.tanggal = tanggal
        self.waktu = waktu
        self.informasi = informasi
        self.detail = detail
        self.is_read = is_read
        self.is_expanded = False
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border: 1px solid #E0E0E0;
                border-radius: 12px;
                padding: 14px 16px;
            }
            QFrame:hover {
                border: 1px solid #2196F3;
                background-color: #F9FBFF;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(8)

        # --- Row utama ---
        row_layout = QHBoxLayout()
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(16)

        # Tanggal
        tanggal_label = QLabel(self.tanggal)
        tanggal_label.setFont(QFont("Segoe UI", 11))
        tanggal_label.setStyleSheet("color: #424242;")
        tanggal_label.setMinimumWidth(220)
        row_layout.addWidget(tanggal_label)

        # Waktu
        waktu_label = QLabel(self.waktu)
        waktu_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        waktu_label.setStyleSheet("color: #1976D2;")
        waktu_label.setMinimumWidth(80)
        waktu_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        row_layout.addWidget(waktu_label)

        # Informasi singkat
        info_label = QLabel(self.informasi)
        info_label.setFont(QFont("Segoe UI", 11))
        info_label.setStyleSheet("color: #212121;")
        info_label.setWordWrap(True)
        row_layout.addWidget(info_label, stretch=1)

        # Tombol expand
        self.expand_btn = QPushButton("˅")
        self.expand_btn.setFont(QFont("Arial", 15))
        self.expand_btn.setFixedSize(34, 34)
        self.expand_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.expand_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: 2px solid #BDBDBD;
                border-radius: 17px;
                color: #616161;
            }
            QPushButton:hover {
                background-color: #E3F2FD;
                border: 2px solid #2196F3;
                color: #2196F3;
            }
        """)
        self.expand_btn.clicked.connect(self.toggle_expand)
        row_layout.addWidget(self.expand_btn)

        main_layout.addLayout(row_layout)

        # --- Detail (disembunyikan default) ---
        self.detail_frame = QFrame()
        self.detail_frame.setStyleSheet("""
            QFrame {
                background-color: #F5F5F5;
                border-radius: 8px;
                border: 1px solid #E0E0E0;
                padding: 12px 14px;
            }
        """)
        detail_layout = QVBoxLayout(self.detail_frame)
        detail_layout.setContentsMargins(4, 4, 4, 4)
        detail_layout.setSpacing(4)

        detail_label = QLabel(
            self.detail if self.detail else "Detail lebih lanjut akan ditampilkan di sini."
        )
        detail_label.setFont(QFont("Segoe UI", 11))
        detail_label.setStyleSheet("color: #424242;")
        detail_label.setWordWrap(True)
        detail_layout.addWidget(detail_label)

        self.detail_frame.setVisible(False)
        main_layout.addWidget(self.detail_frame)

    def toggle_expand(self):
        """Expand/collapse detail."""
        self.is_expanded = not self.is_expanded
        self.detail_frame.setVisible(self.is_expanded)
        self.expand_btn.setText("˄" if self.is_expanded else "˅")
        self.detail_clicked.emit(self.notif_id)


class NotifikasiUI(QWidget):
    """Halaman Notifikasi (I-15) yang rapi & bisa discroll."""

    mark_all_read = pyqtSignal()
    notif_clicked = pyqtSignal(int)
    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.notifications = []
        self.setup_ui()

    # ------------------------------------------------------------------ UI
    def setup_ui(self):
        self.setStyleSheet("background-color: #F8F9FA;")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 35, 45, 35)
        main_layout.setSpacing(24)

        # === Header ===
        header_layout = QHBoxLayout()
        header_layout.setSpacing(14)

        icon_label = QLabel("🔔")
        icon_label.setFont(QFont("Segoe UI Emoji", 28))
        header_layout.addWidget(icon_label)

        title_container = QVBoxLayout()
        title_container.setSpacing(4)

        back_btn = BackButton()
        back_btn.clicked.connect(self.back_clicked.emit)
        title_container.addWidget(back_btn)

        title = QLabel("Notifikasi")
        title.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        title_container.addWidget(title)

        subtitle = QLabel("Lihat semua notifikasi dan update terbaru")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #616161;")
        title_container.addWidget(subtitle)

        header_layout.addLayout(title_container)
        header_layout.addStretch()

        clear_btn = QPushButton("🗑️  Hapus Semua")
        clear_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        clear_btn.setFixedHeight(42)
        clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #424242;
                color: #FFFFFF;
                border-radius: 8px;
                padding: 0 24px;
                border: none;
            }
            QPushButton:hover { background-color: #212121; }
            QPushButton:pressed { background-color: #000000; }
        """)
        clear_btn.clicked.connect(self.mark_all_read)
        header_layout.addWidget(clear_btn)

        main_layout.addLayout(header_layout)

        # === Info Card ===
        stats_frame = QFrame()
        stats_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                            stop:0 #E3F2FD, stop:1 #BBDEFB);
                border-radius: 14px;
                padding: 14px 20px;
                border: 1px solid #90CAF9;
            }
        """)
        stats_layout = QHBoxLayout(stats_frame)
        stats_layout.setContentsMargins(8, 6, 8, 6)
        stats_layout.setSpacing(18)

        info_icon = QLabel("ℹ️")
        info_icon.setFont(QFont("Segoe UI Emoji", 20))
        stats_layout.addWidget(info_icon)

        info_text = QLabel("Anda memiliki notifikasi baru yang perlu dilihat!")
        info_text.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        info_text.setStyleSheet("color: #0D47A1;")
        stats_layout.addWidget(info_text)

        stats_layout.addStretch()

        self.notif_count_label = QLabel("0 Notifikasi")
        self.notif_count_label.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        self.notif_count_label.setStyleSheet("""
            QLabel {
                background-color: #2196F3;
                color: #FFFFFF;
                padding: 6px 18px;
                border-radius: 20px;
            }
        """)
        stats_layout.addWidget(self.notif_count_label)

        main_layout.addWidget(stats_frame)

        # === Header kolom ===
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 12px;
                padding: 10px 20px;
                border: 1px solid #E0E0E0;
            }
        """)
        header_row = QHBoxLayout(header_frame)
        header_row.setContentsMargins(4, 4, 4, 4)
        header_row.setSpacing(32)

        tanggal_h = QLabel("Tanggal")
        tanggal_h.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        tanggal_h.setStyleSheet("color: #424242;")
        tanggal_h.setMinimumWidth(220)
        header_row.addWidget(tanggal_h)

        waktu_h = QLabel("Waktu")
        waktu_h.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        waktu_h.setStyleSheet("color: #424242;")
        waktu_h.setMinimumWidth(80)
        waktu_h.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_row.addWidget(waktu_h)

        informasi_h = QLabel("Informasi")
        informasi_h.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        informasi_h.setStyleSheet("color: #424242;")
        header_row.addWidget(informasi_h, stretch=1)

        header_row.addSpacing(36)  # ruang tombol ˅

        main_layout.addWidget(header_frame)

        # === Scroll Area untuk daftar notifikasi ===
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setMinimumHeight(420)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
            QScrollBar:vertical {
                width: 10px;
                background: #E0E0E0;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #2196F3;
                min-height: 30px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #1976D2;
            }
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)

        scroll_content = QWidget()
        self.notif_layout = QVBoxLayout(scroll_content)
        self.notif_layout.setContentsMargins(0, 4, 0, 4)
        self.notif_layout.setSpacing(12)
        self.notif_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Load dummy data
        self.load_sample_notifications()

        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)

    # ------------------------------------------------------------------ Data & helpers
    def load_sample_notifications(self):
        """Load data notifikasi contoh."""
        sample_notifs = [
            {
                "id": 1,
                "tanggal": "Rabu, 13 November 2025",
                "waktu": "10:10",
                "informasi": "Jangan lupa latihan !",
                "detail": "Waktunya untuk olahraga pagi! Target langkah hari ini: 10.000 langkah. Ayo mulai dengan pemanasan ringan selama 5 menit."
            },
            {
                "id": 2,
                "tanggal": "Minggu, 10 November 2025",
                "waktu": "12:10",
                "informasi": "Waktunya bakar kalori !",
                "detail": "Sesi pembakaran kalori dimulai! Lakukan cardio intensitas sedang selama 30 menit untuk membakar 300-400 kalori."
            },
            {
                "id": 3,
                "tanggal": "Sabtu, 9 November 2025",
                "waktu": "20:21",
                "informasi": "Ayo olahraga !",
                "detail": "Jangan lewatkan sesi olahraga malam ini. Yoga atau stretching ringan akan membantu tidur lebih nyenyak."
            },
            {
                "id": 4,
                "tanggal": "Selasa, 5 November 2025",
                "waktu": "11:15",
                "informasi": "Tarik napas, regangkan badanmu ...",
                "detail": "Sudah duduk terlalu lama? Ambil waktu 5 menit untuk breathing exercise dan peregangan. Ini akan meningkatkan fokus dan produktivitas Anda."
            },
            {
                "id": 5,
                "tanggal": "Senin, 4 November 2025",
                "waktu": "06:07",
                "informasi": "Waktunya olahraga !",
                "detail": "Selamat pagi! Mulai hari Anda dengan olahraga ringan. Jogging 20 menit atau bersepeda akan memberikan energi untuk hari ini."
            },
        ]

        for notif in sample_notifs:
            self.add_notification(
                notif["id"],
                notif["tanggal"],
                notif["waktu"],
                notif["informasi"],
                notif["detail"],
            )

        self.update_count()

    def add_notification(self, notif_id, tanggal, waktu, informasi, detail=""):
        """Tambah satu notifikasi ke list."""
        notif_row = NotifikasiRow(notif_id, tanggal, waktu, informasi, detail)
        notif_row.detail_clicked.connect(self.notif_clicked.emit)
        self.notif_layout.addWidget(notif_row)
        self.notifications.append(notif_row)

    def update_count(self):
        """Update jumlah notifikasi di info card."""
        count = len(self.notifications)
        self.notif_count_label.setText(f"{count} Notifikasi")

    def clear_all_notifications(self):
        """Hapus semua notifikasi dari tampilan."""
        for notif in self.notifications:
            notif.setParent(None)
        self.notifications.clear()
        self.update_count()


if __name__ == "__main__":
    # Untuk quick test standalone
    from PyQt6.QtWidgets import QApplication
    import sys

    app = QApplication(sys.argv)
    win = NotifikasiUI()
    win.show()
    sys.exit(app.exec())
