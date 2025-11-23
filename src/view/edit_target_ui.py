from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QLineEdit, QSlider, QFrame, QScrollArea)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QIntValidator, QDoubleValidator


class TargetInputRow(QFrame):
    """Widget untuk satu baris input target dengan visual yang lebih baik"""
    value_changed = pyqtSignal(str, float)
    
    def __init__(self, jenis, nilai_default, satuan, min_val=0, max_val=20000, is_float=False, icon=""):
        super().__init__()
        self.jenis = jenis
        self.satuan = satuan
        self.is_float = is_float
        self.icon = icon
        self.setup_ui(nilai_default, min_val, max_val)
    
    def setup_ui(self, nilai_default, min_val, max_val):
        self.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 12px;
                padding: 20px;
                border: 2px solid #E0E0E0;
            }
            QFrame:hover {
                border: 2px solid #2196F3;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        
        # Header: Icon + Label jenis
        header_layout = QHBoxLayout()
        
        if self.icon:
            icon_label = QLabel(self.icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 18))
            header_layout.addWidget(icon_label)
        
        label = QLabel(self.jenis)
        label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        label.setStyleSheet("color: #212121;")
        header_layout.addWidget(label)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
        
        # Input dan satuan dengan styling lebih baik
        input_layout = QHBoxLayout()
        input_layout.setSpacing(12)
        
        self.input_field = QLineEdit()
        self.input_field.setText(str(nilai_default))
        self.input_field.setPlaceholderText("Contoh: 15")
        self.input_field.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        self.input_field.setFixedWidth(150)
        self.input_field.setFixedHeight(45)
        self.input_field.setStyleSheet("""
            QLineEdit {
                padding: 10px 15px;
                border: 2px solid #2196F3;
                border-radius: 8px;
                background-color: #F5F5F5;
                color: #212121;
            }
            QLineEdit:focus {
                background-color: white;
                border: 2px solid #1976D2;
            }
        """)
        
        if self.is_float:
            validator = QDoubleValidator(min_val, max_val, 1)
            validator.setNotation(QDoubleValidator.Notation.StandardNotation)
            self.input_field.setValidator(validator)
        else:
            self.input_field.setValidator(QIntValidator(int(min_val), int(max_val)))
        
        self.input_field.textChanged.connect(self.on_input_changed)
        
        satuan_label = QLabel(self.satuan)
        satuan_label.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
        satuan_label.setStyleSheet("color: #757575;")
        
        input_layout.addWidget(self.input_field)
        input_layout.addWidget(satuan_label)
        input_layout.addStretch()
        
        layout.addLayout(input_layout)
        
        # Slider dengan styling yang lebih baik
        slider_container = QVBoxLayout()
        slider_container.setSpacing(8)
        
        # Range labels
        range_layout = QHBoxLayout()
        min_label = QLabel(f"{int(min_val)}")
        min_label.setFont(QFont("Segoe UI", 9))
        min_label.setStyleSheet("color: #9E9E9E;")
        
        max_label = QLabel(f"{int(max_val)}")
        max_label.setFont(QFont("Segoe UI", 9))
        max_label.setStyleSheet("color: #9E9E9E;")
        
        range_layout.addWidget(min_label)
        range_layout.addStretch()
        range_layout.addWidget(max_label)
        
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setMinimum(int(min_val))
        self.slider.setMaximum(int(max_val))
        self.slider.setValue(int(float(nilai_default)))
        self.slider.setFixedHeight(30)
        self.slider.setStyleSheet("""
            QSlider::groove:horizontal {
                border: none;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #E0E0E0, stop:1 #BDBDBD);
                height: 8px;
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                           stop:0 #2196F3, stop:1 #1976D2);
                border: 2px solid white;
                width: 24px;
                height: 24px;
                margin: -8px 0;
                border-radius: 12px;
            }
            QSlider::handle:horizontal:hover {
                background: #1976D2;
                width: 28px;
                height: 28px;
                margin: -10px 0;
            }
            QSlider::sub-page:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #4CAF50, stop:1 #2196F3);
                border-radius: 4px;
            }
        """)
        self.slider.valueChanged.connect(self.on_slider_changed)
        
        slider_container.addWidget(self.slider)
        slider_container.addLayout(range_layout)
        
        layout.addLayout(slider_container)
    
    def on_input_changed(self, text):
        if text:
            try:
                value = float(text) if self.is_float else int(text)
                self.slider.blockSignals(True)
                self.slider.setValue(int(value))
                self.slider.blockSignals(False)
                self.value_changed.emit(self.jenis, value)
            except ValueError:
                pass
    
    def on_slider_changed(self, value):
        self.input_field.blockSignals(True)
        if self.is_float:
            self.input_field.setText(f"{value:.1f}")
        else:
            self.input_field.setText(str(value))
        self.input_field.blockSignals(False)
        self.value_changed.emit(self.jenis, float(value))
    
    def get_value(self):
        try:
            return float(self.input_field.text()) if self.is_float else int(self.input_field.text())
        except ValueError:
            return 0


class EditTargetUI(QWidget):
    """Halaman Edit Target Kesehatan Harian (I-10) - Versi Diperbaiki"""
    save_clicked = pyqtSignal(dict)
    back_clicked = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.inputs = {}
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header dengan instruksi
        header_frame = QFrame()
        header_frame.setStyleSheet("background: transparent;")
        header_layout = QVBoxLayout(header_frame)
        header_layout.setSpacing(10)
        
        header = QLabel("Edit Target Kesehatan Harian")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        header_layout.addWidget(header)
        
        subtitle = QLabel("Sesuaikan target Anda dengan menggunakan input field atau slider di bawah ini")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #616161;")
        subtitle.setWordWrap(True)
        header_layout.addWidget(subtitle)
        
        main_layout.addWidget(header_frame)
        
        # Scroll area untuk input
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(20)
        
        # Target inputs dengan icon
        targets = [
            ("Langkah", 10000, "langkah", 0, 30000, False, "🚶"),
            ("Minum", 2000, "ml", 0, 10000, False, "💧"),
            ("Tidur", 8, "jam", 0, 12, True, "😴"),
            ("Kalori Terbakar", 600, "kkal", 0, 2000, False, "🔥"),
        ]
        
        for jenis, default, satuan, min_v, max_v, is_float, icon in targets:
            input_row = TargetInputRow(jenis, default, satuan, min_v, max_v, is_float, icon)
            self.inputs[jenis.lower().replace(" ", "_")] = input_row
            scroll_layout.addWidget(input_row)
        
        scroll_layout.addStretch()
        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)
        
        # Action buttons dengan layout yang lebih baik
        btn_frame = QFrame()
        btn_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 20px;
                border: 2px solid #E0E0E0;
            }
        """)
        btn_layout = QHBoxLayout(btn_frame)
        btn_layout.setSpacing(15)
        
        # Back button
        back_btn = QPushButton("⬅️  Back")
        back_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.setFixedHeight(50)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #757575;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 35px;
                min-width: 140px;
            }
            QPushButton:hover {
                background-color: #616161;
            }
            QPushButton:pressed {
                background-color: #424242;
            }
        """)
        back_btn.clicked.connect(self.back_clicked.emit)
        
        # Save button
        save_btn = QPushButton("💾  Save Changes")
        save_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.setFixedHeight(50)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 0px 35px;
                min-width: 180px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #388E3C;
            }
        """)
        save_btn.clicked.connect(self.on_save)
        
        btn_layout.addStretch()
        btn_layout.addWidget(back_btn)
        btn_layout.addWidget(save_btn)
        
        main_layout.addWidget(btn_frame)
    
    def on_save(self):
        """Emit data target yang telah diedit"""
        data = {}
        for key, input_widget in self.inputs.items():
            data[key] = input_widget.get_value()
        self.save_clicked.emit(data)
    
    def load_target_data(self, data):
        """Load data target dari controller"""
        mapping = {
            "langkah": "Langkah",
            "minum": "Minum", 
            "tidur": "Tidur",
            "kalori_terbakar": "Kalori Terbakar"
        }
        
        for key, value in data.items():
            if key in self.inputs:
                self.inputs[key].input_field.setText(str(value))