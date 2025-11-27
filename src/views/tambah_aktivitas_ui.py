import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, 
                             QHBoxLayout, QScrollArea, QFrame, QLineEdit, 
                             QPushButton, QTextEdit, QButtonGroup)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

class TambahAktivitasUI(QWidget):
    back_clicked = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Tambah Aktivitas")
        self.resize(1280, 800)

        # --- GLOBAL STYLESHEET (Sama seperti MentorDashboardUI) ---
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                color: #212121;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                background-color: transparent;
                border: none;
            }
            QLineEdit, QTextEdit {
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding: 10px 15px;
                font-size: 14px;
                background-color: #FAFAFA;
            }
            QLineEdit:focus, QTextEdit:focus {
                border: 2px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.setup_content_area()
        main_layout.addWidget(self.scroll_area)
        
    def setup_content_area(self):
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        # --- SCROLLBAR STYLE (Sama seperti MentorDashboardUI) ---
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
        
        # Container Utama (Background Abu-abu Muda)
        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #FAFAFA;") 
        
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(40, 40, 40, 60)
        self.content_layout.setSpacing(25)

        # --- HEADER ---
        lbl_header = QLabel("Aktivitas Baru")
        lbl_header.setStyleSheet("font-size: 14px; font-weight: bold; color: #757575;")
        self.content_layout.addWidget(lbl_header)

        lbl_question = QLabel("Apa yang ingin kamu catat hari ini?")
        lbl_question.setStyleSheet("font-size: 24px; font-weight: bold; color: #212121; margin-bottom: 5px;")
        self.content_layout.addWidget(lbl_question)

        # --- CARD 1: PILIH KATEGORI ---
        self.create_category_card()

        # --- CARD 2: FORM INPUT (DINAMIS) ---
        self.form_card = QFrame()
        self.setup_card_style(self.form_card)
        self.form_layout = QVBoxLayout(self.form_card)
        self.form_layout.setContentsMargins(25, 25, 25, 25)
        self.form_layout.setSpacing(20)

        # Container-container form
        self.widget_olahraga = QWidget()
        self.setup_olahraga_ui()
        self.form_layout.addWidget(self.widget_olahraga)

        self.widget_minum = QWidget()
        self.setup_minum_ui()
        self.form_layout.addWidget(self.widget_minum)
        self.widget_minum.hide()

        self.widget_tidur = QWidget()
        self.setup_tidur_ui()
        self.form_layout.addWidget(self.widget_tidur)
        self.widget_tidur.hide()

        self.content_layout.addWidget(self.form_card)

        # --- CARD 3: CATATAN ---
        self.create_note_card()

        # --- FOOTER BUTTONS ---
        self.create_footer_buttons()
        
        self.content_layout.addStretch()
        self.scroll_area.setWidget(content_widget)

    def setup_card_style(self, widget):
        """Helper untuk membuat widget terlihat seperti Card putih"""
        widget.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 12px;
                border: 1px solid #E0E0E0;
            }
        """)

    def create_category_card(self):
        card = QFrame()
        self.setup_card_style(card)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(25, 20, 25, 25)
        layout.setSpacing(15)

        lbl = QLabel("Pilih Kategori")
        lbl.setStyleSheet("font-weight: bold; font-size: 16px; color: #424242; border: none;")
        layout.addWidget(lbl)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)
        
        self.category_group = QButtonGroup(self)
        self.category_group.setExclusive(True)
        
        categories = ["Olahraga", "Minum", "Tidur"]
        icons = ["🏃", "💧", "😴"]
        
        for i, name in enumerate(categories):
            btn = QPushButton(f"{icons[i]}  {name}")
            btn.setCheckable(True)
            btn.setFixedSize(160, 50)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            if i == 0: btn.setChecked(True)
            
            # Style mirip tombol pill di dashboard
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #FFFFFF; 
                    color: #616161; 
                    border: 1px solid #E0E0E0; 
                    border-radius: 25px;
                    font-weight: 600; 
                    font-size: 14px;
                }
                QPushButton:checked {
                    background-color: #E3F2FD; 
                    color: #1976D2; 
                    border: 1px solid #2196F3;
                }
                QPushButton:hover:!checked {
                    background-color: #F5F5F5;
                }
            """)
            self.category_group.addButton(btn, i)
            btn_layout.addWidget(btn)
            
        btn_layout.addStretch()
        layout.addLayout(btn_layout)
        self.content_layout.addWidget(card)
        
        # Connect signal
        self.category_group.buttonClicked.connect(self.on_category_changed)

    def create_note_card(self):
        card = QFrame()
        self.setup_card_style(card)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(25, 20, 25, 25)
        
        lbl_note = QLabel("Catatan Pengalaman / Jurnal")
        lbl_note.setStyleSheet("font-weight: bold; font-size: 16px; color: #424242; border: none; margin-bottom: 10px;")
        layout.addWidget(lbl_note)

        self.inp_note = QTextEdit()
        self.inp_note.setPlaceholderText("Ceritakan pengalamanmu (misal: Tidur nyenyak, lari lancar, dll)...")
        self.inp_note.setFixedHeight(100)
        # Style override khusus untuk remove border bawaan textedit agar menyatu dengan style global
        self.inp_note.setStyleSheet("""
            QTextEdit {
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding: 15px;
                font-size: 14px;
                background-color: #FAFAFA;
            }
            QTextEdit:focus {
                border: 2px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)
        layout.addWidget(self.inp_note)
        self.content_layout.addWidget(card)

    def on_category_changed(self, button):
        category = button.text()
        self.widget_olahraga.hide()
        self.widget_minum.hide()
        self.widget_tidur.hide()
        
        if "Olahraga" in category:
            self.widget_olahraga.show()
        elif "Minum" in category:
            self.widget_minum.show()
        elif "Tidur" in category:
            self.widget_tidur.show()

    # ================= UI SECTIONS (Inside Card) =================

    def setup_olahraga_ui(self):
        layout = QVBoxLayout(self.widget_olahraga)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)
        
        # Tipe
        lbl_type = QLabel("Jenis Olahraga")
        lbl_type.setStyleSheet("font-weight: bold; font-size: 14px; border: none;")
        layout.addWidget(lbl_type)

        type_layout = QHBoxLayout()
        self.sport_type_group = QButtonGroup(self)
        sports = ["Lari", "Jalan", "Berenang", "Bersepeda", "Gym"]
        
        for i, name in enumerate(sports):
            btn = QPushButton(name)
            btn.setCheckable(True)
            btn.setFixedSize(110, 40)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet(self.get_option_btn_style())
            self.sport_type_group.addButton(btn, i)
            type_layout.addWidget(btn)
        type_layout.addStretch()
        layout.addLayout(type_layout)

        # Durasi
        lbl_dur = QLabel("Durasi Olahraga (Menit)")
        lbl_dur.setStyleSheet("font-weight: bold; font-size: 14px; border: none;")
        layout.addWidget(lbl_dur)
        self.inp_sport_dur = QLineEdit()
        self.inp_sport_dur.setPlaceholderText("Contoh: 45")
        self.inp_sport_dur.setFixedHeight(45)
        layout.addWidget(self.inp_sport_dur)

        # Intensitas
        lbl_int = QLabel("Intensitas")
        lbl_int.setStyleSheet("font-weight: bold; font-size: 14px; border: none;")
        layout.addWidget(lbl_int)

        int_layout = QHBoxLayout()
        self.int_group = QButtonGroup(self)
        intensities = ["Rendah", "Sedang", "Tinggi"]
        for i, level in enumerate(intensities):
            btn = QPushButton(level)
            btn.setCheckable(True)
            btn.setFixedSize(110, 40)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet(self.get_option_btn_style())
            self.int_group.addButton(btn, i)
            int_layout.addWidget(btn)
        int_layout.addStretch()
        layout.addLayout(int_layout)

    def setup_minum_ui(self):
        layout = QVBoxLayout(self.widget_minum)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)
        
        lbl_vol = QLabel("Jumlah Air Minum (ml)")
        lbl_vol.setStyleSheet("font-weight: bold; font-size: 14px; border: none;")
        layout.addWidget(lbl_vol)

        self.inp_water_vol = QLineEdit()
        self.inp_water_vol.setPlaceholderText("Contoh: 250")
        self.inp_water_vol.setFixedHeight(45)
        layout.addWidget(self.inp_water_vol)
        
        # Shortcut buttons
        lbl_quick = QLabel("Tambah Cepat:")
        lbl_quick.setStyleSheet("font-size: 12px; color: #757575; border: none;")
        layout.addWidget(lbl_quick)

        quick_layout = QHBoxLayout()
        quick_vals = [200, 250, 500, 600]
        for val in quick_vals:
            btn = QPushButton(f"+{val} ml")
            btn.setFixedSize(90, 35)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet(self.get_shortcut_btn_style())
            btn.clicked.connect(lambda checked, v=val: self.add_water_val(v))
            quick_layout.addWidget(btn)
        quick_layout.addStretch()
        layout.addLayout(quick_layout)

    def setup_tidur_ui(self):
        layout = QVBoxLayout(self.widget_tidur)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        lbl_dur = QLabel("Durasi Tidur (Jam)")
        lbl_dur.setStyleSheet("font-weight: bold; font-size: 14px; border: none;")
        layout.addWidget(lbl_dur)

        self.inp_sleep_dur = QLineEdit()
        self.inp_sleep_dur.setPlaceholderText("Contoh: 8")
        self.inp_sleep_dur.setFixedHeight(45)
        layout.addWidget(self.inp_sleep_dur)

        # Shortcut buttons
        quick_layout = QHBoxLayout()
        quick_vals = [6, 7, 8, 9]
        for val in quick_vals:
            btn = QPushButton(f"{val} Jam")
            btn.setFixedSize(90, 35)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet(self.get_shortcut_btn_style())
            btn.clicked.connect(lambda checked, v=val: self.inp_sleep_dur.setText(str(v)))
            quick_layout.addWidget(btn)
        quick_layout.addStretch()
        layout.addLayout(quick_layout)

    def add_water_val(self, val):
        current = self.inp_water_vol.text()
        if not current.isdigit(): current = 0
        else: current = int(current)
        self.inp_water_vol.setText(str(current + val))

    # --- Button Styles ---
    def get_option_btn_style(self):
        return """
            QPushButton {
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                background-color: white;
                color: #424242;
                font-weight: 600;
                font-size: 13px;
            }
            QPushButton:checked {
                border: 2px solid #2196F3;
                background-color: #E3F2FD;
                color: #1976D2;
            }
            QPushButton:hover:!checked {
                background-color: #F5F5F5;
            }
        """
    
    def get_shortcut_btn_style(self):
        return """
            QPushButton {
                border: 1px solid #2196F3;
                color: #2196F3;
                border-radius: 17px;
                background: white;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover { background-color: #E3F2FD; }
        """

    def create_footer_buttons(self):
        footer_layout = QHBoxLayout()
        
        self.btn_save = QPushButton("Simpan Aktivitas")
        self.btn_save.setFixedSize(180, 50)
        self.btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50; 
                color: white; 
                font-weight: bold; 
                border-radius: 25px;
                font-size: 15px;
                border: none;
            }
            QPushButton:hover { background-color: #43A047; }
        """)

        self.btn_back = QPushButton("Batal")
        self.btn_back.setFixedSize(120, 50)
        self.btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_back.setStyleSheet("""
            QPushButton {
                background-color: transparent; 
                color: #757575; 
                font-weight: bold; 
                border-radius: 25px;
                font-size: 15px;
                border: 1px solid #E0E0E0;
            }
            QPushButton:hover { background-color: #EEEEEE; color: #424242; }
        """)
        
        self.btn_back.clicked.connect(self.back_clicked.emit)

        footer_layout.addWidget(self.btn_save)
        footer_layout.addSpacing(15)
        footer_layout.addWidget(self.btn_back)
        footer_layout.addStretch()

        self.content_layout.addLayout(footer_layout)

    # --- CONTROLLER API ---
    def get_data(self):
        cat_btn = self.category_group.checkedButton()
        category = cat_btn.text().split("  ")[-1] # Remove Icon
        
        data = {
            "category": category,
            "note": self.inp_note.toPlainText() 
        }

        if category == "Olahraga":
            sport_btn = self.sport_type_group.checkedButton()
            int_btn = self.int_group.checkedButton()
            
            data["type"] = sport_btn.text() if sport_btn else None
            data["duration"] = self.inp_sport_dur.text()
            data["intensity"] = int_btn.text() if int_btn else None
            
        elif category == "Minum":
            data["volume_ml"] = self.inp_water_vol.text()
            
        elif category == "Tidur":
            data["duration_hours"] = self.inp_sleep_dur.text()

        return data

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TambahAktivitasUI()
    window.btn_save.clicked.connect(lambda: print("Data:", window.get_data()))
    window.show()
    sys.exit(app.exec())