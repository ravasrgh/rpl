"""
Database Manager untuk Healthy Buddy
Mengelola koneksi dan operasi databse SQLite
"""
import sqlite3
import os
from typing import List, Dict, Any, Optional
from config import settings


class DatabaseManager:
    """Singleton class untuk manajemen database"""

    _instance = None
    _connection = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Inisialisasi database manager"""
        if self._connection is None:
            self._init_database()
    
    def _init_database(self):
        """Inisialisasi database dan buat tabel jika belum ada"""
        os.makedirs(settings.DATA_DIR, exist_ok=True)

        # Connect ke database
        self._connection = sqlite3.connect(
            settings.DATABASE_PATH,
            check_same_thread=False
        )
        self._connection.row_factory = sqlite3.Row

        # Jalankan schema SQL
        schema_path = os.path.join(
            os.path.dirname(__file__),
            'schema.sql'
        )

        with open(schema_path, 'r', encoding='utf-8') as f:
            schema_sql = f.read()
            self._connection.executescript(schema_sql)

        # ====== Migrations: add new columns to aktivitas if missing ======
        try:
            cur = self._connection.cursor()
            cur.execute("PRAGMA table_info(aktivitas)")
            cols = [r[1] for r in cur.fetchall()]
            # add 'value' column to store numeric value for non-exercise activities (e.g., ml)
            if 'value' not in cols:
                try:
                    cur.execute("ALTER TABLE aktivitas ADD COLUMN value REAL")
                except Exception:
                    pass
            # add 'unit' column to store unit string (e.g., 'ml', 'jam', 'menit')
            if 'unit' not in cols:
                try:
                    cur.execute("ALTER TABLE aktivitas ADD COLUMN unit TEXT")
                except Exception:
                    pass
            # add 'kategori' column to mark 'olahraga' vs 'non_olahraga'
            if 'kategori' not in cols:
                try:
                    cur.execute("ALTER TABLE aktivitas ADD COLUMN kategori TEXT")
                except Exception:
                    pass
            self._connection.commit()
        except Exception:
            # keep init resilient
            pass
        self._connection.commit()
        print(f"Database initialized at: {settings.DATABASE_PATH}")

    def get_connection(self) -> sqlite3.Connection:
        """Dapatkan koneksi database"""
        if self._connection is None:
            self._init_database()
        return self._connection
    
    def execute_query(
            self,
            query: str,
            params: tuple = (),
            fetch_one: bool = False
    ) -> Optional[Any]:
        """
        Eksekusi query SELECT
        
        Args:
            query: SQL query string
            params: Parameter untuk query
            fetch_one: Jika True, return satu row saja
            
        Returns:
            List of dict untuk multiple rows, atau dict untuk single row
        """
        cursor = self._connection.cursor()
        cursor.execute(query, params)

        if fetch_one:
            row = cursor.fetchone()
            return dict(row) if row else None
        else:
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        
    def execute_update(self, query: str, params: tuple = ()) -> int:
        """
        Eksekusi query INSERT, UPDATE, DELETE
        
        Args:
            query: SQL query string
            params: Parameter untuk query
            
        Returns:
            Number of affected rows
        """
        cursor = self._connection.cursor()
        cursor.execute(query, params)
        self._connection.commit()
        return cursor.rowcount
    
    def execute_insert(self, query: str, params: tuple = ()) -> int:
        """
        Eksekusi query INSERT dan return ID yang baru dibuat
        
        Args:
            query: SQL INSERT query
            params: Parameter untuk query
            
        Returns:
            Last inserted row ID
        """
        cursor = self._connection.cursor()
        cursor.execute(query, params)
        self._connection.commit()
        return cursor.lastrowid
    
    def close(self):
        """Tutup koneksi database"""
        if self._connection:
            self._connection.close()
            self._connection = None
            print("Database connection closed")


# Singleton instance
db_manager = DatabaseManager()
