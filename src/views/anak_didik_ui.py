import sys
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QTabWidget, QGridLayout, QSizePolicy,
    QDialog, QFormLayout, QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt, pyqtSignal, QSize
from PyQt6.QtGui import QFont, QColor, QPalette, QCursor

# --- KOMPONEN POPUP PROFIL ---
class StudentProfileDialog(QDialog):
    """Pop-up Dialog untuk menampilkan detail profil siswa"""
    def __init__(self, data, parent=None):
        super().__init__(parent)
        self.data = data
        self.setWindowTitle(f"Profil: {data['nama']}")
        self.setFixedSize(450, 550)
        self.setStyleSheet("background-color: #FFFFFF;")
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # 1. Header dengan Foto & Nama (Gradient Background)
        header = QFrame()
        header.setStyleSheet("""
            QFrame {
                background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #2196F3, stop:1 #1976D2);
                border-bottom-left-radius: 20px;
                border-bottom-right-radius: 20px;
            }
        """)
        header.setFixedHeight(160)
        header_layout = QVBoxLayout(header)
        header_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Icon Avatar Besar
        avatar = QLabel("👤")
        avatar.setFont(QFont("Segoe UI Emoji", 50))
        avatar.setStyleSheet("background: transparent; color: white;")
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(avatar)

        # Nama Siswa
        name_lbl = QLabel(self.data['nama'])
        name_lbl.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        name_lbl.setStyleSheet("color: white; background: transparent;")
        name_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(name_lbl)

        layout.addWidget(header)

        # 2. Konten Detail (Form Layout)
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(30, 30, 30, 20)

        # Grid Informasi
        grid = QGridLayout()
        grid.setVerticalSpacing(15)
        grid.setHorizontalSpacing(10)

        def add_row(row, label, value):
            lbl = QLabel(label)
            lbl.setFont(QFont("Segoe UI", 10, QFont.Weight.Medium))
            lbl.setStyleSheet("color: #7F8C8D;")
            
            val = QLabel(str(value))
            val.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
            val.setStyleSheet("color: #2C3E50;")
            val.setWordWrap(True)
            
            grid.addWidget(lbl, row, 0)
            grid.addWidget(val, row, 1)

        gender_full = "Laki-laki" if self.data['gender'] == 'L' else "Perempuan"
        
        add_row(0, "ID Siswa", f"#{self.data['id']}")
        add_row(1, "Usia", f"{self.data['usia']} Tahun")
        add_row(2, "Jenis Kelamin", gender_full)
        add_row(3, "Riwayat Penyakit", self.data.get('riwayat', '-'))
        add_row(4, "Alergi", self.data.get('alergi', '-'))
        add_row(5, "Status", "Aktif" if self.data.get('status') != 'pending' else "Menunggu Konfirmasi")

        content_layout.addLayout(grid)
        content_layout.addStretch()

        # Tombol Tutup
        btn_close = QPushButton("Tutup")
        btn_close.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_close.setFixedHeight(40)
        btn_close.setStyleSheet("""
            QPushButton {
                background-color: #ECEFF1;
                color: #455A64;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-family: "Segoe UI";
            }
            QPushButton:hover { background-color: #CFD8DC; }
        """)
        btn_close.clicked.connect(self.accept)
        content_layout.addWidget(btn_close)

        layout.addWidget(content_widget)


# --- HALAMAN UTAMA ---
class AnakDidikUI(QWidget):
    # Signal carrying dictionary of changes
    save_clicked = pyqtSignal(dict)
    
    def __init__(self):
        super().__init__()
        # State management
        self.pending_changes = {}
        self.setup_ui()
        self.load_dummy_data()

    def setup_ui(self):
        self.setStyleSheet("background-color: #F8F9FA;") # Background halaman yang bersih

        # Main Layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. Header Title (Fixed & Integrated)
        # PERUBAHAN: Background header disamakan dengan background utama, border dihapus
        header_container = QWidget()
        header_container.setStyleSheet("background-color: #F8F9FA; border: none;")
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(45, 40, 40, 10) # Margin atas diperbesar agar lega
        
        title_label = QLabel("Daftar Anak Didik")
        title_label.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #2C3E50;")
        header_layout.addWidget(title_label)
        
        main_layout.addWidget(header_container)

        # 2. Scroll Area Utama
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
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

        # Content Container dalam Scroll Area
        self.content_container = QWidget()
        self.content_container.setStyleSheet("background-color: transparent;")
        self.content_layout = QVBoxLayout(self.content_container)
        self.content_layout.setContentsMargins(40, 10, 40, 40)
        self.content_layout.setSpacing(20)

        # Setup Tabs
        self.setup_tabs()
        self.content_layout.addWidget(self.tab_widget)

        self.scroll_area.setWidget(self.content_container)
        main_layout.addWidget(self.scroll_area)

        # 3. Sticky Footer (Tombol Simpan)
        footer_container = QWidget()
        footer_container.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                border-top: 1px solid #E0E0E0;
            }
        """)
        # Shadow untuk footer agar terlihat mengambang
        footer_shadow = QGraphicsDropShadowEffect(self)
        footer_shadow.setBlurRadius(20)
        footer_shadow.setColor(QColor(0, 0, 0, 10))
        footer_shadow.setOffset(0, -2)
        footer_container.setGraphicsEffect(footer_shadow)

        footer_layout = QHBoxLayout(footer_container)
        footer_layout.setContentsMargins(40, 15, 40, 15)
        
        self.btn_simpan = QPushButton("Simpan Perubahan")
        self.btn_simpan.setFixedHeight(45)
        self.btn_simpan.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self.btn_simpan.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_simpan.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0 30px;
            }
            QPushButton:hover { background-color: #1976D2; }
            QPushButton:pressed { background-color: #0D47A1; }
            QPushButton:disabled { background-color: #CFD8DC; color: #90A4AE; }
        """)
        self.btn_simpan.clicked.connect(self.emit_save_signal)
        self.btn_simpan.setEnabled(False) # Disable default
        
        footer_layout.addStretch()
        footer_layout.addWidget(self.btn_simpan)
        main_layout.addWidget(footer_container)

    def setup_tabs(self):
        self.tab_widget = QTabWidget()
        self.tab_widget.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        
        # Styling Tab yang Rapi dan Highlight Tetap Ada
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background-color: transparent;
            }
            QTabBar::tab {
                background-color: transparent;
                color: #7F8C8D;
                padding: 12px 25px;
                border-bottom: 3px solid transparent;
                margin-right: 15px;
            }
            /* Highlight saat tab aktif */
            QTabBar::tab:selected {
                color: #2196F3;
                border-bottom: 3px solid #2196F3;
            }
            QTabBar::tab:hover {
                color: #34495E;
                background-color: #EAEDED;
                border-radius: 4px;
            }
        """)

        # Container Tab 1
        self.tab1_container = QWidget()
        self.tab1_layout = QVBoxLayout(self.tab1_container)
        self.tab1_layout.setContentsMargins(0, 20, 0, 0)
        self.tab1_layout.setSpacing(15)
        self.tab1_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Container Tab 2
        self.tab2_container = QWidget()
        self.tab2_layout = QVBoxLayout(self.tab2_container)
        self.tab2_layout.setContentsMargins(0, 20, 0, 0)
        self.tab2_layout.setSpacing(15)
        self.tab2_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.tab_widget.addTab(self.tab1_container, "Permintaan Baru")
        self.tab_widget.addTab(self.tab2_container, "Anak Didik Aktif")

    def load_dummy_data(self):
        # Data dummy
        self.new_requests = [
            {'id': 101, 'nama': 'Budi Santoso', 'usia': 20, 'gender': 'L', 'riwayat': 'Asma ringan', 'alergi': 'Kacang, Debu', 'status': 'pending'},
            {'id': 102, 'nama': 'Siti Aminah', 'usia': 22, 'gender': 'P', 'riwayat': 'Tidak ada', 'alergi': 'Tidak ada', 'status': 'pending'},
            {'id': 103, 'nama': 'Rudi Hartono', 'usia': 25, 'gender': 'L', 'riwayat': 'Cedera lutut (2022)', 'alergi': 'Seafood', 'status': 'pending'},
        ]

        self.active_students = [
            {'id': 201, 'nama': 'Dewi Lestari', 'usia': 24, 'gender': 'P', 'riwayat': 'Maag', 'alergi': 'Tidak ada', 'status': 'active'},
            {'id': 202, 'nama': 'Ahmad Dahlan', 'usia': 28, 'gender': 'L', 'riwayat': 'Hipertensi terkontrol', 'alergi': 'Penicillin', 'status': 'active'},
        ]

        self.refresh_lists()

    def refresh_lists(self):
        self.clear_layout(self.tab1_layout)
        self.clear_layout(self.tab2_layout)

        # Tab 1: Permintaan Baru
        if not self.new_requests:
            self.show_empty_state(self.tab1_layout, "Tidak ada permintaan bimbingan baru.")
        else:
            for data in self.new_requests:
                status = self.pending_changes.get(data['id'])
                card = self.create_student_card(data, is_request=True, current_status=status)
                self.tab1_layout.addWidget(card)

        # Tab 2: Anak Didik Aktif
        if not self.active_students:
            self.show_empty_state(self.tab2_layout, "Belum ada anak didik aktif.")
        else:
            for data in self.active_students:
                card = self.create_student_card(data, is_request=False)
                self.tab2_layout.addWidget(card)

    def show_empty_state(self, layout, message):
        container = QWidget()
        vbox = QVBoxLayout(container)
        
        icon = QLabel("📭")
        icon.setFont(QFont("Segoe UI Emoji", 40))
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        lbl = QLabel(message)
        lbl.setFont(QFont("Segoe UI", 12))
        lbl.setStyleSheet("color: #95A5A6;")
        lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        vbox.addWidget(icon)
        vbox.addWidget(lbl)
        layout.addWidget(container)

    def clear_layout(self, layout):
        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

    def create_student_card(self, data, is_request=True, current_status=None):
        """Membuat Card yang Rapi dan Interaktif"""
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 16px; /* Radius diperbesar */
                border: 1px solid #E0E0E0;
            }
            QFrame:hover {
                border: 1px solid #90CAF9; /* Highlight border saat hover */
                background-color: #FFFFFF;
            }
        """)
        
        # Shadow Effect yang lebih halus
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 0, 0, 10)) # Shadow lebih soft
        shadow.setOffset(0, 4)
        card.setGraphicsEffect(shadow)

        card_layout = QHBoxLayout(card)
        card_layout.setContentsMargins(30, 25, 30, 25) # Padding dalam diperbesar
        card_layout.setSpacing(25)

        # 1. Kolom Foto
        photo_frame = QFrame()
        photo_frame.setFixedSize(70, 70)
        photo_frame.setStyleSheet("""
            background-color: #E3F2FD;
            border-radius: 35px;
            border: none;
        """)
        photo_layout = QVBoxLayout(photo_frame)
        photo_layout.setContentsMargins(0,0,0,0)
        
        emoji = "👨‍🎓" if data['gender'] == 'L' else "👩‍🎓"
        photo_label = QLabel(emoji)
        photo_label.setFont(QFont("Segoe UI Emoji", 32))
        photo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        photo_label.setStyleSheet("background: transparent; border: none;")
        photo_layout.addWidget(photo_label)
        
        card_layout.addWidget(photo_frame, 0, Qt.AlignmentFlag.AlignTop)

        # 2. Kolom Info (Grid Layout)
        info_container = QWidget()
        info_container.setStyleSheet("border: none; background: transparent;")
        info_grid = QGridLayout(info_container)
        info_grid.setContentsMargins(0, 0, 0, 0)
        info_grid.setVerticalSpacing(8)
        info_grid.setHorizontalSpacing(20)

        # Nama
        name_label = QLabel(data['nama'])
        name_label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        name_label.setStyleSheet("color: #2C3E50;")
        info_grid.addWidget(name_label, 0, 0, 1, 2)

        # Detail Helper
        def add_detail(row, label, val):
            l = QLabel(label)
            l.setFont(QFont("Segoe UI", 10, QFont.Weight.Medium))
            l.setStyleSheet("color: #7F8C8D;")
            v = QLabel(val)
            v.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
            v.setStyleSheet("color: #455A64;")
            info_grid.addWidget(l, row, 0)
            info_grid.addWidget(v, row, 1)

        gender = "Laki-laki" if data['gender'] == 'L' else "Perempuan"
        add_detail(1, "Usia / Gender:", f"{data['usia']} thn  |  {gender}")
        add_detail(2, "Riwayat:", data['riwayat'])
        add_detail(3, "Alergi:", data['alergi'])

        card_layout.addWidget(info_container, 1)

        # 3. Kolom Aksi (Tombol)
        actions_container = QWidget()
        actions_container.setStyleSheet("border: none; background: transparent;")
        actions_layout = QVBoxLayout(actions_container)
        actions_layout.setContentsMargins(10, 0, 0, 0)
        actions_layout.setSpacing(10)
        actions_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        student_id = data['id']

        if is_request:
            # Logika Tombol Permintaan (Terima/Tolak/Status)
            if current_status == 'accepted':
                self._add_status_label(actions_layout, "✅ Diterima", "#27ae60")
                card.setStyleSheet("background-color: #F1F8E9; border: 1px solid #C5E1A5; border-radius: 16px;")
            elif current_status == 'rejected':
                self._add_status_label(actions_layout, "❌ Ditolak", "#c0392b")
                card.setStyleSheet("background-color: #FFEBEE; border: 1px solid #FFCDD2; border-radius: 16px;")
            else:
                # Tombol Terima
                btn_acc = QPushButton("Terima")
                btn_acc.setFixedSize(100, 36)
                btn_acc.setCursor(Qt.CursorShape.PointingHandCursor)
                btn_acc.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
                btn_acc.setStyleSheet("""
                    QPushButton { background-color: #4CAF50; color: white; border-radius: 8px; border: none; }
                    QPushButton:hover { background-color: #43A047; }
                """)
                btn_acc.clicked.connect(lambda ch, sid=student_id: self.handle_action(sid, 'accepted'))
                
                # Tombol Tolak
                btn_rej = QPushButton("Tolak")
                btn_rej.setFixedSize(100, 36)
                btn_rej.setCursor(Qt.CursorShape.PointingHandCursor)
                btn_rej.setFont(QFont("Segoe UI", 9))
                btn_rej.setStyleSheet("""
                    QPushButton { background-color: transparent; color: #D32F2F; border: 1px solid #D32F2F; border-radius: 8px; }
                    QPushButton:hover { background-color: #FFEBEE; }
                """)
                btn_rej.clicked.connect(lambda ch, sid=student_id: self.handle_action(sid, 'rejected'))

                actions_layout.addWidget(btn_acc)
                actions_layout.addWidget(btn_rej)
        else:
            # Tombol Lihat Profil (Interaktif)
            btn_profil = QPushButton("Lihat Profil")
            btn_profil.setFixedSize(120, 38)
            btn_profil.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_profil.setFont(QFont("Segoe UI", 9, QFont.Weight.DemiBold))
            btn_profil.setStyleSheet("""
                QPushButton {
                    background-color: transparent; color: #2196F3; border: 1px solid #2196F3; border-radius: 8px;
                }
                QPushButton:hover { background-color: #E3F2FD; }
            """)
            # Hubungkan ke fungsi open_profile_dialog
            btn_profil.clicked.connect(lambda ch, d=data: self.open_profile_dialog(d))
            actions_layout.addWidget(btn_profil)

        card_layout.addWidget(actions_container, 0, Qt.AlignmentFlag.AlignRight)
        return card

    def _add_status_label(self, layout, text, color):
        lbl = QLabel(text)
        lbl.setStyleSheet(f"color: {color}; font-weight: bold; font-size: 14px; border: none;")
        lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(lbl)

    # --- Interactivity Logic ---

    def open_profile_dialog(self, student_data):
        """Membuka Popup Dialog Profil"""
        dialog = StudentProfileDialog(student_data, self)
        dialog.exec() # Modal dialog (block interaction until closed)

    def handle_action(self, student_id, action):
        self.pending_changes[student_id] = action
        count = len(self.pending_changes)
        self.btn_simpan.setEnabled(True)
        self.btn_simpan.setText(f"Simpan ({count}) Perubahan")
        self.refresh_lists()

    def emit_save_signal(self):
        if not self.pending_changes:
            return
        
        # Emit signal
        self.save_clicked.emit(self.pending_changes)

        # Simulate update logic
        accepted_ids = [s_id for s_id, st in self.pending_changes.items() if st == 'accepted']
        
        temp_requests = []
        for req in self.new_requests:
            if req['id'] in accepted_ids:
                # Pindah ke aktif
                req['status'] = 'active'
                self.active_students.append(req)
            elif self.pending_changes.get(req['id']) != 'rejected':
                temp_requests.append(req)
        
        self.new_requests = temp_requests
        self.pending_changes.clear()
        self.btn_simpan.setEnabled(False)
        self.btn_simpan.setText("Simpan Perubahan")
        
        self.refresh_lists()
        if accepted_ids:
            self.tab_widget.setCurrentIndex(1)


# --- TESTING ---
if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication, QMessageBox
    app = QApplication(sys.argv)
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = QWidget()
    window.setWindowTitle("Test Anak Didik UI")
    window.resize(900, 700)
    layout = QVBoxLayout(window)
    layout.setContentsMargins(0,0,0,0)
    
    ui = AnakDidikUI()
    # Dummy handler untuk signal save
    def on_save(data):
        QMessageBox.information(window, "Info", f"Data tersimpan:\n{data}")
        
    ui.save_clicked.connect(on_save)
    layout.addWidget(ui)
    
    window.show()
    sys.exit(app.exec())