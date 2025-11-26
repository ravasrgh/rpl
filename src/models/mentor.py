"""
Model Mentor untuk manajemen data spesifik mentor
"""
from typing import Optional, Dict, Any, List
from models.base_model import BaseModel
from models.user import User

try:
    from ..utils.validator import validator, ValidationError
except ImportError:
    validator = None

class Mentor(BaseModel):
    """
    Kelas untuk mengelola data mentor.
    Mentor memiliki relasi 1-to-1 dengan User (mentor_id == user_id).
    """

    def __init__(self):
        super().__init__()
        self.mentor_id: Optional[int] = None # Foreign Key ke users.user_id
        self.spesialisasi: Optional[str] = None
        self.status: Optional[str] = 'Tersedia'
        
        # Helper untuk menyimpan data user terkait (nama, username, dll)
        self.user_data: Optional[User] = None

    def get_table_name(self) -> str:
        return "mentors"

    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary"""
        return {
            'mentor_id': self.mentor_id,
            'spesialisasi': self.spesialisasi,
            'status': self.status
        }

    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary"""
        self.mentor_id = data.get('mentor_id')
        self.spesialisasi = data.get('spesialisasi')
        self.status = data.get('status')

    # ========== Validasi ==========

    def validate(self) -> None:
        """Validasi data mentor"""
        if validator:
            validator.validate_not_empty(self.spesialisasi, "Spesialisasi")
            validator.validate_in_list(self.status, ['Tersedia', 'Penuh'], "Status Mentor")

    # ========== Database Operations ==========

    def create_mentor(self, user_obj: User, spesialisasi: str) -> int:
        """
        Mendaftarkan mentor baru (Chain registration).
        Proses:
        1. Register data dasar ke tabel Users (via object User)
        2. Insert data spesifik ke tabel Mentors
        """
        #  Pastikan Role User adalah Mentor
        if user_obj.role != 'Mentor':
            user_obj.role = 'Mentor'
        
        # Jika user belum disimpan (user_id masih None), simpan dulu ke tabel users
        if not user_obj.user_id:
            # Kita perlu akses password mentah untuk hashing di create()
            if hasattr(user_obj, '_plain_password') and user_obj._plain_password:
                user_id = user_obj.create(
                    username=user_obj.username,
                    password=user_obj._plain_password,
                    nama=user_obj.nama,
                    role='Mentor'
                )
            else:
                # Fallback jika password hash sudah diset manual
                data_user = user_obj.to_dict()
                user_id = user_obj.insert(data_user)
                
            user_obj.user_id = user_id
        else:
            user_id = user_obj.user_id

        # Simpan data ke tabel Mentors
        self.mentor_id = user_id
        self.spesialisasi = spesialisasi
        self.status = 'Tersedia'
        
        self.validate()
        self.insert(self.to_dict())
        
        return user_id

    def get_all_with_details(self) -> List[Dict[str, Any]]:
        """
        Mengambil semua mentor beserta detail nama dari tabel users.
        Melakukan JOIN query.
        """
        query = """
            SELECT m.*, u.nama, u.username 
            FROM mentors m
            JOIN users u ON m.mentor_id = u.user_id
            ORDER BY u.nama ASC
        """
        return self.db.execute_query(query)

    def filter_by_spesialisasi(self, keyword: str) -> List[Dict[str, Any]]:
        """Cari mentor berdasarkan kata kunci spesialisasi"""
        query = """
            SELECT m.*, u.nama 
            FROM mentors m
            JOIN users u ON m.mentor_id = u.user_id
            WHERE m.spesialisasi LIKE ?
            ORDER BY u.nama ASC
        """
        return self.db.execute_query(query, (f"%{keyword}%",))