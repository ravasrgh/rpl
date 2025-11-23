from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QLineEdit, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QCheckBox, QFrame, QComboBox, QDialog, 
                             QDialogButtonBox, QFormLayout)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QIcon, QColor


class FilterDialog(QDialog):
    """Dialog untuk filter mentor berdasarkan rating dan spesialisasi"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Filter Mentor")
        self.setMinimumWidth(400)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        
        # Title
        title = QLabel("🔍 Filter Pencarian Mentor")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #212121;")
        layout.addWidget(title)
        
        # Form layout
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        # Spesialisasi filter
        self.spesialisasi_combo = QComboBox()
        self.spesialisasi_combo.setFont(QFont("Segoe UI", 11))
        self.spesialisasi_combo.addItems([
            "Semua Spesialisasi",
            "Fat Loss & Metabolik",
            "Muscle & Strength",
            "Running Coach",
            "Weightlifting & Power",
            "Yoga & Breathwork",
            "Combat Fitness",
            "Nutrition Coaching",
            "Sports Specific",
            "Calisthenics",
            "Gym Specialist"
        ])
        self.spesialisasi_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #2196F3;
                border-radius: 6px;
                background-color: white;
                font-size: 11pt;
            }
            QComboBox:hover {
                border: 2px solid #1976D2;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
        """)
        
        spesialisasi_label = QLabel("Spesialisasi:")
        spesialisasi_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        form_layout.addRow(spesialisasi_label, self.spesialisasi_combo)
        
        # Rating filter
        self.rating_combo = QComboBox()
        self.rating_combo.setFont(QFont("Segoe UI", 11))
        self.rating_combo.addItems([
            "Semua Rating",
            "5.0 ⭐⭐⭐⭐⭐",
            "4.5+ ⭐⭐⭐⭐",
            "4.0+ ⭐⭐⭐",
        ])
        self.rating_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #2196F3;
                border-radius: 6px;
                background-color: white;
                font-size: 11pt;
            }
            QComboBox:hover {
                border: 2px solid #1976D2;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
        """)
        
        rating_label = QLabel("Rating Minimum:")
        rating_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        form_layout.addRow(rating_label, self.rating_combo)
        
        # Ketersediaan filter
        self.ketersediaan_combo = QComboBox()
        self.ketersediaan_combo.setFont(QFont("Segoe UI", 11))
        self.ketersediaan_combo.addItems([
            "Semua",
            "Tersedia",
            "Hampir Penuh",
            "Penuh"
        ])
        self.ketersediaan_combo.setStyleSheet("""
            QComboBox {
                padding: 10px;
                border: 2px solid #2196F3;
                border-radius: 6px;
                background-color: white;
                font-size: 11pt;
            }
            QComboBox:hover {
                border: 2px solid #1976D2;
            }
        """)
        
        ketersediaan_label = QLabel("Ketersediaan:")
        ketersediaan_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        form_layout.addRow(ketersediaan_label, self.ketersediaan_combo)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Apply | 
            QDialogButtonBox.StandardButton.Reset |
            QDialogButtonBox.StandardButton.Cancel
        )
        button_box.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                font-size: 11pt;
                font-weight: bold;
                border-radius: 6px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #E3F2FD;
            }
        """)
        
        button_box.button(QDialogButtonBox.StandardButton.Apply).setText("Terapkan")
        button_box.button(QDialogButtonBox.StandardButton.Reset).setText("Reset")
        button_box.button(QDialogButtonBox.StandardButton.Cancel).setText("Batal")
        
        button_box.clicked.connect(self.handle_button)
        
        layout.addWidget(button_box)
    
    def handle_button(self, button):
        role = self.sender().buttonRole(button)
        if role == QDialogButtonBox.ButtonRole.ApplyRole:
            self.accept()
        elif role == QDialogButtonBox.ButtonRole.ResetRole:
            self.reset_filters()
        else:
            self.reject()
    
    def reset_filters(self):
        """Reset semua filter ke default"""
        self.spesialisasi_combo.setCurrentIndex(0)
        self.rating_combo.setCurrentIndex(0)
        self.ketersediaan_combo.setCurrentIndex(0)
    
    def get_filters(self):
        """Return filter values"""
        return {
            "spesialisasi": self.spesialisasi_combo.currentText(),
            "rating": self.rating_combo.currentText(),
            "ketersediaan": self.ketersediaan_combo.currentText()
        }


class DaftarMentorUI(QWidget):
    """Halaman Daftar Mentor (I-08) - Diperbaiki dengan keterbacaan maksimal"""
    mentor_selected = pyqtSignal(list)
    filter_changed = pyqtSignal(dict)  # Changed to dict for filter data
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_mentors = set()
        self.all_mentors = []  # Store all mentor data
        self.current_filters = {}
        self.setup_ui()
    
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(45, 45, 45, 45)
        main_layout.setSpacing(30)
        
        self.setStyleSheet("background-color: #F8F9FA;")
        
        # Header
        header = QLabel("Mentor")
        header.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        header.setStyleSheet("color: #212121;")
        main_layout.addWidget(header)
        
        # Info Cards dengan styling yang lebih menarik
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(20)
        
        card1 = self.create_info_card("Total Mentor Tersedia", "100 Mentor", "#2196F3", "👨‍🏫")
        cards_layout.addWidget(card1)
        
        card2 = self.create_info_card("Over 50+", "Different Specialist", "#4CAF50", "⭐")
        cards_layout.addWidget(card2)
        
        main_layout.addLayout(cards_layout)
        
        # Promotional text
        promo = QLabel("🏃‍♂️ Temukan Mentor Latihanmu !")
        promo.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        promo.setStyleSheet("color: #FF5722; margin: 10px 0;")
        main_layout.addWidget(promo)
        
        # Search and Filter Bar
        search_frame = QFrame()
        search_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 15px;
                border: 2px solid #E0E0E0;
            }
        """)
        search_layout = QHBoxLayout(search_frame)
        search_layout.setSpacing(15)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Cari Mentor...")
        self.search_input.setFont(QFont("Segoe UI", 12))
        self.search_input.setFixedHeight(45)
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 12px 15px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background-color: #F5F5F5;
                color: #212121;
            }
            QLineEdit:focus {
                border: 2px solid #2196F3;
                background-color: white;
            }
        """)
        self.search_input.textChanged.connect(self.on_search_changed)
        
        filter_btn = QPushButton("🔽 Filter")
        filter_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        filter_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        filter_btn.setFixedHeight(45)
        filter_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0px 25px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)
        filter_btn.clicked.connect(self.show_filter_dialog)
        
        # View toggle buttons
        list_view_btn = QPushButton("☰")
        list_view_btn.setCheckable(True)
        list_view_btn.setChecked(True)
        list_view_btn.setFont(QFont("Arial", 16))
        list_view_btn.setFixedSize(45, 45)
        list_view_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:checked {
                background-color: #0D47A1;
            }
        """)
        
        grid_view_btn = QPushButton("▦")
        grid_view_btn.setCheckable(True)
        grid_view_btn.setFont(QFont("Arial", 16))
        grid_view_btn.setFixedSize(45, 45)
        grid_view_btn.setStyleSheet("""
            QPushButton {
                background-color: #E0E0E0;
                color: #666;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #BDBDBD;
            }
        """)
        
        search_layout.addWidget(self.search_input, stretch=3)
        search_layout.addWidget(filter_btn)
        search_layout.addWidget(list_view_btn)
        search_layout.addWidget(grid_view_btn)
        
        main_layout.addWidget(search_frame)
        
        # Mentor Table dengan keterbacaan MAKSIMAL
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "✓", "Nama Mentor", "Spesialisasi", "Kuota", "Rating", "Aksi"
        ])
        
        # Style table - SATU WARNA, SANGAT JELAS
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 2px solid #BDBDBD;
                border-radius: 8px;
                gridline-color: #E0E0E0;
                font-size: 12pt;
            }
            QTableWidget::item {
                padding: 18px 12px;
                color: #212121;
                background-color: white;
                border-bottom: 1px solid #E0E0E0;
            }
            QTableWidget::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
            QHeaderView::section {
                background-color: #2196F3;
                color: white;
                padding: 18px 12px;
                border: none;
                border-bottom: 2px solid #1976D2;
                font-weight: bold;
                font-size: 13pt;
                text-align: center;
            }
        """)
        
        # Configure columns
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        
        self.table.setColumnWidth(0, 60)
        self.table.setAlternatingRowColors(False)  # Disable alternating colors
        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(65)
        self.table.setMinimumHeight(400)
        
        # Load sample data
        self.load_sample_mentors()
        
        main_layout.addWidget(self.table)
        
        # Action button yang lebih menonjol
        submit_btn = QPushButton("✅ Pilih Mentor Terpilih")
        submit_btn.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        submit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        submit_btn.setFixedHeight(55)
        submit_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 0px 40px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #388E3C;
            }
        """)
        submit_btn.clicked.connect(self.on_submit_selection)
        
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(submit_btn)
        main_layout.addLayout(btn_layout)
    
    def create_info_card(self, title, value, color, icon=""):
        """Create info card dengan icon"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                           stop:0 {color}, stop:1 {self.darken_color(color)});
                border-radius: 12px;
                padding: 25px;
            }}
        """)
        
        layout = QHBoxLayout(card)
        
        # Icon
        if icon:
            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 36))
            layout.addWidget(icon_label)
        
        # Text container
        text_layout = QVBoxLayout()
        
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 11))
        title_label.setStyleSheet("color: rgba(255,255,255,0.9);")
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        value_label.setStyleSheet("color: white;")
        
        text_layout.addWidget(title_label)
        text_layout.addWidget(value_label)
        
        layout.addLayout(text_layout)
        layout.addStretch()
        
        return card
    
    def darken_color(self, hex_color):
        """Darken hex color untuk gradient"""
        color = QColor(hex_color)
        return color.darker(120).name()
    
    def load_sample_mentors(self):
        """Load sample mentor data dengan format yang sangat jelas - SATU WARNA"""
        self.all_mentors = [
            {"id": 1, "nama": "Fayyaz Akmal", "spesialisasi": "Fat Loss & Metabolik", "kuota": "4/5", "rating": "5.0"},
            {"id": 2, "nama": "A. Fawwaz", "spesialisasi": "Muscle & Strength", "kuota": "5/5", "rating": "4.0"},
            {"id": 3, "nama": "Fawwaz Azzam", "spesialisasi": "Running Coach", "kuota": "0/5", "rating": "5.0"},
            {"id": 4, "nama": "Akmal Lauda", "spesialisasi": "Weightlifting & Power", "kuota": "3/4", "rating": "4.5"},
            {"id": 5, "nama": "Nathanael Gunawan", "spesialisasi": "Yoga & Breathwork", "kuota": "0/2", "rating": "4.5"},
            {"id": 6, "nama": "Muhammad Faiz", "spesialisasi": "Combat Fitness", "kuota": "3/5", "rating": "4.0"},
            {"id": 7, "nama": "Alfada Dharma", "spesialisasi": "Nutrition Coaching", "kuota": "1/2", "rating": "4.5"},
            {"id": 8, "nama": "Rava Khoman", "spesialisasi": "Sports Specific", "kuota": "3/3", "rating": "5.0"},
            {"id": 9, "nama": "Tuah Saragih", "spesialisasi": "Calisthenics", "kuota": "5/6", "rating": "5.0"},
            {"id": 10, "nama": "Rafif Farras", "spesialisasi": "Gym Specialist", "kuota": "1/4", "rating": "5.0"},
        ]
        
        self.display_mentors(self.all_mentors)
    
    def display_mentors(self, mentors):
        """Display mentors in table - SATU WARNA"""
        self.table.setRowCount(len(mentors))
        
        for row, mentor in enumerate(mentors):
            # Checkbox
            checkbox = QCheckBox()
            checkbox.setStyleSheet("""
                QCheckBox::indicator {
                    width: 22px;
                    height: 22px;
                    border: 2px solid #2196F3;
                    border-radius: 4px;
                    background-color: white;
                }
                QCheckBox::indicator:checked {
                    background-color: #2196F3;
                    image: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdCb3g9IjAgMCAxNiAxNiIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTEzIDRMNiAxMUwzIDgiIHN0cm9rZT0id2hpdGUiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIi8+Cjwvc3ZnPgo=);
                }
            """)
            checkbox_widget = QWidget()
            checkbox_widget.setStyleSheet("background-color: white;")
            checkbox_layout = QHBoxLayout(checkbox_widget)
            checkbox_layout.addWidget(checkbox)
            checkbox_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            checkbox_layout.setContentsMargins(0, 0, 0, 0)
            self.table.setCellWidget(row, 0, checkbox_widget)
            checkbox.stateChanged.connect(lambda state, m_id=mentor["id"]: self.on_checkbox_changed(m_id, state))
            
            # Nama - SANGAT JELAS
            nama_item = QTableWidgetItem(mentor["nama"])
            nama_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            nama_item.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
            nama_item.setForeground(QColor("#212121"))
            nama_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 1, nama_item)
            
            # Spesialisasi
            spec_item = QTableWidgetItem(mentor["spesialisasi"])
            spec_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            spec_item.setFont(QFont("Segoe UI", 12))
            spec_item.setForeground(QColor("#424242"))
            spec_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 2, spec_item)
            
            # Kuota dengan color coding
            kuota_item = QTableWidgetItem(mentor["kuota"])
            kuota_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            kuota_item.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            
            # Warna berdasarkan ketersediaan
            kuota_parts = mentor["kuota"].split("/")
            if len(kuota_parts) == 2:
                current = int(kuota_parts[0])
                total = int(kuota_parts[1])
                if current >= total:
                    kuota_item.setForeground(QColor("#C62828"))  # Penuh - merah gelap
                elif current > total * 0.7:
                    kuota_item.setForeground(QColor("#EF6C00"))  # Hampir penuh - orange gelap
                else:
                    kuota_item.setForeground(QColor("#2E7D32"))  # Tersedia - hijau gelap
            
            kuota_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 3, kuota_item)
            
            # Rating dengan bintang
            rating_item = QTableWidgetItem(f"⭐ {mentor['rating']}/5.0")
            rating_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            rating_item.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            rating_item.setForeground(QColor("#F57C00"))
            rating_item.setBackground(QColor("#FFFFFF"))
            self.table.setItem(row, 4, rating_item)
            
            # Action button
            button_widget = QWidget()
            button_widget.setStyleSheet("background-color: white;")
            button_layout = QHBoxLayout(button_widget)
            button_layout.setContentsMargins(8, 5, 8, 5)
            button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            
            detail_btn = QPushButton("Lihat Detail")
            detail_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            detail_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            detail_btn.setFixedHeight(38)
            detail_btn.setStyleSheet("""
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    border-radius: 6px;
                    padding: 0px 18px;
                }
                QPushButton:hover {
                    background-color: #1976D2;
                }
                QPushButton:pressed {
                    background-color: #0D47A1;
                }
            """)
            detail_btn.clicked.connect(lambda checked, m_id=mentor["id"]: self.show_mentor_detail(m_id))
            button_layout.addWidget(detail_btn)
            
            self.table.setCellWidget(row, 5, button_widget)
    
    def on_checkbox_changed(self, mentor_id, state):
        """Handle checkbox state change"""
        if state == Qt.CheckState.Checked.value:
            self.selected_mentors.add(mentor_id)
        else:
            self.selected_mentors.discard(mentor_id)
    
    def on_submit_selection(self):
        """Emit selected mentors"""
        if self.selected_mentors:
            self.mentor_selected.emit(list(self.selected_mentors))
        else:
            # Show warning (implementasi message box bisa ditambahkan)
            pass
    
    def on_search_changed(self, text):
        """Handle search input change"""
        for row in range(self.table.rowCount()):
            nama_item = self.table.item(row, 1)
            spec_item = self.table.item(row, 2)
            
            if nama_item and spec_item:
                nama = nama_item.text().lower()
                spec = spec_item.text().lower()
                search = text.lower()
                
                match = search in nama or search in spec
                self.table.setRowHidden(row, not match)
    
    def show_filter_dialog(self):
        """Show filter options dialog"""
        pass
    
    def show_mentor_detail(self, mentor_id):
        """Show mentor detail dialog"""
        pass