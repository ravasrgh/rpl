"""
Test suite untuk model Notifikasi
Menguji CRUD, status management, dan validasi
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.notifikasi import Notifikasi
try:
    from src.utils.validator import ValidationError
except ImportError:
    class ValidationError(Exception): pass

class TestNotifikasi:
    """Test case untuk Notifikasi model"""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.notif = Notifikasi()
        yield

    # ========== Test Constants ==========
    
    def test_constants(self):
        """Memastikan konstanta status terdefinisi dengan benar"""
        assert self.notif.STATUS_UNREAD == 'UNREAD'
        assert self.notif.STATUS_READ == 'READ'
        assert self.notif.STATUS_ARCHIVED == 'ARCHIVED'
        assert 'UNREAD' in self.notif.VALID_STATUSES

    # ========== Test Validasi ==========

    def test_validate_valid_data(self):
        self.notif.user_id = 1
        self.notif.pesan = "Pesan Valid"
        self.notif.status = "UNREAD"
        try:
            self.notif.validate()
        except Exception as e:
            pytest.fail(f"Validasi gagal untuk data valid: {e}")

    def test_validate_empty_message_should_fail(self):
        self.notif.user_id = 1
        self.notif.pesan = "" 
        with pytest.raises((ValidationError, ValueError)):
            self.notif.validate()

    def test_validate_invalid_status_should_fail(self):
        self.notif.user_id = 1
        self.notif.pesan = "Info"
        self.notif.status = "DELETED" # Status tidak ada di konstanta
        with pytest.raises((ValidationError, ValueError)):
            self.notif.validate()

    # ========== Test Helper Methods ==========

    def test_get_pesan(self):
        self.notif.pesan = "Halo User"
        assert self.notif.get_pesan() == "Halo User"

    def test_to_dict(self):
        self.notif.notif_id = 10
        self.notif.pesan = "Test"
        data = self.notif.to_dict()
        assert data['notif_id'] == 10
        assert data['pesan'] == "Test"


# ========== Integration Tests (Database) ==========

class TestNotifikasiDatabase:
    """Test integrasi database Notifikasi"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.notif = Notifikasi()
        yield

    @pytest.mark.skip(reason="Requires database setup")
    def test_create_notifikasi(self):
        """Test create dengan default status UNREAD"""
        notif_id = self.notif.create(user_id=1, pesan="Welcome")
        assert notif_id > 0
        assert self.notif.status == 'UNREAD'
        
        # Verify DB
        fetched = self.notif.find_by_id(notif_id)
        assert fetched['status'] == 'UNREAD'

    @pytest.mark.skip(reason="Requires database setup")
    def test_update_status(self):
        """Test update_status method"""
        notif_id = self.notif.create(user_id=1, pesan="Status Test")
        
        # Update ke READ
        success = self.notif.update_status(notif_id, Notifikasi.STATUS_READ)
        assert success is True
        
        fetched = self.notif.find_by_id(notif_id)
        assert fetched['status'] == 'READ'

    @pytest.mark.skip(reason="Requires database setup")
    def test_mark_all_as_read(self):
        """Test fitur mark all as read"""
        user_id = 99
        self.notif.create(user_id=user_id, pesan="Notif 1")
        self.notif.create(user_id=user_id, pesan="Notif 2")
        
        # Pastikan ada 2 unread
        assert self.notif.get_unread_count(user_id) == 2
        
        # Mark all read
        count = self.notif.mark_all_as_read(user_id)
        assert count == 2
        
        # Cek sisa unread
        assert self.notif.get_unread_count(user_id) == 0

    @pytest.mark.skip(reason="Requires database setup")
    def test_archive_notification(self):
        """Test fitur archive"""
        notif_id = self.notif.create(user_id=1, pesan="To Archive")
        
        success = self.notif.archive(notif_id)
        assert success is True
        
        fetched = self.notif.find_by_id(notif_id)
        assert fetched['status'] == 'ARCHIVED'