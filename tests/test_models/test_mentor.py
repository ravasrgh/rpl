"""
Test suite untuk model Mentor
Menguji validasi dan logika spesifik mentor
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.mentor import Mentor
from src.models.user import User
try:
    from src.utils.validator import ValidationError
except ImportError:
    class ValidationError(Exception): pass

class TestMentor:
    """Test case untuk Mentor model"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.mentor = Mentor()
        yield

    # ========== Test Validasi ==========

    def test_validate_valid_data(self):
        """Test validasi data mentor yang benar"""
        self.mentor.spesialisasi = "Yoga"
        self.mentor.status = "Tersedia"
        
        try:
            self.mentor.validate()
        except Exception as e:
            pytest.fail(f"Validation failed: {e}")

    def test_validate_empty_spesialisasi_should_fail(self):
        """Test spesialisasi kosong harus gagal"""
        self.mentor.spesialisasi = ""
        self.mentor.status = "Tersedia"
        
        with pytest.raises((ValidationError, ValueError)):
            self.mentor.validate()

    def test_validate_invalid_status_should_fail(self):
        """Test status selain Tersedia/Penuh harus gagal"""
        self.mentor.spesialisasi = "Gym"
        self.mentor.status = "Libur" # Status tidak valid
        
        with pytest.raises((ValidationError, ValueError)):
            self.mentor.validate()

    # ========== Test Helper Methods ==========

    def test_to_dict(self):
        """Test konversi ke dictionary"""
        self.mentor.mentor_id = 10
        self.mentor.spesialisasi = "Nutrition"
        self.mentor.status = "Penuh"
        
        data = self.mentor.to_dict()
        
        assert data['mentor_id'] == 10
        assert data['spesialisasi'] == "Nutrition"
        assert data['status'] == "Penuh"

    def test_from_dict(self):
        """Test populate dari dictionary"""
        data = {
            'mentor_id': 20,
            'spesialisasi': 'Cardio',
            'status': 'Tersedia'
        }
        
        self.mentor.from_dict(data)
        assert self.mentor.spesialisasi == 'Cardio'
        assert self.mentor.status == 'Tersedia'


# ========== Integration Tests (dengan Database) ==========

class TestMentorDatabase:
    """Test integrasi database untuk Mentor"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.mentor = Mentor()
        yield

    @pytest.mark.skip(reason="Requires database setup")
    def test_create_mentor_chain(self):
        """Test registrasi mentor (User + Mentor tables)"""
        user_obj = User()
        user_obj.username = "mentor_test"
        user_obj.nama = "Bapak Mentor"
        user_obj.set_password("mentor123")
        
        mentor_id = self.mentor.create_mentor(user_obj, "Calisthenics")
        
        assert mentor_id > 0
        assert self.mentor.spesialisasi == "Calisthenics"
        # Pastikan role user berubah jadi Mentor
        assert user_obj.role == "Mentor"

    @pytest.mark.skip(reason="Requires database setup")
    def test_filter_by_spesialisasi(self):
        """Test cari mentor berdasarkan spesialisasi"""
        results = self.mentor.filter_by_spesialisasi("Calis")
        
        assert isinstance(results, list)
        # Jika data test_create_mentor_chain sudah ada
        if len(results) > 0:
            assert "Bapak Mentor" in results[0]['nama']