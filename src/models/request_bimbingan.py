"""
Model RequestBimbingan untuk permintaan bimbingan dari user ke mentor
"""
from typing import Optional, Dict, Any, List
from models.base_model import BaseModel
from utils.validator import ValidationError
from utils.helpers import get_current_timestamp

class RequestBimbingan(BaseModel):
    """
    Kelas untuk mengelola request bimbingan
    """

    # Status constants
    STATUS_PENDING = 'PENDING'
    STATUS_DITERIMA = 'DITERIMA'
    STATUS_DITOLAK = 'DITOLAK'

    def __init__(self):
        super().__init__()
        self.request_id: Optional[int] = None
        self.user_id: Optional[int] = None
        self.mentor_id: Optional[int] = None
        self.status: str = self.STATUS_PENDING
        self.created_at: Optional[str] = None
        self.updated_at: Optional[str] = None

    def get_table_name(self) -> str:
        """Return nama tabel"""
        return "request_bimbingan"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary"""
        return {
            'request_id': self.request_id,
            'user_id': self.user_id,
            'mentor_id': self.mentor_id,
            'status': self.status,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary"""
        self.request_id = data.get('request_id')
        self.user_id = data.get('user_id')
        self.mentor_id = data.get('mentor_id')
        self.status = data.get('status', self.STATUS_PENDING)
        self.created_at = data.get('created_at')
        self.updated_at = data.get('updated_at')

    # ========== Business Logic ==========

    def create_request(self) -> 'RequestBimbingan':
        """
        Membuat request bimbingan baru
        
        Returns:
            self untuk chaining
            
        Raises:
            ValidationError: jika user-id atau mentor_id tidak ada
        """
        if self.user_id is None or self.mentor_id is None:
            raise ValidationError("User ID dan Mentor ID tidak boleh kosong!")
        
        self.update_status(self.STATUS_PENDING)
        return self
    
    def update_status(self, new_status: str) -> None:
        """
        Update status request
        
        Args:
            new_status: Status baru (PENDING/DITERIMA/DITOLAK)
            
        Raises:
            ValidationError: jika status tidak valid
        """
        daftar_status_valid = [self.STATUS_PENDING, self.STATUS_DITERIMA, self.STATUS_DITOLAK]

        if new_status not in daftar_status_valid:
            raise ValidationError(f"Status tidak valid, harus salah satu di antara: {daftar_status_valid}")
        
        self.status = new_status

    def get_status(self) -> str:
        """
        Get status request saat ini
        
        Returns: 
            Status string
        """
        return self.status
    
    # ========== Database Operations ==========

    def create(self, user_id: int, mentor_id: int) -> int:
        """
        Membuat request bimbingan baru
        
        Args:
            user_id: ID user yang request
            mentor_id: ID mentor yang dituju
            
        Returns:
            ID request yang baru dibuat
        """
        # Set data
        self.user_id = user_id
        self.mentor_id = mentor_id
        self.create_request()

        # Cek apakah sudah ada request pending
        existing = self.get_pending_request(user_id, mentor_id)
        if existing:
            raise ValidationError("Sudah mengajukan bimbingan ke mentor tersebut!")
        
        # Insert ke database
        data = {
            'user_id': self.user_id,
            'mentor_id': self.mentor_id,
            'status': self.status
        }

        request_id = self.insert(data)
        self.request_id = request_id
        return request_id
    
    def get_pending_request(self, user_id: int, mentor_id: int) -> Optional[Dict[str, Any]]:
        """
        Cek apakah ada request pending
        
        Args:
            user-id: ID user
            mentor_id: ID mentor
            
        Returns:
            Request data atau None
        """
        query = """
            SELECT * FROM request_bimbingan
            WHERE user_id = ? AND mentor_id = ? AND status = ?
        """
        return self.db.execute_query(
            query, 
            (user_id, mentor_id, self.STATUS_PENDING), 
            fetch_one=True
        )
    
    def get_by_mentor(self, mentor_id: int, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Ambil semua request untuk mentor
        
        Args:
            mentor_id: ID mentor
            status: Filter by status (optional)
            
        Returns:
            List of requests
        """
        if status:
            query = """
                SELECT r.*, u.nama as user_name, u.username
                FROM request_bimbingan r
                JOIN users u ON r.user_id = u.user_id
                WHERE r.mentor_id = ? AND r.status = ?
                ORDER BY r.created_at DESC
            """
            return self.db.execute_query(query, (mentor_id, status))
        else:
            query = """
                SELECT r.*, u.nama as user_name, u.username
                FROM request_bimbingan r
                JOIN users u ON r.user_id = u.user_id
                WHERE r.mentor_id = ?
                ORDER BY r.created_at DESC
            """
            return self.db.execute_query(query, (mentor_id,))
        
    def get_by_user(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Ambil semua request dari user
        
        Args:
            user_id: ID user
            
        Returns:
            List of requests
        """
        query = """
            SELECT r.*, u.nama as mentor_name, u.username
            FROM request_bimbingan r
            JOIN users u ON r.mentor_id = u.user_id
            WHERE r.user_id = ?
            ORDER BY r.created_at DESC
        """
        return self.db.execute_query(query, (user_id,))
    
    def accept_request(self, request_id: int) -> int:
        """
        Terima request bimbingan
        
        Args:
            request_id: ID request
            
        Returns:
            Jumlah row yang terpengaruh
        """
        data = {
            'status': self.STATUS_DITERIMA,
            'updated_at': get_current_timestamp()
        }
        return self.update(request_id, data)
    
    def reject_request(self, request_id: int) -> int:
        """
        Tolak request bimbingan
        
        Args:
            request_id: ID request
            
        Returns:
            Jumlah row yang terpengaruh
        """
        
        data = {
            'status': self.STATUS_DITOLAK,
            'updated_at': get_current_timestamp()
        }
        return self.update(request_id, data)