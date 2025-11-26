"""
Model Notifikasi untuk manajemen pesan pemberitahuan pengguna
"""
from typing import Optional, Dict, Any, List
from .base_model import BaseModel

try:
    from ..utils.validator import validator, ValidationError
except ImportError:
    validator = None
    class ValidationError(Exception): pass

class Notifikasi(BaseModel):
    """
    Kelas untuk mengelola data notifikasi pengguna.
    Sesuai dengan DPPL Section 5.27.
    """
    
    # Status Constants
    STATUS_UNREAD = 'UNREAD'
    STATUS_READ = 'READ'
    STATUS_ARCHIVED = 'ARCHIVED'
    
    VALID_STATUSES = [STATUS_UNREAD, STATUS_READ, STATUS_ARCHIVED]

    def __init__(self):
        super().__init__()
        self.notif_id: Optional[int] = None
        self.user_id: Optional[int] = None
        self.pesan: Optional[str] = None
        self.waktu: Optional[str] = None
        self.status: Optional[str] = self.STATUS_UNREAD

    def get_table_name(self) -> str:
        """Mengembalikan nama tabel database."""
        return "notifikasi"

    def to_dict(self) -> Dict[str, Any]:
        """Konversi objek ke dictionary untuk operasi database."""
        data = {
            'notif_id': self.notif_id,
            'user_id': self.user_id,
            'pesan': self.pesan,
            'waktu': self.waktu,
            'status': self.status
        }
        return {k: v for k, v in data.items() if v is not None}

    def from_dict(self, data: Dict[str, Any]):
        """Mengisi atribut objek dari dictionary database."""
        self.notif_id = data.get('notif_id')
        self.user_id = data.get('user_id')
        self.pesan = data.get('pesan')
        self.waktu = data.get('waktu')
        self.status = data.get('status')

    # ========== Validasi ==========

    def validate(self) -> None:
        """
        Memvalidasi data notifikasi sebelum disimpan.
        Raises:
            ValidationError: Jika data tidak valid.
        """
        if validator:
            if self.user_id is not None:
                validator.validate_positive_integer(self.user_id, "User ID")
            
            validator.validate_not_empty(self.pesan, "Pesan Notifikasi")
            validator.validate_in_list(self.status, self.VALID_STATUSES, "Status Notifikasi")
        elif not self.pesan or self.status not in self.VALID_STATUSES:
             raise ValidationError("Validasi Notifikasi gagal: Pesan kosong atau Status tidak valid.")

    # ========== Business Logic & Database Operations ==========

    def create(self, user_id: int, pesan: str) -> int:
        """
        Membuat notifikasi baru dengan status default UNREAD.
        
        Args:
            user_id: ID pengguna penerima.
            pesan: Isi pesan notifikasi.
            
        Returns:
            ID notifikasi yang baru dibuat.
        """
        self.user_id = user_id
        self.pesan = pesan.strip()
        self.status = self.STATUS_UNREAD
        
        self.validate()
        
        notif_id = self.insert(self.to_dict())
        self.notif_id = notif_id
        return notif_id

    def update_status(self, notif_id: int, new_status: str) -> bool:
        """
        Memperbarui status notifikasi (Algo-27a).
        
        Args:
            notif_id: ID notifikasi yang akan diupdate.
            new_status: Status baru (UNREAD/READ/ARCHIVED).
            
        Returns:
            True jika berhasil, False jika gagal.
        """
        if new_status not in self.VALID_STATUSES:
            raise ValidationError(f"Status tidak valid: {new_status}")

        rows = self.update(notif_id, {'status': new_status})
        if rows > 0:
            if self.notif_id == notif_id:
                self.status = new_status
            return True
        return False

    def get_pesan(self) -> Optional[str]:
        """
        Mengambil isi pesan notifikasi saat ini (Algo-27b).
        
        Returns:
            Isi pesan string atau None.
        """
        return self.pesan

    def mark_as_read(self, notif_id: Optional[int] = None) -> bool:
        """
        Menandai satu notifikasi sebagai sudah dibaca (READ).
        """
        target_id = notif_id if notif_id else self.notif_id
        return self.update_status(target_id, self.STATUS_READ)

    def mark_all_as_read(self, user_id: int) -> int:
        """
        Menandai SEMUA notifikasi UNREAD milik user sebagai READ.
        
        Returns:
            Jumlah notifikasi yang berhasil diupdate.
        """
        query = f"UPDATE {self.get_table_name()} SET status = ? WHERE user_id = ? AND status = ?"
        return self.db.execute_update(query, (self.STATUS_READ, user_id, self.STATUS_UNREAD))

    def archive(self, notif_id: Optional[int] = None) -> bool:
        """
        Mengarsipkan notifikasi (ubah status ke ARCHIVED).
        """
        target_id = notif_id if notif_id else self.notif_id
        return self.update_status(target_id, self.STATUS_ARCHIVED)

    def get_by_user(self, user_id: int, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Mengambil daftar notifikasi milik user tertentu.
        
        Args:
            user_id: ID user pemilik notifikasi.
            status: (Opsional) Filter berdasarkan status tertentu.
            
        Returns:
            List of dictionaries berisi data notifikasi.
        """
        if status:
            if status not in self.VALID_STATUSES:
                 raise ValidationError(f"Status filter tidak valid: {status}")
            query = f"""
                SELECT * FROM {self.get_table_name()} 
                WHERE user_id = ? AND status = ? 
                ORDER BY waktu DESC
            """
            return self.db.execute_query(query, (user_id, status))
        else:
            # Mengambil semua yang belum diarsipkan (opsional, atau ambil semua)
            # Default behavior: ambil semua kecuali archived jika tidak diminta spesifik? 
            # Sesuai requirement: "Get notifikasi by user (with optional status filter)"
            # Kita ambil semua untuk general query.
            query = f"""
                SELECT * FROM {self.get_table_name()} 
                WHERE user_id = ? 
                ORDER BY waktu DESC
            """
            return self.db.execute_query(query, (user_id,))

    def get_unread_count(self, user_id: int) -> int:
        """
        Menghitung jumlah notifikasi yang belum dibaca (UNREAD).
        """
        query = f"SELECT COUNT(*) as total FROM {self.get_table_name()} WHERE user_id = ? AND status = ?"
        result = self.db.execute_query(query, (user_id, self.STATUS_UNREAD), fetch_one=True)
        return result['total'] if result else 0

    # ========== Override BaseModel Methods (ID Correction) ==========

    def find_by_id(self, id_value: int) -> Optional[Dict[str, Any]]:
        query = f"SELECT * FROM {self.get_table_name()} WHERE notif_id = ?"
        return self.db.execute_query(query, (id_value,), fetch_one=True)

    def update(self, id_value: int, data: Dict[str, Any]) -> int:
        set_clause = ', '.join([f"{key} = ?" for key in data.keys()])
        values = list(data.values()) + [id_value]
        query = f"UPDATE {self.get_table_name()} SET {set_clause} WHERE notif_id = ?"
        return self.db.execute_update(query, tuple(values))

    def delete(self, id_value: int) -> int:
        query = f"DELETE FROM {self.get_table_name()} WHERE notif_id = ?"
        return self.db.execute_update(query, (id_value,))