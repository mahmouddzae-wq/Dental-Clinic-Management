import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database configurations
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'dental_clinic.db')}"

# Application configurations
APP_NAME = "Dental Clinic Management System"
VERSION = "1.0.0"

# Theme configurations
THEME_LIGHT = "light"
THEME_DARK = "dark"
DEFAULT_THEME = THEME_LIGHT
