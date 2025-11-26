"""
Session Manager for handling user sessions
"""
from typing import Optional, Dict, Any
import secrets
from datetime import datetime, timedelta
from ..config import settings


class SessionManager:
    """
    Manages user sessions for the application
    Singleton pattern
    """
    
    _instance = None
    _current_session: Optional[Dict[str, Any]] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize session manager"""
        if self._current_session is None:
            self._current_session = None
    
    def create_session(self, user_data: Dict[str, Any]) -> str:
        """
        Create a new session for user
        
        Args:
            user_data: Dictionary containing user info (user_id, username, role, nama)
            
        Returns:
            Session token
        """
        token = secrets.token_urlsafe(32)
        
        self._current_session = {
            'token': token,
            'user_id': user_data.get('user_id'),
            'username': user_data.get('username'),
            'nama': user_data.get('nama'),
            'role': user_data.get('role'),
            'login_time': datetime.now(),
            'expires_at': datetime.now() + timedelta(seconds=settings.SESSION_TIMEOUT)
        }
        
        return token
    
    def get_current_session(self) -> Optional[Dict[str, Any]]:
        """
        Get current active session
        
        Returns:
            Session data or None if no active session
        """
        if self._current_session is None:
            return None
        
        # Check if session expired
        if datetime.now() > self._current_session['expires_at']:
            self.destroy_session()
            return None
        
        return self._current_session
    
    def get_current_user(self) -> Optional[Dict[str, Any]]:
        """
        Get current logged-in user data
        
        Returns:
            User data or None
        """
        session = self.get_current_session()
        if session is None:
            return None
        
        return {
            'user_id': session['user_id'],
            'username': session['username'],
            'nama': session['nama'],
            'role': session['role']
        }
    
    def get_current_user_id(self) -> Optional[int]:
        """Get current user ID"""
        user = self.get_current_user()
        return user['user_id'] if user else None
    
    def get_current_role(self) -> Optional[str]:
        """Get current user role"""
        user = self.get_current_user()
        return user['role'] if user else None
    
    def is_logged_in(self) -> bool:
        """Check if user is logged in"""
        return self.get_current_session() is not None
    
    def is_mentor(self) -> bool:
        """Check if current user is a mentor"""
        role = self.get_current_role()
        return role == 'Mentor'
    
    def is_user(self) -> bool:
        """Check if current user is a regular user"""
        role = self.get_current_role()
        return role == 'User'
    
    def destroy_session(self):
        """Destroy current session (logout)"""
        self._current_session = None
    
    def extend_session(self):
        """Extend session expiration time"""
        if self._current_session:
            self._current_session['expires_at'] = (
                datetime.now() + timedelta(seconds=settings.SESSION_TIMEOUT)
            )


# Singleton instance
session_manager = SessionManager()