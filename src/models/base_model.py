"""
Base Model untuk semua domain models
Menyediakan fungsi-fungsi dasat CRUD
"""
from abc import ABC, abstractmethod
from typing import Optional, List, Dict, Any
from ..database import db_manager

class BaseModel(ABC):
    """
    Abstract base class untuk semua models.
    Menyediakan template method pattern untuk CRUD operations.
    """

    def __init__(self):
        self.db = db_manager

    @abstractmethod
    def get_table_name(self) -> str:
        """Return nama tabel di database."""
        pass

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Convert object ke dictionary."""
        pass

    @abstractmethod
    def from_dict(self, data: Dict[str, Any]):
        """Populate object dari dictionary."""
        pass

    def find_by_id(self, id_value: int) -> Optional[Dict[str, Any]]:
        """
        Cari record berdasarkan ID.
        
        Args:
            id_value: nilai ID yang dicari
            
        Returns:
            Dictionary berisi data atau None jika tidak ditemukan
        """
        table_name = self.get_table_name()
        id_column = f"{table_name[:-1]}_id"

        query = f"SELECT * FROM {table_name} WHERE {id_column} = ?"
        return self.db.execute_query(query, (id_value,), fetch_one=True)
    
    def find_all(self) -> List[Dict[str, Any]]:
        """
        Ambil semua records.
        
        Returns:
            List of dictionaries
        """
        query = f"SELECT * FROM {self.get_table_name()}"
        return self.db.execute_query(query)
    
    def find_by_user_id(self, user_id: int) -> List[Dict[str, Any]]:
        """
        Cari records berdasarkan user_id.
        
        Args:
            user_id: ID user
            
        Returns:
            List of dictionaries
        """
        query = f"SELECT * FROM {self.get_table_name()} WHERE user_id = ?"
        return self.db.execute_query(query, (user_id,))
    
    def insert(self, data: Dict[str, Any]) -> int:
        """
        Insert record baru.
        
        Args:
            data: Dictionary berisi data yang akan diinsert
            
        Returns:
            ID dari record yang baru dibuat
        """
        table_name = self.get_table_name()
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['?' for _ in data])

        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        return self.db.execute_insert(query, tuple(data.values()))
    
    def update(self, id_value: int, data: Dict[str, Any]) -> int:
        """
        Update record berdasarkan ID.
        
        Args:
            id_value: ID record yang akan diupdate
            data: Dictionary berisi data yang akan diupdate
            
        Returns:
            Jumlah row yang terpengaruh
        """
        table_name = self.get_table_name()
        id_column = f"{table_name[:-1]}_id"

        set_clause = ', '.join([f"{key} = ?" for key in data.keys()])
        values = list(data.values()) + [id_value]

        query = f"UPDATE {table_name} SET {set_clause} WHERE {id_column} = ?"
        return self.db.execute_update(query, tuple(values))
    
    def delete(self, id_value: int) -> int:
        """
        Delete record berdasarkan ID.
        
        Args:
            id_value: ID yang akan dihapus
            
        Returns:
            Jumlah row yang terhapus
        """
        table_name = self.get_table_name()
        id_column = f"{table_name[:-1]}_id"

        query = f"DELETE FROM {table_name} WHERE {id_column} = ?"
        return self.db.execute_update(query, (id_value,))