"""
Konfigurasi aplikasi Healthy Buddy
"""
import os

# Path directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
ASSETS_DIR = os.path.join(PROJECT_ROOT, 'assets')

# Database
DATABASE_PATH = os.path.join(DATA_DIR, 'healthy_buddy.db')

# Application Settings
APP_NAME = "Healthy Buddy"
APP_VERSION = "1.0.0"

# GUI Settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
WINDOW_MIN_WIDTH = 800
WINDOW_MIN_HEIGHT = 600

# Session Settings
SESSION_TIMEOUT = 3600  # seconds (1 hour)

# Security
PASSWORD_MIN_LENGTH = 8
SALT_ROUNDS = 12  # for bcrypt

# Pagination
ITEMS_PER_PAGE = 10

# Date Format
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"