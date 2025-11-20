"""
Validator utility untuk validasi input
"""
from typing import Any, List, Optional
import re

class ValidationError(Exception):
    """Custom exception untuk validation error."""
    pass

class Validator:
    """Class untuk validasi berbagai jenis input."""

    @staticmethod
    def validate_not_empty(value: Any, field_name: str) -> None:
        """
        Validasi bahwa value tidak kosong.
        
        Args:
            value: Nilai yang akan divalidasi
            field_name: nama field untuk error message
            
        Raises:
            ValidationError: jika value kosong
        """
        if value is None or (isinstance(value, str) and value.strip() == ""):
            raise ValidationError(f"{field_name} tidak boleh kosong!")
        
    @staticmethod
    def validation_positive_number(value: float, field_name: str) -> None:
        """
        Validasi bahwa value adalah angka positif.
        
        Args:
            value: nilai yang akan divalidasi
            field_name: nama field untuk error message
            
        Raises:
            ValidationError: jika value bukan angka positif
        """
        try:
            num = float(value)
            if num <= 0:
                raise ValidationError(f"{field_name} harus berupa angka positif!")
        except (TypeError, ValueError):
            raise ValidationError(f"{field_name} harus berupa angka!")
        
    @staticmethod
    def validate_non_negative_number(value: float, field_name: str) -> None:
        """
        Validasi bahwa value adalah angka non-negatif (>= 0).
        
        Args:
            value: nilai yang akan divalidasi
            field_name: nama field untuk error message
            
        Raises:
            ValidationError: jika value negatif"""
        try:
            num = float(value)
            if (num < 0):
                raise ValidationError(f"{field_name} tidak boleh negatif!")
        except (TypeError, ValueError):
            raise ValidationError(f"{field_name} harus berupa angka!")
        
    @staticmethod
    def validate_range(
        value: float,
        min_val: float,
        max_val: float,
        field_name: str
    ) -> None:
        """
        Validasi bahwa value dalam range tertentu.
        
        Args:
            value: nilai yang akan divalidasi
            min_val: nilai minimum
            max_val: nilai maksimum
            field_name: nama field untuk error message
        
        Raises:
            ValidationError: jika value di luar range
        """
        try:
            num = float(value)
            if num < min_val or num > max_val:
                raise ValidationError(f"{field_name} harus antara {min_val} dan {max_val}!")
        except (TypeError, ValueError):
            raise ValidationError(f"{field_name} harus berupa angka!")
        
    @staticmethod
    def validate_in_list(value: Any, valid_values: List, field_name: str) -> None:
        """
        Validasi bahwa value ada dalam list yang valid.
        
        Args:
            value: nilai yang akan divalidasi
            valid_values: list nilai yang valid
            field_name: nama field untuk error message
            
        Raises:
            ValidationError: jika value tidak ada dalam list
        """
        if value not in valid_values:
            raise ValidationError(f"{field_name} harus salah satu dari: {', '.join(map(str, valid_values))}!")
        
    @staticmethod
    def validate_date_format(date_str: str, field_name: str) -> None:
        """
        Validasi format tanggal (YYYY-MM-DD).
        
        Args:
            date_str: string tanggal
            field_name: nama field untuk error message
        
        Raises:
            ValidationError: jika format tanggal salah
        """
        pattern = r'^\d{4}-\d{2}-\d{2}$'
        if not re.match(pattern, date_str):
            raise ValidationError(f"{field_name} harus dalam format YYYY-MM-DD!")
        
    @staticmethod
    def validate_string_length(
        value: str,
        min_length: int = 0,
        max_length: Optional[int] = None,
        field_name: str = "Field"
    ) -> None:
        """
        Validasi panjang string.
        
        Args:
            value: string yang akan divalidasi
            min_length: panjang minimum
            max_length: panjang maksimum (optional)
            field_name: nama field untuk error message
        
        Raises:
            ValidationError: jika panjang string tidak sesuai
        """
        length = len(value)

        if length < min_length:
            raise ValidationError(f"{field_name} minimal {min_length} karakter!")
        
        if max_length and length > max_length:
            raise ValidationError(f"{field_name} maksimal {max_length} karakter!")
        

# Singleton instance
validator = Validator()