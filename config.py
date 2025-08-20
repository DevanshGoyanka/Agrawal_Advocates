import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'agrawal-advocates-secret-key-2025'
    
    # Database Configuration
    DB_HOST = 'localhost'
    DB_USER = 'root'
    DB_PASSWORD = 'Dsg@1234'
    DB_NAME = 'firm_ledger'
    DB_PORT = 3306

    # Email Configuration
    EMAIL_HOST = 'smtp.gmail.com'
    EMAIL_PORT = 587
    EMAIL_HOST_USER = 'Thebitshub@gmail.com'
    EMAIL_HOST_PASSWORD = 'hlvc hllt cmku ihyb'  # Gmail App Password
    EMAIL_USE_TLS = True

    
    # File paths
    OUTPUT_FOLDER = r'C:\Users\Devansh\Documents\Agrawal_Advocates_Reports'
