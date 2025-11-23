from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QScrollArea, QLineEdit,
                             QCheckBox, QComboBox, QSpinBox, QGroupBox,
                             QFormLayout, QTextEdit)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor


class SettingGroup(QGroupBox):
    """Group box untuk satu kategori pengaturan"""
    def __init__(self, title, icon=""):
        super().__init__()
        self.group_title = title
        self.group_icon = icon
        self.setup_ui()
    
    def setup_ui(self):
        self.setTitle(f"{self.group_icon}  {self.group_title}")
        self.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        self.setStyleSheet("""
            QGroupBox {
                background-color: white;
                border: 2px solid #E0E0E0;
                border-radius: 12px;
                padding: 25px 20px 20px 20px;
                margin-top: 15px;
                color: #212121;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 5px 15px;
                background-color: white;
                border-radius: 6px;
                color: #2196F3;
            }
        """)


class SettingRow(QFrame):
    """Widget untuk satu baris pengaturan"""
    def __init__(self, label, widget):
        super().__init__()
        self.setup_ui(label, widget)
    
    def setup_ui(self, label, widget):
        self.setStyleSheet("""
            QFrame {
                background-color: transparent;
                border: none;
                padding: 8px 0px;
            }
        """)
        
        layout = QHBoxLayout(self)
        layout.setSpacing(20)
        
        # Label
        label_widget = QLabel(label)
        label_widget.setFont(QFont("Segoe UI", 12))
        label_widget.setStyleSheet("color: #424242;")
        label_widget.setMinimumWidth(250)
        layout.addWidget(label_widget)
        
        # Widget (input/checkbox/etc)
        layout.addWidget(widget, stretch=1)


class SetelanUI(QWidget):
    """Halaman Pengaturan/Setelan"""
    save_settings = pyqtSignal(dict)
    reset_settings = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings_widgets = {}
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header
        header_layout = QHBoxLayout()
        header_layout.setSpacing(15)
        
        icon_label = QLabel("⚙️")
        icon_label.setFont(QFont("Segoe UI Emoji", 28))
        header_layout.addWidget(icon_label)
        
        title_container = QVBoxLayout()
        title_container.setSpacing(5)
        
        header = QLabel("Pengaturan")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        title_container.addWidget(header)
        
        subtitle = QLabel("Sesuaikan aplikasi sesuai preferensi Anda")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #616161;")
        title_container.addWidget(subtitle)
        
        header_layout.addLayout(title_container)
        header_layout.addStretch()
        
        main_layout.addLayout(header_layout)
        
        # Scroll area untuk pengaturan
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)
        
        scroll_content = QWidget()
        settings_layout = QVBoxLayout(scroll_content)
        settings_layout.setSpacing(25)
        settings_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        # 1. Notifikasi
        notif_group = SettingGroup("Notifikasi", "🔔")
        notif_layout = QVBoxLayout()
        notif_layout.setSpacing(15)
        
        # Notifikasi push
        self.notif_push = QCheckBox("Aktifkan notifikasi push")
        self.notif_push.setFont(QFont("Segoe UI", 11))
        self.notif_push.setChecked(True)
        self.notif_push.setStyleSheet(self.get_checkbox_style())
        notif_layout.addWidget(self.notif_push)
        
        # Notifikasi email
        self.notif_email = QCheckBox("Kirim notifikasi via email")
        self.notif_email.setFont(QFont("Segoe UI", 11))
        self.notif_email.setStyleSheet(self.get_checkbox_style())
        notif_layout.addWidget(self.notif_email)
        
        # Reminder target
        self.reminder_target = QCheckBox("Pengingat target harian")
        self.reminder_target.setFont(QFont("Segoe UI", 11))
        self.reminder_target.setChecked(True)
        self.reminder_target.setStyleSheet(self.get_checkbox_style())
        notif_layout.addWidget(self.reminder_target)
        
        # Waktu reminder
        reminder_time_layout = QHBoxLayout()
        reminder_label = QLabel("Waktu pengingat:")
        reminder_label.setFont(QFont("Segoe UI", 11))
        reminder_label.setStyleSheet("color: #424242;")
        
        self.reminder_hour = QSpinBox()
        self.reminder_hour.setRange(0, 23)
        self.reminder_hour.setValue(8)
        self.reminder_hour.setSuffix(":00")
        self.reminder_hour.setFont(QFont("Segoe UI", 11))
        self.reminder_hour.setFixedHeight(40)
        self.reminder_hour.setStyleSheet(self.get_input_style())
        
        reminder_time_layout.addWidget(reminder_label)
        reminder_time_layout.addWidget(self.reminder_hour)
        reminder_time_layout.addStretch()
        
        notif_layout.addLayout(reminder_time_layout)
        
        notif_group.setLayout(notif_layout)
        settings_layout.addWidget(notif_group)
        
        # 2. Privasi & Keamanan
        privacy_group = SettingGroup("Privasi & Keamanan", "🔒")
        privacy_layout = QVBoxLayout()
        privacy_layout.setSpacing(15)
        
        # Profil publik
        self.profil_publik = QCheckBox("Jadikan profil saya publik")
        self.profil_publik.setFont(QFont("Segoe UI", 11))
        self.profil_publik.setStyleSheet(self.get_checkbox_style())
        privacy_layout.addWidget(self.profil_publik)
        
        # Bagikan progres
        self.share_progress = QCheckBox("Izinkan mentor melihat progres saya")
        self.share_progress.setFont(QFont("Segoe UI", 11))
        self.share_progress.setChecked(True)
        self.share_progress.setStyleSheet(self.get_checkbox_style())
        privacy_layout.addWidget(self.share_progress)
        
        # Ubah password button
        change_pass_btn = QPushButton("🔑 Ubah Password")
        change_pass_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        change_pass_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        change_pass_btn.setFixedHeight(45)
        change_pass_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0px 25px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #F57C00;
            }
        """)
        privacy_layout.addWidget(change_pass_btn)
        
        privacy_group.setLayout(privacy_layout)
        settings_layout.addWidget(privacy_group)
        
        # 3. Tampilan
        display_group = SettingGroup("Tampilan", "🎨")
        display_layout = QVBoxLayout()
        display_layout.setSpacing(15)
        
        # Tema
        theme_layout = QHBoxLayout()
        theme_label = QLabel("Tema:")
        theme_label.setFont(QFont("Segoe UI", 11))
        theme_label.setStyleSheet("color: #424242;")
        theme_label.setMinimumWidth(250)
        
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Light (Terang)", "Dark (Gelap)", "Auto (Sistem)"])
        self.theme_combo.setFont(QFont("Segoe UI", 11))
        self.theme_combo.setFixedHeight(40)
        self.theme_combo.setStyleSheet(self.get_combo_style())
        
        theme_layout.addWidget(theme_label)
        theme_layout.addWidget(self.theme_combo, stretch=1)
        
        display_layout.addLayout(theme_layout)
        
        # Bahasa
        lang_layout = QHBoxLayout()
        lang_label = QLabel("Bahasa:")
        lang_label.setFont(QFont("Segoe UI", 11))
        lang_label.setStyleSheet("color: #424242;")
        lang_label.setMinimumWidth(250)
        
        self.lang_combo = QComboBox()
        self.lang_combo.addItems(["Bahasa Indonesia", "English", "简体中文"])
        self.lang_combo.setFont(QFont("Segoe UI", 11))
        self.lang_combo.setFixedHeight(40)
        self.lang_combo.setStyleSheet(self.get_combo_style())
        
        lang_layout.addWidget(lang_label)
        lang_layout.addWidget(self.lang_combo, stretch=1)
        
        display_layout.addLayout(lang_layout)
        
        display_group.setLayout(display_layout)
        settings_layout.addWidget(display_group)
        
        # 4. Data & Storage
        data_group = SettingGroup("Data & Storage", "💾")
        data_layout = QVBoxLayout()
        data_layout.setSpacing(15)
        
        # Auto backup
        self.auto_backup = QCheckBox("Backup otomatis data kesehatan")
        self.auto_backup.setFont(QFont("Segoe UI", 11))
        self.auto_backup.setChecked(True)
        self.auto_backup.setStyleSheet(self.get_checkbox_style())
        data_layout.addWidget(self.auto_backup)
        
        # Clear cache button
        clear_cache_btn = QPushButton("🗑️ Bersihkan Cache")
        clear_cache_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        clear_cache_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        clear_cache_btn.setFixedHeight(45)
        clear_cache_btn.setStyleSheet("""
            QPushButton {
                background-color: #9E9E9E;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0px 25px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #757575;
            }
        """)
        data_layout.addWidget(clear_cache_btn)
        
        # Export data button
        export_btn = QPushButton("📤 Export Data Kesehatan")
        export_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        export_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        export_btn.setFixedHeight(45)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0px 25px;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        data_layout.addWidget(export_btn)
        
        data_group.setLayout(data_layout)
        settings_layout.addWidget(data_group)
        
        # 5. Tentang
        about_group = SettingGroup("Tentang Aplikasi", "ℹ️")
        about_layout = QVBoxLayout()
        about_layout.setSpacing(10)
        
        app_info = QLabel(
            "Healthy Buddy v1.0.0\n"
            "© 2025 K02-G08 404 Not Found\n"
            "Institut Teknologi Bandung"
        )
        app_info.setFont(QFont("Segoe UI", 11))
        app_info.setStyleSheet("color: #616161; line-height: 1.6;")
        about_layout.addWidget(app_info)
        
        about_group.setLayout(about_layout)
        settings_layout.addWidget(about_group)
        
        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)
        
        # Action buttons
        button_frame = QFrame()
        button_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 20px;
                border: 2px solid #E0E0E0;
            }
        """)
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(15)
        
        # Reset button
        reset_btn = QPushButton("🔄 Reset ke Default")
        reset_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        reset_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        reset_btn.setFixedHeight(50)
        reset_btn.setStyleSheet("""
            QPushButton {
                background-color: #757575;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 35px;
            }
            QPushButton:hover {
                background-color: #616161;
            }
        """)
        reset_btn.clicked.connect(self.on_reset)
        
        # Save button
        save_btn = QPushButton("💾 Simpan Pengaturan")
        save_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.setFixedHeight(50)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 35px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)
        save_btn.clicked.connect(self.on_save)
        
        button_layout.addStretch()
        button_layout.addWidget(reset_btn)
        button_layout.addWidget(save_btn)
        
        main_layout.addWidget(button_frame)
    
    def get_input_style(self):
        """Style untuk input fields"""
        return """
            QLineEdit, QSpinBox {
                padding: 10px 15px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background-color: white;
                color: #212121;
            }
            QLineEdit:focus, QSpinBox:focus {
                border: 2px solid #2196F3;
            }
        """
    
    def get_checkbox_style(self):
        """Style untuk checkbox"""
        return """
            QCheckBox {
                color: #212121;
                spacing: 10px;
                padding: 5px;
            }
            QCheckBox::indicator {
                width: 22px;
                height: 22px;
                border: 2px solid #BDBDBD;
                border-radius: 4px;
                background-color: white;
            }
            QCheckBox::indicator:checked {
                background-color: #2196F3;
                border: 2px solid #2196F3;
                image: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdCb3g9IjAgMCAxNiAxNiIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTEzIDRMNiAxMUwzIDgiIHN0cm9rZT0id2hpdGUiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIi8+Cjwvc3ZnPgo=);
            }
            QCheckBox::indicator:hover {
                border: 2px solid #2196F3;
            }
        """
    
    def get_combo_style(self):
        """Style untuk combobox"""
        return """
            QComboBox {
                padding: 10px 15px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background-color: white;
                color: #212121;
            }
            QComboBox:hover {
                border: 2px solid #2196F3;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
        """
    
    def on_save(self):
        """Collect and emit settings data"""
        settings = {
            "notif_push": self.notif_push.isChecked(),
            "notif_email": self.notif_email.isChecked(),
            "reminder_target": self.reminder_target.isChecked(),
            "reminder_hour": self.reminder_hour.value(),
            "profil_publik": self.profil_publik.isChecked(),
            "share_progress": self.share_progress.isChecked(),
            "theme": self.theme_combo.currentText(),
            "language": self.lang_combo.currentText(),
            "auto_backup": self.auto_backup.isChecked()
        }
        self.save_settings.emit(settings)
        
        # Show confirmation
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.information(
            self,
            "✅ Pengaturan Disimpan",
            "Pengaturan Anda telah berhasil disimpan!\n\n"
            "Beberapa perubahan mungkin memerlukan restart aplikasi."
        )
    
    def on_reset(self):
        """Reset all settings to default"""
        from PyQt6.QtWidgets import QMessageBox
        reply = QMessageBox.question(
            self,
            "Reset Pengaturan",
            "Apakah Anda yakin ingin mereset semua pengaturan ke default?\n\n"
            "Tindakan ini tidak dapat dibatalkan.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            # Reset to defaults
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
    
    def load_settings(self, settings):
        """Load settings from controller"""
        self.nama_input.setText(settings.get("nama", ""))
        self.email_input.setText(settings.get("email", ""))
        self.notif_push.setChecked(settings.get("notif_push", True))
        self.notif_email.setChecked(settings.get("notif_email", False))
        self.reminder_target.setChecked(settings.get("reminder_target", True))
        self.reminder_hour.setValue(settings.get("reminder_hour", 8))
        self.profil_publik.setChecked(settings.get("profil_publik", False))
        self.share_progress.setChecked(settings.get("share_progress", True))
        
        # Theme
        theme_map = {"Light (Terang)": 0, "Dark (Gelap)": 1, "Auto (Sistem)": 2}
        self.theme_combo.setCurrentIndex(theme_map.get(settings.get("theme", "Light (Terang)"), 0))
        
        # Language
        lang_map = {"Bahasa Indonesia": 0, "English": 1, "简体中文": 2}
        self.lang_combo.setCurrentIndex(lang_map.get(settings.get("language", "Bahasa Indonesia"), 0))
        
        self.auto_backup.setChecked(settings.get("auto_backup", True))