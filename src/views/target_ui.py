from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QProgressBar, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from views.components import BackButton


class TargetCard(QFrame):
    """Widget kartu untuk menampilkan satu jenis target."""
    def __init__(self, jenis, nilai_current, nilai_target, satuan, icon=""):
        super().__init__()
        self.jenis = jenis
        self.nilai_current = nilai_current
        self.nilai_target = nilai_target
        self.satuan = satuan
        self.icon = icon

        # widget referensi (supaya mudah di-update)
        self.nilai_label = None
        self.progress_bar = None
        self.sisa_label = None

        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 18px;
                padding: 22px;
                border: 2px solid #E0E0E0;
            }
            QFrame:hover {
                border: 2px solid #2196F3;
                background-color: #FAFAFA;
            }
        """)
        self.setMinimumWidth(260)

        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(4, 4, 4, 4)

        # Header: icon + jenis
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        if self.icon:
            icon_label = QLabel(self.icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 26))
            header_layout.addWidget(icon_label)

        label_jenis = QLabel(self.jenis)
        label_jenis.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        label_jenis.setStyleSheet("color: #212121;")
        header_layout.addWidget(label_jenis)
        header_layout.addStretch()
        layout.addLayout(header_layout)

        # Nilai saat ini / target
        current_str, target_str = self._format_values(self.nilai_current, self.nilai_target)

        self.nilai_label = QLabel(f"{current_str} / {target_str} {self.satuan}")
        self.nilai_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        self.nilai_label.setStyleSheet("color: #2196F3; padding: 4px 0px;")
        # put nilai + percent on same row
        value_row = QHBoxLayout()
        value_row.addWidget(self.nilai_label)
        self.percent_label = QLabel("")
        self.percent_label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        self.percent_label.setStyleSheet("color: #424242; padding-left: 12px;")
        value_row.addWidget(self.percent_label)
        value_row.addStretch()
        layout.addLayout(value_row)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(12)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: none;
                border-radius: 6px;
                background-color: #E8F5E9;
                height: 12px;
            }
            QProgressBar::chunk {
                border-radius: 6px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #4CAF50, stop:1 #8BC34A);
            }
        """)
        layout.addWidget(self.progress_bar)

        # Label sisa
        self.sisa_label = QLabel()
        self.sisa_label.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
        self.sisa_label.setStyleSheet("padding-top: 6px;")
        layout.addWidget(self.sisa_label)

        # Set nilai awal ke widget
        self._apply_progress()

    # ---------- helper format & progress ----------

    def _format_number(self, value):
        if isinstance(value, float) and value % 1 != 0:
            return f"{value:.1f}"
        return f"{int(value):,}"

    def _format_values(self, current, target):
        return self._format_number(current), self._format_number(target)

    def _apply_progress(self):
        # set progress bar range
        max_val = self.nilai_target if self.nilai_target > 0 else 1
        self.progress_bar.setMaximum(int(max_val * 10))
        self.progress_bar.setValue(int(self.nilai_current * 10))

        # perhitungan persentase & sisa
        persentase = (self.nilai_current / max_val * 100) if max_val > 0 else 0
        sisa = self.nilai_target - self.nilai_current
        sisa_str = self._format_number(sisa)

        if persentase >= 100:
            color = "#4CAF50"
            status = "✅ Target tercapai!"
        elif persentase >= 75:
            color = "#8BC34A"
            status = f"🎯 Tinggal {sisa_str} {self.satuan} lagi"
        elif persentase >= 50:
            color = "#FFC107"
            status = f"⚡ {sisa_str} {self.satuan} lagi ({persentase:.0f}%)"
        else:
            color = "#FF9800"
            status = f"💪 {sisa_str} {self.satuan} lagi ({persentase:.0f}%)"

        current_str, target_str = self._format_values(self.nilai_current, self.nilai_target)
        self.nilai_label.setText(f"{current_str} / {target_str} {self.satuan}")
        # show percent
        try:
            self.percent_label.setText(f"{persentase:.0f}%")
        except Exception:
            self.percent_label.setText("")

        self.sisa_label.setText(status)
        self.sisa_label.setStyleSheet(f"color: {color}; padding-top: 6px;")

    def update_values(self, current, target):
        """Update nilai tanpa membuat ulang layout."""
        self.nilai_current = current
        self.nilai_target = target
        self._apply_progress()


class TargetUI(QWidget):
    """Halaman Target Kesehatan Harian (I-09) dengan layout rapi & scroll penuh."""
    edit_clicked = pyqtSignal()
    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.cards = []
        self.target_data = []
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("background-color: #F8F9FA;")

        # Root: semua konten di dalam satu QScrollArea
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
        header_layout = QHBoxLayout()
        header_layout.setSpacing(20)

        back_btn = BackButton()
        back_btn.clicked.connect(self.back_clicked.emit)
        header_layout.addWidget(back_btn)
        
        header = QLabel("Target Kesehatan Harian")
        header.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))       
        header.setStyleSheet("color: #212121;")
        header_layout.addWidget(header)
        header_layout.addStretch()

        main_layout.addLayout(header_layout)

        desc = QLabel(
            "Tetapkan dan lacak target kesehatan harian Anda agar tetap termotivasi "
            "dan mencapai tujuan kebugaran Anda."
        )
        desc.setWordWrap(True)
        desc.setFont(QFont("Segoe UI", 12))
        desc.setStyleSheet("color: #616161; line-height: 1.6;")
        main_layout.addWidget(desc)

        # --- Data Target ---
        self.target_data = [
            {"jenis": "Langkah", "current": 8500, "target": 10000, "satuan": "langkah", "icon": "🚶"},
            {"jenis": "Tidur", "current": 7.5, "target": 8, "satuan": "jam", "icon": "😴"},
            {"jenis": "Minum", "current": 2.5, "target": 3, "satuan": "liter", "icon": "💧"},
            {"jenis": "Kalori Terbakar", "current": 400, "target": 600, "satuan": "kkal", "icon": "🔥"},
        ]

        # Container kartu (2 kolom, rapi)
        cards_container = QWidget()
        cards_layout = QHBoxLayout(cards_container)
        cards_layout.setSpacing(22)

        # buat dua kolom vertikal
        left_col = QVBoxLayout()
        left_col.setSpacing(20)
        right_col = QVBoxLayout()
        right_col.setSpacing(20)

        for i, data in enumerate(self.target_data):
            card = TargetCard(
                data["jenis"],
                data["current"],
                data["target"],
                data["satuan"],
                data.get("icon", "")
            )
            self.cards.append(card)
            if i % 2 == 0:
                left_col.addWidget(card)
            else:
                right_col.addWidget(card)

        left_col.addStretch()
        right_col.addStretch()
        cards_layout.addLayout(left_col)
        cards_layout.addLayout(right_col)

        main_layout.addWidget(cards_container)

        # ---------- Edit Target ----------
        edit_frame = QFrame()
        edit_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 20px;
                border: 1px solid #E0E0E0;
            }
        """)
        edit_layout = QHBoxLayout(edit_frame)
        edit_layout.setContentsMargins(16, 10, 16, 10)
        edit_layout.setSpacing(12)

        edit_info = QLabel("✨ Ingin mengubah target harian Anda?")
        edit_info.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        edit_info.setStyleSheet("color: #424242;")

        edit_btn = QPushButton("✏️  Edit Target")
        edit_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        edit_btn.setFixedHeight(46)
        edit_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 30px;
            }
            QPushButton:hover { background-color: #1976D2; }
            QPushButton:pressed { background-color: #0D47A1; }
        """)
        edit_btn.clicked.connect(self.edit_clicked.emit)

        edit_layout.addWidget(edit_info)
        edit_layout.addStretch()
        edit_layout.addWidget(edit_btn)

        main_layout.addWidget(edit_frame)

        # ---------- Tips Section ----------
        tips_frame = QFrame()
        tips_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #FFF9C4, stop:1 #FFF59D);
                border-radius: 15px;
                padding: 22px;
                border: 1px solid #FBC02D;
            }
        """)
        tips_layout = QVBoxLayout(tips_frame)
        tips_layout.setSpacing(12)

        tips_title = QLabel("💡 Tips Menentukan Target")
        tips_title.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        tips_title.setStyleSheet("color: #F57F17;")
        tips_layout.addWidget(tips_title)

        tips = [
            ("🎯", "Be Realistic",
             "Tetapkan tujuan yang menantang tetapi dapat dicapai berdasarkan gaya hidup Anda saat ini."),
            ("🌱", "Start Small",
             "Mulailah dengan target sederhana dan tingkatkan secara bertahap seiring Anda membangun kebiasaan."),
            ("📈", "Track Consistently",
             "Catat aktivitas Anda setiap hari untuk melihat kemajuan dan tetap termotivasi."),
            ("🔄", "Review Regularly",
             "Tinjau secara teratur dan perbarui target Anda agar tetap selaras dengan tujuan jangka panjang."),
        ]

        for icon, title, text in tips:
            row = QHBoxLayout()
            row.setSpacing(10)

            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 18))
            icon_label.setFixedWidth(30)

            text_layout = QVBoxLayout()
            text_layout.setSpacing(2)

            title_label = QLabel(title)
            title_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            title_label.setStyleSheet("color: #5D4037;")

            desc_label = QLabel(text)
            desc_label.setWordWrap(True)
            desc_label.setFont(QFont("Segoe UI", 10))
            desc_label.setStyleSheet("color: #6D4C41;")

            text_layout.addWidget(title_label)
            text_layout.addWidget(desc_label)

            row.addWidget(icon_label)
            row.addLayout(text_layout)

            tips_layout.addLayout(row)

        main_layout.addWidget(tips_frame)
        main_layout.addStretch()

    # ---------- Public API ----------

    def update_target_data(self, target_list):
        """Dipanggil controller untuk meng-update data target."""
        # Create mapping of jenis -> card by matching jenis names
        jenis_to_card = {}
        for card in self.cards:
            jenis_key = card.jenis.lower().replace(" ", "_").replace("kalori_terbakar", "kalori").replace("air_", "").replace("minum", "minum").replace("tidur", "waktu_tidur").replace("langkah", "langkah")
            # Simpler: just use the lowercase and strip
            jenis_simple = card.jenis.lower().strip()
            jenis_to_card[jenis_simple] = card
        
        # Update cards by matching jenis
        for data in target_list:
            jenis = data.get("jenis", "").lower().strip()
            # Map controller jenis names to card jenis names
            if jenis == "langkah":
                card = jenis_to_card.get("langkah")
            elif jenis == "waktu_tidur":
                card = jenis_to_card.get("tidur")
            elif jenis == "minum":
                card = jenis_to_card.get("minum")
            elif jenis == "kalori":
                card = jenis_to_card.get("kalori terbakar") or jenis_to_card.get("kalori")
            else:
                card = None
            
            if card:
                # Update both values and satuan
                card.nilai_current = data["current"]
                card.nilai_target = data["target"]
                # Also update satuan based on jenis
                if jenis == "langkah":
                    card.satuan = "langkah"
                elif jenis == "waktu_tidur":
                    card.satuan = "jam"
                elif jenis == "minum":
                    card.satuan = "liter"
                elif jenis == "kalori":
                    card.satuan = "kkal"
                card._apply_progress()
