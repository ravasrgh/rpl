import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, 
                             QHBoxLayout, QScrollArea, QFrame, QLineEdit, 
                             QPushButton, QTextEdit, QButtonGroup)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

class TambahAktivitasUI(QWidget):
    # DEFINE SIGNAL AGAR BISA DITANGKAP DI TESTING.PY
    back_clicked = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Tambah Aktivitas")
        self.resize(1280, 800)

        self.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                color: #000000;
                font-family: 'Segoe UI', sans-serif;
            }
            QLabel {
                color: #000000;
                border: none;
            }
        """)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 2. Content
        self.setup_content_area()
        main_layout.addWidget(self.scroll_area)
        
    def setup_content_area(self):
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        # === UPDATE STYLE SCROLLBAR (SAMA DENGAN REKOMENDASI_UI) ===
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
        content_widget.setStyleSheet("background-color: #FFFFFF;")
        
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(50, 40, 50, 40)
        self.content_layout.setSpacing(25)

        # --- Header ---
        lbl_header = QLabel("Aktivitas")
        lbl_header.setStyleSheet("font-size: 16px; font-weight: bold; color: #757575;")
        self.content_layout.addWidget(lbl_header)

        lbl_question = QLabel("Apa aktivitas yang kamu lakukan?")
        lbl_question.setWordWrap(True)
        lbl_question.setStyleSheet("font-size: 28px; font-weight: bold; color: #000000; margin-bottom: 10px;")
        self.content_layout.addWidget(lbl_question)

        # --- Section 1: Tipe Aktivitas (Buttons) ---
        self.create_type_section()

        # --- Section 2: Durasi ---
        lbl_dur = QLabel("Durasi (Menit)")
        lbl_dur.setStyleSheet("font-weight: bold; font-size: 14px; margin-top: 10px;")
        self.content_layout.addWidget(lbl_dur)

        self.inp_dur = QLineEdit()
        self.inp_dur.setPlaceholderText("Contoh: 30")
        self.inp_dur.setFixedHeight(50)
        self.inp_dur.setStyleSheet("""
            QLineEdit {
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding: 0 15px;
                font-size: 14px;
                background-color: #FAFAFA;
            }
            QLineEdit:focus {
                border: 2px solid #2196F3;
                background-color: #FFFFFF;
            }
        """)
        self.content_layout.addWidget(self.inp_dur)

        # --- Section 3: Intensitas ---
        self.create_intensity_section()

        # --- Section 4: Catatan ---
        lbl_note = QLabel("Catatan Pengalaman")
        lbl_note.setStyleSheet("font-weight: bold; font-size: 14px; margin-top: 10px;")
        self.content_layout.addWidget(lbl_note)

        self.inp_note = QTextEdit()
        self.inp_note.setPlaceholderText("Ceritakan pengalaman olahragamu hari ini...")
        self.inp_note.setFixedHeight(120)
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
        self.content_layout.addWidget(self.inp_note)

        self.content_layout.addSpacing(20)

        # --- Footer Buttons ---
        self.create_footer_buttons()
        
        self.content_layout.addStretch()
        self.scroll_area.setWidget(content_widget)

    def create_type_section(self):
        lbl_type = QLabel("Tipe Aktivitas")
        lbl_type.setStyleSheet("font-weight: bold; font-size: 14px;")
        self.content_layout.addWidget(lbl_type)

        type_layout = QHBoxLayout()
        type_layout.setSpacing(15)
        
        self.type_group = QButtonGroup(self)
        self.type_group.setExclusive(True) 
        
        activity_types = ["Lari", "Jalan", "Berenang", "Bersepeda", "Tidur", "Minum", "Lainnya"]
        for i, name in enumerate(activity_types):
            btn = QPushButton(name)
            btn.setCheckable(True)
            btn.setFixedSize(150, 50)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    border: 1px solid #E0E0E0;
                    border-radius: 8px;
                    background-color: white;
                    color: black;
                    font-weight: bold;
                    font-size: 14px;
                }
                QPushButton:checked {
                    border: 2px solid #2196F3;
                    background-color: #E3F2FD;
                    color: #1976D2;
                }
                QPushButton:hover {
                    background-color: #F5F5F5;
                    border: 1px solid #BDBDBD;
                }
            """)
            self.type_group.addButton(btn, i)
            type_layout.addWidget(btn)
        
        type_layout.addStretch()
        self.content_layout.addLayout(type_layout)
        # connect to update duration label/placeholder when type changes
        for btn in self.type_group.buttons():
            btn.clicked.connect(self._on_type_changed)

    def _on_type_changed(self):
        btn = self.type_group.checkedButton()
        t = btn.text() if btn else None
        # change durasi label/placeholder based on type
        if hasattr(self, 'lbl_dur'):
            if t == 'Minum':
                self.lbl_dur.setText('Jumlah (ml)')
                self.inp_dur.setPlaceholderText('Contoh: 2500')
            elif t == 'Tidur':
                self.lbl_dur.setText('Durasi (Jam)')
                self.inp_dur.setPlaceholderText('Contoh: 7.5')
            else:
                self.lbl_dur.setText('Durasi (Menit)')
                self.inp_dur.setPlaceholderText('Contoh: 30')

    def create_intensity_section(self):
        lbl_int = QLabel("Intensitas")
        lbl_int.setStyleSheet("font-weight: bold; font-size: 14px; margin-top: 10px;")
        self.content_layout.addWidget(lbl_int)

        int_layout = QHBoxLayout()
        int_layout.setSpacing(15)
        
        self.int_group = QButtonGroup(self)
        self.int_group.setExclusive(True)

        intensities = ["Rendah", "Sedang", "Tinggi"]
        
        for i, level in enumerate(intensities):
            btn = QPushButton(level)
            btn.setCheckable(True)
            btn.setFixedSize(150, 50)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    border: 1px solid #E0E0E0;
                    border-radius: 8px;
                    background-color: white;
                    color: black;
                    font-weight: bold;
                    font-size: 14px;
                }
                QPushButton:checked {
                    border: 2px solid #2196F3;
                    background-color: #E3F2FD;
                    color: #1976D2;
                }
                QPushButton:hover {
                    background-color: #F5F5F5;
                    border: 1px solid #BDBDBD;
                }
            """)
            self.int_group.addButton(btn, i)
            int_layout.addWidget(btn)

        int_layout.addStretch()
        self.content_layout.addLayout(int_layout)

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
                font-size: 14px;
                border: none;
            }
            QPushButton:hover { background-color: #43A047; }
            QPushButton:pressed { background-color: #388E3C; }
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
                font-size: 14px;
                border: 1px solid #E0E0E0;
            }
            QPushButton:hover { background-color: #F5F5F5; color: #616161; }
        """)
        
        # CONNECT SIGNAL: Saat tombol Batal diklik, emit sinyal back_clicked
        self.btn_back.clicked.connect(self.back_clicked.emit)

        footer_layout.addWidget(self.btn_save)
        footer_layout.addSpacing(15)
        footer_layout.addWidget(self.btn_back)
        footer_layout.addStretch()

        self.content_layout.addLayout(footer_layout)

    # --- PUBLIC METHODS (CONTROLLER API) ---

    def get_activity_data(self):
        """Mengambil data dari form dalam bentuk dictionary"""
        type_btn = self.type_group.checkedButton()
        act_type = type_btn.text() if type_btn else None

        int_btn = self.int_group.checkedButton()
        intensity = int_btn.text() if int_btn else None

        return {
            "type": act_type,
            "duration": self.inp_dur.text(),
            "intensity": intensity,
            "note": self.inp_note.toPlainText()
        }
    
    def clear_form(self):
        """Mereset semua input"""
        self.inp_dur.clear()
        self.inp_note.clear()
        
        self.type_group.setExclusive(False)
        for btn in self.type_group.buttons():
            btn.setChecked(False)
        self.type_group.setExclusive(True)

        self.int_group.setExclusive(False)
        for btn in self.int_group.buttons():
            btn.setChecked(False)
        self.int_group.setExclusive(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TambahAktivitasUI()
    
    # --- SIMULASI CONTROLLER ---
    def handle_save():
        data = window.get_activity_data()
        if not data['type']:
            print("Error: Tipe Aktivitas belum dipilih!")
        elif not data['duration']:
            print("Error: Durasi belum diisi!")
        else:
            print("Data Disimpan:", data)
            window.clear_form()

    window.btn_save.clicked.connect(handle_save)
    # Test signal back
    window.back_clicked.connect(lambda: print("Sinyal Back Diterima!"))
    
    window.show()
    sys.exit(app.exec())