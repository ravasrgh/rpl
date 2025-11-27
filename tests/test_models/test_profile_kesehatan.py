"""
Test suite untuk model ProfileKesehatan
Menguji validasi data medis dan logic summary
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.profile_kesehatan import ProfileKesehatan
try:
    from src.utils.validator import ValidationError
except ImportError:
    class ValidationError(Exception): pass

class TestProfileKesehatan:
    """Test case untuk ProfileKesehatan model"""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.profile = ProfileKesehatan()
        yield

    # ========== Test Validasi ==========

    def test_validate_valid_data(self):
        """Test data profil valid"""
        self.profile.usia = 25
        self.profile.tinggi_badan = 170.5
        self.profile.berat_badan = 65.0
        self.profile.jenis_kelamin = 'L'
        
        try:
            self.profile.validate()
        except Exception:
            pytest.fail("Validasi harusnya berhasil")

    def test_validate_negative_age_should_fail(self):
        """Test usia negatif harus gagal"""
        self.profile.usia = -5
        
        with pytest.raises((ValidationError, ValueError)):
            self.profile.validate()

    def test_validate_invalid_gender_should_fail(self):
        """Test jenis kelamin selain L/P harus gagal"""
        self.profile.jenis_kelamin = 'X'
        
        with pytest.raises((ValidationError, ValueError)):
            self.profile.validate()

    # ========== Test Business Logic ==========

    def test_get_summary(self):
        """Test format ringkasan profil"""
        self.profile.usia = 20
        self.profile.tinggi_badan = 160
        self.profile.berat_badan = 50
        self.profile.jenis_kelamin = 'P'
        
        summary = self.profile.get_summary()
        expected = "Usia: 20 th | TB: 160 cm | BB: 50 kg | JK: P"
        
        assert summary == expected

    def test_to_dict_and_from_dict(self):
        """Test konversi data"""
        data = {
            'profile_id': 1,
            'user_id': 10,
            'usia': 30,
            'tinggi_badan': 175.0,
            'berat_badan': 70.0,
            'jenis_kelamin': 'L',
            'riwayat_penyakit': 'Asma',
            'alergi': 'Kacang',
            'preferensi_olahraga': 'Lari',
            'waktu_tidur': '22:00'
        }
        
        self.profile.from_dict(data)
        
        assert self.profile.riwayat_penyakit == 'Asma'
        assert self.profile.alergi == 'Kacang'
        
        new_dict = self.profile.to_dict()
        assert new_dict['user_id'] == 10


# ========== Integration Tests (dengan Database) ==========

class TestProfileDatabase:
    """Test integrasi database untuk Profil"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.profile = ProfileKesehatan()
        yield

    @pytest.mark.skip(reason="Requires database setup")
    def test_save_or_update_new(self):
        """Test simpan profil baru (Insert)"""
        self.profile.user_id = 1
        self.profile.usia = 20
        self.profile.tinggi_badan = 170
        self.profile.berat_badan = 60
        self.profile.jenis_kelamin = 'L'
        
        profile_id = self.profile.save_or_update()
        assert profile_id > 0

    @pytest.mark.skip(reason="Requires database setup")
    def test_save_or_update_existing(self):
        """Test update profil yang sudah ada"""
        # Asumsi user_id 1 sudah punya profil dari test sebelumnya
        self.profile.user_id = 1
        self.profile.usia = 21 # Update usia
        self.profile.tinggi_badan = 170
        self.profile.berat_badan = 62 # Update berat
        self.profile.jenis_kelamin = 'L'
        
        result_id = self.profile.save_or_update()
        
        # Harus mengembalikan ID yang sama atau sukses update
        assert result_id > 0