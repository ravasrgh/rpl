"""
Test suite untuk model RequestBimbingan
Menguji operasi CRUD dan business logic
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.request_bimbingan import RequestBimbingan
from src.utils.validator import ValidationError


class TestRequestBimbingan:
    """Test case untuk RequestBimbingan model"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.request = RequestBimbingan()
        yield
    
    # ========== Test create_request ==========
    
    def test_create_request_valid(self):
        """Test create_request dengan data valid"""
        self.request.user_id = 100
        self.request.mentor_id = 10
        
        result = self.request.create_request()
        
        assert result == self.request
        assert self.request.status == RequestBimbingan.STATUS_PENDING
    
    def test_create_request_without_user_id_should_fail(self):
        """Test create_request tanpa user_id"""
        self.request.user_id = None
        self.request.mentor_id = 10
        
        with pytest.raises(ValidationError, match="User ID dan Mentor ID tidak boleh kosong!"):
            self.request.create_request()
    
    def test_create_request_without_mentor_id_should_fail(self):
        """Test create_request tanpa mentor_id"""
        self.request.user_id = 100
        self.request.mentor_id = None
        
        with pytest.raises(ValidationError, match="User ID dan Mentor ID tidak boleh kosong!"):
            self.request.create_request()
    
    def test_create_request_both_ids_none_should_fail(self):
        """Test create_request dengan kedua ID None"""
        self.request.user_id = None
        self.request.mentor_id = None
        
        with pytest.raises(ValidationError):
            self.request.create_request()
    
    # ========== Test update_status ==========
    
    def test_update_status_to_diterima(self):
        """Test update status ke DITERIMA"""
        self.request.update_status(RequestBimbingan.STATUS_DITERIMA)
        
        assert self.request.status == RequestBimbingan.STATUS_DITERIMA
    
    def test_update_status_to_ditolak(self):
        """Test update status ke DITOLAK"""
        self.request.update_status(RequestBimbingan.STATUS_DITOLAK)
        
        assert self.request.status == RequestBimbingan.STATUS_DITOLAK
    
    def test_update_status_to_pending(self):
        """Test update status ke PENDING"""
        self.request.update_status(RequestBimbingan.STATUS_PENDING)
        
        assert self.request.status == RequestBimbingan.STATUS_PENDING
    
    def test_update_status_invalid_should_fail(self):
        """Test update status dengan status tidak valid"""
        with pytest.raises(ValidationError):
            self.request.update_status('INVALID_STATUS')
    
    def test_update_status_lowercase_should_fail(self):
        """Test update status dengan lowercase (harus uppercase)"""
        with pytest.raises(ValidationError):
            self.request.update_status('pending')
    
    # ========== Test get_status ==========
    
    def test_get_status_default(self):
        """Test get_status default (PENDING)"""
        assert self.request.get_status() == RequestBimbingan.STATUS_PENDING
    
    def test_get_status_after_update(self):
        """Test get_status setelah update"""
        self.request.update_status(RequestBimbingan.STATUS_DITERIMA)
        
        assert self.request.get_status() == RequestBimbingan.STATUS_DITERIMA
    
    # ========== Test Status Constants ==========
    
    def test_status_constants_exist(self):
        """Test bahwa status constants terdefinisi"""
        assert RequestBimbingan.STATUS_PENDING == 'PENDING'
        assert RequestBimbingan.STATUS_DITERIMA == 'DITERIMA'
        assert RequestBimbingan.STATUS_DITOLAK == 'DITOLAK'
    
    # ========== Test to_dict & from_dict ==========
    
    def test_to_dict(self):
        """Test konversi object ke dictionary"""
        self.request.request_id = 1
        self.request.user_id = 100
        self.request.mentor_id = 10
        self.request.status = RequestBimbingan.STATUS_PENDING
        
        data = self.request.to_dict()
        
        assert data['request_id'] == 1
        assert data['user_id'] == 100
        assert data['mentor_id'] == 10
        assert data['status'] == 'PENDING'
    
    def test_from_dict(self):
        """Test populate object dari dictionary"""
        data = {
            'request_id': 1,
            'user_id': 100,
            'mentor_id': 10,
            'status': 'DITERIMA'
        }
        
        self.request.from_dict(data)
        
        assert self.request.request_id == 1
        assert self.request.user_id == 100
        assert self.request.mentor_id == 10
        assert self.request.status == 'DITERIMA'
    
    def test_from_dict_default_status(self):
        """Test from_dict dengan status default"""
        data = {
            'request_id': 1,
            'user_id': 100,
            'mentor_id': 10
        }
        
        self.request.from_dict(data)
        
        assert self.request.status == RequestBimbingan.STATUS_PENDING
    
    # ========== Test Chaining ==========
    
    def test_create_request_returns_self(self):
        """Test create_request returns self untuk chaining"""
        self.request.user_id = 100
        self.request.mentor_id = 10
        
        result = self.request.create_request()
        
        assert result is self.request


# ========== Integration Tests (dengan Database) ==========

class TestRequestBimbinganDatabase:
    """
    Test integrasi dengan database
    CATATAN: Jalankan hanya jika database sudah di-setup
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup database connection"""
        self.request = RequestBimbingan()
        yield
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_create_request_in_database(self):
        """Test create request di database"""
        request_id = self.request.create(user_id=100, mentor_id=10)
        
        assert request_id > 0
        assert self.request.request_id == request_id
        assert self.request.status == RequestBimbingan.STATUS_PENDING
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_by_mentor(self):
        """Test get requests by mentor"""
        # Create test request
        self.request.create(user_id=100, mentor_id=10)
        
        # Query
        results = self.request.get_by_mentor(10)
        
        assert len(results) > 0
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_by_user(self):
        """Test get requests by user"""
        results = self.request.get_by_user(100)
        
        assert isinstance(results, list)
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_accept_request(self):
        """Test accept request"""
        # Create request
        request_id = self.request.create(user_id=100, mentor_id=10)
        
        # Accept
        rows = self.request.accept_request(request_id)
        
        assert rows > 0
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_reject_request(self):
        """Test reject request"""
        # Create request
        request_id = self.request.create(user_id=100, mentor_id=10)
        
        # Reject
        rows = self.request.reject_request(request_id)
        
        assert rows > 0