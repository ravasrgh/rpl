"""
Test suite untuk model User
Menguji autentikasi, validasi, dan operasi dasar
"""
import pytest
import sys
import os

# Setup path agar bisa import dari src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.user import User
# Import ValidationError jika tersedia di utils, jika tidak gunakan Exception biasa untuk mocking
try:
    from src.utils.validator import ValidationError
except ImportError:
    class ValidationError(Exception): pass

class TestUser:
    """Test case untuk User model"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.user = User()
        yield

    # ========== Test Password & Autentikasi ==========

    def test_set_password(self):
        """Test hashing password"""
        password_plain = "rahasia123"
        self.user.set_password(password_plain)
        
        assert self.user.password_hash is not None
        assert self.user.password_hash != password_plain
        assert self.user._plain_password == password_plain

    def test_verify_password_correct(self):
        """Test verifikasi password yang benar"""
        self.user.set_password("rahasia123")
        assert self.user.verify_password("rahasia123") is True

    def test_verify_password_wrong(self):
        """Test verifikasi password yang salah"""
        self.user.set_password("rahasia123")
        assert self.user.verify_password("salah123") is False

    def test_verify_password_no_hash(self):
        """Test verifikasi jika password belum diset"""
        self.user.password_hash = None
        assert self.user.verify_password("apapun") is False

    # ========== Test Validasi Data ==========

    def test_validate_valid_data(self):
        """Test validasi dengan data lengkap"""
        self.user.username = "budi01"
        self.user.nama = "Budi Santoso"
        self.user.role = "User"
        
        try:
            self.user.validate()
        except Exception as e:
            pytest.fail(f"Validation failed for valid data: {e}")

    def test_validate_empty_username_should_fail(self):
        """Test validasi username kosong"""
        self.user.username = ""
        self.user.nama = "Budi"
        self.user.role = "User"
        
        with pytest.raises((ValidationError, ValueError)):
            self.user.validate()

    def test_validate_invalid_role_should_fail(self):
        """Test validasi role yang tidak dikenali"""
        self.user.username = "budi01"
        self.user.nama = "Budi"
        self.user.role = "Admin" # Role tidak ada di list valid
        
        with pytest.raises((ValidationError, ValueError)):
            self.user.validate()

    # ========== Test Helper Methods ==========

    def test_to_dict(self):
        """Test konversi ke dictionary"""
        self.user.user_id = 1
        self.user.username = "budi"
        self.user.nama = "Budi"
        self.user.role = "User"
        
        data = self.user.to_dict()
        
        assert data['user_id'] == 1
        assert data['username'] == "budi"
        assert data['role'] == "User"

    def test_from_dict(self):
        """Test populate dari dictionary"""
        data = {
            'user_id': 5,
            'username': 'siti',
            'nama': 'Siti Aminah',
            'role': 'Mentor'
        }
        
        self.user.from_dict(data)
        
        assert self.user.user_id == 5
        assert self.user.username == 'siti'
        assert self.user.role == 'Mentor'


# ========== Integration Tests (dengan Database) ==========

class TestUserDatabase:
    """
    Test integrasi dengan database
    CATATAN: Jalankan hanya jika database sudah di-setup
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.user = User()
        yield

    @pytest.mark.skip(reason="Requires database setup")
    def test_create_user(self):
        """Test insert user ke database"""
        user_id = self.user.create(
            username="test_user_db",
            password="password123",
            nama="Test User",
            role="User"
        )
        
        assert user_id > 0
        assert self.user.user_id == user_id

    @pytest.mark.skip(reason="Requires database setup")
    def test_get_by_username(self):
        """Test ambil user berdasarkan username"""

        self.user.create("test_login", "pass", "Test Login", "User")
        
        found_user = self.user.get_by_username("test_login")
        
        assert found_user is not None
        assert found_user.username == "test_login"
        assert found_user.verify_password("pass") is True