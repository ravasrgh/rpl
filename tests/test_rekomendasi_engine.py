"""
Test suite untuk RekomendasiEngine
Menguji logic rekomendasi personal
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.rekomendasi_engine import RekomendasiEngine


class TestRekomendasiEngine:
    """Test case untuk RekomendasiEngine"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.engine = RekomendasiEngine()
        yield
    
    # ========== Test Rekomendasi Kategori ==========
    
    def test_rekomendasi_kebugaran(self):
        """Test rekomendasi kategori kebugaran"""
        rekomendasi = self.engine._rekomendasi_kebugaran(user_id=1)
        
        assert isinstance(rekomendasi, list)
        assert len(rekomendasi) > 0
        assert any('pemanasan' in r.lower() for r in rekomendasi)
    
    def test_rekomendasi_nutrisi(self):
        """Test rekomendasi kategori nutrisi"""
        rekomendasi = self.engine._rekomendasi_nutrisi(user_id=1)
        
        assert isinstance(rekomendasi, list)
        assert len(rekomendasi) > 0
        assert any('air' in r.lower() for r in rekomendasi)
    
    def test_rekomendasi_motivasi(self):
        """Test rekomendasi kategori motivasi"""
        rekomendasi = self.engine._rekomendasi_motivasi(user_id=1)
        
        assert isinstance(rekomendasi, list)
        assert len(rekomendasi) > 0
        assert any('konsisten' in r.lower() or 'progress' in r.lower() for r in rekomendasi)
    
    def test_get_rekomendasi_by_kategori_kebugaran(self):
        """Test get rekomendasi by kategori: kebugaran"""
        rekomendasi = self.engine.get_rekomendasi_by_kategori(1, 'kebugaran')
        
        assert isinstance(rekomendasi, list)
        assert len(rekomendasi) > 0
    
    def test_get_rekomendasi_by_kategori_nutrisi(self):
        """Test get rekomendasi by kategori: nutrisi"""
        rekomendasi = self.engine.get_rekomendasi_by_kategori(1, 'nutrisi')
        
        assert isinstance(rekomendasi, list)
        assert len(rekomendasi) > 0
    
    def test_get_rekomendasi_by_kategori_motivasi(self):
        """Test get rekomendasi by kategori: motivasi"""
        rekomendasi = self.engine.get_rekomendasi_by_kategori(1, 'motivasi')
        
        assert isinstance(rekomendasi, list)
        assert len(rekomendasi) > 0
    
    def test_get_rekomendasi_by_kategori_invalid_fallback(self):
        """Test kategori invalid akan fallback ke generate_rekomendasi"""
        rekomendasi = self.engine.get_rekomendasi_by_kategori(1, 'invalid_kategori')
        
        assert isinstance(rekomendasi, list)
        # Karena user_id=1 mungkin tidak ada profil, akan return rekomendasi default
    
    # ========== Test Helper Methods ==========
    
    @pytest.mark.skip(reason="Requires database with test data")
    def test_get_user_profile(self):
        """Test get user profile"""
        profile = self.engine._get_user_profile(1)
        
        # Jika ada profile
        if profile:
            assert 'user_id' in profile
            assert 'tinggi_badan' in profile
            assert 'berat_badan' in profile
    
    @pytest.mark.skip(reason="Requires database with test data")
    def test_get_user_targets(self):
        """Test get user targets"""
        targets = self.engine._get_user_targets(1)
        
        assert isinstance(targets, list)
    
    @pytest.mark.skip(reason="Requires database with test data")
    def test_get_recent_aktivitas(self):
        """Test get recent aktivitas"""
        aktivitas = self.engine._get_recent_aktivitas(1, limit=7)
        
        assert isinstance(aktivitas, list)
        assert len(aktivitas) <= 7


# ========== Integration Tests (dengan Database) ==========

class TestRekomendasiEngineDatabase:
    """
    Test integrasi dengan database
    CATATAN: Jalankan hanya jika database sudah di-setup dengan data
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup database connection"""
        self.engine = RekomendasiEngine()
        yield
    
    @pytest.mark.skip(reason="Requires database with complete user data")
    def test_generate_rekomendasi_no_profile(self):
        """Test generate rekomendasi tanpa profil"""
        rekomendasi = self.engine.generate_rekomendasi(user_id=999)  # user tidak ada
        
        assert len(rekomendasi) > 0
        assert any('lengkapi profil' in r.lower() for r in rekomendasi)
    
    @pytest.mark.skip(reason="Requires database with complete user data")
    def test_generate_rekomendasi_with_profile(self):
        """Test generate rekomendasi dengan profil lengkap"""
        # Asumsi user_id=1 punya profil lengkap
        rekomendasi = self.engine.generate_rekomendasi(user_id=1)
        
        assert isinstance(rekomendasi, list)
        assert len(rekomendasi) > 0
    
    @pytest.mark.skip(reason="Requires database with complete user data")
    def test_generate_rekomendasi_bmi_calculation(self):
        """Test rekomendasi berdasarkan BMI"""
        # Asumsi user punya tinggi=170cm, berat=85kg (BMI = 29.4, overweight)
        rekomendasi = self.engine.generate_rekomendasi(user_id=1)
        
        # Harus ada rekomendasi tentang berat badan
        assert any('bmi' in r.lower() or 'berat' in r.lower() for r in rekomendasi)