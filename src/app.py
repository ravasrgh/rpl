"""
Application Manager - Koordinator utama aplikasi
"""
import sys
from typing import Optional
from .config import settings
from .database import db_manager
from .database.init_db import init_database
from .utils.session_managers import session_manager


class HealthyBuddyApp:
    """
    Main Application Class
    Handles initialization and coordination of all components
    """
    
    def __init__(self):
        """Initialize application"""
        self.window = None
        self.current_view = None
        
    def initialize(self):
        """
        Initialize application components
        - Database
        - Session manager
        - UI framework
        """
        print("=" * 50)
        print(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
        print("=" * 50)
        
        # Initialize database
        try:
            init_database()
        except Exception as e:
            print(f"Database initialization failed: {e}")
            return False
        
        # Initialize session manager (already singleton)
        print("Session manager ready")
        
        return True
    
    def show_login(self):
        """Show login screen"""
        from .views.login_ui import LoginUI
        from .controllers.auth_controller import AuthController
        
        # Create login view
        login_view = LoginUI()
        auth_controller = AuthController()
        
        # Connect login view to controller
        # (Implementation depends on your UI framework)
        
        self.current_view = login_view
        return login_view
    
    def show_dashboard(self):
        """Show dashboard based on user role"""
        if not session_manager.is_logged_in():
            return self.show_login()
        
        # Check role
        if session_manager.is_mentor():
            from .views.mentor_dashboard_ui import MentorDashboardUI
            self.current_view = MentorDashboardUI()
        else:
            from .views.dashboard_ui import DashboardUI
            self.current_view = DashboardUI()
        
        return self.current_view
    
    def logout(self):
        """Logout current user"""
        session_manager.destroy_session()
        return self.show_login()
    
    def cleanup(self):
        """Cleanup before exit"""
        print("\n" + "=" * 50)
        print("Shutting down Healthy Buddy...")
        print("=" * 50)
        
        # Close database connection
        db_manager.close()
        
        print("Goodbye!")


# Singleton instance
app = HealthyBuddyApp()