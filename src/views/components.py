"""
Reusable UI Components untuk Healthy Buddy
"""
from PyQt6.QtWidgets import QPushButton, QHBoxLayout, QWidget, QLabel
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont


class BackButton(QPushButton):
    """Tombol Back yang konsisten di semua halaman"""
    
    def __init__(self, parent=None):
        super().__init__("< Kembali", parent)
        self.setMaximumWidth(120)
        self.setMinimumHeight(40)
        
        font = QFont("Segoe UI", 11)
        self.setFont(font)
        
        self.setStyleSheet("""
            QPushButton {
                background-color: #E8F5E9;
                color: #2E7D32;
                border: 1px solid #2E7D32;
                border-radius: 8px;
                padding: 8px 12px;
                font-weight: bold;
                cursor: pointer;
            }
            QPushButton:hover {
                background-color: #C8E6C9;
            }
            QPushButton:pressed {
                background-color: #A5D6A7;
            }
        """)
        
        self.setCursor(Qt.CursorShape.PointingHandCursor)


class PageHeader(QWidget):
    """Header konsisten untuk semua halaman dengan judul dan tombol back"""
    
    back_clicked = pyqtSignal()
    
    def __init__(self, title: str, show_back: bool = True, parent=None):
        super().__init__(parent)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)
        
        # Tombol back
        if show_back:
            self.back_button = BackButton()
            self.back_button.clicked.connect(self.back_clicked.emit)
            layout.addWidget(self.back_button)
        
        # Judul halaman
        title_label = QLabel(title)
        title_font = QFont("Segoe UI", 24)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #1A237E;")
        layout.addWidget(title_label)
        
        # Spacing
        layout.addStretch()
        
        self.setStyleSheet("""
            QWidget {
                background-color: #F8F9FA;
                border-bottom: 2px solid #E0E0E0;
            }
        """)


class SimpleBackButton(QPushButton):
    """Tombol back simple - minimal design"""
    
    def __init__(self, parent=None):
        super().__init__("◄ Kembali", parent)
        self.setMaximumWidth(100)
        self.setMinimumHeight(36)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        self.setStyleSheet("""
            QPushButton {
                background-color: #FAFAFA;
                color: #424242;
                border: 1px solid #BDBDBD;
                border-radius: 6px;
                padding: 6px 10px;
                cursor: pointer;
            }
            QPushButton:hover {
                background-color: #F5F5F5;
                border: 1px solid #757575;
            }
            QPushButton:pressed {
                background-color: #EEEEEE;
            }
        """)
        
        self.setCursor(Qt.CursorShape.PointingHandCursor)
