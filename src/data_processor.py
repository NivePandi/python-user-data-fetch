import json
import csv
import os
from typing import List, Dict, Optional
from datetime import datetime
from src.user_fetcher import User
from config.config import Config
from src.logger import setup_logger

logger = setup_logger(__name__)

class DataProcessor:
    """Process and export user data"""
    
    def __init__(self, export_dir: str = Config.DATA_EXPORT_DIR):
        self.export_dir = export_dir
        os.makedirs(export_dir, exist_ok=True)
    
    def export_to_json(self, users: List[User], filename: Optional[str] = None) -> str:
        """Export users to JSON file"""
        if filename is None:
            filename = f'users_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            users_data = [user.to_dict() for user in users]
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(users_data, f, indent=2, ensure_ascii=False)
            
            self.logger.info(f'Exported {len(users)} users to {filepath}')
            return filepath
            
        except Exception as e:
            self.logger.error(f'Error exporting to JSON: {e}')
            raise
    
    def export_to_csv(self, users: List[User], filename: Optional[str] = None) -> str:
        """Export users to CSV file"""
        if filename is None:
            filename = f'users_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            if not users:
                self.logger.warning('No users to export')
                return filepath
            
            fieldnames = ['id', 'name', 'email', 'username', 'phone', 'website', 'company']
            
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                
                for user in users:
                    writer.writerow(user.to_dict())
            
            self.logger.info(f'Exported {len(users)} users to {filepath}')
            return filepath
            
        except Exception as e:
            self.logger.error(f'Error exporting to CSV: {e}')
            raise
    
    def export_to_txt(self, users: List[User], filename: Optional[str] = None) -> str:
        """Export users to text file"""
        if filename is None:
            filename = f'users_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
        
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f'User Data Export\n')
                f.write(f'Exported: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
                f.write(f'Total Users: {len(users)}\n')
                f.write('=' * 80 + '\n\n')
                
                for user in users:
                    f.write(f'ID: {user.id}\n')
                    f.write(f'Name: {user.name}\n')
                    f.write(f'Email: {user.email}\n')
                    f.write(f'Username: {user.username}\n')
                    f.write(f'Phone: {user.phone}\n')
                    f.write(f'Website: {user.website}\n')
                    f.write(f'Company: {user.company}\n')
                    f.write('-' * 80 + '\n\n')
            
            self.logger.info(f'Exported {len(users)} users to {filepath}')
            return filepath
            
        except Exception as e:
            self.logger.error(f'Error exporting to TXT: {e}')
            raise
    
    @staticmethod
    def validate_users(users: List[User]) -> tuple[List[User], List[Dict]]:
        """Validate user data and return valid users and errors"""
        valid_users = []
        errors = []
        
        for i, user in enumerate(users):
            user_errors = []
            
            if not user.name or len(user.name) < Config.MIN_NAME_LENGTH:
                user_errors.append('Invalid name')
            
            if not user.email or len(user.email) < Config.MIN_EMAIL_LENGTH:
                user_errors.append('Invalid email')
            
            if user_errors:
                errors.append({
                    'user_id': user.id,
                    'errors': user_errors
                })
            else:
                valid_users.append(user)
        
        return valid_users, errors
    
    @staticmethod
    def filter_users(users: List[User], **kwargs) -> List[User]:
        """Filter users based on criteria"""
        filtered = users
        
        if 'name' in kwargs:
            filtered = [u for u in filtered if kwargs['name'].lower() in u.name.lower()]
        
        if 'email' in kwargs:
            filtered = [u for u in filtered if kwargs['email'].lower() in u.email.lower()]
        
        if 'username' in kwargs:
            filtered = [u for u in filtered if u.username and kwargs['username'].lower() in u.username.lower()]
        
        if 'company' in kwargs:
            filtered = [u for u in filtered if u.company and kwargs['company'].lower() in u.company.lower()]
        
        return filtered
    
    @staticmethod
    def sort_users(users: List[User], key: str = 'name', reverse: bool = False) -> List[User]:
        """Sort users by specified key"""
        valid_keys = ['id', 'name', 'email', 'username']
        
        if key not in valid_keys:
            logger.warning(f'Invalid sort key: {key}. Using default (name)')
            key = 'name'
        
        return sorted(users, key=lambda u: getattr(u, key, ''), reverse=reverse)
