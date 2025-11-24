from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea, QGridLayout
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont


class RekomendasiCard(QFrame):
    """Widget kartu untuk satu rekomendasi dengan desain yang menarik."""
    def __init__(self, judul, kategori, deskripsi, full_width=False):
        super().__init__()
        self.judul = judul
        self.kategori = kategori
        self.deskripsi = deskripsi
        self.full_width = full_width
        self.setup_ui()

    def setup_ui(self):
        base_style = """
            QFrame {
                background-color: white;
                border-radius: 15px;
                border: 2px solid #E0E0E0;
            }
            QFrame:hover {
                border: 2px solid #2196F3;
                background-color: #FAFAFA;
            }
        """
        self.setStyleSheet(base_style)
        # ukuran default; akan di-adjust lagi di display_recommendations
        self.setMaximumWidth(380)
        self.setMinimumHeight(320)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header gambar (gradient + ikon)
        image_container = QFrame()
        image_container.setFixedHeight(170)

        gradient = self.get_category_gradient(self.kategori)
        image_container.setStyleSheet(f"""
            QFrame {{
                background: {gradient};
                border-radius: 15px 15px 0 0;
                border: none;
            }}
        """)

        image_layout = QVBoxLayout(image_container)
        image_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon = self.get_category_icon(self.kategori)
        image_label = QLabel(icon)
        image_label.setFont(QFont("Segoe UI Emoji", 56))
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_layout.addWidget(image_label)

        layout.addWidget(image_container)

        # Area konten
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(20, 18, 20, 18)
        content_layout.setSpacing(10)

        # Badge kategori
        kategori_label = QLabel(self.kategori)
        kategori_label.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        kategori_label.setStyleSheet(self.get_kategori_style(self.kategori))
        kategori_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        kategori_label.setMaximumWidth(140)
        content_layout.addWidget(kategori_label)

        # Judul
        judul_label = QLabel(self.judul)
        judul_label.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        judul_label.setWordWrap(True)
        judul_label.setStyleSheet("color: #212121; line-height: 1.3;")
        content_layout.addWidget(judul_label)

        # Deskripsi
        desc_label = QLabel(self.deskripsi)
        desc_label.setFont(QFont("Segoe UI", 11))
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #616161; line-height: 1.5;")
        content_layout.addWidget(desc_label)

        content_layout.addStretch()
        layout.addWidget(content)

    def apply_layout_mode(self, full_width: bool):
        """Dipanggil dari luar untuk menyesuaikan ukuran kartu (grid vs list)."""
        self.full_width = full_width
        if full_width:
            self.setMaximumWidth(9999)
            self.setMinimumHeight(220)
        else:
            self.setMaximumWidth(380)
            self.setMinimumHeight(320)

    def get_category_gradient(self, kategori):
        gradients = {
            "Nutrisi": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #E8F5E9, stop:1 #C8E6C9)",
            "Kebugaran": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #E3F2FD, stop:1 #BBDEFB)",
            "Motivasi": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #FFF3E0, stop:1 #FFE0B2)",
        }
        return gradients.get(
            kategori,
            "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #F5F5F5, stop:1 #E0E0E0)",
        )

    def get_category_icon(self, kategori):
        icons = {
            "Nutrisi": "🥗",
            "Kebugaran": "💪",
            "Motivasi": "🎯",
        }
        return icons.get(kategori, "⭐")

    def get_kategori_style(self, kategori):
        styles = {
            "Nutrisi": """
                background-color: #4CAF50; color: white;
                padding: 6px 14px; border-radius: 15px; font-weight: bold;
            """,
            "Kebugaran": """
                background-color: #2196F3; color: white;
                padding: 6px 14px; border-radius: 15px; font-weight: bold;
            """,
            "Motivasi": """
                background-color: #FF9800; color: white;
                padding: 6px 14px; border-radius: 15px; font-weight: bold;
            """,
        }
        return styles.get(
            kategori,
            "background-color: #9E9E9E; color: white; padding: 6px 14px; "
            "border-radius: 15px; font-weight: bold;",
        )


class RekomendasiUI(QWidget):
    """Halaman Rekomendasi (I-11) dengan layout rapi & scroll penuh."""

    filter_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_filter = "Semua"
        self.view_mode = "grid"  # 'grid' atau 'list'
        self.all_recommendations = []
        self.filter_buttons = {}
        self.list_btn = None
        self.grid_btn = None
        self.setup_ui()

    # ====================== UI SETUP ======================

    def setup_ui(self):
        self.setStyleSheet("background-color: #F8F9FA;")

        # Root: scroll satu halaman penuh
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        page_scroll = QScrollArea()
        page_scroll.setWidgetResizable(True)
        page_scroll.setFrameShape(QFrame.Shape.NoFrame)
        page_scroll.setStyleSheet("""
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
                border-radius: 5px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #1976D2;
            }
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)
        root_layout.addWidget(page_scroll)

        page = QWidget()
        page_scroll.setWidget(page)

        main_layout = QVBoxLayout(page)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(24)

        # ---------- Header ----------
        header = QLabel("Rekomendasi")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        main_layout.addWidget(header)

        desc = QLabel(
            "Temukan kiat kesehatan personal dan pesan motivasi yang disesuaikan dengan "
            "tujuan dan kemajuan Anda. Rekomendasi ini dirancang untuk menginspirasi dan "
            "memandu Anda menuju pilihan yang lebih sehat."
        )
        desc.setWordWrap(True)
        desc.setFont(QFont("Segoe UI", 12))
        desc.setStyleSheet("color: #616161; line-height: 1.6;")
        main_layout.addWidget(desc)

        # ---------- Filter section ----------
        filter_frame = QFrame()
        filter_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 14px;
                padding: 18px 20px;
                border: 1px solid #E0E0E0;
            }
        """)
        filter_layout = QHBoxLayout(filter_frame)
        filter_layout.setSpacing(12)

        filter_label = QLabel("Filter berdasarkan kategori:")
        filter_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        filter_label.setStyleSheet("color: #212121;")
        filter_layout.addWidget(filter_label)

        categories = ["Semua", "Kebugaran", "Motivasi", "Nutrisi"]
        for cat in categories:
            btn = QPushButton(cat)
            btn.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setCheckable(True)
            btn.setFixedHeight(38)
            btn.clicked.connect(lambda checked, c=cat: self.on_filter_clicked(c))
            filter_layout.addWidget(btn)
            self.filter_buttons[cat] = btn

        # set default filter
        self.filter_buttons["Semua"].setChecked(True)
        self.update_filter_button_styles()

        filter_layout.addStretch()

        # View mode toggle buttons (list/grid)
        self.list_btn = QPushButton("☰")
        self.list_btn.setCheckable(True)
        self.list_btn.setFixedSize(40, 40)
        self.list_btn.setFont(QFont("Arial", 16))
        self.list_btn.clicked.connect(self.set_list_view)

        self.grid_btn = QPushButton("▦")
        self.grid_btn.setCheckable(True)
        self.grid_btn.setFixedSize(40, 40)
        self.grid_btn.setFont(QFont("Arial", 16))
        self.grid_btn.clicked.connect(self.set_grid_view)

        filter_layout.addWidget(self.list_btn)
        filter_layout.addWidget(self.grid_btn)

        # default ke grid aktif
        self.set_grid_view(initial=True)

        main_layout.addWidget(filter_frame)

        # ---------- Grid rekomendasi ----------
        grid_container = QWidget()
        self.grid_layout = QGridLayout(grid_container)
        self.grid_layout.setSpacing(25)
        self.grid_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        main_layout.addWidget(grid_container)

        # stretch bawah supaya tidak terlalu nempel
        main_layout.addStretch()

        # Data dummy awal
        self.load_sample_recommendations()

    # ==================== FILTER BUTTONS ====================

    def get_filter_button_style(self, active: bool) -> str:
        if active:
            return """
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    border-radius: 20px;
                    padding: 8px 22px;
                }
                QPushButton:hover {
                    background-color: #1976D2;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: #F5F5F5;
                    color: #424242;
                    border: 2px solid #E0E0E0;
                    border-radius: 20px;
                    padding: 8px 22px;
                }
                QPushButton:hover {
                    background-color: #E0E0E0;
                    border: 2px solid #BDBDBD;
                }
            """

    def update_filter_button_styles(self):
        for cat, btn in self.filter_buttons.items():
            is_active = (cat == self.current_filter)
            btn.setStyleSheet(self.get_filter_button_style(is_active))
            btn.setChecked(is_active)

    def on_filter_clicked(self, category: str):
        self.current_filter = category
        self.update_filter_button_styles()
        self.filter_recommendations(category)
        self.filter_changed.emit(category)

    # ==================== VIEW TOGGLE ====================

    def get_view_toggle_style(self, active: bool) -> str:
        if active:
            return """
                QPushButton {
                    background-color: #2196F3;
                    color: #FFFFFF;
                    border: none;
                    border-radius: 10px;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: #E0E0E0;
                    color: #424242;
                    border: none;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    background-color: #BDBDBD;
                }
            """

    def set_list_view(self, initial: bool = False):
        self.view_mode = "list"
        if self.list_btn and self.grid_btn:
            self.list_btn.setChecked(True)
            self.grid_btn.setChecked(False)
            self.list_btn.setStyleSheet(self.get_view_toggle_style(True))
            self.grid_btn.setStyleSheet(self.get_view_toggle_style(False))
        if not initial:
            # refresh tampilan sesuai view_mode
            self.filter_recommendations(self.current_filter)

    def set_grid_view(self, initial: bool = False):
        self.view_mode = "grid"
        if self.list_btn and self.grid_btn:
            self.grid_btn.setChecked(True)
            self.list_btn.setChecked(False)
            self.grid_btn.setStyleSheet(self.get_view_toggle_style(True))
            self.list_btn.setStyleSheet(self.get_view_toggle_style(False))
        if not initial:
            self.filter_recommendations(self.current_filter)

    # ==================== DATA & DISPLAY ====================

    def load_sample_recommendations(self):
        self.all_recommendations = [
            {
                "judul": "Tingkatkan Asupan Zat Besi",
                "kategori": "Nutrisi",
                "deskripsi": (
                    "Pertimbangkan untuk menambahkan makanan kaya zat besi ke dalam "
                    "makanan Anda, seperti bayam, daging tanpa lemak, dan kacang-kacangan."
                ),
            },
            {
                "judul": "Coba Latihan Interval",
                "kategori": "Kebugaran",
                "deskripsi": (
                    "Anda telah konsisten mencapai durasi lari. Tingkatkan dengan latihan "
                    "interval intensitas tinggi (HIIT)."
                ),
            },
            {
                "judul": "Rayakan Kemenangan Mikro",
                "kategori": "Motivasi",
                "deskripsi": (
                    "Jangan lupa merayakan kemajuan Anda! Mencapai 5 dari 7 target tidur "
                    "mingguan adalah progres fantastis."
                ),
            },
            {
                "judul": "Hidrasi yang Optimal",
                "kategori": "Nutrisi",
                "deskripsi": (
                    "Pastikan minum cukup air sepanjang hari. Targetkan minimal 8 gelas "
                    "per hari untuk fungsi tubuh optimal."
                ),
            },
            {
                "judul": "Peregangan Pagi",
                "kategori": "Kebugaran",
                "deskripsi": (
                    "Mulai hari dengan sesi peregangan 10 menit. Ini meningkatkan "
                    "fleksibilitas dan mengurangi risiko cedera."
                ),
            },
            {
                "judul": "Tetap Termotivasi",
                "kategori": "Motivasi",
                "deskripsi": (
                    "Ingat mengapa Anda memulai perjalanan kesehatan ini. Visualisasikan "
                    "tujuan Anda setiap hari."
                ),
            },
        ]
        self.display_recommendations(self.all_recommendations)

    def display_recommendations(self, recommendations):
        # bersihkan dulu layout
        for i in reversed(range(self.grid_layout.count())):
            item = self.grid_layout.itemAt(i)
            w = item.widget()
            if w:
                w.setParent(None)

        # jumlah kolom tergantung view_mode
        max_cols = 1 if self.view_mode == "list" else 3
        full_width = (self.view_mode == "list")

        for idx, rec in enumerate(recommendations):
            row = idx // max_cols
            col = idx % max_cols

            card = RekomendasiCard(
                rec["judul"],
                rec["kategori"],
                rec["deskripsi"],
                full_width=full_width,
            )
            card.apply_layout_mode(full_width)
            self.grid_layout.addWidget(card, row, col)

    def filter_recommendations(self, category: str):
        if category == "Semua":
            filtered = self.all_recommendations
        else:
            filtered = [
                r for r in self.all_recommendations if r["kategori"] == category
            ]
        self.display_recommendations(filtered)

    def update_recommendations(self, recommendations_list):
        """Bisa dipanggil dari controller untuk meng-update data rekomendasi."""
        self.all_recommendations = recommendations_list
        self.filter_recommendations(self.current_filter)


# Quick test mandiri
if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication
    import sys

    app = QApplication(sys.argv)
    w = RekomendasiUI()
    w.show()
    sys.exit(app.exec())
