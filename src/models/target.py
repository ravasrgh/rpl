"""
Model Target untuk manajemen target kesehatan harian
"""
from typing import Optional, Dict, Any, List
from .base_model import BaseModel
from ..utils.validator import validator, ValidationError
from ..utils.helpers import get_current_timestamp

class Target(BaseModel):
    """
    Kelas untuk mengelola target kesehatan harian pengguna.
    """

    def __init__(self):
        super().__init__()
        self.target_id: Optional[int] = None
        self.user_id: Optional[int] = None
        self.jenis_target: Optional[str] = None
        self.nilai: Optional[float] = None
        self.dibuat_oleh: Optional[str] = None
        self.created_at: Optional[str] = None
        self.updated_at: Optional[str] = None
    
    def get_table_name(self) -> str:
        """Return nama tabel."""
        return "targets"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary."""
        return{
            'target_id': self.target_id,
            'user_id': self.user_id,
            'jenis_target': self.jenis_target,
            'nilai': self.nilai,
            'dibuat_oleh': self.dibuat_oleh,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    def from_dict(self, data: Dict[str, Any]):
        """Populate object dati dictionary."""
        self.target_id = data.get('target_id')
        self.user_id = data.get('user_id')
        self.jenis_target = data.get('jenis_target')
        self.nilai = data.get('nilai')
        self.dibuat_oleh = data.get('dibuat_oleh')
        self.created_at = data.get('created_at')
        self.updated_at = data.get('jenis_target')

    # ========== Validasi ==========

    def validate(self) -> None:
        """Validasi data target sebelum disimpan."""
        # Validasi jenis target tidak kosong
        validator.validate_not_empty(self.jenis_target, "Jenis target")

        # Validasi nilai target tidak kosong
        if self.nilai is None:
            raise ValidationError("Nilai target wajib diisi.")
        
        # Validasi nilai tidak boleh negatif
        validator.validate_non_negative_number(self.nilai, "Nilai target")

        # Validasi jenis target harus dari daftar yang valid
        jenis_valid = ['langkah', 'kalori', 'durasi_olahraga', 'berat_badan', 'jarak', 'waktu_tidur']
        validator.validate_date_list(self.jenis_target, jenis_valid, "Jenis target")

    # ========== Business Logic Methods ==========

    def set_nilai(self, nilai: float) -> None:
        """Mengubah nilai target."""
        validator.validate_non_negative_number(nilai, "Nilai target")
        self.nilai = nilai

    def get_nilai(self) -> Optional[float]:
        """Mengembalikan nilai target."""
        return self.nilai
    
    def get_pembuat(self) -> Optional[str]:
        """Mengembalikan informasi pembuat target."""
        return self.dibuat_oleh
    
    # ========== Database Operations ==========
    
    def create(self, user_id: int, jenis_target: str, nilai: float, dibuat_oleh: str = 'User') -> int:
        """
        Membuat target baru.
        
        Args:
            user_id: ID user
            jenis_target: Jenis target (langkah, kalori, dll)
            nilai: Nilai target
            dibuat_oleh: 'User' atau 'Mentor'
            
        Returns:
            ID target yang baru dibuat
        """
        # Set data
        self.user_id = user_id
        self.jenis_target = jenis_target.lower().strip()
        self.nilai = nilai
        self.dibuat_oleh = dibuat_oleh

        # Validasi
        self.validate

        # Insert ke database
        data = {
            'user_id': self.user_id,
            'jenis_target': self.jenis_target,
            'nilai': self.nilai,
            'dibuat_oleh': self.dibuat_oleh
        }

        target_id = self.insert(data)
        self.target_id = target_id
        return target_id
    
    def update_target(self, target_id: int, nilai: float) -> int:
        """Update nilai target.
        
        Args:
            target_id: ID target yang akan diupdate
            nilai: Nilai target baru
            
        Returns:
            Jumlah row yang terpengaruh
        """
        validator.validate_non_negative_number(nilai, "Nilai target")

        data = {
            'nilai': nilai,
            'dibuat_oleh': get_current_timestamp()
        }

        return self.update(target_id, data)
    
    def get_by_user_and_jenis(self, user_id: int, jenis_target: str) -> Optional[Dict[str, Any]]:
        """
        Ambil target berdasarkan user_id dan jenis_target.
        
        Args:
            user_id: ID user
            jenis_target: Jenis target
            
        Returns:
            Dictionary berisi data target atau None
        """
        query = """
            SELECT * FROM targets
            WHERE user_id = ? AND jenis_target = ?
            ORDER BY created_at DESC
            LIMIT 1
        """
        return self.db.execute_query(query, (user_id, jenis_target), fetch_one=True)
    
    def get_all_by_user(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Ambil semua target user
        
        Args:
            user_id: ID user
            
        Returns:
            List of dictionaries berisi data target
        """
        return self.find_by_user_id(user_id)