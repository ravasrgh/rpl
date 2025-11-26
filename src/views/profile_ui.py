import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QHBoxLayout, QScrollArea, QFrame, QLineEdit,
    QPushButton, QGridLayout, QTextEdit, QFileDialog,
    QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap, QFont

from views.sidebar_ui import SidebarNavigation as Sidebar
from views.components import BackButton


class ProfileUI(QWidget):
    # signal untuk dihubungkan dengan controller utama
    save_profile = pyqtSignal(dict)
    profile_image_changed = pyqtSignal(str)
    back_clicked = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Public Profile")
        self.resize(1280, 800)

        # Styling global
        self.setStyleSheet("""
            QWidget {
                background-color: #F8F9FA;
                color: #000000;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                color: #000000;
                border: none;
            }
            QLineEdit, QTextEdit {
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding: 10px;
                background-color: #FFFFFF;
                font-size: 14px;
                color: #000000;
            }
            QLineEdit:focus, QTextEdit:focus {
                border: 1px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Area konten dalam satu QScrollArea
        self.setup_content_area()
        main_layout.addWidget(self.scroll_area)

    # ======================== CONTENT ========================

    def setup_content_area(self):
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.scroll_area.setStyleSheet("""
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

        content_widget = QWidget()
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(45, 40, 45, 40)
        self.content_layout.setSpacing(24)

        # ---- Back Button + Title ----
        header_layout = QHBoxLayout()
        back_btn = BackButton()
        back_btn.clicked.connect(self.back_clicked.emit)
        header_layout.addWidget(back_btn)
        
        title = QLabel("Public Profile")
        title.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        self.content_layout.addLayout(header_layout)

        subtitle = QLabel(
            "Atur profil publik dan data kesehatanmu. Informasi ini dapat "
            "membantu mentor memahami kebutuhan kesehatanmu."
        )
        subtitle.setWordWrap(True)
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #616161;")
        self.content_layout.addWidget(subtitle)

        # ---- Card atas: data profil + foto ----
        self.create_top_card()

        # ---- Section: Data Kesehatan ----
        health_title = QLabel("Data Kesehatan")
        health_title.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        health_title.setStyleSheet("color: #212121; margin-top: 10px;")
        self.content_layout.addWidget(health_title)

        self.create_health_card()

        self.content_layout.addStretch()
        self.scroll_area.setWidget(content_widget)

    # ======================== TOP CARD ========================

    def create_top_card(self):
        top_card = QFrame()
        top_card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 18px;
                border: 1px solid #E0E0E0;
                padding: 24px 28px;
            }
        """)

        card_layout = QHBoxLayout(top_card)
        card_layout.setSpacing(40)

        # ---- Left: form ----
        left_form = QVBoxLayout()
        left_form.setSpacing(14)

        name_label = QLabel("Name")
        name_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_name = self._make_field(
            "Name", "Contoh: Fayyaz Akmal Lauda"
        )

        nick_label = QLabel("Nickname")
        nick_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_nickname = self._make_field(
            "Nickname", "Contoh: Fayyaz"
        )

        bio_label = QLabel("Bio")
        bio_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_bio = self._make_field(
            "Bio", "Tulis deskripsi singkat tentang dirimu", is_textarea=True
        )
        self.inp_bio.setFixedHeight(90)

        left_form.addWidget(name_label)
        left_form.addWidget(self.inp_name)
        left_form.addWidget(nick_label)
        left_form.addWidget(self.inp_nickname)
        left_form.addWidget(bio_label)
        left_form.addWidget(self.inp_bio)

        card_layout.addLayout(left_form, stretch=2)

        # ---- Right: foto profil + tombol ----
        right_col = QVBoxLayout()
        right_col.setAlignment(Qt.AlignmentFlag.AlignTop)
        right_col.setSpacing(14)

        self.lbl_profile_pic = QLabel("IMG")
        self.lbl_profile_pic.setFixedSize(180, 180)
        self.lbl_profile_pic.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_profile_pic.setStyleSheet("""
            QLabel {
                background-color: #EEEEEE;
                border-radius: 90px;
                border: 4px solid #FFFFFF;
                color: #BDBDBD;
                font-weight: bold;
            }
        """)

        self.btn_edit_pic = QPushButton("Edit Foto")
        self.btn_edit_pic.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_edit_pic.setFixedWidth(120)
        self.btn_edit_pic.setFixedHeight(34)
        self.btn_edit_pic.setStyleSheet("""
            QPushButton {
                background-color: #424242;
                color: #FFFFFF;
                border-radius: 16px;
                font-size: 12px;
                padding: 4px 10px;
            }
            QPushButton:hover { background-color: #616161; }
        """)

        self.btn_save = QPushButton("Simpan Profile")
        self.btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_save.setFixedSize(180, 46)
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: #FFFFFF;
                font-weight: bold;
                border-radius: 10px;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #1976D2; }
            QPushButton:pressed { background-color: #0D47A1; }
        """)

        right_col.addWidget(self.lbl_profile_pic, alignment=Qt.AlignmentFlag.AlignCenter)
        right_col.addWidget(self.btn_edit_pic, alignment=Qt.AlignmentFlag.AlignCenter)
        right_col.addSpacing(18)
        right_col.addWidget(self.btn_save, alignment=Qt.AlignmentFlag.AlignCenter)

        card_layout.addLayout(right_col, stretch=1)

        # koneksi tombol
        self.btn_edit_pic.clicked.connect(self.on_edit_photo_clicked)
        self.btn_save.clicked.connect(self.on_save_clicked)

        self.content_layout.addWidget(top_card)

    # ===================== HEALTH CARD =======================

    def create_health_card(self):
        health_card = QFrame()
        health_card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 18px;
                border: 1px solid #E0E0E0;
                padding: 24px 28px;
            }
        """)
        outer_layout = QVBoxLayout(health_card)
        outer_layout.setSpacing(18)

        grid = QGridLayout()
        grid.setSpacing(18)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        # Row 1: Gender & Age
        gender_label = QLabel("Jenis Kelamin")
        gender_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_gender = self._make_field("Jenis Kelamin", "L / P")

        age_label = QLabel("Usia (tahun)")
        age_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_age = self._make_field("Usia (tahun)", "Contoh: 19")

        grid.addWidget(gender_label, 0, 0)
        grid.addWidget(self.inp_gender, 1, 0)
        grid.addWidget(age_label, 0, 1)
        grid.addWidget(self.inp_age, 1, 1)

        # Row 2: Height & Weight
        height_label = QLabel("Tinggi Badan (cm)")
        height_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_height = self._make_field("Tinggi Badan (cm)", "170")

        weight_label = QLabel("Berat Badan (kg)")
        weight_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_weight = self._make_field("Berat Badan (kg)", "65")

        grid.addWidget(height_label, 2, 0)
        grid.addWidget(self.inp_height, 3, 0)
        grid.addWidget(weight_label, 2, 1)
        grid.addWidget(self.inp_weight, 3, 1)

        # Row 3: History
        history_label = QLabel("Riwayat Penyakit")
        history_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_history = self._make_field(
            "Riwayat Penyakit", "Contoh: asma, diabetes...", is_textarea=True
        )
        self.inp_history.setFixedHeight(90)

        grid.addWidget(history_label, 4, 0, 1, 2)
        grid.addWidget(self.inp_history, 5, 0, 1, 2)

        # Row 4: Alergi
        alergi_label = QLabel("Alergi")
        alergi_label.setStyleSheet("font-weight: 600; font-size: 14px;")
        _, self.inp_alergi = self._make_field(
            "Alergi", "Contoh: obat, kacang...", is_textarea=True
        )
        self.inp_alergi.setFixedHeight(90)

        grid.addWidget(alergi_label, 6, 0, 1, 2)
        grid.addWidget(self.inp_alergi, 7, 0, 1, 2)

        outer_layout.addLayout(grid)
        self.content_layout.addWidget(health_card)

    # ====================== HELPERS ==========================

    def _make_field(self, label_text, placeholder, is_textarea=False):
        """Membuat input (LineEdit / TextEdit) dan mengembalikan (label, input)."""
        lbl = QLabel(label_text)
        if is_textarea:
            inp = QTextEdit()
            inp.setPlaceholderText(placeholder)
        else:
            inp = QLineEdit()
            inp.setPlaceholderText(placeholder)
            inp.setFixedHeight(45)
        return lbl, inp

    # ================== PUBLIC CONTROLLER API =================

    def get_profile_data(self):
        """Mengambil semua data dari form dalam bentuk dictionary."""
        return {
            "name": self.inp_name.text(),
            "nickname": self.inp_nickname.text(),
            "bio": self.inp_bio.toPlainText(),
            "gender": self.inp_gender.text(),
            "age": self.inp_age.text(),
            "height": self.inp_height.text(),
            "weight": self.inp_weight.text(),
            "history": self.inp_history.toPlainText(),
            "alergi": self.inp_alergi.toPlainText(),
        }

    def set_profile_data(self, data: dict):
        """Mengisi form dengan data dari dictionary (misal dari database)."""
        self.inp_name.setText(data.get("name", ""))
        self.inp_nickname.setText(data.get("nickname", ""))
        self.inp_bio.setText(data.get("bio", ""))

        self.inp_gender.setText(data.get("gender", ""))
        self.inp_age.setText(str(data.get("age", "")))
        self.inp_height.setText(str(data.get("height", "")))
        self.inp_weight.setText(str(data.get("weight", "")))

        self.inp_history.setText(data.get("history", ""))
        self.inp_alergi.setText(data.get("alergi", ""))

    def set_profile_image(self, image_path: str):
        """Menampilkan gambar profil berbentuk lingkaran."""
        pixmap = QPixmap(image_path)
        if pixmap.isNull():
            return

        scaled = pixmap.scaled(
            180, 180,
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation,
        )
        self.lbl_profile_pic.setPixmap(scaled)
        self.lbl_profile_pic.setStyleSheet("""
            QLabel {
                border-radius: 90px;
                border: 4px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)

    # =================== BUTTON HANDLERS =====================

    def on_edit_photo_clicked(self):
        """Buka file dialog untuk memilih foto profil."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Pilih Foto Profil",
            "",
            "Image Files (*.png *.jpg *.jpeg *.bmp)"
        )
        if file_path:
            self.set_profile_image(file_path)
            self.profile_image_changed.emit(file_path)

    def on_save_clicked(self):
        """Ambil data form, emit signal, dan tampilkan notifikasi."""
        data = self.get_profile_data()
        self.save_profile.emit(data)

        QMessageBox.information(
            self,
            "Profil Disimpan",
            "Data profilmu berhasil disimpan."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProfileUI()

    # contoh pengisian awal
    dummy = {
        "name": "Test User",
        "nickname": "Tester",
        "bio": "Testing the Healthy Buddy application",
        "gender": "L",
        "age": 25,
        "height": 175,
        "weight": 70,
        "history": "Tidak ada riwayat penyakit serius.",
        "alergi": "Alergi debu."
    }
    window.set_profile_data(dummy)

    # contoh koneksi signal
    window.save_profile.connect(lambda d: print("Saved data:", d))
    window.profile_image_changed.connect(lambda p: print("Image changed to:", p))

    window.show()
    sys.exit(app.exec())
