from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QTableWidget, QTableWidgetItem,
    QHeaderView, QCheckBox, QFrame, QComboBox, QDialog,
    QDialogButtonBox, QFormLayout, QScrollArea, QSizePolicy,
    QGraphicsDropShadowEffect, QGridLayout
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor

# ===================== DIALOG FILTER (TIDAK BERUBAH BANYAK) =====================

class FilterDialog(QDialog):
    """Dialog untuk filter mentor berdasarkan rating dan spesialisasi"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Filter Mentor")
        self.setMinimumWidth(430)
        self.setStyleSheet("""
            QDialog { background-color: #FFFFFF; }
        """)
        self.setup_ui()

    def combo_style(self) -> str:
        return """
            QComboBox {
                padding: 8px 10px; border: 1px solid #E0E0E0; border-radius: 8px;
                background-color: #FAFAFA; font-size: 11pt; color: #212121;
            }
            QComboBox:hover { border: 1px solid #2196F3; background-color: #FFFFFF; }
            QComboBox::drop-down { border: none; width: 26px; }
        """

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)

        title = QLabel("🔍 Filter Pencarian Mentor")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        layout.addWidget(title)

        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

        label_style = "color: #424242; font-size: 11pt; font-weight: 600;"

        self.spesialisasi_combo = QComboBox()
        self.spesialisasi_combo.setFont(QFont("Segoe UI", 10))
        self.spesialisasi_combo.addItems([
            "Semua Spesialisasi", "Fat Loss & Metabolik", "Muscle & Strength",
            "Running Coach", "Weightlifting & Power", "Yoga & Breathwork",
            "Combat Fitness", "Nutrition Coaching", "Sports Specific",
            "Calisthenics", "Gym Specialist"
        ])
        self.spesialisasi_combo.setStyleSheet(self.combo_style())
        spes_label = QLabel("Spesialisasi")
        spes_label.setStyleSheet(label_style)
        form_layout.addRow(spes_label, self.spesialisasi_combo)

        self.rating_combo = QComboBox()
        self.rating_combo.setFont(QFont("Segoe UI", 10))
        self.rating_combo.addItems(["Semua Rating", "5.0 ⭐⭐⭐⭐⭐", "4.5+ ⭐⭐⭐⭐", "4.0+ ⭐⭐⭐"])
        self.rating_combo.setStyleSheet(self.combo_style())
        rating_label = QLabel("Rating Minimum")
        rating_label.setStyleSheet(label_style)
        form_layout.addRow(rating_label, self.rating_combo)

        self.ketersediaan_combo = QComboBox()
        self.ketersediaan_combo.setFont(QFont("Segoe UI", 10))
        self.ketersediaan_combo.addItems(["Semua", "Tersedia", "Hampir Penuh", "Penuh"])
        self.ketersediaan_combo.setStyleSheet(self.combo_style())
        ket_label = QLabel("Ketersediaan")
        ket_label.setStyleSheet(label_style)
        form_layout.addRow(ket_label, self.ketersediaan_combo)

        layout.addLayout(form_layout)
        layout.addStretch()

        button_box = QHBoxLayout()
        btn_reset = QPushButton("Reset")
        btn_apply = QPushButton("Terapkan Filter")
        
        btn_reset.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_apply.setCursor(Qt.CursorShape.PointingHandCursor)

        btn_reset.setStyleSheet("""
            QPushButton {
                padding: 8px 16px; font-weight: 600; border-radius: 8px;
                background-color: #F5F5F5; color: #757575; border: 1px solid #E0E0E0;
            }
            QPushButton:hover { background-color: #EEEEEE; color: #424242; }
        """)
        
        btn_apply.setStyleSheet("""
            QPushButton {
                padding: 8px 20px; font-weight: 600; border-radius: 8px;
                background-color: #2196F3; color: white; border: none;
            }
            QPushButton:hover { background-color: #1976D2; }
        """)

        btn_reset.clicked.connect(self.reset_filters)
        btn_apply.clicked.connect(self.accept)

        button_box.addWidget(btn_reset)
        button_box.addStretch()
        button_box.addWidget(btn_apply)
        layout.addLayout(button_box)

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
    """Dialog detail mentor"""

    def __init__(self, mentor: dict, parent=None):
        super().__init__(parent)
        self.mentor = mentor
        self.setWindowTitle(f"Detail Mentor - {mentor.get('nama', '')}")
        self.setMinimumWidth(500)
        self.setStyleSheet("background-color: #FFFFFF;")
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        title = QLabel("👨‍🏫 Detail Mentor")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        layout.addWidget(title)

        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #FAFAFA; border-radius: 12px; border: 1px solid #EEEEEE;
            }
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(25, 25, 25, 25)
        
        name_label = QLabel(self.mentor.get("nama", ""))
        name_label.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        name_label.setStyleSheet("color: #212121;")
        card_layout.addWidget(name_label)

        info_layout = QGridLayout()
        info_layout.setVerticalSpacing(10)
        
        def add_info(row, label, val, color="#424242"):
            l = QLabel(label)
            l.setStyleSheet("color: #757575; font-weight: 500;")
            v = QLabel(val)
            v.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            v.setStyleSheet(f"color: {color};")
            info_layout.addWidget(l, row, 0)
            info_layout.addWidget(v, row, 1)

        add_info(0, "Spesialisasi:", self.mentor.get('spesialisasi', '-'))
        add_info(1, "Rating:", f"{self.mentor.get('rating', '0')}/5.0", "#F57C00")
        add_info(2, "Kuota:", self.mentor.get('kuota', '-'))

        card_layout.addLayout(info_layout)
        card_layout.addSpacing(15)

        desc = QLabel(
            "Mentor profesional yang siap membantu Anda mencapai target kesehatan "
            "dengan program yang terstruktur dan personal."
        )
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #616161; line-height: 1.4;")
        card_layout.addWidget(desc)
        layout.addWidget(card)

        btn_box = QHBoxLayout()
        btn_close = QPushButton("Tutup")
        btn_select = QPushButton("Pilih Mentor Ini")

        btn_close.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_select.setCursor(Qt.CursorShape.PointingHandCursor)
        
        btn_close.setFixedHeight(45)
        btn_select.setFixedHeight(45)

        btn_close.setStyleSheet("""
            QPushButton {
                background-color: #FFFFFF; border: 1px solid #E0E0E0;
                color: #757575; border-radius: 8px; font-weight: bold;
            }
            QPushButton:hover { background-color: #F5F5F5; }
        """)
        
        btn_select.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50; color: white;
                border: none; border-radius: 8px; font-weight: bold; padding: 0 20px;
            }
            QPushButton:hover { background-color: #43A047; }
        """)

        btn_close.clicked.connect(self.reject)
        btn_select.clicked.connect(self.accept)

        btn_box.addWidget(btn_close)
        btn_box.addStretch()
        btn_box.addWidget(btn_select)
        layout.addLayout(btn_box)


# ===================== HALAMAN DAFTAR MENTOR =====================

class DaftarMentorUI(QWidget):
    """Halaman Daftar Mentor (I-08) - Ultra Clean Look (Zero Focus Outlines)"""

    mentor_selected = pyqtSignal(list)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_mentors = set()
        self.all_mentors = []
        self.setup_ui()

    def setup_ui(self):
        # PERBAIKAN UTAMA DI SINI:
        # Menambahkan stylesheet global di level container utama
        # untuk mematikan outline pada SEMUA widget anak yang bisa menerima fokus.
        self.setStyleSheet("""
            QWidget {
                background-color: #F8F9FA;
                outline: none; /* Matikan outline secara default */
            }
            /* Memastikan tidak ada garis saat widget mendapat fokus keyboard/klik */
            *:focus {
               outline: none;
               border: none;
            }
        """)

        # === Scroll Area ===
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        # Memastikan area scroll juga bersih dari garis fokus
        scroll.setStyleSheet("""
            QScrollArea { border: none; background: transparent; outline: none; }
            QWidget#scrollContent { background-color: #F8F9FA; outline: none; }
            QScrollBar:vertical { width: 10px; background: #E0E0E0; border-radius: 5px; }
            QScrollBar::handle:vertical { background: #2196F3; border-radius: 5px; min-height: 30px; }
            QScrollBar::handle:vertical:hover { background: #1976D2; }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
        """)

        content = QWidget()
        content.setObjectName("scrollContent") # Beri nama untuk target CSS
        scroll.setWidget(content)

        main_layout = QVBoxLayout(content)
        main_layout.setContentsMargins(40, 40, 40, 60)
        main_layout.setSpacing(25)

        # ===== Header =====
        header = QLabel("Mentor")
        header.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        header.setStyleSheet("color: #1A1A1A; border: none; outline: none;")
        main_layout.addWidget(header)

        # ===== Info cards =====
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(20)

        card1 = self.create_info_card("Total Mentor Tersedia", "100 Mentor", 
                                      "qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #1976D2, stop:1 #2196F3)", 
                                      "🧑‍🏫")
        cards_layout.addWidget(card1)

        card2 = self.create_info_card("Variasi Spesialisasi", "50+ Jenis", 
                                      "qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #388E3C, stop:1 #4CAF50)", 
                                      "⭐")
        cards_layout.addWidget(card2)

        main_layout.addLayout(cards_layout)

        # ===== Promo text =====
        promo = QLabel("🏃‍♂️ Temukan Mentor Latihanmu !")
        promo.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        promo.setStyleSheet("color: #E65100; margin-top: 10px; border: none; outline: none;")
        main_layout.addWidget(promo)

        # ===== Search + Filter bar =====
        search_frame = QFrame()
        search_frame.setStyleSheet("""
            QFrame {
                background-color: white; border-radius: 12px; border: 1px solid #E0E0E0; outline: none;
            }
        """)
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0,0,0,15))
        shadow.setOffset(0,4)
        search_frame.setGraphicsEffect(shadow)

        search_layout = QHBoxLayout(search_frame)
        search_layout.setContentsMargins(15, 12, 15, 12)
        search_layout.setSpacing(15)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Cari Mentor berdasarkan nama atau spesialisasi...")
        self.search_input.setFont(QFont("Segoe UI", 11))
        self.search_input.setFixedHeight(45)
        # CSS Input yang sangat spesifik untuk menghilangkan outline
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 0 15px; border: 1px solid #EEEEEE; border-radius: 8px;
                background-color: #FAFAFA; color: #424242;
                outline: none; /* Kunci 1 */
            }
            QLineEdit:focus {
                border: 1px solid #2196F3; background-color: #FFFFFF;
                outline: none; /* Kunci 2: Pastikan tidak ada outline di atas border */
            }
        """)
        self.search_input.textChanged.connect(self.on_search_changed)

        filter_btn = QPushButton("  Filter")
        filter_btn.setIcon(self.style().standardIcon(self.style().StandardPixmap.SP_FileDialogListView))
        filter_btn.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        filter_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        filter_btn.setFixedHeight(45)
        # CSS Tombol Filter yang agresif menghilangkan outline
        filter_btn.setStyleSheet("""
            QPushButton {
                background-color: white; color: #424242; border: 1px solid #E0E0E0;
                border-radius: 8px; padding: 0 20px; 
                outline: none; /* Wajib ada */
            }
            QPushButton:hover { background-color: #F5F5F5; border: 1px solid #BDBDBD; }
            QPushButton:focus, QPushButton:pressed { 
                outline: none; border: 1px solid #2196F3; background-color: #F5F5F5;
            } 
        """)
        filter_btn.clicked.connect(self.show_filter_dialog)

        search_layout.addWidget(self.search_input, stretch=1)
        search_layout.addWidget(filter_btn)
        main_layout.addWidget(search_frame)

        # ===== Table card =====
        table_card = QFrame()
        table_card.setStyleSheet("background-color: white; border-radius: 16px; border: 1px solid #E0E0E0; outline: none;")
        
        shadow_tbl = QGraphicsDropShadowEffect(self)
        shadow_tbl.setBlurRadius(20)
        shadow_tbl.setColor(QColor(0,0,0,15))
        shadow_tbl.setOffset(0,4)
        table_card.setGraphicsEffect(shadow_tbl)

        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(0, 0, 0, 0)
        table_layout.setSpacing(0)

        # Judul Tabel
        header_container = QWidget()
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(25, 20, 25, 15)
        table_title = QLabel("📋 Daftar Mentor Tersedia")
        table_title.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        table_title.setStyleSheet("color: #424242; outline: none;")
        header_layout.addWidget(table_title)
        table_layout.addWidget(header_container)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["", "Nama Mentor", "Spesialisasi", "Kuota", "Rating", ""])

        # === UPDATE STYLE TABEL SUPER BERSIH ===
        # Menggunakan selektor yang lebih kuat untuk memastikan tidak ada garis fokus
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white; 
                border: none; 
                gridline-color: transparent;
                selection-background-color: transparent;
                outline: none; /* Menghilangkan outline utama tabel */
            }
            /* Menargetkan viewport tabel (area di dalam scrollbar) */
            QTableWidget > QWidget {
                 outline: none;
            }
            QTableWidget::item {
                border-bottom: 1px solid #F5F5F5; 
                outline: none; /* Menghilangkan outline pada item normal */
                padding: 5px;
            }
            /* SANGAT PENTING: Saat item mendapat FOKUS atau DIPILIH, 
               pastikan outline dan border tambahan dimatikan total. */
            QTableWidget::item:focus, QTableWidget::item:selected {
                outline: none;
                border: none;
                border-bottom: 1px solid #F5F5F5; /* Pertahankan hanya garis pemisah bawah */
                background-color: transparent;
                color: inherit; /* Jangan ubah warna teks */
            }
            QHeaderView::section {
                background-color: #FAFAFA; color: #757575; padding: 15px 10px;
                border: none; font-weight: bold; font-size: 12px; text-transform: uppercase;
                border-bottom: 1px solid #E0E0E0; border-top: 1px solid #E0E0E0;
                outline: none;
            }
             QHeaderView:focus, QHeaderView::section:focus {
                 outline: none;
             }
        """)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Fixed)

        self.table.setColumnWidth(0, 60)
        self.table.setColumnWidth(3, 100)
        self.table.setColumnWidth(4, 100)
        self.table.setColumnWidth(5, 150)

        self.table.setAlternatingRowColors(False)
        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(90)
        self.table.setShowGrid(False)
        
        # Mematikan kebijakan fokus pada tabel itu sendiri
        self.table.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.table.setSelectionMode(QTableWidget.SelectionMode.NoSelection)

        self.load_sample_mentors()
        self.adjust_table_height()

        table_layout.addWidget(self.table)
        
        bottom_spacer = QWidget()
        bottom_spacer.setFixedHeight(10)
        table_layout.addWidget(bottom_spacer)
        
        main_layout.addWidget(table_card)

        # ===== Tombol Submit =====
        submit_btn = QPushButton("Pilih Mentor Terpilih")
        submit_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        submit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        submit_btn.setFixedHeight(50)
        # CSS Tombol Submit yang bersih dari outline
        submit_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3; color: white; border: none;
                border-radius: 12px; padding: 0 40px; 
                outline: none; /* Kunci */
            }
            QPushButton:hover { background-color: #1976D2; margin-top: 2px; }
            QPushButton:pressed { background-color: #1565C0; margin-top: 4px; outline: none; }
            QPushButton:focus { outline: none; border: none; }
        """)
        submit_btn.clicked.connect(self.on_submit_selection)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(submit_btn)
        main_layout.addLayout(btn_layout)
        
        layout_wrapper = QVBoxLayout(self)
        layout_wrapper.setContentsMargins(0,0,0,0)
        layout_wrapper.addWidget(scroll)

    def create_info_card(self, title, value, bg_style, icon=""):
        card = QFrame()
        card.setFixedHeight(140)
        # Pastikan frame kartu juga tidak punya outline
        card.setStyleSheet(f"""
            QFrame {{
                background: {bg_style};
                border-radius: 16px;
                outline: none;
            }}
        """)
        
        layout = QHBoxLayout(card)
        layout.setContentsMargins(25, 20, 25, 20)
        layout.setSpacing(15)

        if icon:
            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 36))
            icon_label.setStyleSheet("background: transparent; color: rgba(255,255,255,0.9); outline: none;")
            layout.addWidget(icon_label)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(2)
        
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 11))
        title_label.setStyleSheet("color: rgba(255,255,255,0.9); background: transparent; outline: none;")

        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        value_label.setStyleSheet("color: #FFFFFF; background: transparent; outline: none;")

        text_layout.addWidget(title_label)
        text_layout.addWidget(value_label)
        text_layout.addStretch()

        layout.addLayout(text_layout)
        layout.addStretch()
        return card

    def load_sample_mentors(self):
        self.all_mentors = [
            {"id": 1, "nama": "Fayyaz Akmal", "spesialisasi": "Fat Loss & Metabolik", "kuota": "4/5", "rating": "5.0"},
            {"id": 2, "nama": "A. Fawwaz", "spesialisasi": "Muscle & Strength", "kuota": "5/5", "rating": "4.0"},
            {"id": 3, "nama": "Fawwaz Azzam", "spesialisasi": "Running Coach", "kuota": "0/5", "rating": "5.0"},
            {"id": 4, "nama": "Akmal Lauda", "spesialisasi": "Weightlifting & Power", "kuota": "3/4", "rating": "4.5"},
            {"id": 5, "nama": "Nathanael G.", "spesialisasi": "Yoga & Breathwork", "kuota": "0/2", "rating": "4.5"},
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
        total_height = vh.length() + hh.height() + 20
        self.table.setMinimumHeight(total_height)
        self.table.setMaximumHeight(total_height)

    def display_mentors(self, mentors):
        self.table.setRowCount(len(mentors))
        self.table.clearContents()

        for row, mentor in enumerate(mentors):
            # 1. Checkbox
            cb_widget = QWidget()
            checkbox = QCheckBox()
            checkbox.setCursor(Qt.CursorShape.PointingHandCursor)
            # CSS Checkbox yang bersih dari outline saat difokus
            checkbox.setStyleSheet("""
                QCheckBox::indicator {
                    width: 22px; height: 22px;
                    background-color: white;
                    border: 2px solid #E0E0E0; border-radius: 6px;
                }
                QCheckBox::indicator:hover { border-color: #2196F3; }
                QCheckBox::indicator:checked {
                    background-color: #2196F3; border-color: #2196F3;
                }
                /* Kunci: Hilangkan outline saat checkbox di-klik/tab */
                QCheckBox:focus, QCheckBox::indicator:focus { outline: none; } 
            """)
            
            cb_layout = QHBoxLayout(cb_widget)
            cb_layout.addWidget(checkbox)
            cb_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            cb_layout.setContentsMargins(0, 0, 0, 0)
            self.table.setCellWidget(row, 0, cb_widget)

            checkbox.stateChanged.connect(lambda s, mid=mentor["id"]: self.on_checkbox_changed(mid, s))

            # 2. Nama
            nama_item = QTableWidgetItem(mentor["nama"])
            nama_item.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            nama_item.setForeground(QColor("#212121"))
            self.table.setItem(row, 1, nama_item)

            # 3. Spesialisasi
            spec_item = QTableWidgetItem(mentor["spesialisasi"])
            spec_item.setFont(QFont("Segoe UI", 11))
            spec_item.setForeground(QColor("#616161"))
            self.table.setItem(row, 2, spec_item)

            # 4. Kuota (Badge)
            kuota_widget = QWidget()
            k_layout = QHBoxLayout(kuota_widget)
            k_layout.setContentsMargins(5, 5, 5, 5)
            k_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            curr, total = map(int, mentor["kuota"].split("/"))
            k_label = QLabel(f"{curr}/{total}")
            k_label.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
            k_label.setFixedSize(60, 28)
            k_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            # Pastikan label badge juga tidak punya outline
            base_badge_style = "border-radius: 14px; outline: none;"

            if curr >= total:
                k_label.setStyleSheet(f"background-color: #FFEBEE; color: #D32F2F; {base_badge_style}")
            elif curr >= total * 0.7:
                k_label.setStyleSheet(f"background-color: #FFF3E0; color: #EF6C00; {base_badge_style}")
            else:
                k_label.setStyleSheet(f"background-color: #E8F5E9; color: #2E7D32; {base_badge_style}")
            
            k_layout.addWidget(k_label)
            self.table.setCellWidget(row, 3, kuota_widget)

            # 5. Rating
            rating_item = QTableWidgetItem(f"⭐ {mentor['rating']}")
            rating_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            rating_item.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            rating_item.setForeground(QColor("#F9A825"))
            self.table.setItem(row, 4, rating_item)

            # 6. Tombol Aksi
            btn_widget = QWidget()
            btn_layout = QHBoxLayout(btn_widget)
            btn_layout.setContentsMargins(10, 5, 10, 5)
            btn_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            detail_btn = QPushButton("Lihat Detail")
            detail_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            detail_btn.setFixedSize(110, 36)
            detail_btn.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
            # CSS Tombol Detail yang bersih dari outline saat di-klik
            detail_btn.setStyleSheet("""
                QPushButton {
                    background-color: #FFFFFF;
                    color: #2196F3;
                    border: 1px solid #BBDEFB;
                    border-radius: 8px;
                    outline: none; /* Wajib ada */
                }
                QPushButton:hover {
                    background-color: #E3F2FD;
                    border: 1px solid #2196F3;
                }
                QPushButton:pressed {
                    background-color: #BBDEFB;
                    outline: none;
                }
                QPushButton:focus { 
                    outline: none; border: 1px solid #2196F3; 
                }
            """)
            detail_btn.clicked.connect(lambda c, m=mentor: self.show_mentor_detail(m))
            
            btn_layout.addWidget(detail_btn)
            self.table.setCellWidget(row, 5, btn_widget)

            # Vertical Alignment & ensure no internal padding causes outline issues
            nama_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            spec_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        self.adjust_table_height()

    def on_checkbox_changed(self, mentor_id, state):
        if state == Qt.CheckState.Checked.value:
            self.selected_mentors.add(mentor_id)
        else:
            self.selected_mentors.discard(mentor_id)

    def on_submit_selection(self):
        if self.selected_mentors:
            self.mentor_selected.emit(list(self.selected_mentors))
            print(f"Selected: {self.selected_mentors}")
        else:
            print("Belum ada yang dipilih")

    def on_search_changed(self, text):
        search = text.lower().strip()
        for row in range(self.table.rowCount()):
            nama_item = self.table.item(row, 1)
            spec_item = self.table.item(row, 2)
            if not nama_item: continue
            
            match = (search in nama_item.text().lower()) or (search in spec_item.text().lower())
            self.table.setRowHidden(row, not match)

    def show_filter_dialog(self):
        dialog = FilterDialog(self)
        # Terapkan juga style bersih pada dialog filter
        dialog.setStyleSheet("QDialog { background-color: #FFFFFF; outline: none; } *:focus { outline: none; }")
        if dialog.exec():
            filters = dialog.get_filters()
            self.apply_filters(filters)

    def apply_filters(self, filters):
        filtered = self.all_mentors
        spes = filters.get("spesialisasi", "Semua Spesialisasi")
        if spes != "Semua Spesialisasi":
            filtered = [m for m in filtered if m["spesialisasi"] == spes]

        rating_text = filters.get("rating", "Semua Rating")
        min_rating = 0.0
        if rating_text.startswith("5.0"): min_rating = 5.0
        elif rating_text.startswith("4.5"): min_rating = 4.5
        elif rating_text.startswith("4.0"): min_rating = 4.0

        if min_rating > 0:
            filtered = [m for m in filtered if float(m["rating"]) >= min_rating]

        ketersediaan = filters.get("ketersediaan", "Semua")
        if ketersediaan != "Semua":
            def status(m):
                cur, total = map(int, m["kuota"].split("/"))
                if cur >= total: return "Penuh"
                elif cur > total * 0.7: return "Hampir Penuh"
                else: return "Tersedia"
            filtered = [m for m in filtered if status(m) == ketersediaan]

        self.display_mentors(filtered)

    def show_mentor_detail(self, mentor):
        dialog = MentorDetailDialog(mentor, self)
        # Terapkan juga style bersih pada dialog detail
        dialog.setStyleSheet("QDialog { background-color: #FFFFFF; outline: none; } *:focus { outline: none; }")
        dialog.exec()