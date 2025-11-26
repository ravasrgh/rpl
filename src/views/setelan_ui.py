from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea, QLineEdit,
    QCheckBox, QComboBox, QSpinBox, QGroupBox,
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from views.components import BackButton


# ===================== HELPER GROUP & ROW =====================

class SettingGroup(QGroupBox):
    """Card/group untuk satu kategori pengaturan."""
    def __init__(self, title: str, icon: str = ""):
        super().__init__()
        self.group_title = title
        self.group_icon = icon
        self.setup_ui()

    def setup_ui(self):
        self.setTitle(f"{self.group_icon}  {self.group_title}")
        self.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        self.setStyleSheet("""
            QGroupBox {
                background-color: #FFFFFF;
                border: 1px solid #E0E0E0;
                border-radius: 14px;
                padding: 22px 20px 20px 20px;
                margin-top: 18px;
                color: #212121;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 4px 14px;
                border-radius: 8px;
                background-color: #FFFFFF;
                color: #2196F3;
            }
        """)


class SettingRow(QFrame):
    """Baris label + kontrol (dipakai kalau mau)."""
    def __init__(self, label: str, widget: QWidget):
        super().__init__()
        self.setup_ui(label, widget)

    def setup_ui(self, label: str, widget: QWidget):
        self.setStyleSheet("QFrame { border: none; background: transparent; }")
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 4, 0, 4)
        layout.setSpacing(18)

        lbl = QLabel(label)
        lbl.setFont(QFont("Segoe UI", 11))
        lbl.setStyleSheet("color: #424242;")
        lbl.setMinimumWidth(230)

        layout.addWidget(lbl)
        layout.addWidget(widget, stretch=1)


# ========================= MAIN UI ===========================

class SetelanUI(QWidget):
    """Halaman Pengaturan/Setelan Healthy Buddy (scroll full page)."""

    save_settings = pyqtSignal(dict)
    reset_settings = pyqtSignal()
    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings_widgets = {}
        self.setup_ui()

    # ------------------------ UI SETUP ------------------------

    def setup_ui(self):
        self.setStyleSheet("background-color: #F8F9FA;")

        # root → langsung QScrollArea agar 1 halaman full bisa discroll
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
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
        root_layout.addWidget(scroll_area)

        # isi scroll
        content = QWidget()
        scroll_area.setWidget(content)

        main_layout = QVBoxLayout(content)
        main_layout.setContentsMargins(45, 35, 45, 35)
        main_layout.setSpacing(24)

        # ========== HEADER ==========
        header_layout = QHBoxLayout()
        header_layout.setSpacing(15)

        back_btn = BackButton()
        back_btn.clicked.connect(self.back_clicked.emit)
        header_layout.addWidget(back_btn)

        icon_label = QLabel("⚙️")
        icon_label.setFont(QFont("Segoe UI Emoji", 28))
        header_layout.addWidget(icon_label)

        title_container = QVBoxLayout()
        title_container.setSpacing(3)

        header = QLabel("Pengaturan")
        header.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        title_container.addWidget(header)

        subtitle = QLabel("Sesuaikan aplikasi sesuai preferensi Anda")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #616161;")
        title_container.addWidget(subtitle)

        header_layout.addLayout(title_container)
        header_layout.addStretch()
        main_layout.addLayout(header_layout)

        # ================== 2. NOTIFIKASI =====================
        notif_group = SettingGroup("Notifikasi", "🔔")
        notif_layout = QVBoxLayout()
        notif_layout.setSpacing(10)

        self.notif_push = QCheckBox("Aktifkan notifikasi push")
        self.notif_push.setFont(QFont("Segoe UI", 11))
        self.notif_push.setChecked(True)
        self.notif_push.setStyleSheet(self.get_checkbox_style())
        notif_layout.addWidget(self.notif_push)

        self.notif_email = QCheckBox("Kirim notifikasi via email")
        self.notif_email.setFont(QFont("Segoe UI", 11))
        self.notif_email.setStyleSheet(self.get_checkbox_style())
        notif_layout.addWidget(self.notif_email)

        self.reminder_target = QCheckBox("Pengingat target harian")
        self.reminder_target.setFont(QFont("Segoe UI", 11))
        self.reminder_target.setChecked(True)
        self.reminder_target.setStyleSheet(self.get_checkbox_style())
        notif_layout.addWidget(self.reminder_target)

        # Waktu pengingat
        time_row_layout = QHBoxLayout()
        time_row_layout.setSpacing(12)

        lbl_time = QLabel("Waktu pengingat:")
        lbl_time.setFont(QFont("Segoe UI", 11))
        lbl_time.setStyleSheet("color: #424242;")
        time_row_layout.addWidget(lbl_time)

        self.reminder_hour = QSpinBox()
        self.reminder_hour.setRange(0, 23)
        self.reminder_hour.setValue(8)
        self.reminder_hour.setSuffix(":00")
        self.reminder_hour.setFont(QFont("Segoe UI", 11))
        self.reminder_hour.setFixedHeight(40)
        self.reminder_hour.setStyleSheet(self.get_input_style())
        self.reminder_hour.setMinimumWidth(90)

        time_row_layout.addWidget(self.reminder_hour)
        time_row_layout.addStretch()
        notif_layout.addLayout(time_row_layout)

        notif_group.setLayout(notif_layout)
        main_layout.addWidget(notif_group)

        # ================== 3. PRIVASI & KEAMANAN =============
        privacy_group = SettingGroup("Privasi & Keamanan", "🔒")
        privacy_layout = QVBoxLayout()
        privacy_layout.setSpacing(10)

        self.profil_publik = QCheckBox("Jadikan profil saya publik")
        self.profil_publik.setFont(QFont("Segoe UI", 11))
        self.profil_publik.setStyleSheet(self.get_checkbox_style())
        privacy_layout.addWidget(self.profil_publik)

        self.share_progress = QCheckBox("Izinkan mentor melihat progres saya")
        self.share_progress.setFont(QFont("Segoe UI", 11))
        self.share_progress.setChecked(True)
        self.share_progress.setStyleSheet(self.get_checkbox_style())
        privacy_layout.addWidget(self.share_progress)

        change_pass_btn = QPushButton("🔑 Ubah Password")
        change_pass_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        change_pass_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        change_pass_btn.setFixedHeight(42)
        change_pass_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 9px;
                padding: 0 22px;
                text-align: left;
            }
            QPushButton:hover { background-color: #F57C00; }
        """)
        privacy_layout.addWidget(change_pass_btn)

        privacy_group.setLayout(privacy_layout)
        main_layout.addWidget(privacy_group)

        # ================== 4. TAMPILAN =======================
        display_group = SettingGroup("Tampilan", "🎨")
        display_layout = QVBoxLayout()
        display_layout.setSpacing(10)

        # Tema
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Light (Terang)", "Dark (Gelap)", "Auto (Sistem)"])
        self.theme_combo.setFont(QFont("Segoe UI", 11))
        self.theme_combo.setFixedHeight(40)
        self.theme_combo.setStyleSheet(self.get_combo_style())
        display_layout.addWidget(SettingRow("Tema", self.theme_combo))

        # Bahasa
        self.lang_combo = QComboBox()
        self.lang_combo.addItems(["Bahasa Indonesia", "English", "简体中文"])
        self.lang_combo.setFont(QFont("Segoe UI", 11))
        self.lang_combo.setFixedHeight(40)
        self.lang_combo.setStyleSheet(self.get_combo_style())
        display_layout.addWidget(SettingRow("Bahasa", self.lang_combo))

        display_group.setLayout(display_layout)
        main_layout.addWidget(display_group)

        # ================== 5. DATA & STORAGE =================
        data_group = SettingGroup("Data & Storage", "💾")
        data_layout = QVBoxLayout()
        data_layout.setSpacing(10)

        self.auto_backup = QCheckBox("Backup otomatis data kesehatan")
        self.auto_backup.setFont(QFont("Segoe UI", 11))
        self.auto_backup.setChecked(True)
        self.auto_backup.setStyleSheet(self.get_checkbox_style())
        data_layout.addWidget(self.auto_backup)

        clear_cache_btn = QPushButton("🗑️ Bersihkan Cache")
        clear_cache_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        clear_cache_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        clear_cache_btn.setFixedHeight(42)
        clear_cache_btn.setStyleSheet("""
            QPushButton {
                background-color: #9E9E9E;
                color: white;
                border: none;
                border-radius: 9px;
                padding: 0 22px;
                text-align: left;
            }
            QPushButton:hover { background-color: #757575; }
        """)
        data_layout.addWidget(clear_cache_btn)

        export_btn = QPushButton("📤 Export Data Kesehatan")
        export_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        export_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        export_btn.setFixedHeight(42)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 9px;
                padding: 0 22px;
                text-align: left;
            }
            QPushButton:hover { background-color: #45A049; }
        """)
        data_layout.addWidget(export_btn)

        data_group.setLayout(data_layout)
        main_layout.addWidget(data_group)

        # ================== 6. TENTANG ========================
        about_group = SettingGroup("Tentang Aplikasi", "ℹ️")
        about_layout = QVBoxLayout()
        about_layout.setSpacing(6)

        app_info = QLabel(
            "Healthy Buddy v1.0.0\n"
            "© 2025 K02-G08 404 Not Found\n"
            "Institut Teknologi Bandung"
        )
        app_info.setFont(QFont("Segoe UI", 11))
        app_info.setStyleSheet("color: #616161; line-height: 1.6;")
        about_layout.addWidget(app_info)

        about_group.setLayout(about_layout)
        main_layout.addWidget(about_group)

        # ================ ACTION BUTTONS ======================
        button_frame = QFrame()
        button_frame.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1px solid #E0E0E0;
                padding: 18px 20px;
            }
        """)
        button_layout = QHBoxLayout(button_frame)
        button_layout.setContentsMargins(0, 0, 0, 0)
        button_layout.setSpacing(14)

        reset_btn = QPushButton("🔄 Reset ke Default")
        reset_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        reset_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        reset_btn.setFixedHeight(48)
        reset_btn.setStyleSheet("""
            QPushButton {
                background-color: #757575;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0 28px;
            }
            QPushButton:hover { background-color: #616161; }
        """)
        reset_btn.clicked.connect(self.on_reset)

        save_btn = QPushButton("💾 Simpan Pengaturan")
        save_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.setFixedHeight(48)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0 32px;
            }
            QPushButton:hover { background-color: #1976D2; }
            QPushButton:pressed { background-color: #0D47A1; }
        """)
        save_btn.clicked.connect(self.on_save)

        button_layout.addStretch()
        button_layout.addWidget(reset_btn)
        button_layout.addWidget(save_btn)

        main_layout.addWidget(button_frame)
        main_layout.addStretch()

    # ------------------------ STYLE HELPERS ------------------------

    def get_input_style(self) -> str:
        return """
            QLineEdit, QSpinBox {
                padding: 8px 12px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background-color: #FFFFFF;
                color: #212121;
            }
            QLineEdit:focus, QSpinBox:focus {
                border: 2px solid #2196F3;
            }
        """

    def get_checkbox_style(self) -> str:
        return """
            QCheckBox {
                color: #212121;
                spacing: 10px;
                padding: 4px 0;
            }
            QCheckBox::indicator {
                width: 22px;
                height: 22px;
                border: 2px solid #BDBDBD;
                border-radius: 4px;
                background-color: #FFFFFF;
            }
            QCheckBox::indicator:checked {
                background-color: #2196F3;
                border: 2px solid #2196F3;
            }
            QCheckBox::indicator:hover {
                border: 2px solid #2196F3;
            }
        """

    def get_combo_style(self) -> str:
        return """
            QComboBox {
                padding: 8px 12px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background-color: #FFFFFF;
                color: #212121;
            }
            QComboBox:hover {
                border: 2px solid #2196F3;
            }
            QComboBox::drop-down {
                border: none;
                width: 26px;
            }
        """

    # ------------------------ LOGIC ------------------------

    def on_save(self):
        """Kumpulkan & kirim data pengaturan."""
        settings = {
            "nama": self.nama_input.text(),
            "email": self.email_input.text(),
            "notif_push": self.notif_push.isChecked(),
            "notif_email": self.notif_email.isChecked(),
            "reminder_target": self.reminder_target.isChecked(),
            "reminder_hour": self.reminder_hour.value(),
            "profil_publik": self.profil_publik.isChecked(),
            "share_progress": self.share_progress.isChecked(),
            "theme": self.theme_combo.currentText(),
            "language": self.lang_combo.currentText(),
            "auto_backup": self.auto_backup.isChecked(),
        }
        self.save_settings.emit(settings)

        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.information(
            self,
            "✅ Pengaturan Disimpan",
            "Pengaturan Anda telah berhasil disimpan!\n\n"
            "Beberapa perubahan mungkin memerlukan restart aplikasi."
        )

    def on_reset(self):
        """Reset semua pengaturan ke default."""
        from PyQt6.QtWidgets import QMessageBox
        reply = QMessageBox.question(
            self,
            "Reset Pengaturan",
            "Apakah Anda yakin ingin mereset semua pengaturan ke default?\n\n"
            "Tindakan ini tidak dapat dibatalkan.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.nama_input.clear()
            self.email_input.clear()
            self.notif_push.setChecked(True)
            self.notif_email.setChecked(False)
            self.reminder_target.setChecked(True)
            self.reminder_hour.setValue(8)
            self.profil_publik.setChecked(False)
            self.share_progress.setChecked(True)
            self.theme_combo.setCurrentIndex(0)
            self.lang_combo.setCurrentIndex(0)
            self.auto_backup.setChecked(True)

            self.reset_settings.emit()

            QMessageBox.information(
                self,
                "✅ Reset Berhasil",
                "Semua pengaturan telah direset ke default."
            )

    def load_settings(self, settings: dict):
        """Dipanggil controller untuk mengisi nilai dari data."""
        self.nama_input.setText(settings.get("nama", ""))
        self.email_input.setText(settings.get("email", ""))
        self.notif_push.setChecked(settings.get("notif_push", True))
        self.notif_email.setChecked(settings.get("notif_email", False))
        self.reminder_target.setChecked(settings.get("reminder_target", True))
        self.reminder_hour.setValue(settings.get("reminder_hour", 8))
        self.profil_publik.setChecked(settings.get("profil_publik", False))
        self.share_progress.setChecked(settings.get("share_progress", True))

        theme_map = {"Light (Terang)": 0, "Dark (Gelap)": 1, "Auto (Sistem)": 2}
        self.theme_combo.setCurrentIndex(
            theme_map.get(settings.get("theme", "Light (Terang)"), 0)
        )

        lang_map = {"Bahasa Indonesia": 0, "English": 1, "简体中文": 2}
        self.lang_combo.setCurrentIndex(
            lang_map.get(settings.get("language", "Bahasa Indonesia"), 0)
        )

        self.auto_backup.setChecked(settings.get("auto_backup", True))


# Quick test standalone
if __name__ == "__main__":
    from PyQt6.QtWidgets import QApplication
    import sys

    app = QApplication(sys.argv)
    win = SetelanUI()
    win.show()
    sys.exit(app.exec())
