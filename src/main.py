"""
Main Entry Point untuk Healthy Buddy Application

Script ini merupakan starting point untuk menjalankan aplikasi Healthy Buddy.
Bertanggung jawab untuk:
1. Inisialisasi PyQt6 Application
2. Inisialisasi komponen aplikasi (database, session, logger)
3. Menampilkan halaman login
4. Mengelola event loop aplikasi

Usage:
    python main.py              # Run normal application
    python main.py --seed       # Run with sample data seeding
"""
import sys
import os
from pathlib import Path
import argparse

# Add src directory ke Python path
src_path = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, src_path)

from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import Qt

# Import aplikasi utama
from app import app as healthy_buddy_app
from utils.logger import logger


def setup_qt_app():
    """
    Inisialisasi PyQt6 Application dan konfigurasi dasar
    
    Returns:
        QApplication instance
    """
    # Buat QApplication (harus dibuat sebelum widget lainnya)
    qt_app = QApplication(sys.argv)
    
    # Set aplikasi style properties
    qt_app.setStyle('Fusion')  # Modern style
    
    # Konfigurasi additional properties (try-catch untuk compatibility)
    try:
        # Try PyQt6 6.5+
        if hasattr(Qt.ApplicationAttribute, 'AA_EnableHighDpiScaling'):
            qt_app.setAttribute(Qt.ApplicationAttribute.AA_EnableHighDpiScaling)
    except Exception:
        # Ignore jika attribute tidak ada (PyQt6 versi lama)
        pass
    
    logger.info("PyQt6 Application initialized")
    return qt_app


def show_startup_error(message: str):
    """
    Tampilkan error dialog saat startup
    
    Args:
        message: Error message
    """
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    
    QMessageBox.critical(None, "Healthy Buddy - Error", message)
    logger.error(f"Startup error: {message}")


def main():
    """
    Main function - Entry point aplikasi
    """
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Healthy Buddy Application')
    parser.add_argument('--seed', action='store_true', help='Seed database dengan sample data')
    args = parser.parse_args()
    
    logger.info("=" * 70)
    logger.info("HEALTHY BUDDY APPLICATION STARTUP")
    logger.info("=" * 70)
    
    # Jika --seed flag, seed database terlebih dahulu
    if args.seed:
        logger.info("Step 0: Seeding database dengan sample data...")
        try:
            from database.seed_data import seed_all
            seed_all()
            logger.info("[OK] Database seeding completed")
        except Exception as e:
            logger.error(f"Error during seeding: {e}", exc_info=True)
            # Lanjut ke aplikasi meski seeding gagal
    
    try:
        # ================================
        # 1. INISIALISASI PyQt APPLICATION
        # ================================
        logger.info("Step 1: Initializing PyQt6 Application...")
        qt_app = setup_qt_app()
        logger.info("[OK] PyQt6 Application ready")
        
        # ================================
        # 2. INISIALISASI APLIKASI UTAMA
        # ================================
        logger.info("Step 2: Initializing Healthy Buddy Application...")
        if not healthy_buddy_app.initialize():
            logger.error("✗ Failed to initialize Healthy Buddy Application")
            show_startup_error(
                "Gagal menginisialisasi aplikasi.\n\n"
                "Silakan periksa:\n"
                "- Database dapat diakses\n"
                "- Folder data ada dan dapat ditulis\n"
                "- Dependencies ter-install dengan benar"
            )
            sys.exit(1)
        logger.info("[OK] Healthy Buddy Application initialized")
        
        # ================================
        # 3. TAMPILKAN LOGIN PAGE
        # ================================
        logger.info("Step 3: Loading Login Page...")
        healthy_buddy_app.show_login()
        logger.info("[OK] Login page displayed")
        
        # ================================
        # 4. JALANKAN EVENT LOOP
        # ================================
        logger.info("Step 4: Starting event loop...")
        logger.info("=" * 70)
        logger.info("APPLICATION RUNNING - Waiting for user interaction...")
        logger.info("=" * 70)
        
        exit_code = qt_app.exec()
        
        # ================================
        # 5. CLEANUP & SHUTDOWN
        # ================================
        logger.info("Event loop ended with exit code: {}".format(exit_code))
        healthy_buddy_app.cleanup()
        
        sys.exit(exit_code)
        
    except KeyboardInterrupt:
        logger.info("\n" + "=" * 70)
        logger.info("APPLICATION INTERRUPTED BY USER (Ctrl+C)")
        logger.info("=" * 70)
        try:
            healthy_buddy_app.cleanup()
        except:
            pass
        sys.exit(0)
        
    except Exception as e:
        logger.error("=" * 70)
        logger.error("FATAL ERROR DURING STARTUP")
        logger.error("=" * 70)
        logger.error(str(e), exc_info=True)
        
        # Tampilkan error dialog jika aplikasi sudah dibuat
        try:
            show_startup_error(
                f"Terjadi error fatal saat startup:\n\n{str(e)}\n\n"
                "Silakan periksa log file untuk detail lebih lanjut."
            )
        except:
            pass
        
        # Cleanup
        try:
            healthy_buddy_app.cleanup()
        except:
            pass
        
        sys.exit(1)


if __name__ == "__main__":
    main()