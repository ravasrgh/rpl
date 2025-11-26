"""
Main Entry Point for Healthy Buddy Application
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app


def main():
    """Main function"""
    
    try:
        # Initialize application
        if not app.initialize():
            print("Failed to initialize application")
            sys.exit(1)
        
        # Show login screen
        login_view = app.show_login()
        
        # Start UI event loop (depends on your UI framework)
        from PyQt6.QtWidgets import QApplication
        qt_app = QApplication(sys.argv)
        login_view.show()
        sys.exit(qt_app.exec())

        # TEMPORARY: Simple CLI for testing without UI
        print("\n" + "=" * 50)
        print("HEALTHY BUDDY - COMMAND LINE INTERFACE")
        print("=" * 50)
        print("\nApplication started successfully!")
        print("UI framework not yet connected.")
        print("\nTo run with UI:")
        print("1. Uncomment the UI framework code above")
        print("2. Implement LoginUI.show() method")
        print("3. Run: python src/main.py")
        
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user")
    except Exception as e:
        print(f"\nFatal error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Cleanup
        app.cleanup()


if __name__ == "__main__":
    main()