from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFrame, QScrollArea, QGridLayout)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QPixmap, QIcon


class RekomendasiCard(QFrame):
    """Widget kartu untuk satu rekomendasi dengan desain yang lebih menarik"""
    def __init__(self, judul, kategori, deskripsi, image_path=None):
        super().__init__()
        self.judul = judul
        self.kategori = kategori
        self.deskripsi = deskripsi
        self.image_path = image_path
        self.setup_ui()
    
    def setup_ui(self):
        self.setFrameStyle(QFrame.Shape.Box | QFrame.Shadow.Raised)
        self.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                border: 2px solid #E0E0E0;
            }
            QFrame:hover {
                border: 2px solid #2196F3;
                background-color: #FAFAFA;
            }
        """)
        self.setMaximumWidth(380)
        self.setMinimumHeight(340)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Image header dengan gradient dan icon
        image_container = QFrame()
        image_container.setFixedHeight(180)
        
        # Gradient berdasarkan kategori
        gradient = self.get_category_gradient(self.kategori)
        image_container.setStyleSheet(f"""
            QFrame {{
                background: {gradient};
                border-radius: 15px 15px 0 0;
                border: none;
            }}
        """)
        
        image_layout = QVBoxLayout(image_container)
        image_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Icon kategori
        icon = self.get_category_icon(self.kategori)
        image_label = QLabel(icon)
        image_label.setFont(QFont("Segoe UI Emoji", 56))
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_layout.addWidget(image_label)
        
        layout.addWidget(image_container)
        
        # Content area
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(10)
        
        # Kategori badge
        kategori_label = QLabel(self.kategori)
        kategori_label.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        kategori_label.setStyleSheet(self.get_kategori_style(self.kategori))
        kategori_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        kategori_label.setMaximumWidth(120)
        content_layout.addWidget(kategori_label)
        
        # Judul
        judul_label = QLabel(self.judul)
        judul_label.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        judul_label.setWordWrap(True)
        judul_label.setStyleSheet("color: #212121; line-height: 1.3;")
        content_layout.addWidget(judul_label)
        
        # Deskripsi
        desc_label = QLabel(self.deskripsi)
        desc_label.setFont(QFont("Segoe UI", 11))
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #616161; line-height: 1.5;")
        content_layout.addWidget(desc_label)
        
        content_layout.addStretch()
        layout.addWidget(content)
    
    def get_category_gradient(self, kategori):
        """Get gradient based on category"""
        gradients = {
            "Nutrisi": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #E8F5E9, stop:1 #C8E6C9)",
            "Kebugaran": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #E3F2FD, stop:1 #BBDEFB)",
            "Motivasi": "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #FFF3E0, stop:1 #FFE0B2)",
        }
        return gradients.get(kategori, "qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #F5F5F5, stop:1 #E0E0E0)")
    
    def get_category_icon(self, kategori):
        """Get icon based on category"""
        icons = {
            "Nutrisi": "🥗",
            "Kebugaran": "💪",
            "Motivasi": "🎯",
        }
        return icons.get(kategori, "⭐")
    
    def get_kategori_style(self, kategori):
        """Get style based on category"""
        styles = {
            "Nutrisi": "background-color: #4CAF50; color: white; padding: 6px 14px; border-radius: 15px; font-weight: bold;",
            "Kebugaran": "background-color: #2196F3; color: white; padding: 6px 14px; border-radius: 15px; font-weight: bold;",
            "Motivasi": "background-color: #FF9800; color: white; padding: 6px 14px; border-radius: 15px; font-weight: bold;",
        }
        return styles.get(kategori, "background-color: #9E9E9E; color: white; padding: 6px 14px; border-radius: 15px; font-weight: bold;")


class RekomendasiUI(QWidget):
    """Halaman Rekomendasi (I-11) - Diperbaiki"""
    filter_changed = pyqtSignal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_filter = "Semua"
        self.all_recommendations = []
        self.filter_buttons = {}
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header
        header = QLabel("Rekomendasi")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        main_layout.addWidget(header)
        
        # Description
        desc = QLabel(
            "Temukan kiat kesehatan personal dan pesan motivasi yang disesuaikan dengan "
            "tujuan dan kemajuan Anda. Rekomendasi ini dirancang untuk menginspirasi dan "
            "memandu Anda menuju pilihan yang lebih sehat."
        )
        desc.setWordWrap(True)
        desc.setFont(QFont("Segoe UI", 12))
        desc.setStyleSheet("color: #616161; line-height: 1.6;")
        main_layout.addWidget(desc)
        
        # Filter section dengan frame
        filter_frame = QFrame()
        filter_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 20px;
                border: 2px solid #E0E0E0;
            }
        """)
        filter_layout = QHBoxLayout(filter_frame)
        filter_layout.setSpacing(12)
        
        filter_label = QLabel("Filter berdasarkan kategori:")
        filter_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        filter_label.setStyleSheet("color: #212121;")
        filter_layout.addWidget(filter_label)
        
        # Filter buttons dengan styling yang lebih baik
        categories = ["Semua", "Kebugaran", "Motivasi", "Nutrisi"]
        
        for cat in categories:
            btn = QPushButton(cat)
            btn.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setCheckable(True)
            btn.setFixedHeight(40)
            btn.clicked.connect(lambda checked, c=cat: self.on_filter_clicked(c))
            filter_layout.addWidget(btn)
            self.filter_buttons[cat] = btn
        
        # Set default active
        self.filter_buttons["Semua"].setChecked(True)
        self.update_filter_button_styles()
        
        filter_layout.addStretch()
        
        # View toggle buttons
        list_btn = QPushButton("☰")
        list_btn.setFixedSize(40, 40)
        list_btn.setFont(QFont("Arial", 16))
        list_btn.setStyleSheet("""
            QPushButton {
                background-color: #E0E0E0;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #BDBDBD;
            }
        """)
        
        grid_btn = QPushButton("▦")
        grid_btn.setFixedSize(40, 40)
        grid_btn.setFont(QFont("Arial", 16))
        grid_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 8px;
            }
        """)
        
        filter_layout.addWidget(list_btn)
        filter_layout.addWidget(grid_btn)
        
        main_layout.addWidget(filter_frame)
        
        # Recommendations grid dengan scroll
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)
        
        scroll_widget = QWidget()
        self.grid_layout = QGridLayout(scroll_widget)
        self.grid_layout.setSpacing(25)
        self.grid_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        scroll_area.setWidget(scroll_widget)
        main_layout.addWidget(scroll_area)
        
        # Load sample recommendations
        self.load_sample_recommendations()
    
    def get_filter_button_style(self, active):
        """Get style for filter button"""
        if active:
            return """
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    border-radius: 20px;
                    padding: 10px 25px;
                }
                QPushButton:hover {
                    background-color: #1976D2;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: #F5F5F5;
                    color: #424242;
                    border: 2px solid #E0E0E0;
                    border-radius: 20px;
                    padding: 10px 25px;
                }
                QPushButton:hover {
                    background-color: #E0E0E0;
                    border: 2px solid #BDBDBD;
                }
            """
    
    def update_filter_button_styles(self):
        """Update all filter button styles"""
        for cat, btn in self.filter_buttons.items():
            is_active = (cat == self.current_filter)
            btn.setStyleSheet(self.get_filter_button_style(is_active))
            btn.setChecked(is_active)
    
    def on_filter_clicked(self, category):
        """Handle filter button click"""
        self.current_filter = category
        self.update_filter_button_styles()
        self.filter_recommendations(category)
        self.filter_changed.emit(category)
    
    def load_sample_recommendations(self):
        """Load sample recommendation data"""
        self.all_recommendations = [
            {
                "judul": "Tingkatkan Asupan Zat Besi",
                "kategori": "Nutrisi",
                "deskripsi": "Pertimbangkan untuk menambahkan makanan kaya zat besi ke dalam makanan Anda, seperti bayam, daging tanpa lemak, dan kacang-kacangan."
            },
            {
                "judul": "Coba Latihan Interval",
                "kategori": "Kebugaran",
                "deskripsi": "Anda telah konsisten mencapai durasi lari. Tingkatkan dengan latihan interval intensitas tinggi (HIIT)."
            },
            {
                "judul": "Rayakan Kemenangan Mikro",
                "kategori": "Motivasi",
                "deskripsi": "Jangan lupa merayakan kemajuan Anda! Mencapai 5 dari 7 target tidur mingguan adalah progres fantastis."
            },
            {
                "judul": "Hidrasi yang Optimal",
                "kategori": "Nutrisi",
                "deskripsi": "Pastikan minum cukup air sepanjang hari. Targetkan minimal 8 gelas per hari untuk fungsi tubuh optimal."
            },
            {
                "judul": "Peregangan Pagi",
                "kategori": "Kebugaran",
                "deskripsi": "Mulai hari dengan sesi peregangan 10 menit. Ini meningkatkan fleksibilitas dan mengurangi risiko cedera."
            },
            {
                "judul": "Tetap Termotivasi",
                "kategori": "Motivasi",
                "deskripsi": "Ingat mengapa Anda memulai perjalanan kesehatan ini. Visualisasikan tujuan Anda setiap hari."
            },
        ]
        
        self.display_recommendations(self.all_recommendations)
    
    def display_recommendations(self, recommendations):
        """Display recommendations in grid"""
        # Clear existing cards
        for i in reversed(range(self.grid_layout.count())):
            widget = self.grid_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)
        
        # Add new cards - 3 kolom
        max_cols = 3
        
        for idx, rec in enumerate(recommendations):
            row = idx // max_cols
            col = idx % max_cols
            
            card = RekomendasiCard(
                rec["judul"],
                rec["kategori"],
                rec["deskripsi"]
            )
            self.grid_layout.addWidget(card, row, col)
    
    def filter_recommendations(self, category):
        """Filter recommendations by category"""
        if category == "Semua":
            filtered = self.all_recommendations
        else:
            filtered = [r for r in self.all_recommendations if r["kategori"] == category]
        
        self.display_recommendations(filtered)
    
    def update_recommendations(self, recommendations_list):
        """Update recommendations from controller"""
        self.all_recommendations = recommendations_list
        self.filter_recommendations(self.current_filter)