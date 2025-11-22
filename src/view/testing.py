"""
Testing Runner untuk Healthy Buddy UI Components
Jalankan file ini untuk melihat preview semua UI yang telah dibuat

Cara menjalankan:
    python testing.py

Requirements:
    pip install PyQt6 PyQt6-Charts
"""

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QStackedWidget, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

# Import semua UI yang sudah dibuat
try:
    from sidebar_ui import SidebarNavigation
    from target_ui import TargetUI
    from edit_target_ui import EditTargetUI
    from progress_ui import ProgressUI
    from daftar_mentor_ui import DaftarMentorUI
    from rekomendasi_ui import RekomendasiUI
    IMPORTS_OK = True
except ImportError as e:
    print(f"❌ Error importing UI modules: {e}")
    print("\n📁 Pastikan file-file berikut ada di folder yang sama:")
    print("   - sidebar_ui.py")
    print("   - target_ui.py")
    print("   - edit_target_ui.py")
    print("   - progress_ui.py")
    print("   - daftar_mentor_ui.py")
    print("   - rekomendasi_ui.py")
    IMPORTS_OK = False


class UITestRunner(QMainWindow):
    """Main window untuk testing semua UI components"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Healthy Buddy - UI Testing Runner")
        self.setGeometry(100, 100, 1500, 950)
        
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = SidebarNavigation(show_full_menu=True)
        main_layout.addWidget(self.sidebar)
        
        # Content area
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.setStyleSheet("background-color: #F8F9FA;")
        main_layout.addWidget(self.stacked_widget)
        
        # Setup pages
        self.setup_pages()
        self.connect_signals()
        
        # Set default page
        self.show_page(0)
    
    def setup_pages(self):
        """Setup semua halaman UI"""
        
        # 0. Target UI
        self.target_page = TargetUI()
        self.stacked_widget.addWidget(self.target_page)
        
        # 1. Edit Target UI
        self.edit_target_page = EditTargetUI()
        self.stacked_widget.addWidget(self.edit_target_page)
        
        # 2. Progress UI
        self.progress_page = ProgressUI()
        self.stacked_widget.addWidget(self.progress_page)
        
        # 3. Daftar Mentor UI
        self.mentor_page = DaftarMentorUI()
        self.stacked_widget.addWidget(self.mentor_page)
        
        # 4. Rekomendasi UI
        self.rekomendasi_page = RekomendasiUI()
        self.stacked_widget.addWidget(self.rekomendasi_page)
    
    def connect_signals(self):
        """Connect all signals"""
        
        # Sidebar navigation
        self.sidebar.target_clicked.connect(lambda: self.show_page(0))
        self.sidebar.progress_clicked.connect(lambda: self.show_page(2))
        self.sidebar.mentor_clicked.connect(lambda: self.show_page(3))
        self.sidebar.rekomendasi_clicked.connect(lambda: self.show_page(4))
        self.sidebar.logout_clicked.connect(self.on_logout)
        self.sidebar.profile_clicked.connect(self.on_profile_clicked)
        
        # Target page signals
        self.target_page.edit_clicked.connect(self.on_edit_target_clicked)
        
        # Edit Target page signals
        self.edit_target_page.save_clicked.connect(self.on_save_target)
        self.edit_target_page.back_clicked.connect(self.on_back_from_edit)
        
        # Mentor page signals
        self.mentor_page.mentor_selected.connect(self.on_mentor_selected)
        
        # Rekomendasi page signals
        self.rekomendasi_page.filter_changed.connect(self.on_rekomendasi_filter_changed)
    
    def show_page(self, index):
        """Show page by index and update sidebar"""
        self.stacked_widget.setCurrentIndex(index)
        
        # Update sidebar active menu
        menu_map = {
            0: "Target",
            1: "Target",  # Edit Target juga highlight Target
            2: "Progress",
            3: "Mentor",
            4: "Rekomendasi"
        }
        
        if index in menu_map:
            self.sidebar.set_active_menu(menu_map[index])
        
        # Print navigation info
        page_names = ["Target", "Edit Target", "Progress", "Daftar Mentor", "Rekomendasi"]
        if index < len(page_names):
            print(f"📄 Navigasi ke: {page_names[index]}")
    
    # ========== Event Handlers ==========
    
    def on_edit_target_clicked(self):
        """Handler untuk tombol Edit Target"""
        print("✏️ Membuka halaman Edit Target")
        self.show_page(1)
        
        QMessageBox.information(
            self,
            "Edit Target",
            "Anda sekarang di halaman Edit Target.\n\n"
            "✨ Fitur yang dapat ditest:\n"
            "• Ubah nilai dengan input field\n"
            "• Gunakan slider untuk menyesuaikan nilai\n"
            "• Klik 'Save Changes' untuk menyimpan\n"
            "• Klik 'Back' untuk kembali"
        )
    
    def on_save_target(self, data):
        """Handler untuk tombol Save di Edit Target"""
        print("💾 Menyimpan data target:")
        for key, value in data.items():
            print(f"   - {key}: {value}")
        
        # Format pesan dengan rapi
        data_str = "\n".join([f"• {k.replace('_', ' ').title()}: {v}" for k, v in data.items()])
        
        QMessageBox.information(
            self,
            "✅ Target Berhasil Disimpan",
            f"Target kesehatan Anda telah diperbarui!\n\n{data_str}\n\n"
            "Data ini akan dikirim ke TargetController untuk disimpan ke database.\n"
            "Kembali ke halaman Target..."
        )
        
        # Update target page dengan data baru (simulasi)
        target_list = [
            {"current": data.get('langkah', 10000) * 0.85, "target": data.get('langkah', 10000)},
            {"current": data.get('minum', 2000) * 0.25, "target": data.get('minum', 2000)},
            {"current": data.get('tidur', 8) * 0.9, "target": data.get('tidur', 8)},
            {"current": data.get('kalori_terbakar', 600) * 0.67, "target": data.get('kalori_terbakar', 600)},
        ]
        self.target_page.update_target_data(target_list)
        
        self.show_page(0)
    
    def on_back_from_edit(self):
        """Handler untuk tombol Back"""
        print("⬅️ Kembali ke halaman Target")
        self.show_page(0)
    
    def on_mentor_selected(self, mentor_ids):
        """Handler untuk pemilihan mentor"""
        print(f"👨‍🏫 Mentor dipilih: {mentor_ids}")
        
        QMessageBox.information(
            self,
            "✅ Mentor Dipilih",
            f"Anda telah memilih {len(mentor_ids)} mentor.\n\n"
            f"🆔 ID Mentor: {', '.join(map(str, mentor_ids))}\n\n"
            "Dalam implementasi sebenarnya:\n"
            "• Request bimbingan akan dikirim ke BimbinganController\n"
            "• Mentor akan menerima notifikasi\n"
            "• Status request akan diupdate di database"
        )
    
    def on_rekomendasi_filter_changed(self, category):
        """Handler untuk perubahan filter rekomendasi"""
        print(f"🔍 Filter rekomendasi: {category}")
    
    def on_logout(self):
        """Handler untuk logout"""
        reply = QMessageBox.question(
            self,
            "Logout",
            "Apakah Anda yakin ingin keluar dari aplikasi?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            print("👋 Logout - Menutup aplikasi")
            QApplication.quit()
    
    def on_profile_clicked(self):
        """Handler untuk tombol View Profile"""
        QMessageBox.information(
            self,
            "Profile",
            "Halaman Profile belum diimplementasikan dalam testing ini.\n\n"
            "Fitur yang akan ada:\n"
            "• Edit profil kesehatan\n"
            "• Update foto profil\n"
            "• Lihat statistik personal"
        )


def main():
    """Main function untuk menjalankan aplikasi"""
    
    if not IMPORTS_OK:
        print("\n❌ Tidak dapat menjalankan aplikasi karena import error.")
        print("💡 Pastikan semua file UI ada di folder yang sama dengan testing.py")
        return
    
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Set font default
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Create and show main window
    window = UITestRunner()
    window.show()
    
    # Print welcome message
    print("=" * 70)
    print("🚀 HEALTHY BUDDY - UI TESTING RUNNER")
    print("=" * 70)
    print("\n📱 NAVIGASI:")
    print("   • Gunakan sidebar untuk berpindah halaman")
    print("   • Semua tombol sudah interaktif dan terhubung")
    print("   • Signal dan event handler sudah diimplementasikan")
    print("\n✅ UI COMPONENTS YANG TERSEDIA:")
    print("   1. 🎯 Target Kesehatan Harian - Lihat dan kelola target harian")
    print("   2. ✏️  Edit Target - Ubah target dengan input/slider")
    print("   3. 📊 Progress & Laporan - Tabel dan grafik progres")
    print("   4. 👨‍🏫 Daftar Mentor - Cari dan pilih mentor")
    print("   5. ⭐ Rekomendasi - Filter rekomendasi berdasarkan kategori")
    print("\n💡 TIPS PENGGUNAAN:")
    print("   • Klik 'Edit Target' untuk mengubah nilai target")
    print("   • Gunakan slider atau ketik langsung di input field")
    print("   • Checkbox di tabel mentor untuk memilih multiple mentor")
    print("   • Filter rekomendasi dengan tombol kategori")
    print("   • Semua aksi akan menampilkan message box atau log")
    print("\n🎨 FITUR DESAIN:")
    print("   • Teks yang sangat terbaca dengan kontras tinggi")
    print("   • Tabel dengan alternating row colors")
    print("   • Hover effects pada tombol dan card")
    print("   • Color coding untuk status (hijau=bagus, merah=perlu perhatian)")
    print("   • Gradient dan shadows untuk depth")
    print("\n" + "=" * 70)
    print("✨ Aplikasi siap digunakan! Selamat testing!")
    print("=" * 70 + "\n")
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()