"""
Test suite untuk model Target
Menguji operasi CRUD dan business logic
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.target import Target
from src.utils.validator import ValidationError


class TestTarget:
    """Test case untuk Target model"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.target = Target()
        yield
    
    # ========== Test Validasi ==========
    
    def test_set_nilai_valid(self):
        """Test set nilai dengan input valid"""
        self.target.set_nilai(10000)
        assert self.target.get_nilai() == 10000
    
    def test_set_nilai_zero(self):
        """Test set nilai dengan 0 (harus valid karena non-negative)"""
        self.target.set_nilai(0)
        assert self.target.get_nilai() == 0
    
    def test_set_nilai_negative_should_fail(self):
        """Test set nilai dengan angka negatif (harus gagal)"""
        with pytest.raises(ValidationError):
            self.target.set_nilai(-100)
    
    def test_set_nilai_float_valid(self):
        """Test set nilai dengan float"""
        self.target.set_nilai(67.5)
        assert self.target.get_nilai() == 67.5
    
    # ========== Test Business Logic ==========
    
    def test_get_pembuat(self):
        """Test get pembuat target"""
        self.target.dibuat_oleh = 'User'
        assert self.target.get_pembuat() == 'User'
        
        self.target.dibuat_oleh = 'Mentor'
        assert self.target.get_pembuat() == 'Mentor'
    
    def test_to_dict(self):
        """Test konversi object ke dictionary"""
        self.target.target_id = 1
        self.target.user_id = 100
        self.target.jenis_target = 'langkah'
        self.target.nilai = 10000
        self.target.dibuat_oleh = 'User'
        
        data = self.target.to_dict()
        
        assert data['target_id'] == 1
        assert data['user_id'] == 100
        assert data['jenis_target'] == 'langkah'
        assert data['nilai'] == 10000
        assert data['dibuat_oleh'] == 'User'
    
    def test_from_dict(self):
        """Test populate object dari dictionary"""
        data = {
            'target_id': 1,
            'user_id': 100,
            'jenis_target': 'kalori',
            'nilai': 2000,
            'dibuat_oleh': 'Mentor'
        }
        
        self.target.from_dict(data)
        
        assert self.target.target_id == 1
        assert self.target.user_id == 100
        assert self.target.jenis_target == 'kalori'
        assert self.target.nilai == 2000
        assert self.target.dibuat_oleh == 'Mentor'
    
    # ========== Test Validasi Data ==========
    
    def test_validate_jenis_target_empty_should_fail(self):
        """Test validasi dengan jenis target kosong (harus gagal)"""
        self.target.jenis_target = ''
        self.target.nilai = 1000
        
        with pytest.raises(ValidationError, match="Jenis target tidak boleh kosong"):
            self.target.validate()
    
    def test_validate_nilai_none_should_fail(self):
        """Test validasi dengan nilai None (harus gagal)"""
        self.target.jenis_target = 'langkah'
        self.target.nilai = None
        
        with pytest.raises(ValidationError, match="Nilai target wajib diisi"):
            self.target.validate()
    
    def test_validate_jenis_invalid_should_fail(self):
        """Test validasi dengan jenis tidak valid (harus gagal)"""
        self.target.jenis_target = 'invalid_jenis'
        self.target.nilai = 1000
        
        with pytest.raises(ValidationError):
            self.target.validate()
    
    def test_validate_all_valid(self):
        """Test validasi dengan semua data valid"""
        self.target.jenis_target = 'langkah'
        self.target.nilai = 10000
        
        # Tidak boleh raise exception
        try:
            self.target.validate()
            assert True
        except ValidationError:
            pytest.fail("Validation should pass for valid data")
    
    # ========== Test Jenis Target Valid ==========
    
    def test_jenis_target_langkah_valid(self):
        """Test jenis target 'langkah' valid"""
        self.target.jenis_target = 'langkah'
        self.target.nilai = 10000
        self.target.validate()
        assert True
    
    def test_jenis_target_kalori_valid(self):
        """Test jenis target 'kalori' valid"""
        self.target.jenis_target = 'kalori'
        self.target.nilai = 2000
        self.target.validate()
        assert True
    
    def test_jenis_target_waktu_tidur_valid(self):
        """Test jenis target 'waktu_tidur' valid"""
        self.target.jenis_target = 'waktu_tidur'
        self.target.nilai = 8
        self.target.validate()
        assert True


# ========== Integration Tests (dengan Database) ==========

class TestTargetDatabase:
    """
    Test integrasi dengan database
    CATATAN: Jalankan hanya jika database sudah di-setup
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup database connection"""
        self.target = Target()
        yield
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_create_target(self):
        """Test create target di database"""
        target_id = self.target.create(
            user_id=1,
            jenis_target='langkah',
            nilai=10000,
            dibuat_oleh='User'
        )
        
        assert target_id > 0
        assert self.target.target_id == target_id
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_update_target(self):
        """Test update target di database"""
        # Create first
        target_id = self.target.create(
            user_id=1,
            jenis_target='langkah',
            nilai=10000,
            dibuat_oleh='User'
        )
        
        # Update
        rows_affected = self.target.update_target(target_id, 15000)
        
        assert rows_affected > 0
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_by_user_and_jenis(self):
        """Test get target by user dan jenis"""
        # Create target
        self.target.create(
            user_id=1,
            jenis_target='kalori',
            nilai=2000,
            dibuat_oleh='User'
        )
        
        # Retrieve
        result = self.target.get_by_user_and_jenis(1, 'kalori')
        
        assert result is not None
        assert result['jenis_target'] == 'kalori'
        assert result['nilai'] == 2000