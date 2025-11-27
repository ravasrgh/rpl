from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea, QGridLayout,
    QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor
from views.components import BackButton


class RekomendasiCard(QFrame):
    """Widget kartu untuk satu rekomendasi dengan desain modern & shadow."""
    def __init__(self, judul, kategori, deskripsi, full_width=False):
        super().__init__()
        self.judul = judul
        self.kategori = kategori
        self.deskripsi = deskripsi
        self.full_width = full_width
        self.setup_ui()

    def setup_ui(self):
        # Container Style
        self.setObjectName("CardFrame")
        self.setStyleSheet("""
            QFrame#CardFrame {
                background-color: white;
                border-radius: 20px;
                border: 1px solid #F0F0F0;
            }
            QFrame#CardFrame:hover {
                border: 1px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)
        
        # Efek Bayangan (Shadow)
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 15)) # Hitam transparan halus
        shadow.setOffset(0, 4)
        self.setGraphicsEffect(shadow)

        # Ukuran default
        self.setMaximumWidth(380)
        self.setMinimumHeight(340)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # --- Header Gambar (Gradient) ---
        image_container = QFrame()
        image_container.setFixedHeight(150)
        gradient = self.get_category_gradient(self.kategori)
        image_container.setStyleSheet(f"""
            QFrame {{
                background: {gradient};
                border-top-left-radius: 20px;
                border-top-right-radius: 20px;
                border-bottom-left-radius: 0px;
                border-bottom-right-radius: 0px;
                border: none;
            }}
        """)
        
        # Layout icon di tengah header
        image_layout = QVBoxLayout(image_container)
        image_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Lingkaran pembungkus ikon agar lebih estetik
        icon_circle = QLabel(self.get_category_icon(self.kategori))
        icon_circle.setFixedSize(80, 80)
        icon_circle.setFont(QFont("Segoe UI Emoji", 40))
        icon_circle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_circle.setStyleSheet("""
            background-color: rgba(255, 255, 255, 0.4);
            border-radius: 40px;
        """)
        image_layout.addWidget(icon_circle)

        layout.addWidget(image_container)

        # --- Area Konten ---
        content = QWidget()
        content.setStyleSheet("background-color: transparent; border: none;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(24, 20, 24, 24)
        content_layout.setSpacing(12)

        # Badge Kategori
        badge_container = QHBoxLayout()
        badge_container.setAlignment(Qt.AlignmentFlag.AlignLeft)
        
        kategori_label = QLabel(self.kategori)
        kategori_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        kategori_label.setStyleSheet(self.get_kategori_style(self.kategori))
        kategori_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        kategori_label.setFixedHeight(26)
        # Padding horizontal pada badge
        kategori_label.setContentsMargins(10, 0, 10, 0) 
        
        badge_container.addWidget(kategori_label)
        content_layout.addLayout(badge_container)

        # Judul
        judul_label = QLabel(self.judul)
        judul_label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        judul_label.setWordWrap(True)
        judul_label.setStyleSheet("color: #263238; line-height: 1.2; margin-top: 4px;")
        content_layout.addWidget(judul_label)

        # Deskripsi
        desc_label = QLabel(self.deskripsi)
        desc_label.setFont(QFont("Segoe UI", 10))
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #546E7A; line-height: 1.5;")
        content_layout.addWidget(desc_label)

        content_layout.addStretch()
        layout.addWidget(content)

    def apply_layout_mode(self, full_width: bool):
        """Dipanggil dari luar untuk menyesuaikan ukuran kartu (grid vs list)."""
        self.full_width = full_width
        if full_width:
            self.setMaximumWidth(9999)
            self.setMinimumHeight(180)
            # Ubah layout jadi horizontal jika list view (opsional, disini tetap vertikal tapi lebar)
        else:
            self.setMaximumWidth(380)
            self.setMinimumHeight(340)

    def get_category_gradient(self, kategori):
        # Warna gradient yang lebih soft dan modern
        gradients = {
            "Nutrisi": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #66BB6A, stop:1 #A5D6A7)", # Hijau Segar
            "Kebugaran": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #42A5F5, stop:1 #90CAF9)", # Biru Langit
            "Motivasi": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #FFA726, stop:1 #FFCC80)", # Orange Hangat
        }
        return gradients.get(
            kategori,
            "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #BDBDBD, stop:1 #EEEEEE)",
        )

    def get_category_icon(self, kategori):
        icons = {
            "Nutrisi": "🥗",
            "Kebugaran": "⚡", # Ganti icon otot dengan petir/sepatu agar lebih universal
            "Motivasi": "🎯",
        }
        return icons.get(kategori, "⭐")

    def get_kategori_style(self, kategori):
        # Style badge yang lebih flat
        styles = {
            "Nutrisi": "background-color: #E8F5E9; color: #2E7D32; border-radius: 13px;",
            "Kebugaran": "background-color: #E3F2FD; color: #1565C0; border-radius: 13px;",
            "Motivasi": "background-color: #FFF3E0; color: #EF6C00; border-radius: 13px;",
        }
        return styles.get(
            kategori,
            "background-color: #EEEEEE; color: #616161; border-radius: 13px;",
        )


class RekomendasiUI(QWidget):
    """Halaman Rekomendasi (I-11) dengan layout rapi & scroll penuh."""

    filter_changed = pyqtSignal(str)
    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_filter = "Semua"
        self.view_mode = "grid"
        self.all_recommendations = []
        self.filter_buttons = {}
        self.list_btn = None
        self.grid_btn = None
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("background-color: #F8F9FA;") # Background halaman sedikit abu-abu

        # Root: scroll satu halaman penuh
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        page_scroll = QScrollArea()
        page_scroll.setWidgetResizable(True)
        page_scroll.setFrameShape(QFrame.Shape.NoFrame)
        # Style scrollbar tetap sesuai permintaan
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
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(30)

        # ---------- Header ----------
        header_container = QWidget()
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(0,0,0,0)
        header_layout.setSpacing(20)

        back_btn = BackButton()
        back_btn.clicked.connect(self.back_clicked.emit)
        header_layout.addWidget(back_btn)
        
        header = QLabel("Rekomendasi")
        header.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        header.setStyleSheet("color: #263238;")
        header_layout.addWidget(header)
        header_layout.addStretch()

        main_layout.addWidget(header_container)

        desc = QLabel(
            "Temukan kiat kesehatan personal dan pesan motivasi yang disesuaikan dengan "
            "tujuan dan kemajuan Anda."
        )
        desc.setWordWrap(True)
        desc.setFont(QFont("Segoe UI", 12))
        desc.setStyleSheet("color: #78909C; margin-bottom: 10px;")
        main_layout.addWidget(desc)

        # ---------- Filter Bar (Floating Look) ----------
        filter_frame = QFrame()
        # Desain filter bar tanpa border kotak, lebih bersih
        filter_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 16px;
            }
        """)
        # Tambahkan shadow ke filter bar juga
        shadow_filter = QGraphicsDropShadowEffect(self)
        shadow_filter.setBlurRadius(15)
        shadow_filter.setColor(QColor(0, 0, 0, 8))
        shadow_filter.setOffset(0, 2)
        filter_frame.setGraphicsEffect(shadow_filter)

        filter_layout = QHBoxLayout(filter_frame)
        filter_layout.setContentsMargins(20, 15, 20, 15)
        filter_layout.setSpacing(15)

        filter_label = QLabel("Kategori:")
        filter_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        filter_label.setStyleSheet("color: #37474F;")
        filter_layout.addWidget(filter_label)

        categories = ["Semua", "Kebugaran", "Motivasi", "Nutrisi"]
        for cat in categories:
            btn = QPushButton(cat)
            btn.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setCheckable(True)
            btn.setFixedHeight(36)
            btn.clicked.connect(lambda checked, c=cat: self.on_filter_clicked(c))
            filter_layout.addWidget(btn)
            self.filter_buttons[cat] = btn

        self.filter_buttons["Semua"].setChecked(True)
        self.update_filter_button_styles()

        filter_layout.addStretch()

        # View mode toggle (List/Grid)
        # Menggunakan teks/emoji unicode yang lebih rapi
        self.list_btn = QPushButton("☰ List")
        self.list_btn.setCheckable(True)
        self.list_btn.setFixedSize(70, 36)
        self.list_btn.setFont(QFont("Segoe UI", 9))
        self.list_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.list_btn.clicked.connect(self.set_list_view)

        self.grid_btn = QPushButton("▦ Grid")
        self.grid_btn.setCheckable(True)
        self.grid_btn.setFixedSize(70, 36)
        self.grid_btn.setFont(QFont("Segoe UI", 9))
        self.grid_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.grid_btn.clicked.connect(self.set_grid_view)

        filter_layout.addWidget(self.list_btn)
        filter_layout.addWidget(self.grid_btn)

        self.set_grid_view(initial=True)

        main_layout.addWidget(filter_frame)

        # ---------- Grid rekomendasi Container ----------
        # Container ini transparan, cards di dalamnya yang punya background
        grid_container = QWidget()
        self.grid_layout = QGridLayout(grid_container)
        self.grid_layout.setContentsMargins(5, 10, 5, 10) # Margin untuk shadow
        self.grid_layout.setSpacing(30)
        self.grid_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        main_layout.addWidget(grid_container)
        main_layout.addStretch()

        # Data dummy
        self.load_sample_recommendations()

    # ==================== STYLES & LOGIC ====================

    def get_filter_button_style(self, active: bool) -> str:
        if active:
            return """
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    border-radius: 18px;
                    padding: 0 20px;
                }
                QPushButton:hover { background-color: #1E88E5; }
            """
        else:
            return """
                QPushButton {
                    background-color: transparent;
                    color: #78909C;
                    border: 1px solid #CFD8DC;
                    border-radius: 18px;
                    padding: 0 20px;
                }
                QPushButton:hover {
                    background-color: #F5F5F5;
                    color: #212121;
                    border: 1px solid #BDBDBD;
                }
            """

    def get_view_toggle_style(self, active: bool) -> str:
        if active:
            return """
                QPushButton {
                    background-color: #E3F2FD;
                    color: #1976D2;
                    border: 1px solid #2196F3;
                    border-radius: 8px;
                    font-weight: bold;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: transparent;
                    color: #9E9E9E;
                    border: 1px solid #E0E0E0;
                    border-radius: 8px;
                }
                QPushButton:hover { background-color: #F5F5F5; }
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

    def set_list_view(self, initial: bool = False):
        self.view_mode = "list"
        if self.list_btn and self.grid_btn:
            self.list_btn.setChecked(True)
            self.grid_btn.setChecked(False)
            self.list_btn.setStyleSheet(self.get_view_toggle_style(True))
            self.grid_btn.setStyleSheet(self.get_view_toggle_style(False))
        if not initial:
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

    def load_sample_recommendations(self):
        self.all_recommendations = [
            {
                "judul": "Tingkatkan Asupan Zat Besi",
                "kategori": "Nutrisi",
                "deskripsi": "Pertimbangkan untuk menambahkan makanan kaya zat besi seperti bayam dan daging tanpa lemak.",
            },
            {
                "judul": "Coba Latihan Interval",
                "kategori": "Kebugaran",
                "deskripsi": "Tingkatkan performa kardiovaskular Anda dengan latihan interval intensitas tinggi (HIIT).",
            },
            {
                "judul": "Rayakan Kemenangan Mikro",
                "kategori": "Motivasi",
                "deskripsi": "Mencapai 5 dari 7 target tidur mingguan adalah progres fantastis. Teruskan!",
            },
            {
                "judul": "Hidrasi yang Optimal",
                "kategori": "Nutrisi",
                "deskripsi": "Targetkan minimal 8 gelas per hari untuk fungsi tubuh optimal dan kulit yang sehat.",
            },
            {
                "judul": "Peregangan Pagi",
                "kategori": "Kebugaran",
                "deskripsi": "Mulai hari dengan sesi peregangan 10 menit untuk meningkatkan fleksibilitas.",
            },
            {
                "judul": "Visualisasi Tujuan",
                "kategori": "Motivasi",
                "deskripsi": "Ingat mengapa Anda memulai. Visualisasikan hasil akhir setiap pagi.",
            },
        ]
        self.display_recommendations(self.all_recommendations)

    def display_recommendations(self, recommendations):
        # Hapus widget lama
        for i in reversed(range(self.grid_layout.count())):
            item = self.grid_layout.itemAt(i)
            w = item.widget()
            if w:
                w.setParent(None)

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
            filtered = [r for r in self.all_recommendations if r["kategori"] == category]
        self.display_recommendations(filtered)

    def update_recommendations(self, recommendations_list):
        self.all_recommendations = recommendations_list
        self.filter_recommendations(self.current_filter)

if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication
    import sys
    app = QApplication(sys.argv)
    w = RekomendasiUI()
    w.resize(1200, 800)
    w.show()
    sys.exit(app.exec())