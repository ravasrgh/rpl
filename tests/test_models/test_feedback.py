"""
Test suite untuk model Feedback
Menguji operasi CRUD dan business logic
"""
import pytest
import sys
import os

# Setup path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.models.feedback import Feedback
from src.utils.validator import ValidationError


class TestFeedback:
    """Test case untuk Feedback model"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup sebelum setiap test"""
        self.feedback = Feedback()
        yield
    
    # ========== Test is_feedback_valid ==========
    
    def test_is_feedback_valid_all_correct(self):
        """Test is_feedback_valid dengan data valid"""
        result = self.feedback.is_feedback_valid(
            "Great progress! Keep it up with your exercise routine.",
            "You're doing amazing!"
        )
        
        assert result == True
    
    def test_is_feedback_valid_empty_isi_feedback(self):
        """Test is_feedback_valid dengan isi feedback kosong"""
        result = self.feedback.is_feedback_valid("", "Keep going!")
        
        assert result == False
    
    def test_is_feedback_valid_none_isi_feedback(self):
        """Test is_feedback_valid dengan isi feedback None"""
        result = self.feedback.is_feedback_valid(None, "Keep going!")
        
        assert result == False
    
    def test_is_feedback_valid_whitespace_only_isi_feedback(self):
        """Test is_feedback_valid dengan isi feedback hanya whitespace"""
        result = self.feedback.is_feedback_valid("   ", "Keep going!")
        
        assert result == False
    
    def test_is_feedback_valid_empty_motivation(self):
        """Test is_feedback_valid dengan motivation kosong"""
        result = self.feedback.is_feedback_valid("Good job!", "")
        
        assert result == False
    
    def test_is_feedback_valid_none_motivation(self):
        """Test is_feedback_valid dengan motivation None"""
        result = self.feedback.is_feedback_valid("Good job!", None)
        
        assert result == False
    
    def test_is_feedback_valid_too_short_isi_feedback(self):
        """Test is_feedback_valid dengan isi feedback kurang dari 10 karakter"""
        result = self.feedback.is_feedback_valid("Good!", "Keep going!")
        
        assert result == False
    
    def test_is_feedback_valid_exactly_10_chars(self):
        """Test is_feedback_valid dengan isi feedback tepat 10 karakter"""
        result = self.feedback.is_feedback_valid("Good work!", "Nice!")
        
        assert result == True
    
    def test_is_feedback_valid_both_empty(self):
        """Test is_feedback_valid dengan kedua parameter kosong"""
        result = self.feedback.is_feedback_valid("", "")
        
        assert result == False
    
    # ========== Test Validasi ==========
    
    def test_validate_isi_feedback_kosong_should_fail(self):
        """Test validasi dengan isi feedback kosong"""
        self.feedback.isi_feedback = ''
        self.feedback.motivation = 'Keep going!'
        
        with pytest.raises(ValidationError, match="Isi feedback tidak boleh kosong"):
            self.feedback.validate()
    
    def test_validate_isi_feedback_too_short_should_fail(self):
        """Test validasi dengan isi feedback terlalu pendek"""
        self.feedback.isi_feedback = 'Good'  # kurang dari 10 karakter
        self.feedback.motivation = 'Keep going!'
        
        with pytest.raises(ValidationError, match="minimal 10 karakter"):
            self.feedback.validate()
    
    def test_validate_motivation_kosong_should_fail(self):
        """Test validasi dengan motivation kosong"""
        self.feedback.isi_feedback = 'Great progress today!'
        self.feedback.motivation = ''
        
        with pytest.raises(ValidationError, match="Motivation tidak boleh kosong"):
            self.feedback.validate()
    
    def test_validate_all_valid(self):
        """Test validasi dengan semua data valid"""
        self.feedback.isi_feedback = 'Excellent work on your fitness goals!'
        self.feedback.motivation = 'Keep pushing forward!'
        
        try:
            self.feedback.validate()
            assert True
        except ValidationError:
            pytest.fail("Validation should pass for valid data")
    
    # ========== Test to_dict & from_dict ==========
    
    def test_to_dict(self):
        """Test konversi object ke dictionary"""
        self.feedback.feedback_id = 1
        self.feedback.mentor_id = 10
        self.feedback.user_id = 100
        self.feedback.isi_feedback = 'Great progress!'
        self.feedback.motivation = 'Keep it up!'
        
        data = self.feedback.to_dict()
        
        assert data['feedback_id'] == 1
        assert data['mentor_id'] == 10
        assert data['user_id'] == 100
        assert data['isi_feedback'] == 'Great progress!'
        assert data['motivation'] == 'Keep it up!'
    
    def test_from_dict(self):
        """Test populate object dari dictionary"""
        data = {
            'feedback_id': 1,
            'mentor_id': 10,
            'user_id': 100,
            'isi_feedback': 'Excellent work!',
            'motivation': 'Stay motivated!'
        }
        
        self.feedback.from_dict(data)
        
        assert self.feedback.feedback_id == 1
        assert self.feedback.mentor_id == 10
        assert self.feedback.user_id == 100
        assert self.feedback.isi_feedback == 'Excellent work!'
        assert self.feedback.motivation == 'Stay motivated!'


# ========== Integration Tests (dengan Database) ==========

class TestFeedbackDatabase:
    """
    Test integrasi dengan database
    CATATAN: Jalankan hanya jika database sudah di-setup
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup database connection"""
        self.feedback = Feedback()
        yield
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_create_feedback(self):
        """Test create feedback di database"""
        feedback_id = self.feedback.create(
            mentor_id=10,
            user_id=100,
            isi_feedback='Great progress on your fitness journey!',
            motivation='Keep up the excellent work!'
        )
        
        assert feedback_id > 0
        assert self.feedback.feedback_id == feedback_id
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_by_user(self):
        """Test get feedback by user"""
        # Create test feedback
        self.feedback.create(
            mentor_id=10,
            user_id=100,
            isi_feedback='Good job today!',
            motivation='Stay strong!'
        )
        
        # Query
        results = self.feedback.get_by_user(100, limit=10)
        
        assert len(results) > 0
    
    @pytest.mark.skip(reason="Requires database setup")
    def test_get_by_mentor(self):
        """Test get feedback by mentor"""
        results = self.feedback.get_by_mentor(10, limit=20)
        
        assert isinstance(results, list)