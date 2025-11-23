from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QProgressBar, QScrollArea)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor


class TargetCard(QFrame):
    """Widget kartu untuk menampilkan satu jenis target"""
    def __init__(self, jenis, nilai_current, nilai_target, satuan, icon=""):
        super().__init__()
        self.jenis = jenis
        self.nilai_current = nilai_current
        self.nilai_target = nilai_target
        self.satuan = satuan
        self.icon = icon
        self.setup_ui()
    
    def setup_ui(self):
        self.setFrameStyle(QFrame.Shape.Box | QFrame.Shadow.Raised)
        self.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-radius: 15px;
                padding: 25px;
                border: 2px solid #E0E0E0;
            }
            QFrame:hover {
                border: 2px solid #2196F3;
            }
        """)
        self.setMinimumWidth(250)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        
        # Icon + Label jenis target
        header_layout = QHBoxLayout()
        
        if self.icon:
            icon_label = QLabel(self.icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 20))
            header_layout.addWidget(icon_label)
        
        label_jenis = QLabel(self.jenis)
        label_jenis.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        label_jenis.setStyleSheet("color: #212121;")
        header_layout.addWidget(label_jenis)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
        
        # Progress nilai dengan format yang lebih baik
        if isinstance(self.nilai_current, float) and self.nilai_current % 1 != 0:
            current_str = f"{self.nilai_current:.1f}"
        else:
            current_str = f"{int(self.nilai_current):,}"
        
        if isinstance(self.nilai_target, float) and self.nilai_target % 1 != 0:
            target_str = f"{self.nilai_target:.1f}"
        else:
            target_str = f"{int(self.nilai_target):,}"
        
        nilai_label = QLabel(f"{current_str} / {target_str} {self.satuan}")
        nilai_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        nilai_label.setStyleSheet("color: #2196F3; padding: 5px 0px;")
        layout.addWidget(nilai_label)
        
        # Progress bar dengan styling yang lebih baik
        progress = QProgressBar()
        progress.setMaximum(int(self.nilai_target * 10))
        progress.setValue(int(self.nilai_current * 10))
        progress.setTextVisible(False)
        progress.setFixedHeight(12)
        progress.setStyleSheet("""
            QProgressBar {
                border: none;
                border-radius: 6px;
                background-color: #E8F5E9;
                height: 12px;
            }
            QProgressBar::chunk {
                border-radius: 6px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #4CAF50, stop:1 #8BC34A);
            }
        """)
        layout.addWidget(progress)
        
        # Label sisa dengan info persentase
        persentase = (self.nilai_current / self.nilai_target * 100) if self.nilai_target > 0 else 0
        sisa = self.nilai_target - self.nilai_current
        
        if isinstance(sisa, float) and sisa % 1 != 0:
            sisa_str = f"{sisa:.1f}"
        else:
            sisa_str = f"{int(sisa):,}"
        
        # Warna berbeda berdasarkan progress
        if persentase >= 100:
            color = "#4CAF50"
            status = "✅ Target tercapai!"
        elif persentase >= 75:
            color = "#8BC34A"
            status = f"🎯 Tinggal {sisa_str} {self.satuan} lagi"
        elif persentase >= 50:
            color = "#FFC107"
            status = f"⚡ {sisa_str} {self.satuan} lagi ({persentase:.0f}%)"
        else:
            color = "#FF9800"
            status = f"💪 {sisa_str} {self.satuan} lagi ({persentase:.0f}%)"
        
        sisa_label = QLabel(status)
        sisa_label.setFont(QFont("Segoe UI", 10, QFont.Weight.DemiBold))
        sisa_label.setStyleSheet(f"color: {color}; padding-top: 5px;")
        layout.addWidget(sisa_label)
    
    def update_values(self, current, target):
        """Update nilai tanpa recreate widget"""
        self.nilai_current = current
        self.nilai_target = target
        # Clear and rebuild
        for i in reversed(range(self.layout().count())): 
            self.layout().itemAt(i).widget().setParent(None)
        self.setup_ui()


class TargetUI(QWidget):
    """Halaman Target Kesehatan Harian (I-09)"""
    edit_clicked = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.cards = []
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header Section
        header_frame = QFrame()
        header_frame.setStyleSheet("background: transparent;")
        header_layout = QVBoxLayout(header_frame)
        header_layout.setSpacing(8)
        
        header = QLabel("Target Kesehatan Harian")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        header_layout.addWidget(header)
        
        desc = QLabel(
            "Tetapkan dan lacak target kesehatan harian Anda agar tetap termotivasi "
            "dan mencapai tujuan kebugaran Anda."
        )
        desc.setWordWrap(True)
        desc.setFont(QFont("Segoe UI", 12))
        desc.setStyleSheet("color: #616161; line-height: 1.6;")
        header_layout.addWidget(desc)
        
        main_layout.addWidget(header_frame)
        
        # Container untuk kartu target dengan scroll
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(20)
        
        # Cards layout dengan 2x2 grid
        cards_container = QWidget()
        cards_grid = QHBoxLayout(cards_container)
        cards_grid.setSpacing(20)
        
        # Data target dengan icon
        self.target_data = [
            {"jenis": "Langkah", "current": 8500, "target": 10000, "satuan": "langkah", "icon": "🚶"},
            {"jenis": "Minum", "current": 2500, "target": 10000, "satuan": "ml", "icon": "💧"},
            {"jenis": "Tidur", "current": 7.5, "target": 8, "satuan": "jam", "icon": "😴"},
            {"jenis": "Kalori Terbakar", "current": 400, "target": 600, "satuan": "kkal", "icon": "🔥"},
        ]
        
        # Buat 2 baris
        for i in range(0, len(self.target_data), 2):
            col_layout = QVBoxLayout()
            col_layout.setSpacing(20)
            
            # Card pertama di kolom
            if i < len(self.target_data):
                data = self.target_data[i]
                card = TargetCard(
                    data["jenis"], 
                    data["current"], 
                    data["target"], 
                    data["satuan"],
                    data.get("icon", "")
                )
                self.cards.append(card)
                col_layout.addWidget(card)
            
            # Card kedua di kolom
            if i + 1 < len(self.target_data):
                data = self.target_data[i + 1]
                card = TargetCard(
                    data["jenis"], 
                    data["current"], 
                    data["target"], 
                    data["satuan"],
                    data.get("icon", "")
                )
                self.cards.append(card)
                col_layout.addWidget(card)
            
            col_layout.addStretch()
            cards_grid.addLayout(col_layout)
        
        scroll_layout.addWidget(cards_container)
        
        # Edit button section
        edit_frame = QFrame()
        edit_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 20px;
                border: 2px solid #E0E0E0;
            }
        """)
        edit_layout = QHBoxLayout(edit_frame)
        
        edit_info = QLabel("✨ Ingin mengubah target harian Anda?")
        edit_info.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        edit_info.setStyleSheet("color: #424242;")
        
        edit_btn = QPushButton("✏️  Edit Target")
        edit_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        edit_btn.setFixedHeight(48)
        edit_btn.setStyleSheet("""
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
        edit_btn.clicked.connect(self.edit_clicked.emit)
        
        edit_layout.addWidget(edit_info)
        edit_layout.addStretch()
        edit_layout.addWidget(edit_btn)
        
        scroll_layout.addWidget(edit_frame)
        
        # Tips Section
        tips_frame = QFrame()
        tips_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #FFF9C4, stop:1 #FFF59D);
                border-radius: 15px;
                padding: 25px;
                border: 2px solid #FBC02D;
            }
        """)
        tips_layout = QVBoxLayout(tips_frame)
        tips_layout.setSpacing(15)
        
        tips_title = QLabel("💡 Tips Menentukan Target")
        tips_title.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        tips_title.setStyleSheet("color: #F57F17;")
        tips_layout.addWidget(tips_title)
        
        tips = [
            ("🎯", "Be Realistic", "Tetapkan tujuan yang menantang tetapi dapat dicapai berdasarkan gaya hidup Anda saat ini."),
            ("🌱", "Start Small", "Mulailah dengan target sederhana dan tingkatkan secara bertahap seiring Anda membangun kebiasaan."),
            ("📈", "Track Consistently", "Catat aktivitas Anda setiap hari untuk melihat kemajuan dan tetap termotivasi."),
            ("🔄", "Review Regularly", "Tinjau secara teratur dan perbarui target Anda untuk memastikan target tersebut selaras dengan tujuan Anda.")
        ]
        
        for icon, title, desc in tips:
            tip_container = QHBoxLayout()
            tip_container.setSpacing(12)
            
            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 16))
            icon_label.setFixedWidth(30)
            
            text_container = QVBoxLayout()
            text_container.setSpacing(3)
            
            title_label = QLabel(title)
            title_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            title_label.setStyleSheet("color: #5D4037;")
            
            desc_label = QLabel(desc)
            desc_label.setWordWrap(True)
            desc_label.setFont(QFont("Segoe UI", 10))
            desc_label.setStyleSheet("color: #6D4C41;")
            
            text_container.addWidget(title_label)
            text_container.addWidget(desc_label)
            
            tip_container.addWidget(icon_label)
            tip_container.addLayout(text_container)
            
            tips_layout.addLayout(tip_container)
        
        scroll_layout.addWidget(tips_frame)
        scroll_layout.addStretch()
        
        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)
    
    def update_target_data(self, target_list):
        """Update data target dari controller"""
        for i, data in enumerate(target_list):
            if i < len(self.cards):
                self.cards[i].update_values(data["current"], data["target"])