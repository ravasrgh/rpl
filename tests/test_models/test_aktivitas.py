"""
Test suite untuk model Aktivitas
Menguji operasi CRUD dan business logic
"""
import pytest
import sys
import os
from datetime import datetime

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.aktivitas import Aktivitas
from src.utils.validator import ValidationError
from src.utils.helpers import get_current_date


class TestAktivitas:
    """Test case untuk Aktivitas model"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.aktivitas = Aktivitas()
        yield
    
    # ========== Test set_aktivitas ==========
    
    def test_set_aktivitas_valid(self):
        """Test set aktivitas dengan data valid"""
        self.aktivitas.set_aktivitas('lari', 30, '2025-01-15')
        
        assert self.aktivitas.jenis == 'lari'
        assert self.aktivitas.durasi == 30
        assert self.aktivitas.tanggal == '2025-01-15'
    
    def test_set_aktivitas_normalize_jenis(self):
        """Test normalisasi jenis aktivitas (lowercase & trim)"""
        self.aktivitas.set_aktivitas('  LARI  ', 30, '2025-01-15')
        
        assert self.aktivitas.jenis == 'lari'
    
    def test_set_aktivitas_invalid_jenis_fallback(self):
        """Test jenis invalid akan fallback ke 'lainnya'"""
        self.aktivitas.set_aktivitas('aktivitas_aneh', 30, '2025-01-15')
        
        assert self.aktivitas.jenis == 'lainnya'
    
    def test_set_aktivitas_durasi_zero_should_fail(self):
        """Test durasi 0 harus gagal"""
        with pytest.raises(ValidationError, match="Durasi harus > 0"):
            self.aktivitas.set_aktivitas('lari', 0, '2025-01-15')
    
    def test_set_aktivitas_durasi_negative_should_fail(self):
        """Test durasi negatif harus gagal"""
        with pytest.raises(ValidationError, match="Durasi harus > 0"):
            self.aktivitas.set_aktivitas('lari', -10, '2025-01-15')
    
    def test_set_aktivitas_invalid_date_format_should_fail(self):
        """Test format tanggal salah harus gagal"""
        with pytest.raises(ValidationError):
            self.aktivitas.set_aktivitas('lari', 30, '15-01-2025')  # format salah
    
    # ========== Test get_aktivitas ==========
    
    def test_get_aktivitas_complete_data(self):
        """Test get aktivitas dengan data lengkap"""
        self.aktivitas.set_aktivitas('lari', 30, '2025-01-15')
        self.aktivitas.intensitas = 'Sedang'
        self.aktivitas.catatan = 'Pagi hari'
        
        data = self.aktivitas.get_aktivitas()
        
        assert data['jenis'] == 'lari'
        assert data['durasi'] == 30
        assert data['tanggal'] == '2025-01-15'
        assert data['intensitas'] == 'Sedang'
        assert data['catatan'] == 'Pagi hari'
    
    def test_get_aktivitas_incomplete_should_fail(self):
        """Test get aktivitas dengan data tidak lengkap harus gagal"""
        self.aktivitas.jenis = 'lari'
        # durasi dan tanggal tidak diset
        
        with pytest.raises(ValidationError, match="Data aktivitas belum lengkap"):
            self.aktivitas.get_aktivitas()
    
    # ========== Test Validasi ==========
    
    def test_validate_jenis_kosong_should_fail(self):
        """Test validasi jenis kosong"""
        self.aktivitas.jenis = ''
        self.aktivitas.durasi = 30
        self.aktivitas.tanggal = '2025-01-15'
        
        with pytest.raises(ValidationError, match="Jenis aktivitas tidak boleh kosong"):
            self.aktivitas.validate()
    
    def test_validate_intensitas_invalid_should_fail(self):
        """Test validasi intensitas tidak valid"""
        self.aktivitas.jenis = 'lari'
        self.aktivitas.durasi = 30
        self.aktivitas.tanggal = '2025-01-15'
        self.aktivitas.intensitas = 'Invalid'
        
        with pytest.raises(ValidationError):
            self.aktivitas.validate()
    
    def test_validate_intensitas_valid(self):
        """Test validasi intensitas valid"""
        self.aktivitas.jenis = 'lari'
        self.aktivitas.durasi = 30
        self.aktivitas.tanggal = '2025-01-15'
        
        for intensitas in ['Rendah', 'Sedang', 'Tinggi']:
            self.aktivitas.intensitas = intensitas
            # Tidak boleh raise exception
            try:
                self.aktivitas.validate()
                assert True
            except ValidationError:
                pytest.fail(f"Validation should pass for intensitas: {intensitas}")
    
    # ========== Test to_dict & from_dict ==========
    
    def test_to_dict(self):
        """Test konversi object ke dictionary"""
        self.aktivitas.aktivitas_id = 1
        self.aktivitas.user_id = 100
        self.aktivitas.jenis = 'lari'
        self.aktivitas.durasi = 30
        self.aktivitas.tanggal = '2025-01-15'
        self.aktivitas.intensitas = 'Sedang'
        self.aktivitas.catatan = 'Test'
        
        data = self.aktivitas.to_dict()
        
        assert data['aktivitas_id'] == 1
        assert data['user_id'] == 100
        assert data['jenis'] == 'lari'
        assert data['durasi'] == 30
        assert data['intensitas'] == 'Sedang'
    
    def test_from_dict(self):
        """Test populate object dari dictionary"""
        data = {
            'aktivitas_id': 1,
            'user_id': 100,
            'jenis': 'berenang',
            'durasi': 45,
            'tanggal': '2025-01-16',
            'intensitas': 'Tinggi',
            'catatan': 'Test catatan'
        }
        
        self.aktivitas.from_dict(data)
        
        assert self.aktivitas.aktivitas_id == 1
        assert self.aktivitas.jenis == 'berenang'
        assert self.aktivitas.durasi == 45
        assert self.aktivitas.intensitas == 'Tinggi'


# ========== Integration Tests (dengan Database) ==========

class TestAktivitasDatabase:
    """
    Test integrasi dengan database
    CATATAN: Jalankan hanya jika database sudah di-setup
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup database connection"""
        self.aktivitas = Aktivitas()
        yield
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_create_aktivitas(self):
        """Test create aktivitas di database"""
        aktivitas_id = self.aktivitas.create(
            user_id=1,
            jenis='lari',
            durasi=30,
            tanggal='2025-01-15',
            intensitas='Sedang',
            catatan='Pagi hari'
        )
        
        assert aktivitas_id > 0
        assert self.aktivitas.aktivitas_id == aktivitas_id
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_today_aktivitas(self):
        """Test get aktivitas hari ini"""
        # Create aktivitas hari ini
        today = get_current_date()
        self.aktivitas.create(
            user_id=1,
            jenis='lari',
            durasi=30,
            tanggal=today
        )
        
        # Retrieve
        results = self.aktivitas.get_today_aktivitas(1)
        
        assert len(results) > 0
        assert results[0]['tanggal'] == today
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_total_durasi_by_date(self):
        """Test hitung total durasi per tanggal"""
        tanggal = '2025-01-15'
        
        # Create multiple aktivitas
        self.aktivitas.create(user_id=1, jenis='lari', durasi=30, tanggal=tanggal)
        
        aktivitas2 = Aktivitas()
        aktivitas2.create(user_id=1, jenis='gym', durasi=45, tanggal=tanggal)
        
        # Get total
        total = self.aktivitas.get_total_durasi_by_date(1, tanggal)
        
        assert total == 75  # 30 + 45