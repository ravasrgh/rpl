"""
Model User untuk manajemen data akun pengguna
"""
import hashlib
from typing import Optional, Dict, Any
from models.base_model import BaseModel

# Import validator jika tersedia
try:
    from ..utils.validator import validator, ValidationError
except ImportError:
    validator = None

class User(BaseModel):
    """
    Kelas untuk mengelola data akun pengguna (User & Mentor).
    """

    def __init__(self):
        super().__init__()
        self.user_id: Optional[int] = None
        self.username: Optional[str] = None
        self.password_hash: Optional[str] = None
        self.nama: Optional[str] = None
        self.role: Optional[str] = None
        self.created_at: Optional[str] = None
        
        # Atribut helper untuk password plain (tidak disimpan di DB)
        self._plain_password: Optional[str] = None

    def get_table_name(self) -> str:
        return "users"

    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary"""
        data = {
            'user_id': self.user_id,
            'username': self.username,
            'nama': self.nama,
            'role': self.role,
            'created_at': self.created_at
        }
        # Sertakan password_hash hanya jika sudah di-set
        if self.password_hash:
            data['password_hash'] = self.password_hash
        return data

    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary"""
        self.user_id = data.get('user_id')
        self.username = data.get('username')
        self.password_hash = data.get('password_hash')
        self.nama = data.get('nama')
        self.role = data.get('role')
        self.created_at = data.get('created_at')

    # ========== Validasi ==========

    def validate(self) -> None:
        """Validasi data user sebelum disimpan"""
        if validator:
            # Validasi username & nama tidak kosong
            validator.validate_not_empty(self.username, "Username")
            validator.validate_not_empty(self.nama, "Nama")
            
            # Validasi Role harus User atau Mentor
            role_valid = ['User', 'Mentor']
            validator.validate_in_list(self.role, role_valid, "Role")

    # ========== Business Logic Methods ==========

    def set_password(self, password: str) -> None:
        """Hash password menggunakan SHA-256"""
        if not password:
            raise ValueError("Password tidak boleh kosong")
        self._plain_password = password
        self.password_hash = hashlib.sha256(password.encode()).hexdigest()

    def verify_password(self, input_password: str) -> bool:
        """Verifikasi password login"""
        if not self.password_hash:
            return False
        input_hash = hashlib.sha256(input_password.encode()).hexdigest()
        return input_hash == self.password_hash

    # ========== Database Operations ==========

    def create(self, username: str, password: str, nama: str, role: str = 'User') -> int:
        """
        Register user baru dengan hashing password otomatis.
        
        Returns:
            ID user yang baru dibuat
        """
        self.username = username.strip()
        self.nama = nama.strip()
        self.role = role
        self.set_password(password)

        # Validasi sebelum insert
        self.validate()

        data = {
            'username': self.username,
            'password_hash': self.password_hash,
            'nama': self.nama,
            'role': self.role
        }

        # Menggunakan method insert dari BaseModel
        user_id = self.insert(data)
        self.user_id = user_id
        return user_id

    def get_by_username(self, username: str) -> Optional['User']:
        """
        Cari user berdasarkan username (untuk Login).
        """
        query = f"SELECT * FROM {self.get_table_name()} WHERE username = ?"
        result = self.db.execute_query(query, (username,), fetch_one=True)
        
        if result:
            user = User()
            user.from_dict(result)
            return user
        return None