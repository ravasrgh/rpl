"""
Model Feedback untuk umpan balik mentor ke pengguna
"""
from typing import Optional, Dict, Any, List
from models.base_model import BaseModel
from utils.validator import validator

class Feedback(BaseModel):
    """
    Kelas untuk mengelola feedback dari mentor
    """

    def __init__(self):
        super().__init__()
        self.feedback_id: Optional[int] = None
        self.mentor_id: Optional[int] = None
        self.user_id: Optional[int] = None
        self.isi_feedback: Optional[str] = None
        self.motivation: Optional[str] = None
        self.created_at: Optional[str] = None

    def get_table_name(self) -> str:
        """Return nama tabel"""
        return "feedback"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary"""
        return {
            'feedback_id': self.feedback_id,
            'mentor_id': self.mentor_id,
            'user_id': self.user_id,
            'isi_feedback': self.isi_feedback,
            'motivation': self.motivation,
            'created_at': self.created_at
        }
    
    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary"""
        self.feedback_id = data.get('feedback_id')
        self.mentor_id = data.get('mentor_id')
        self.user_id = data.get('user_id')
        self.isi_feedback = data.get('isi_feedback')
        self.motivation = data.get('motivation')
        self.created_at = data.get('created_at')

    # ========== Validasi ==========

    def is_feedback_valid(self, isi_feedback: str, motivation: str) -> bool:
        """
        Mengecek validitas feedback
        
        Args:
            isi_feedback: Isi feedback
            motivation: Pesan motivasi
            
        Returns:
            True jika valid, False jika tidak
        """
        # Cek isi feedback tidak kosong
        if isi_feedback is None or isi_feedback.strip() == "":
            return False
        
        # Cek motivation tidak kosong
        if motivation is None or motivation.strip() == "":
            return False
        
        # Cek panjang minimal isi feedback
        if len(isi_feedback.strip()) < 10:
            return False
        
        return True
    
    def validate(self) -> None:
        """Validasi data feedback sebelum disimpan"""
        # Validasi isi feedback
        validator.validate_not_empty(self.isi_feedback, "Isi feedback")
        validator.validate_string_length(
            self.isi_feedback, 
            min_length=10, 
            field_name="Isi feedback"
        )

        # Validasi motivation
        validator.validate_not_empty(self.motivation, "Motivation")

    # ========== Database Operations ==========

    def create(self, mentor_id: int, user_id: int, isi_feedback: str, motivation: str) -> int:
        """
        Membuat feedback baru
        
        Args:
            mentor_id: ID mentor
            user_id: ID user penerima fedback
            isi_feedback: Isi feedback
            motivation: Pesan motivasi
            
        Returns:
            ID feedback yang baru dibuat
        """
        # Set data
        self.mentor_id = mentor_id
        self.user_id = user_id
        self.isi_feedback = isi_feedback.strip()
        self.motivation = motivation.strip()

        # Validasi
        self.validate()

        # Insert ke database
        data = {
            'mentor_id': self.mentor_id,
            'user_id': self.user_id,
            'isi_feedback': self.isi_feedback,
            'motivation': self.motivation
        }

        feedback_id = self.insert(data)
        self.feedback_id = feedback_id
        return feedback_id
    
    def get_by_user(self, user_id: int, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Ambil feedback untuk user tertentu
        
        Args:
            user_id: ID user
            limit: Jumlah feedback maksimal
            
        Returns: 
            List of feedback
        """
        query = """
            SELECT f.*, u.nama as mentor_name
            FROM feedback f
            JOIN users u ON f.mentor_id = u.user_id
            WHERE f.user_id = ?
            ORDER BY f.created_at DESC
            LIMIT ?
        """
        return self.db.execute_query(query, (user_id, limit))
    
    def get_by_mentor(self, mentor_id: int, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Ambil semua feedback yang diberikan mentor
        
        Args:
            mentor_id: ID mentor
            limit: Jumlah feedback maksimal
            
        Returns:
            List of feedback
        """
        query = """
            SELECT f.*, u.nama as user_name
            FROM feedback f
            JOIN users u ON f.user_id = u.user_id
            WHERE f.mentor_id = ?
            ORDER BY f.created_at DESC
            LIMIT ?
        """
        return self.db.execute_query(query, (mentor_id, limit))