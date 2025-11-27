"""
Test suite untuk model ProgressData
Menguji operasi CRUD dan business logic
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.progress_data import ProgressData
from src.utils.validator import ValidationError


class TestProgressData:
    """Test case untuk ProgressData model"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.progress = ProgressData()
        yield
    
    # ========== Test is_data_lengkap ==========
    
    def test_is_data_lengkap_complete(self):
        """Test is_data_lengkap dengan data lengkap"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = 30
        self.progress.kalori = 200
        
        assert self.progress.is_data_lengkap() == True
    
    def test_is_data_lengkap_missing_tanggal(self):
        """Test is_data_lengkap tanpa tanggal"""
        self.progress.tanggal = None
        self.progress.durasi = 30
        self.progress.kalori = 200
        
        assert self.progress.is_data_lengkap() == False
    
    def test_is_data_lengkap_missing_durasi(self):
        """Test is_data_lengkap tanpa durasi"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = None
        self.progress.kalori = 200
        
        assert self.progress.is_data_lengkap() == False
    
    def test_is_data_lengkap_missing_kalori(self):
        """Test is_data_lengkap tanpa kalori"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = 30
        self.progress.kalori = None
        
        assert self.progress.is_data_lengkap() == False
    
    def test_is_data_lengkap_all_missing(self):
        """Test is_data_lengkap semua data kosong"""
        self.progress.tanggal = None
        self.progress.durasi = None
        self.progress.kalori = None
        
        assert self.progress.is_data_lengkap() == False
    
    # ========== Test Validasi ==========
    
    def test_validate_tanggal_kosong_should_fail(self):
        """Test validasi dengan tanggal kosong"""
        self.progress.tanggal = ''
        self.progress.durasi = 30
        self.progress.kalori = 200
        
        with pytest.raises(ValidationError, match="Tanggal tidak boleh kosong"):
            self.progress.validate()
    
    def test_validate_tanggal_format_salah_should_fail(self):
        """Test validasi dengan format tanggal salah"""
        self.progress.tanggal = '15-01-2025'  # format salah
        self.progress.durasi = 30
        self.progress.kalori = 200
        
        with pytest.raises(ValidationError):
            self.progress.validate()
    
    def test_validate_durasi_negatif_should_fail(self):
        """Test validasi dengan durasi negatif"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = -10
        self.progress.kalori = 200
        
        with pytest.raises(ValidationError, match="Durasi tidak boleh negatif"):
            self.progress.validate()
    
    def test_validate_kalori_negatif_should_fail(self):
        """Test validasi dengan kalori negatif"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = 30
        self.progress.kalori = -50
        
        with pytest.raises(ValidationError, match="Kalori tidak boleh negatif"):
            self.progress.validate()
    
    def test_validate_durasi_zero_valid(self):
        """Test validasi dengan durasi 0 (valid karena non-negative)"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = 0
        self.progress.kalori = 0
        
        # Tidak boleh raise exception
        try:
            self.progress.validate()
            assert True
        except ValidationError:
            pytest.fail("Validation should pass for zero values")
    
    def test_validate_durasi_none_valid(self):
        """Test validasi dengan durasi None (valid)"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = None
        self.progress.kalori = 100
        
        # Tidak boleh raise exception
        try:
            self.progress.validate()
            assert True
        except ValidationError:
            pytest.fail("Validation should pass for None durasi")
    
    def test_validate_all_valid(self):
        """Test validasi dengan semua data valid"""
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = 45
        self.progress.kalori = 300.5
        
        try:
            self.progress.validate()
            assert True
        except ValidationError:
            pytest.fail("Validation should pass for valid data")
    
    # ========== Test to_dict & from_dict ==========
    
    def test_to_dict(self):
        """Test konversi object ke dictionary"""
        self.progress.progress_id = 1
        self.progress.user_id = 100
        self.progress.tanggal = '2025-01-15'
        self.progress.durasi = 30
        self.progress.kalori = 200.5
        self.progress.catatan = 'Good progress'
        
        data = self.progress.to_dict()
        
        assert data['progress_id'] == 1
        assert data['user_id'] == 100
        assert data['tanggal'] == '2025-01-15'
        assert data['durasi'] == 30
        assert data['kalori'] == 200.5
        assert data['catatan'] == 'Good progress'
    
    def test_from_dict(self):
        """Test populate object dari dictionary"""
        data = {
            'progress_id': 1,
            'user_id': 100,
            'tanggal': '2025-01-16',
            'durasi': 60,
            'kalori': 450.0,
            'catatan': 'Great workout'
        }
        
        self.progress.from_dict(data)
        
        assert self.progress.progress_id == 1
        assert self.progress.user_id == 100
        assert self.progress.tanggal == '2025-01-16'
        assert self.progress.durasi == 60
        assert self.progress.kalori == 450.0
        assert self.progress.catatan == 'Great workout'


# ========== Integration Tests (dengan Database) ==========

class TestProgressDataDatabase:
    """
    Test integrasi dengan database
    CATATAN: Jalankan hanya jika database sudah di-setup
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup database connection"""
        self.progress = ProgressData()
        yield
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_create_progress(self):
        """Test create progress di database"""
        progress_id = self.progress.create(
            user_id=1,
            tanggal='2025-01-15',
            durasi=30,
            kalori=200.5,
            catatan='Test progress'
        )
        
        assert progress_id > 0
        assert self.progress.progress_id == progress_id
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_by_date_range(self):
        """Test get progress by date range"""
        # Create test data
        self.progress.create(user_id=1, tanggal='2025-01-15', durasi=30, kalori=200)
        
        # Query
        results = self.progress.get_by_date_range(1, '2025-01-01', '2025-01-31')
        
        assert len(results) > 0
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_summary_by_user(self):
        """Test get summary by user"""
        results = self.progress.get_summary_by_user(1, limit=7)
        
        assert isinstance(results, list)