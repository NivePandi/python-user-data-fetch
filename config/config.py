import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration settings"""
    
    # API Endpoints
    GITHUB_API_URL = 'https://api.github.com'
    JSONPLACEHOLDER_API_URL = 'https://jsonplaceholder.typicode.com'
    
    # GitHub Configuration
    GITHUB_TOKEN = os.getenv('GITHUB_TOKEN', '')
    GITHUB_USER_ENDPOINT = f'{GITHUB_API_URL}/users'
    
    # JSONPlaceholder Configuration
    JSONPLACEHOLDER_USERS_ENDPOINT = f'{JSONPLACEHOLDER_API_URL}/users'
    JSONPLACEHOLDER_POSTS_ENDPOINT = f'{JSONPLACEHOLDER_API_URL}/posts'
    
    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = 'logs/app.log'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Data Export Configuration
    DATA_EXPORT_DIR = 'data/exports'
    EXPORT_FORMATS = ['json', 'csv', 'txt']
    
    # Request Configuration
    REQUEST_TIMEOUT = 10
    RETRY_ATTEMPTS = 3
    RETRY_DELAY = 1
    
    # Validation
    VALIDATE_ON_FETCH = True
    MIN_NAME_LENGTH = 1
    MIN_EMAIL_LENGTH = 3
