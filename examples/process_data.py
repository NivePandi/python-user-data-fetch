#!/usr/bin/env python3
"""
Example: Process and export user data
"""

from src.api_fetcher import APIUserFetcher
from src.data_processor import DataProcessor
from src.logger import setup_logger

logger = setup_logger(__name__)

def main():
    """Main example function"""
    
    # Fetch users
    print('Fetching users from API...')
    fetcher = APIUserFetcher()
    users = fetcher.fetch_users()
    print(f'Fetched {len(users)} users')
    
    # Validate users
    print('\nValidating users...')
    processor = DataProcessor()
    valid_users, errors = processor.validate_users(users)
    print(f'Valid users: {len(valid_users)}')
    print(f'Invalid users: {len(errors)}')
    
    # Export to different formats
    print('\nExporting data...')
    
    # JSON export
    json_file = processor.export_to_json(valid_users, 'users_export.json')
    print(f'✓ JSON: {json_file}')
    
    # CSV export
    csv_file = processor.export_to_csv(valid_users, 'users_export.csv')
    print(f'✓ CSV: {csv_file}')
    
    # TXT export
    txt_file = processor.export_to_txt(valid_users, 'users_export.txt')
    print(f'✓ TXT: {txt_file}')
    
    # Filter and sort examples
    print('\n' + '='*50)
    print('Filtering and Sorting Examples')
    print('='*50)
    
    # Filter by company
    print('\nUsers from Deckow-Crist:')
    filtered = processor.filter_users(valid_users, company='Deckow-Crist')
    for user in filtered:
        print(f'  - {user.name} ({user.email})')
    
    # Sort by name
    print('\nTop 5 users (sorted by name):')
    sorted_users = processor.sort_users(valid_users, key='name')
    for user in sorted_users[:5]:
        print(f'  - {user.name}')
    
    # Sort by ID (reverse)
    print('\nLast 5 users (sorted by ID, descending):')
    sorted_users = processor.sort_users(valid_users, key='id', reverse=True)
    for user in sorted_users[:5]:
        print(f'  - {user.name}')

if __name__ == '__main__':
    main()
