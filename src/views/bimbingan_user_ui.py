import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QGraphicsDropShadowEffect, QMessageBox,
    QDialog, QTextEdit, QDialogButtonBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor

# --- DIALOG UBAH TARGET ---
class EditTargetDialog(QDialog):
    def __init__(self, current_target, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ubah Target Bimbingan")
        self.setFixedSize(400, 300)
        # Background putih bersih
        self.setStyleSheet("""
            QDialog { background-color: white; }
            QLabel { color: #212121; }
        """)
        
        layout = QVBoxLayout(self)
        
        lbl = QLabel("Masukkan target baru yang ingin dicapai:")
        lbl.setFont(QFont("Segoe UI", 10))
        layout.addWidget(lbl)
        
        self.input_target = QTextEdit()
        self.input_target.setPlainText(current_target)
        self.input_target.setStyleSheet("""
            QTextEdit {
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding: 10px;
                font-family: 'Segoe UI';
                font-size: 13px;
                background-color: #FAFAFA;
                color: #212121; /* Pastikan teks input hitam */
            }
            QTextEdit:focus { border: 1px solid #2196F3; background-color: #FFFFFF; }
        """)
        layout.addWidget(self.input_target)
        
        # Tombol Dialog
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel)
        buttons.button(QDialogButtonBox.StandardButton.Save).setText("Simpan Perubahan")
        buttons.button(QDialogButtonBox.StandardButton.Save).setCursor(Qt.CursorShape.PointingHandCursor)
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Style Tombol
        buttons.setStyleSheet("""
            QPushButton { padding: 8px 16px; border-radius: 6px; font-family: 'Segoe UI'; font-weight: bold; }
            QPushButton[text="Simpan Perubahan"] { background-color: #2196F3; color: white; border: none; }
            QPushButton[text="Cancel"] { background-color: white; color: #757575; border: 1px solid #E0E0E0; }
        """)
        
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def get_new_target(self):
        return self.input_target.toPlainText()

# --- UI UTAMA ---
class BimbinganUserUI(QWidget):
    # Signals
    back_clicked = pyqtSignal()
    target_updated = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.current_target_text = "Mengurangi body fat sebanyak 5%" 
        self.setup_ui()
        self.set_dummy_data()

    def setup_ui(self):
        # Background Abu Soft
        self.setStyleSheet("""
            QWidget { background-color: #F8F9FA; color: #212121; }
            /* Style global untuk QMessageBox agar teks terbaca */
            QMessageBox { background-color: white; }
            QMessageBox QLabel { color: #000000; font-size: 13px; }
            QMessageBox QPushButton {
                background-color: #2196F3;
                color: white;
                border-radius: 5px;
                padding: 5px 15px;
                font-weight: bold;
            }
        """) 

        # Layout Utama
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Scroll Area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        
        # === UPDATE STYLE SCROLLBAR (SAMA DENGAN REKOMENDASI_UI) ===
        scroll_area.setStyleSheet("""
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

        # Kontainer Konten
        self.content_widget = QWidget()
        self.content_widget.setStyleSheet("background-color: #F8F9FA;")
        
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(40, 40, 40, 60)
        self.content_layout.setSpacing(25)

        # 1. Header
        self.lbl_title = QLabel("Bimbingan Saya")
        self.lbl_title.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        self.lbl_title.setStyleSheet("color: #263238;")
        self.content_layout.addWidget(self.lbl_title)

        # 2. Kartu Mentor
        self.create_mentor_card()

        # 3. Kartu Detail (Target & Status)
        self.create_target_card()

        # 4. Kartu Feedback
        self.create_feedback_card()

        # 5. Action Buttons (Telah Disederhanakan)
        self.create_actions()

        self.content_layout.addStretch()
        scroll_area.setWidget(self.content_widget)
        main_layout.addWidget(scroll_area)

    def add_shadow(self, widget):
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 15))
        widget.setGraphicsEffect(shadow)

    def create_mentor_card(self):
        card = QFrame()
        card.setStyleSheet("background-color: #FFFFFF; border-radius: 16px;")
        self.add_shadow(card)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        avatar = QLabel("👨‍🏫")
        avatar.setFixedSize(70, 70)
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setFont(QFont("Segoe UI Emoji", 35))
        avatar.setStyleSheet("background-color: #FFF3E0; border-radius: 35px; border: 2px solid #FF9800;")
        layout.addWidget(avatar)

        info = QVBoxLayout()
        lbl_label = QLabel("MENTOR PEMBIMBING")
        lbl_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        lbl_label.setStyleSheet("color: #90A4AE; letter-spacing: 1px;")
        
        self.lbl_mentor_name = QLabel("Nama Mentor")
        self.lbl_mentor_name.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        self.lbl_mentor_name.setStyleSheet("color: #263238;")
        
        self.lbl_mentor_spec = QLabel("Spesialisasi")
        self.lbl_mentor_spec.setFont(QFont("Segoe UI", 11))
        self.lbl_mentor_spec.setStyleSheet("color: #546E7A;")

        info.addWidget(lbl_label)
        info.addWidget(self.lbl_mentor_name)
        info.addWidget(self.lbl_mentor_spec)
        layout.addLayout(info)
        
        self.content_layout.addWidget(card)

    def create_target_card(self):
        card = QFrame()
        card.setStyleSheet("background-color: #FFFFFF; border-radius: 16px;")
        self.add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)

        h_layout = QHBoxLayout()
        lbl_icon = QLabel("🎯")
        lbl_icon.setFont(QFont("Segoe UI Emoji", 18))
        
        lbl_head = QLabel("Target Bimbingan")
        lbl_head.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_head.setStyleSheet("color: #263238;")
        
        self.lbl_status = QLabel("Sedang Berjalan")
        self.lbl_status.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        self.lbl_status.setStyleSheet("""
            background-color: #E8F5E9; color: #2E7D32; 
            padding: 6px 12px; border-radius: 12px;
        """)

        h_layout.addWidget(lbl_icon)
        h_layout.addWidget(lbl_head)
        h_layout.addStretch()
        h_layout.addWidget(self.lbl_status)
        layout.addLayout(h_layout)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setStyleSheet("color: #F5F5F5;")
        layout.addWidget(line)

        self.lbl_target_desc = QLabel(self.current_target_text)
        self.lbl_target_desc.setFont(QFont("Segoe UI", 16))
        self.lbl_target_desc.setStyleSheet("color: #37474F;")
        self.lbl_target_desc.setWordWrap(True)
        layout.addWidget(self.lbl_target_desc)

        self.content_layout.addWidget(card)

    def create_feedback_card(self):
        card = QFrame()
        card.setStyleSheet("background-color: #FFFFFF; border-radius: 16px;")
        self.add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)

        lbl_head = QLabel("💬 Feedback Terakhir")
        lbl_head.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_head.setStyleSheet("color: #263238;")
        layout.addWidget(lbl_head)

        self.lbl_date = QLabel("12 November 2025")
        self.lbl_date.setFont(QFont("Segoe UI", 10))
        self.lbl_date.setStyleSheet("color: #90A4AE;")
        layout.addWidget(self.lbl_date)

        lbl_fb_title = QLabel("Evaluasi:")
        lbl_fb_title.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        lbl_fb_title.setStyleSheet("color: #546E7A; margin-top: 5px;")
        layout.addWidget(lbl_fb_title)

        self.lbl_feedback = QLabel("-")
        self.lbl_feedback.setFont(QFont("Segoe UI", 12))
        self.lbl_feedback.setStyleSheet("color: #263238;")
        self.lbl_feedback.setWordWrap(True)
        layout.addWidget(self.lbl_feedback)

        lbl_mot_title = QLabel("Pesan Motivasi:")
        lbl_mot_title.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        lbl_mot_title.setStyleSheet("color: #FF9800; margin-top: 10px;")
        layout.addWidget(lbl_mot_title)

        self.lbl_motivation = QLabel("-")
        self.lbl_motivation.setFont(QFont("Segoe UI", 12, QFont.Weight.Medium))
        self.lbl_motivation.setStyleSheet("color: #455A64; font-style: italic;")
        self.lbl_motivation.setWordWrap(True)
        layout.addWidget(self.lbl_motivation)

        self.content_layout.addWidget(card)

    def create_actions(self):
        layout = QHBoxLayout()
        layout.setSpacing(15)

        # Tombol Ubah Target (Hitam)
        btn_edit = QPushButton("📝 Ubah Target")
        btn_edit.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_edit.setFixedSize(160, 45)
        btn_edit.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        btn_edit.setStyleSheet("""
            QPushButton {
                background-color: #212121; color: white; border-radius: 8px; border: none;
            }
            QPushButton:hover { background-color: #424242; }
        """)
        btn_edit.clicked.connect(self.handle_ubah_target)
        layout.addWidget(btn_edit)

        layout.addStretch() # Spacer agar tombol back di kanan

        # Tombol Back (Merah)
        btn_back = QPushButton("⬅ Kembali")
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setFixedSize(120, 45)
        btn_back.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        btn_back.setStyleSheet("""
            QPushButton {
                background-color: #F44336; color: white; border-radius: 8px; border: none;
            }
            QPushButton:hover { background-color: #D32F2F; }
        """)
        btn_back.clicked.connect(self.back_clicked.emit)
        layout.addWidget(btn_back)

        self.content_layout.addLayout(layout)

    # --- FUNGSI INTERAKTIF ---

    def handle_ubah_target(self):
        """Membuka Dialog Edit Target"""
        dialog = EditTargetDialog(self.current_target_text, self)
        if dialog.exec():
            new_target = dialog.get_new_target()
            if new_target:
                self.current_target_text = new_target
                self.lbl_target_desc.setText(new_target)
                self.target_updated.emit(new_target)
                
                # Menggunakan QMessageBox dengan style global agar teks terbaca
                msg = QMessageBox(self)
                msg.setWindowTitle("Sukses")
                msg.setText("Permintaan ubah target telah dikirim ke Mentor.")
                msg.setIcon(QMessageBox.Icon.Information)
                msg.exec()

    # --- SETTER DATA ---

    def set_dummy_data(self):
        self.lbl_mentor_name.setText("Fayyaz Akmal")
        self.lbl_mentor_spec.setText("Fat Loss & Metabolik Specialist")
        
        self.current_target_text = "Mengurangi body fat sebanyak 5% dalam 2 bulan dengan pola makan rendah gula."
        self.lbl_target_desc.setText(self.current_target_text)
        
        self.lbl_feedback.setText("Mengurangi konsumsi tepung dan gorengan. Coba perbanyak protein saat sarapan.")
        self.lbl_motivation.setText("Semangat terus! Progres minggu ini sudah sangat bagus.")

# --- TESTING BLOCK ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = BimbinganUserUI()
    window.resize(800, 700)
    window.setWindowTitle("Test Bimbingan User UI")
    window.show()
    
    sys.exit(app.exec())