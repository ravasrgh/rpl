"""
Model ProgressData untuk tracking progress kesehatan harian
"""
from typing import Optional, Dict, Any, List
from models.base_model import BaseModel
from utils.validator import validator

class ProgressData(BaseModel):
    """
    Kelas untuk mengelola data progress kesehatan harian
    """

    def __init__(self):
        super().__init__()
        self.progress_id: Optional[int] = None
        self.user_id: Optional[int] = None
        self.tanggal: Optional[str] = None
        self.durasi: Optional[int] = None
        self.kalori: Optional[float] = None
        self.catatan: Optional[str] = None
        self.created_at: Optional[str] = None

    def get_table_name(self) -> str:
        """Return nama tabel"""
        return "progress_data"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary"""
        return {
            'progress_id': self.progress_id,
            'user_id': self.user_id,
            'tanggal': self.tanggal,
            'durasi': self.durasi,
            'kalori': self.kalori,
            'catatan': self.catatan,
            'created_at': self.created_at
        }
    
    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary"""
        self.progress_id = data.get('progress_id')
        self.user_id = data.get('user_id')
        self.tanggal = data.get('tanggal')
        self.durasi = data.get('durasi')
        self.kalori = data.get('kalori')
        self.catatan = data.get('catatan')
        self.created_at = data.get('created_at')

    # ========== Validasi ==========

    def is_data_lengkap(self) -> bool:
        """
        Mengecek apakah data progress lengkap
        
        Returns:
            True jika lengkap, False jika tidak
        """
        if self.tanggal is None or self.durasi is None or self.kalori is None:
            return False
        return True
    
    def validate(self) -> None:
        """Validasi data progress sebelum disimpan"""
        # Validasi tanggal tidak kosong
        validator.validate_not_empty(self.tanggal, "Tanggal")

        # Validasi format tanggal
        validator.validate_date_format(self.tanggal, "Tanggal")

        # Validasi durasi (boleh None atau >= 0)
        if self.durasi is not None:
            validator.validate_non_negative_number(self.durasi, "Durasi")

        # Validasi kalori
        if self.durasi is not None:
            validator.validate_non_negative_number(self.kalori, "Kalori")

    # ========== Database Operations ==========

    def create(self, user_id: int, tanggal: Optional[str] =  None,
                durasi: Optional[int] = None, kalori: Optional[float] = None,
                catatan: Optional[str] = None) -> int:
        """
        Membuat progress data baru
            
        Args:   
            user_id: ID user
            tanggal: Tanggal progress (default: hari ini)
            durasi: Total durasi aktivitas (menit)
            kalori: Total kalori terbakar
            catatan: Catatan tambahan
            
        Returns:
            ID progress yang baru dibuat
        """
        # Set data
        self.user_id = user_id
        self.tanggal = tanggal
        self.durasi = durasi
        self.kalori = kalori
        self.catatan = catatan

        # Validasi
        self.validate() 

        data = {
            'user_id': self.user_id,
            'tanggal': self.tanggal,
            'durasi': self.durasi,
            'kalori': self.kalori,
            'catatan': self.catatan
        }
            
        progress_id = self.insert(data)
        self.progress_id = progress_id
        return progress_id
    
    def get_by_date_range(self, user_id: int, start_date: str, end_date: str) -> List[Dict[str, Any]]:
        """
        Ambil progress berdasarkan rentang tanggal
        
        Args:
            user_id: ID user
            start_date: Tanggal mulai (YYYY-MM-DD)
            end_date: Tanggal akhir (YYYY-MM-DD)
            
        Returns:
            List of dictionaries berisi data progress
        """
        query = """
            SELECT * FROM progress_data 
            WHERE user_id = ? AND tanggal BETWEEN ? AND ?
            ORDER BY tanggal DESC
        """
        return self.db.execute_query(query, (user_id, start_date, end_date))
    
    def get_summary_by_user(self, user_id: int, limit: int = 30) -> List[Dict[str, Any]]:
        """
        Ambil summary progress user (default 30 hari terakhir)
        
        Args:
            user_id: ID user
            limit: Jumlah hari terakhir
            
        Returns:
            List of progress summary
        """
        query = """
            SELECT tanggal, durasi, kalori, catatan
            FROM progress_data
            WHERE user_id = ?
            ORDER BY tanggal DESC
            LIMIT ?
        """
        return self.db.execute_query(query, (user_id, limit))
    
    def update_progress(self, progress_id: int, durasi: Optional[int] = None,
                       kalori: Optional[float] = None, 
                       catatan: Optional[str] = None) -> int:
        """
        Update progress data
        
        Args: 
            progress_id: ID progress
            durasi: Durasi baru
            kalori: Kalori baru
            catatan: Catatan baru
            
        Returns:
            Jumlah row yang terpengaruh
        """
        data = {}

        if durasi is not None:
            validator.validate_non_negative_number(durasi, "Durasi")
            data['durasi'] = durasi

        if kalori is not None:
            validator.validate_non_negative_number(kalori, "Kalori")
            data['kalori'] = kalori

        if catatan is not None:
            data['catatan'] = catatan

        if not data:
            return 0
        
        return self.update(progress_id, data)