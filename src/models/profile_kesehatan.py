"""
Model Profile Kesehatan untuk data medis dan preferensi pengguna
"""
from typing import Optional, Dict, Any
from models.base_model import BaseModel

try:
    from utils.validator import validator, ValidationError
except ImportError:
    validator = None

class ProfileKesehatan(BaseModel):
    """
    Kelas untuk mengelola profil kesehatan pengguna
    """

    def __init__(self):
        super().__init__()
        self.profile_id: Optional[int] = None
        self.user_id: Optional[int] = None
        self.usia: Optional[int] = None
        self.tinggi_badan: Optional[float] = None
        self.berat_badan: Optional[float] = None
        self.jenis_kelamin: Optional[str] = None
        self.riwayat_penyakit: Optional[str] = None
        self.alergi: Optional[str] = None
        self.preferensi_olahraga: Optional[str] = None
        self.waktu_tidur: Optional[str] = None
        self.created_at: Optional[str] = None
        self.updated_at: Optional[str] = None

    def get_table_name(self) -> str:
        return "profile_kesehatan"

    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary"""
        return {
            'profile_id': self.profile_id,
            'user_id': self.user_id,
            'usia': self.usia,
            'tinggi_badan': self.tinggi_badan,
            'berat_badan': self.berat_badan,
            'jenis_kelamin': self.jenis_kelamin,
            'riwayat_penyakit': self.riwayat_penyakit,
            'alergi': self.alergi,
            'preferensi_olahraga': self.preferensi_olahraga,
            'waktu_tidur': self.waktu_tidur,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary"""
        self.profile_id = data.get('profile_id')
        self.user_id = data.get('user_id')
        self.usia = data.get('usia')
        self.tinggi_badan = data.get('tinggi_badan')
        self.berat_badan = data.get('berat_badan')
        self.jenis_kelamin = data.get('jenis_kelamin')
        self.riwayat_penyakit = data.get('riwayat_penyakit')
        self.alergi = data.get('alergi')
        self.preferensi_olahraga = data.get('preferensi_olahraga')
        self.waktu_tidur = data.get('waktu_tidur')
        self.created_at = data.get('created_at')
        self.updated_at = data.get('updated_at')

    # ========== Validasi ==========

    def validate(self) -> None:
        """Validasi data profil"""
        if validator:
            if self.usia is not None:
                validator.validate_positive_integer(self.usia, "Usia")
            if self.tinggi_badan is not None:
                validator.validate_positive_number(self.tinggi_badan, "Tinggi Badan")
            if self.berat_badan is not None:
                validator.validate_positive_number(self.berat_badan, "Berat Badan")
            if self.jenis_kelamin:
                validator.validate_in_list(self.jenis_kelamin, ['L', 'P'], "Jenis Kelamin")

    # ========== Business Logic ==========

    def get_summary(self) -> str:
        """Ringkasan profil string untuk tampilan dashboard/list"""
        return (f"Usia: {self.usia} th | TB: {self.tinggi_badan} cm | "
                f"BB: {self.berat_badan} kg | JK: {self.jenis_kelamin}")

    def save_or_update(self) -> int:
        """
        Helper Logic: Cek apakah user sudah punya profil.
        Jika sudah -> Update.
        Jika belum -> Insert.
        Returns: ID Profile
        """
        # Cek eksistensi profil berdasarkan user_id
        query = "SELECT * FROM profile_kesehatan WHERE user_id = ?"
        existing = self.db.execute_query(query, (self.user_id,), fetch_one=True)
        
        # Siapkan data untuk disimpan (buang kolom sistem agar tidak tertimpa)
        data = self.to_dict()
        keys_to_remove = ['profile_id', 'created_at', 'updated_at']
        for key in keys_to_remove:
            if key in data:
                del data[key]

        if existing:
            # Mode Update
            profile_id = existing['profile_id']
            self.update(profile_id, data)
            return profile_id
        else:
            # Mode Insert
            return self.insert(data)

    def find_by_id(self, id_value: int) -> Optional[Dict[str, Any]]:
        query = f"SELECT * FROM {self.get_table_name()} WHERE profile_id = ?"
        return self.db.execute_query(query, (id_value,), fetch_one=True)

    def update(self, id_value: int, data: Dict[str, Any]) -> int:
        set_clause = ', '.join([f"{key} = ?" for key in data.keys()])
        values = list(data.values()) + [id_value]
        # Tambahkan updated_at = CURRENT_TIMESTAMP secara manual di query
        query = f"UPDATE {self.get_table_name()} SET {set_clause}, updated_at = CURRENT_TIMESTAMP WHERE profile_id = ?"
        return self.db.execute_update(query, tuple(values))

    def delete(self, id_value: int) -> int:
        query = f"DELETE FROM {self.get_table_name()} WHERE profile_id = ?"
        return self.db.execute_update(query, (id_value,))