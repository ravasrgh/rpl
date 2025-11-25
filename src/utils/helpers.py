"""
Helper functions untuk aplikasi
"""
from datetime import datetime
from typing import Any, Optional
from ..config import settings


def get_current_timestamp() -> str:
    """
    Dapatkan timestamp sekarang dalam format string
    
    Returns:
        String timestamp dalam format DATETIME_FORMAT
    """
    return datetime.now().strftime(settings.DATETIME_FORMAT)


def get_current_date() -> str:
    """
    Dapatkan tanggal sekarang dalam format string
    
    Returns:
        String date dalam format DATE_FORMAT
    """
    return datetime.now().strftime(settings.DATE_FORMAT)


def parse_date(date_str: str) -> Optional[datetime]:
    """
    Parse string tanggal ke datetime object
    
    Args:
        date_str: string tanggal dalam format DATE_FORMAT
        
    Returns:
        datetime object atau None jika gagal parse
    """
    try:
        return datetime.strptime(date_str, settings.DATE_FORMAT)
    except ValueError:
        return None


def format_date(date_obj: datetime) -> str:
    """
    Format datetime object ke string
    
    Args:
        date_obj: datetime object
        
    Returns:
        String date dalam format DATE_FORMAT
    """
    return date_obj.strftime(settings.DATE_FORMAT)


def trim_string(value: Any) -> str:
    """
    Trim whitespace dari string
    
    Args:
        value: nilai yang akan di-trim
        
    Returns:
        String yang sudah di-trim
    """
    if value is None:
        return ""
    return str(value).strip()


def safe_float(value: Any, default: float = 0.0) -> float:
    """
    Convert value ke float dengan aman
    
    Args:
        value: nilai yang akan diconvert
        default: nilai default jika gagal convert
        
    Returns:
        Float value atau default
    """
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def safe_int(value: Any, default: int = 0) -> int:
    """
    Convert value ke int dengan aman
    
    Args:
        value: nilai yang akan diconvert
        default: nilai default jika gagal convert
        
    Returns:
        Int value atau default
    """
    try:
        return int(value)
    except (TypeError, ValueError):
        return default