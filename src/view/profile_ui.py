import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, 
                             QHBoxLayout, QScrollArea, QFrame, QLineEdit, 
                             QPushButton, QGridLayout, QTextEdit, QSizePolicy)
from PyQt6.QtCore import Qt
from sidebar_ui import SidebarNavigation as Sidebar
from PyQt6.QtGui import QPixmap

class ProfileUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - Public Profile")
        self.resize(1280, 800)
        self.setStyleSheet("""
            QWidget {
                background-color: #FAFAFA;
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
                background-color: white;
                font-size: 14px;
                color: #000;
            }
            QLineEdit:focus, QTextEdit:focus {
                border: 1px solid #2196F3;
            }
        """)

        # Main Layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. Sidebar
        self.sidebar = Sidebar()
        self.sidebar.set_active_menu("Profile")
        main_layout.addWidget(self.sidebar)

        # 2. Scrollable Content
        self.setup_content_area()
        main_layout.addWidget(self.scroll_area)
        
    def setup_content_area(self):
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("border: none;")
        
        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #FFFFFF;")
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setContentsMargins(50, 40, 50, 40)
        self.content_layout.setSpacing(30)

        # --- Title ---
        lbl_title = QLabel("Public Profile")
        lbl_title.setStyleSheet("font-size: 28px; font-weight: bold; color: #212121;")
        self.content_layout.addWidget(lbl_title)

        # --- Top Section: Personal Info & Profile Pic ---
        self.create_top_section()

        self.content_layout.addSpacing(20)

        # --- Section: Data Kesehatan ---
        lbl_health = QLabel("Data Kesehatan")
        lbl_health.setStyleSheet("font-size: 28px; font-weight: bold; color: #212121;")
        self.content_layout.addWidget(lbl_health)

        # --- Health Data Grid ---
        self.create_health_grid()
        
        self.content_layout.addStretch()
        self.scroll_area.setWidget(content_widget)

    def create_top_section(self):
        top_section = QHBoxLayout()
        top_section.setSpacing(40)
        
        # --- Left Column: Inputs ---
        left_form = QVBoxLayout()
        left_form.setSpacing(15)

        # Simpan widget ke self agar bisa diakses controller
        _, self.inp_name = self._make_field("Name", "Contoh: Fayyaz Akmal Lauda")
        _, self.inp_nickname = self._make_field("Nickname", "Contoh: Fayyaz")
        _, self.inp_bio = self._make_field("Bio", "Tulis deskripsi tentang dirimu", is_textarea=True)

        left_form.addWidget(QLabel("Name", styleSheet="font-weight: bold; font-size: 14px;"))
        left_form.addWidget(self.inp_name)
        
        left_form.addWidget(QLabel("Nickname", styleSheet="font-weight: bold; font-size: 14px;"))
        left_form.addWidget(self.inp_nickname)
        
        left_form.addWidget(QLabel("Bio", styleSheet="font-weight: bold; font-size: 14px;"))
        left_form.addWidget(self.inp_bio)

        top_section.addLayout(left_form, stretch=2)

        # --- Right Column: Profile Picture & Save Button ---
        right_col = QVBoxLayout()
        right_col.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        # Circle Image Placeholder
        self.lbl_profile_pic = QLabel("IMG")
        self.lbl_profile_pic.setFixedSize(180, 180)
        self.lbl_profile_pic.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_profile_pic.setStyleSheet("""
            QLabel {
                background-color: #EEEEEE;
                border-radius: 90px; /* Circle: half of size */
                border: 4px solid #FFFFFF;
                box-shadow: 0px 4px 6px rgba(0,0,0,0.1);
                color: #BDBDBD;
                font-weight: bold;
            }
        """)
        
        # Edit Button
        self.btn_edit_pic = QPushButton(" Edit Foto")
        self.btn_edit_pic.setFixedWidth(100)
        self.btn_edit_pic.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_edit_pic.setStyleSheet("""
            QPushButton { background-color: #424242; color: white; border-radius: 15px; padding: 5px; font-size: 12px;}
            QPushButton:hover { background-color: #616161; }
        """)
        
        # Save Button
        self.btn_save = QPushButton("Simpan Profile")
        self.btn_save.setFixedSize(140, 45)
        self.btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #212121;
                color: white;
                font-weight: bold;
                border-radius: 8px;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #424242; }
        """)

        right_col.addWidget(self.lbl_profile_pic, alignment=Qt.AlignmentFlag.AlignCenter)
        right_col.addSpacing(10)
        right_col.addWidget(self.btn_edit_pic, alignment=Qt.AlignmentFlag.AlignCenter)
        right_col.addSpacing(30)
        right_col.addWidget(self.btn_save, alignment=Qt.AlignmentFlag.AlignCenter)
        
        top_section.addLayout(right_col, stretch=1)
        
        self.content_layout.addLayout(top_section)

    def create_health_grid(self):
        grid = QGridLayout()
        grid.setSpacing(20)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)

        # Row 1: Gender & Age
        _, self.inp_gender = self._make_field("Jenis Kelamin", "L / P")
        _, self.inp_age = self._make_field("Usia (tahun)", "Contoh: 19")

        grid.addWidget(QLabel("Jenis Kelamin", styleSheet="font-weight: bold; font-size: 14px;"), 0, 0)
        grid.addWidget(self.inp_gender, 1, 0)
        
        grid.addWidget(QLabel("Usia (tahun)", styleSheet="font-weight: bold; font-size: 14px;"), 0, 1)
        grid.addWidget(self.inp_age, 1, 1)

        # Row 2: Height & Weight
        _, self.inp_height = self._make_field("Tinggi Badan (cm)", "170")
        _, self.inp_weight = self._make_field("Berat Badan (kg)", "65")

        grid.addWidget(QLabel("Tinggi Badan (cm)", styleSheet="font-weight: bold; font-size: 14px;"), 2, 0)
        grid.addWidget(self.inp_height, 3, 0)
        
        grid.addWidget(QLabel("Berat Badan (kg)", styleSheet="font-weight: bold; font-size: 14px;"), 2, 1)
        grid.addWidget(self.inp_weight, 3, 1)

        # Row 3: History
        _, self.inp_history = self._make_field("Riwayat Penyakit", "Contoh: asma, diabetes...", is_textarea=True)
        grid.addWidget(QLabel("Riwayat Penyakit", styleSheet="font-weight: bold; font-size: 14px;"), 4, 0, 1, 2)
        grid.addWidget(self.inp_history, 5, 0, 1, 2)

        # Row 4: alergi
        _, self.inp_alergi = self._make_field("Alergi", "Contoh: obat, kacang...", is_textarea=True)
        grid.addWidget(QLabel("Alergi", styleSheet="font-weight: bold; font-size: 14px;"), 6, 0, 1, 2)
        grid.addWidget(self.inp_alergi, 7, 0, 1, 2)

        self.content_layout.addLayout(grid)

    # --- HELPER PRIVATE METHODS ---
    
    def _make_field(self, label_text, placeholder, is_textarea=False):
        """Creates a label and an input field (LineEdit or TextEdit)"""
        lbl = QLabel(label_text)
        
        if is_textarea:
            inp = QTextEdit()
            inp.setPlaceholderText(placeholder)
            inp.setFixedHeight(100)
        else:
            inp = QLineEdit()
            inp.setPlaceholderText(placeholder)
            inp.setFixedHeight(45)
            
        return lbl, inp

    # --- PUBLIC METHODS (CONTROLLER API) ---

    def get_profile_data(self):
        """Mengambil semua data dari form dalam bentuk dictionary"""
        return {
            "name": self.inp_name.text(),
            "nickname": self.inp_nickname.text(),
            "bio": self.inp_bio.toPlainText(),
            "gender": self.inp_gender.text(),
            "age": self.inp_age.text(),
            "height": self.inp_height.text(),
            "weight": self.inp_weight.text(),
            "history": self.inp_history.toPlainText(),
            "alergi": self.inp_alergi.toPlainText()
        }

    def set_profile_data(self, data):
        """Mengisi form dengan data dari dictionary (misal dari Database)"""
        self.inp_name.setText(data.get("name", ""))
        self.inp_nickname.setText(data.get("nickname", ""))
        self.inp_bio.setText(data.get("bio", ""))
        
        self.inp_gender.setText(data.get("gender", ""))
        self.inp_age.setText(str(data.get("age", "")))
        self.inp_height.setText(str(data.get("height", "")))
        self.inp_weight.setText(str(data.get("weight", "")))
        
        self.inp_history.setText(data.get("history", ""))
        self.inp_alergi.setText(data.get("alergi", ""))
        
    def set_profile_image(self, image_path):
        """Menampilkan gambar profil"""
        pixmap = QPixmap(image_path)
        if not pixmap.isNull():
            scaled = pixmap.scaled(180, 180, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation)
            
            # Create circular mask (Advanced) or just set pixmap on Label
            self.lbl_profile_pic.setPixmap(scaled)
            
            # Simple circular styling via stylesheet (works best if image is square)
            self.lbl_profile_pic.setStyleSheet(f"""
                QLabel {{
                    border-radius: 90px;
                    border: 4px solid #2196F3;
                }}
            """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProfileUI()
    
    # --- SIMULASI CONTROLLER ---
    dummy_data = {
        "name": "Fayyaz Akmal",
        "nickname": "Yaz",
        "bio": "Vibe coder yang hobi lari marathon.",
        "gender": "L",
        "age": 25,
        "height": 175,
        "weight": 70,
        "history": "Tidak ada riwayat penyakit serius.",
        "alergi": "Alergi debu."
    }
    window.set_profile_data(dummy_data)
    
    window.btn_save.clicked.connect(lambda: print("Data Saved:", window.get_profile_data()))
    
    window.show()
    sys.exit(app.exec())