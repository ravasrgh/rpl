from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QTableWidget, QTableWidgetItem,
    QHeaderView, QCheckBox, QFrame, QComboBox, QDialog,
    QDialogButtonBox, QFormLayout, QScrollArea, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor


# ===================== DIALOG FILTER =====================

class FilterDialog(QDialog):
    """Dialog untuk filter mentor berdasarkan rating dan spesialisasi"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Filter Mentor")
        self.setMinimumWidth(430)
        self.setStyleSheet("""
            QDialog {
                background-color: #F8F9FA;
            }
        """)
        self.setup_ui()

    def combo_style(self) -> str:
        # style bersama untuk semua QComboBox di dialog, termasuk popup list-nya
        return """
            QComboBox {
                padding: 8px 10px;
                border: 2px solid #2196F3;
                border-radius: 8px;
                background-color: #FFFFFF;
                font-size: 11pt;
                color: #212121;
            }
            QComboBox:hover {
                border: 2px solid #1976D2;
            }
            QComboBox::drop-down {
                border: none;
                width: 26px;
            }
            /* dropdown list */
            QComboBox QAbstractItemView {
                background-color: #FFFFFF;
                color: #212121;
                selection-background-color: #E3F2FD;
                selection-color: #0D47A1;
                border: 1px solid #BDBDBD;
            }
        """

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(18)
        layout.setContentsMargins(24, 20, 24, 20)

        # Title
        title = QLabel("🔍 Filter Pencarian Mentor")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        layout.addWidget(title)

        # Form
        form_layout = QFormLayout()
        form_layout.setSpacing(14)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        label_style = "color: #212121; font-size: 12pt; font-weight: 600;"

        # Spesialisasi
        self.spesialisasi_combo = QComboBox()
        self.spesialisasi_combo.setFont(QFont("Segoe UI", 11))
        self.spesialisasi_combo.addItems([
            "Semua Spesialisasi",
            "Fat Loss & Metabolik",
            "Muscle & Strength",
            "Running Coach",
            "Weightlifting & Power",
            "Yoga & Breathwork",
            "Combat Fitness",
            "Nutrition Coaching",
            "Sports Specific",
            "Calisthenics",
            "Gym Specialist"
        ])
        self.spesialisasi_combo.setStyleSheet(self.combo_style())
        spes_label = QLabel("Spesialisasi:")
        spes_label.setStyleSheet(label_style)
        form_layout.addRow(spes_label, self.spesialisasi_combo)

        # Rating
        self.rating_combo = QComboBox()
        self.rating_combo.setFont(QFont("Segoe UI", 11))
        self.rating_combo.addItems([
            "Semua Rating",
            "5.0 ⭐⭐⭐⭐⭐",
            "4.5+ ⭐⭐⭐⭐",
            "4.0+ ⭐⭐⭐",
        ])
        self.rating_combo.setStyleSheet(self.combo_style())
        rating_label = QLabel("Rating Minimum:")
        rating_label.setStyleSheet(label_style)
        form_layout.addRow(rating_label, self.rating_combo)

        # Ketersediaan
        self.ketersediaan_combo = QComboBox()
        self.ketersediaan_combo.setFont(QFont("Segoe UI", 11))
        self.ketersediaan_combo.addItems([
            "Semua",
            "Tersedia",
            "Hampir Penuh",
            "Penuh"
        ])
        self.ketersediaan_combo.setStyleSheet(self.combo_style())
        ket_label = QLabel("Ketersediaan:")
        ket_label.setStyleSheet(label_style)
        form_layout.addRow(ket_label, self.ketersediaan_combo)

        layout.addLayout(form_layout)

        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Apply |
            QDialogButtonBox.StandardButton.Reset |
            QDialogButtonBox.StandardButton.Cancel
        )
        button_box.button(QDialogButtonBox.StandardButton.Apply).setText("Terapkan")
        button_box.button(QDialogButtonBox.StandardButton.Reset).setText("Reset")
        button_box.button(QDialogButtonBox.StandardButton.Cancel).setText("Batal")

        button_box.setStyleSheet("""
            QPushButton {
                padding: 8px 18px;
                font-size: 11pt;
                font-weight: 600;
                border-radius: 8px;
                background-color: #E0E0E0;
            }
            QPushButton:hover {
                background-color: #D5D5D5;
            }
            QPushButton[text="Terapkan"] {
                background-color: #2196F3;
                color: white;
            }
            QPushButton[text="Terapkan"]:hover {
                background-color: #1976D2;
            }
        """)
        button_box.clicked.connect(self.handle_button)
        layout.addWidget(button_box)

    def handle_button(self, button):
        role = self.sender().buttonRole(button)
        if role == QDialogButtonBox.ButtonRole.ApplyRole:
            self.accept()
        elif role == QDialogButtonBox.ButtonRole.ResetRole:
            self.reset_filters()
        else:
            self.reject()

    def reset_filters(self):
        self.spesialisasi_combo.setCurrentIndex(0)
        self.rating_combo.setCurrentIndex(0)
        self.ketersediaan_combo.setCurrentIndex(0)

    def get_filters(self):
        return {
            "spesialisasi": self.spesialisasi_combo.currentText(),
            "rating": self.rating_combo.currentText(),
            "ketersediaan": self.ketersediaan_combo.currentText()
        }


# ===================== DIALOG DETAIL MENTOR =====================

class MentorDetailDialog(QDialog):
    """Dialog detail mentor yang muncul dari tombol 'Lihat Detail'."""

    def __init__(self, mentor: dict, parent=None):
        super().__init__(parent)
        self.mentor = mentor
        self.setWindowTitle(f"Detail Mentor - {mentor.get('nama', '')}")
        self.setMinimumWidth(480)
        self.setStyleSheet("""
            QDialog {
                background-color: #F8F9FA;
            }
        """)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 20)
        layout.setSpacing(18)

        # Header
        title = QLabel("👨‍🏫 Detail Mentor")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        layout.addWidget(title)

        # Card utama
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 14px;
                border: 1px solid #E0E0E0;
            }
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 16, 20, 16)
        card_layout.setSpacing(10)

        # Nama besar
        name_label = QLabel(self.mentor.get("nama", ""))
        name_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        name_label.setStyleSheet("color: #212121;")
        card_layout.addWidget(name_label)

        # Spesialisasi & rating & kuota
        info_layout = QHBoxLayout()
        info_layout.setSpacing(20)

        spec_label = QLabel(f"🧩 Spesialisasi: {self.mentor.get('spesialisasi', '-')}")
        spec_label.setFont(QFont("Segoe UI", 11))
        spec_label.setStyleSheet("color: #424242;")
        info_layout.addWidget(spec_label)

        rating = self.mentor.get("rating", "0")
        rating_label = QLabel(f"⭐ Rating: {rating}/5.0")
        rating_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        rating_label.setStyleSheet("color: #F57C00;")
        info_layout.addWidget(rating_label)

        kuota = self.mentor.get("kuota", "-")
        kuota_label = QLabel(f"👥 Kuota: {kuota}")
        kuota_label.setFont(QFont("Segoe UI", 11))
        kuota_label.setStyleSheet("color: #424242;")
        info_layout.addWidget(kuota_label)

        info_layout.addStretch()
        card_layout.addLayout(info_layout)

        # Deskripsi singkat
        desc = QLabel(
            "Mentor ini berpengalaman membantu klien mencapai tujuan kesehatan dan kebugaran "
            "melalui program latihan yang terstruktur dan bisa disesuaikan dengan kebutuhanmu."
        )
        desc.setWordWrap(True)
        desc.setFont(QFont("Segoe UI", 11))
        desc.setStyleSheet("color: #616161; margin-top: 6px;")
        card_layout.addWidget(desc)

        layout.addWidget(card)

        # Buttons
        btn_box = QDialogButtonBox()
        btn_pilih = QPushButton("✅ Pilih Mentor Ini")
        btn_tutup = QPushButton("Tutup")

        for b in (btn_pilih, btn_tutup):
            b.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.setFixedHeight(40)

        btn_pilih.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border-radius: 10px;
                padding: 0 24px;
            }
            QPushButton:hover {
                background-color: #43A047;
            }
        """)
        btn_tutup.setStyleSheet("""
            QPushButton {
                background-color: #E0E0E0;
                color: #212121;
                border-radius: 10px;
                padding: 0 22px;
            }
            QPushButton:hover {
                background-color: #D5D5D5;
            }
        """)

        btn_box.addButton(btn_tutup, QDialogButtonBox.ButtonRole.RejectRole)
        btn_box.addButton(btn_pilih, QDialogButtonBox.ButtonRole.AcceptRole)

        btn_box.accepted.connect(self.accept)
        btn_box.rejected.connect(self.reject)

        layout.addWidget(btn_box)


# ===================== HALAMAN DAFTAR MENTOR =====================

class DaftarMentorUI(QWidget):
    """Halaman Daftar Mentor (I-08) - rapi & elegan"""

    mentor_selected = pyqtSignal(list)
    filter_changed = pyqtSignal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_mentors = set()
        self.all_mentors = []
        self.current_filters = {}
        self.setup_ui()

    def setup_ui(self):
        # Root + scroll agar bisa digeser
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        # samakan style scrollbar dengan halaman UI lain
        scroll.setStyleSheet("""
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
            /* horizontal scrollbar disembunyikan */
            QScrollBar:horizontal {
                height: 0;
            }
        """)

        root_layout.addWidget(scroll)

        content = QWidget()
        scroll.setWidget(content)

        main_layout = QVBoxLayout(content)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(22)

        self.setStyleSheet("background-color: #F8F9FA;")

        # ===== Header =====
        header = QLabel("Mentor")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        main_layout.addWidget(header)

        # ===== Info cards (diperkecil) =====
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(18)

        card1 = self.create_info_card("Total Mentor Tersedia", "100 Mentor",
                                      "#2196F3", "🧑‍🏫")
        cards_layout.addWidget(card1)

        card2 = self.create_info_card("Over 50+", "Different Specialist",
                                      "#4CAF50", "⭐")
        cards_layout.addWidget(card2)

        main_layout.addLayout(cards_layout)

        # ===== Promo text =====
        promo = QLabel("🏃‍♂️ Temukan Mentor Latihanmu !")
        promo.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        promo.setStyleSheet("color: #FF5722; margin-top: 6px;")
        main_layout.addWidget(promo)

        # ===== Search + Filter bar =====
        search_frame = QFrame()
        search_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 14px;
                border: 2px solid #E0E0E0;
            }
        """)
        search_outer_layout = QVBoxLayout(search_frame)
        search_outer_layout.setContentsMargins(18, 12, 18, 12)
        search_outer_layout.setSpacing(8)

        search_layout = QHBoxLayout()
        search_layout.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Cari Mentor...")
        self.search_input.setFont(QFont("Segoe UI", 12))
        self.search_input.setFixedHeight(40)
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 0 14px;
                border: 2px solid #E0E0E0;
                border-radius: 10px;
                background-color: #F5F5F5;
                color: #212121;
            }
            QLineEdit:focus {
                border: 2px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)
        self.search_input.textChanged.connect(self.on_search_changed)

        filter_btn = QPushButton("🔽 Filter")
        filter_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        filter_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        filter_btn.setFixedHeight(40)
        filter_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0 24px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
        """)
        filter_btn.clicked.connect(self.show_filter_dialog)

        search_layout.addWidget(self.search_input, stretch=1)
        search_layout.addWidget(filter_btn)
        search_outer_layout.addLayout(search_layout)
        main_layout.addWidget(search_frame)

        # ===== Table card =====
        table_card = QFrame()
        table_card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 14px;
                border: 1px solid #E0E0E0;
            }
        """)
        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(16, 16, 16, 16)
        table_layout.setSpacing(10)

        table_title = QLabel("📋 Daftar Mentor")
        table_title.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        table_title.setStyleSheet("color: #212121;")
        table_layout.addWidget(table_title)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(
            ["✓", "Nama Mentor", "Spesialisasi", "Kuota", "Rating", "Aksi"]
        )

        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 2px solid #BDBDBD;
                border-radius: 10px;
                gridline-color: #E0E0E0;
                font-size: 12pt;
            }
            QTableWidget::item {
                padding: 18px 12px;
                color: #212121;
                background-color: white;
                border-bottom: 1px solid #E0E0E0;
            }
            QTableWidget::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
            QHeaderView::section {
                background-color: #2196F3;
                color: white;
                padding: 16px 12px;
                border: none;
                border-bottom: 2px solid #1976D2;
                font-weight: bold;
                font-size: 13pt;
                text-align: center;
            }
        """)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Fixed)

        self.table.setColumnWidth(0, 52)
        self.table.setColumnWidth(5, 220)  # lebih lebar agar tombol lega

        self.table.setAlternatingRowColors(False)
        self.table.verticalHeader().setVisible(False)
        # tinggi baris dibuat lebih besar supaya tombol tidak kepotong
        self.table.verticalHeader().setDefaultSectionSize(70)

        # scroll vertikal internal dimatikan
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        self.load_sample_mentors()
        self.adjust_table_height()

        table_layout.addWidget(self.table)
        main_layout.addWidget(table_card)

        # ===== Tombol Pilih Mentor Terpilih =====
        submit_btn = QPushButton("✅ Pilih Mentor Terpilih")
        submit_btn.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        submit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        submit_btn.setFixedHeight(50)
        submit_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 0 40px;
            }
            QPushButton:hover {
                background-color: #43A047;
            }
        """)
        submit_btn.clicked.connect(self.on_submit_selection)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(submit_btn)
        main_layout.addLayout(btn_layout)
        main_layout.addStretch()

    # ---------- Helper UI ----------

    def create_info_card(self, title, value, color, icon=""):
        card = QFrame()
        card.setFixedHeight(150)
        card.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                    stop:0 {color}, stop:1 {self.darken_color(color)});
                border-radius: 20px;
            }}
        """)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(18, 12, 18, 12)
        layout.setSpacing(14)

        if icon:
            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 30))
            icon_label.setStyleSheet("color: white;")
            layout.addWidget(icon_label)

        text_layout = QVBoxLayout()
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 11))
        title_label.setStyleSheet("color: rgba(255,255,255,0.9);")

        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        value_label.setStyleSheet("color: #FFFFFF;")

        text_layout.addWidget(title_label)
        text_layout.addWidget(value_label)
        text_layout.addStretch()

        layout.addLayout(text_layout)
        layout.addStretch()
        return card

    def darken_color(self, hex_color):
        c = QColor(hex_color)
        return c.darker(125).name()

    # ---------- Data & tabel ----------

    def load_sample_mentors(self):
        self.all_mentors = [
            {"id": 1, "nama": "Fayyaz Akmal", "spesialisasi": "Fat Loss & Metabolik", "kuota": "4/5", "rating": "5.0"},
            {"id": 2, "nama": "A. Fawwaz", "spesialisasi": "Muscle & Strength", "kuota": "5/5", "rating": "4.0"},
            {"id": 3, "nama": "Fawwaz Azzam", "spesialisasi": "Running Coach", "kuota": "0/5", "rating": "5.0"},
            {"id": 4, "nama": "Akmal Lauda", "spesialisasi": "Weightlifting & Power", "kuota": "3/4", "rating": "4.5"},
            {"id": 5, "nama": "Nathanael Gunawan", "spesialisasi": "Yoga & Breathwork", "kuota": "0/2", "rating": "4.5"},
            {"id": 6, "nama": "Muhammad Faiz", "spesialisasi": "Combat Fitness", "kuota": "3/5", "rating": "4.0"},
            {"id": 7, "nama": "Alfada Dharma", "spesialisasi": "Nutrition Coaching", "kuota": "1/2", "rating": "4.5"},
            {"id": 8, "nama": "Rava Khoman", "spesialisasi": "Sports Specific", "kuota": "3/3", "rating": "5.0"},
            {"id": 9, "nama": "Tuah Saragih", "spesialisasi": "Calisthenics", "kuota": "5/6", "rating": "5.0"},
            {"id": 10, "nama": "Rafif Farras", "spesialisasi": "Gym Specialist", "kuota": "1/4", "rating": "5.0"},
        ]
        self.display_mentors(self.all_mentors)

    def adjust_table_height(self):
        vh = self.table.verticalHeader()
        hh = self.table.horizontalHeader()
        # tambahkan margin ekstra supaya cell-widget (tombol) tidak kepotong
        total_height = vh.length() + hh.height() + 18
        self.table.setMinimumHeight(total_height)
        self.table.setMaximumHeight(total_height)

    def display_mentors(self, mentors):
        self.table.setRowCount(len(mentors))
        self.table.clearContents()

        for row, mentor in enumerate(mentors):
            # Checkbox
            checkbox = QCheckBox()
            checkbox.setStyleSheet("""
                QCheckBox::indicator {
                    width: 20px;
                    height: 20px;
                    border: 2px solid #2196F3;
                    border-radius: 4px;
                    background-color: white;
                }
                QCheckBox::indicator:checked {
                    background-color: #2196F3;
                    image: url();
                }
            """)
            checkbox_widget = QWidget()
            checkbox_widget.setStyleSheet("background-color: white;")
            cb_layout = QHBoxLayout(checkbox_widget)
            cb_layout.addWidget(checkbox)
            cb_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            cb_layout.setContentsMargins(0, 0, 0, 0)
            self.table.setCellWidget(row, 0, checkbox_widget)

            checkbox.stateChanged.connect(
                lambda state, m_id=mentor["id"]: self.on_checkbox_changed(m_id, state)
            )

            # Nama
            nama_item = QTableWidgetItem(mentor["nama"])
            nama_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            nama_item.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
            nama_item.setForeground(QColor("#212121"))
            self.table.setItem(row, 1, nama_item)

            # Spesialisasi
            spec_item = QTableWidgetItem(mentor["spesialisasi"])
            spec_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            spec_item.setFont(QFont("Segoe UI", 12))
            spec_item.setForeground(QColor("#424242"))
            self.table.setItem(row, 2, spec_item)

            # Kuota
            kuota_item = QTableWidgetItem(mentor["kuota"])
            kuota_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            kuota_item.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            kuota_parts = mentor["kuota"].split("/")
            if len(kuota_parts) == 2:
                cur = int(kuota_parts[0])
                total = int(kuota_parts[1])
                if cur >= total:
                    kuota_item.setForeground(QColor("#C62828"))
                elif cur > total * 0.7:
                    kuota_item.setForeground(QColor("#EF6C00"))
                else:
                    kuota_item.setForeground(QColor("#2E7D32"))
            self.table.setItem(row, 3, kuota_item)

            # Rating
            rating_item = QTableWidgetItem(f"⭐ {mentor['rating']}/5.0")
            rating_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            rating_item.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            rating_item.setForeground(QColor("#F57C00"))
            self.table.setItem(row, 4, rating_item)

            # Tombol Aksi
            button_widget = QWidget()
            button_widget.setStyleSheet("background-color: white;")
            b_layout = QHBoxLayout(button_widget)
            b_layout.setContentsMargins(4, 4, 4, 4)
            b_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            detail_btn = QPushButton("Lihat Detail")
            detail_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            detail_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            detail_btn.setFixedHeight(36)
            detail_btn.setMinimumWidth(130)
            detail_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
            detail_btn.setStyleSheet("""
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    border-radius: 10px;
                    padding: 0 18px;
                }
                QPushButton:hover {
                    background-color: #1976D2;
                }
            """)
            detail_btn.clicked.connect(
                lambda checked, m=mentor: self.show_mentor_detail(m)
            )
            b_layout.addWidget(detail_btn)
            self.table.setCellWidget(row, 5, button_widget)

        self.adjust_table_height()

    # ---------- Interaksi ----------

    def on_checkbox_changed(self, mentor_id, state):
        if state == Qt.CheckState.Checked.value:
            self.selected_mentors.add(mentor_id)
        else:
            self.selected_mentors.discard(mentor_id)

    def on_submit_selection(self):
        if self.selected_mentors:
            self.mentor_selected.emit(list(self.selected_mentors))
        else:
            pass

    def on_search_changed(self, text):
        search = text.lower().strip()
        for row in range(self.table.rowCount()):
            nama_item = self.table.item(row, 1)
            spec_item = self.table.item(row, 2)
            if not nama_item or not spec_item:
                continue
            nama = nama_item.text().lower()
            spec = spec_item.text().lower()
            match = (search in nama) or (search in spec)
            self.table.setRowHidden(row, not match)

    def show_filter_dialog(self):
        dialog = FilterDialog(self)
        if dialog.exec():
            filters = dialog.get_filters()
            self.current_filters = filters
            self.filter_changed.emit(filters)
            self.apply_filters(filters)

    def apply_filters(self, filters):
        filtered = self.all_mentors

        # Spesialisasi
        spes = filters.get("spesialisasi", "Semua Spesialisasi")
        if spes != "Semua Spesialisasi":
            filtered = [m for m in filtered if m["spesialisasi"] == spes]

        # Rating minimum
        rating_text = filters.get("rating", "Semua Rating")
        min_rating = 0.0
        if rating_text.startswith("5.0"):
            min_rating = 5.0
        elif rating_text.startswith("4.5"):
            min_rating = 4.5
        elif rating_text.startswith("4.0"):
            min_rating = 4.0

        if min_rating > 0:
            filtered = [m for m in filtered if float(m["rating"]) >= min_rating]

        # Ketersediaan
        ketersediaan = filters.get("ketersediaan", "Semua")
        if ketersediaan != "Semua":
            def status(m):
                cur, total = map(int, m["kuota"].split("/"))
                if cur >= total:
                    return "Penuh"
                elif cur > total * 0.7:
                    return "Hampir Penuh"
                else:
                    return "Tersedia"

            filtered = [m for m in filtered if status(m) == ketersediaan]

        self.display_mentors(filtered)

    def show_mentor_detail(self, mentor):
        dialog = MentorDetailDialog(mentor, self)
        dialog.exec()
