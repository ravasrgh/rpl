"""
Model Aktivitas untuk pencatatan aktivitas harian
"""
from typing import Optional, Dict, Any, List
from models.base_model import BaseModel # Asumsi ini ada
from utils.validator import validator, ValidationError # Asumsi ini ada
from utils.helpers import get_current_date, parse_date # Asumsi ini ada

class Aktivitas(BaseModel):
    """
    Kelas untuk mengelola aktivitas harian pengguna
    """

    def __init__(self):
        super().__init__()
        self.aktivitas_id: Optional[int] = None
        self.user_id: Optional[int] = None
        self.jenis: Optional[str] = None
        self.durasi: Optional[int] = None
        self.tanggal: Optional[str] = None
        self.intensitas: Optional[str] = None
        self.catatan: Optional[str] = None
        # new fields (migration adds these columns)
        self.value: Optional[float] = None
        self.unit: Optional[str] = None
        self.kategori: Optional[str] = None
        self.kalori: Optional[int] = None  # <--- BARU: Tambahkan di sini
        self.created_at: Optional[str] = None

    def get_table_name(self) -> str:
        """Return nama tabel"""
        return "aktivitas"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary"""
        return {
            'aktivitas_id': self.aktivitas_id,
            'user_id': self.user_id,
            'jenis': self.jenis,
            'durasi': self.durasi,
            'value': self.value,
            'unit': self.unit,
            'kategori': self.kategori,
            'kalori': self.kalori, # <--- BARU: Tambahkan di sini
            'tanggal': self.tanggal,
            'intensitas': self.intensitas,
            'catatan': self.catatan,
            'created_at': self.created_at
        }
    
    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary"""
        self.aktivitas_id = data.get('aktivitas_id')
        self.user_id = data.get('user_id')
        self.jenis = data.get('jenis')
        self.durasi = data.get('durasi')
        self.value = data.get('value')
        self.unit = data.get('unit')
        self.kategori = data.get('kategori')
        self.kalori = data.get('kalori') # <--- BARU: Tambahkan di sini
        self.tanggal = data.get('tanggal')
        self.intensitas = data.get('intensitas')
        self.catatan = data.get('catatan')
        self.created_at = data.get('created_at')

    # ========== Validasi ==========

    def validate(self) -> None:
        """Validasi data aktivitas sebelum disimpan"""
        # Validasi jenis tidak kosong
        validator.validate_not_empty(self.jenis, "Jenis aktivitas")

        # Validasi durasi harus > 0
        if self.durasi is None or self.durasi <= 0:
            raise ValidationError("Durasi harus > 0 menit")
        
        # Validasi tanggal tidak kosong
        validator.validate_not_empty(self.tanggal, "Tanggal aktivitas")

        # Validasi format tanggal
        validator.validate_date_format(self.tanggal, "Tanggal aktivitas")

        # Validasi jenis aktivitas
        jenis_valid = ['lari', 'bersepeda', 'berenang', 'jalan', 'lainnya', 'tidur', 'minum']
        if self.jenis.lower() not in jenis_valid:
            self.jenis = 'lainnya'

        # Validasi intensitas
        if self.intensitas:
            intensitas_valid = ['Rendah', 'Sedang', 'Tinggi']
            validator.validate_in_list(self.intensitas, intensitas_valid, "Intensitas")
            
        # Validasi Kalori (hanya cek non-negatif)
        if self.kalori is not None and self.kalori < 0:
            raise ValidationError("Kalori tidak boleh negatif")

    # ========== Business Logic Methods ==========

    def set_aktivitas(self, jenis: str, durasi: int, tanggal: str) -> None:
        """Mengatur data aktivitas"""
        # Normalisasi dan trimming
        self.jenis = jenis.strip().lower()
        self.durasi = durasi
        self.tanggal = tanggal.strip()
        # set kategori based on jenis
        olahraga_types = {'lari', 'bersepeda', 'berenang', 'jalan', 'lainnya'}
        if self.jenis in olahraga_types:
            self.kategori = 'olahraga'
        else:
            self.kategori = 'non_olahraga'  # tidur, minum, etc.

        # Validasi
        self.validate()

    def get_aktivitas(self) -> Dict[str, Any]:
        """Mengembalikan data aktivitas"""
        if not self.jenis or not self.durasi or not self.tanggal:
            raise ValidationError("Data aktivitas belum lengkap!")
        
        return {
            'jenis': self.jenis,
            'durasi': self.durasi,
            'value': self.value,
            'unit': self.unit,
            'kalori': self.kalori, # <--- BARU: Tambahkan di sini
            'tanggal': self.tanggal,
            'intensitas': self.intensitas,
            'catatan': self.catatan
        }
    
    @staticmethod
    def hitung_kalori_olahraga(durasi_menit: int, intensitas: str) -> int:
        """Estimasi kalori terbakar (kkal) per menit berdasarkan intensitas (dasar)."""
        intensitas = intensitas.lower()
        
        if intensitas == "tinggi":
            rate = 10.0  
        elif intensitas == "sedang":
            rate = 7.0   
        else: # Rendah / Default
            rate = 4.0   
            
        kalori = durasi_menit * rate
        return int(kalori)
    
    # ========== Database Operations ==========

    def create(self, user_id: int, jenis: str, durasi: int, 
               tanggal: Optional[str] = None, intensitas: Optional[str] = None, 
               catatan: Optional[str] = None, kalori: Optional[int] = 0) -> int: # <--- PERBAIKAN UTAMA: Tambah 'kalori' di sini!
        """
        Membuat aktivitas baru
        
        Args:
            user_id: ID user
            jenis: Jenis aktivitas
            durasi: Durasi dalam menit
            tanggal: Tanggal aktivitas (default: hari ini)
            intensitas: Tingkat intensitas
            catatan: Catatan tambahan
            kalori: Jumlah kalori yang terbakar (BARU)
        
        Returns:
            ID aktivitas yang baru dibuat
        """ 
        # Set data ke instance
        self.user_id = user_id
        self.jenis = jenis.strip().lower()
        self.durasi = durasi
        self.tanggal = tanggal or get_current_date()
        self.intensitas = intensitas
        self.catatan = catatan
        self.kalori = kalori # <--- SET KALORI DARI ARGUMEN
        
        # Set kategori (ulang, untuk memastikan)
        olahraga_types = {'lari', 'bersepeda', 'berenang', 'jalan', 'lainnya'}
        if self.jenis in olahraga_types:
            self.kategori = 'olahraga'
        else:
            self.kategori = 'non_olahraga'
        
        # Validasi
        self.validate()

        # Insert ke database
        data = {
            'user_id': self.user_id,
            'jenis': self.jenis,
            'durasi': self.durasi,
            'value': self.value,
            'unit': self.unit,
            'kategori': self.kategori,
            'kalori': self.kalori, # <--- Masukkan kalori ke dictionary data
            'tanggal': self.tanggal,
            'intensitas': self.intensitas,
            'catatan': self.catatan
        }

        aktivitas_id = self.insert(data) # Asumsi self.insert() menangani kolom 'kalori'
        self.aktivitas_id = aktivitas_id
        return aktivitas_id
    
    def get_by_date_range(self, user_id: int, start_date: str, end_date: str) -> List[Dict[str, Any]]:
        """
        Ambil aktivitas berdasarkan rentang tanggal
        """
        query = """
            SELECT * FROM aktivitas
            WHERE user_id = ? AND tanggal BETWEEN ? AND ?
            ORDER BY tanggal DESC, created_at DESC
        """
        return self.db.execute_query(query, (user_id, start_date, end_date))
    
    def get_today_aktivitas(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Ambil aktivitas hari ini
        """
        today = get_current_date()
        query = """
            SELECT * FROM aktivitas
            WHERE user_id = ? AND tanggal = ?
            ORDER BY created_at DESC
        """
        # Perhatian: Pastikan get_current_date() menggunakan zona waktu yang sama dengan saat menyimpan data!
        return self.db.execute_query(query, (user_id, today))
    
    def get_total_durasi_by_date(self, user_id: int, tanggal: str) -> int:
        """
        Hitung total durasi aktivitas di tanggal tertentu
        """
        query = """
            SELECT COALESCE(SUM(durasi), 0) as total 
            FROM aktivitas 
            WHERE user_id = ? AND tanggal = ?
        """
        result = self.db.execute_query(query, (user_id, tanggal), fetch_one=True)
        return result['total'] if result else 0