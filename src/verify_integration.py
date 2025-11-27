#!/usr/bin/env python
"""
Healthy Buddy - Integration Verification Script
Script ini memverifikasi bahwa semua komponen terintegrasi dengan baik

Jalankan dengan: python src/verify_integration.py
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

def check_imports():
    """Verify semua imports dapat di-load"""
    print("=" * 70)
    print("CHECKING IMPORTS")
    print("=" * 70)
    
    imports_to_check = [
        ("PyQt6.QtWidgets", "PyQt6 - GUI Framework"),
        ("config.settings", "Application Settings"),
        ("database.db_manager", "Database Manager"),
        ("database.init_db", "Database Initialization"),
        ("models.user", "User Model"),
        ("models.base_model", "Base Model"),
        ("controllers.auth_controller", "Auth Controller"),
        ("views.login_ui", "Login UI"),
        ("views.register_ui", "Register UI"),
        ("views.dashboard_ui", "Dashboard UI"),
        ("utils.session_managers", "Session Manager"),
        ("utils.helpers", "Helper Functions"),
        ("utils.logger", "Logger"),
        ("utils.validator", "Validator"),
        ("app", "Application Manager"),
    ]
    
    failed_imports = []
    
    for module_name, description in imports_to_check:
        try:
            __import__(module_name)
            print(f"[OK] {description:<40} ({module_name})")
        except ImportError as e:
            print(f"[ERROR] {description:<40} ({module_name})")
            print(f"  Error: {str(e)}")
            failed_imports.append(module_name)
    
    print()
    return len(failed_imports) == 0, failed_imports


def check_database():
    """Verify database dapat di-initialize"""
    print("=" * 70)
    print("CHECKING DATABASE")
    print("=" * 70)
    
    try:
        from database.db_manager import DatabaseManager
        from config import settings
        import os
        
        db = DatabaseManager()
        conn = db.get_connection()
        
        if conn is None:
            print("✗ Database connection failed")
            return False
        
        # Check tables
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        print(f"[OK] Database initialized at: {settings.DATABASE_PATH}")
        print(f"[OK] Tables found: {len(tables)}")
        
        if tables:
            print("\n  Table list:")
            for table in tables:
                print(f"    - {table[0]}")
        
        print()
        return True
        
    except Exception as e:
        print(f"✗ Database check failed: {str(e)}")
        return False


def check_session_manager():
    """Verify session manager"""
    print("=" * 70)
    print("CHECKING SESSION MANAGER")
    print("=" * 70)
    
    try:
        from utils.session_managers import session_manager
        
        # Check if not logged in initially
        if session_manager.is_logged_in():
            print("✗ Session manager should not have active session")
            return False
        
        print("[OK] Session Manager initialized")
        print("[OK] No active session (expected)")
        print()
        
        return True
        
    except Exception as e:
        print(f"✗ Session manager check failed: {str(e)}")
        return False


def check_config():
    """Verify configuration"""
    print("=" * 70)
    print("CHECKING CONFIGURATION")
    print("=" * 70)
    
    try:
        from config import settings
        
        config_items = [
            ("APP_NAME", settings.APP_NAME),
            ("APP_VERSION", settings.APP_VERSION),
            ("DATABASE_PATH", settings.DATABASE_PATH),
            ("WINDOW_WIDTH", settings.WINDOW_WIDTH),
            ("WINDOW_HEIGHT", settings.WINDOW_HEIGHT),
            ("SESSION_TIMEOUT", settings.SESSION_TIMEOUT),
            ("PASSWORD_MIN_LENGTH", settings.PASSWORD_MIN_LENGTH),
        ]
        
        print("Configuration loaded:")
        for key, value in config_items:
            print(f"  {key:<25} = {value}")
        
        print()
        return True
        
    except Exception as e:
        print(f"✗ Configuration check failed: {str(e)}")
        return False


def check_logger():
    """Verify logger setup"""
    print("=" * 70)
    print("CHECKING LOGGER")
    print("=" * 70)
    
    try:
        from utils.logger import logger
        
        logger.info("[OK] Logger test message")
        print("[OK] Logger initialized and working")
        print(f"[OK] Log files will be stored in: logs/ directory")
        print()
        
        return True
        
    except Exception as e:
        print(f"✗ Logger check failed: {str(e)}")
        return False


def main():
    """Run all verification checks"""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "  HEALTHY BUDDY - INTEGRATION VERIFICATION".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    print()
    
    checks = [
        ("Imports", check_imports),
        ("Configuration", check_config),
        ("Logger", check_logger),
        ("Database", check_database),
        ("Session Manager", check_session_manager),
    ]
    
    results = []
    
    for check_name, check_func in checks:
        try:
            result = check_func()
            if isinstance(result, tuple):
                results.append((check_name, result[0]))
            else:
                results.append((check_name, result))
        except Exception as e:
            print(f"✗ {check_name} check error: {str(e)}")
            results.append((check_name, False))
    
    # Summary
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for check_name, result in results:
        status = "[OK]  PASS" if result else "[ERROR] FAIL"
        print(f"{status:<15} {check_name}")
    
    print()
    print(f"Result: {passed}/{total} checks passed")
    print()
    
    if passed == total:
        print("[OK] ALL CHECKS PASSED!")
        print()
        print("Aplikasi siap dijalankan dengan command:")
        print("  python src/main.py")
        return 0
    else:
        print("[ERROR] SOME CHECKS FAILED!")
        print()
        print("Silakan periksa error messages di atas.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
