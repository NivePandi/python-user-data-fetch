#!/usr/bin/env python3
"""
Basic example: Fetch users from JSONPlaceholder API
"""

from src.api_fetcher import APIUserFetcher
from src.logger import setup_logger

logger = setup_logger(__name__)

def main():
    """Main example function"""
    
    # Initialize fetcher
    fetcher = APIUserFetcher()
    
    # Fetch all users
    print('Fetching all users from JSONPlaceholder API...')
    users = fetcher.fetch_users()
    
    print(f'\nSuccessfully fetched {len(users)} users:\n')
    
    # Display users
    for user in users:
        print(f'ID: {user.id}')
        print(f'  Name: {user.name}')
        print(f'  Email: {user.email}')
        print(f'  Username: {user.username}')
        print(f'  Phone: {user.phone}')
        print(f'  Website: {user.website}')
        print(f'  Company: {user.company}')
        print()
    
    # Fetch a specific user
    print('\n' + '='*50)
    print('Fetching a specific user (ID: 1)...')
    user = fetcher.fetch_user('1')
    
    if user:
        print(f'User: {user.name}')
        print(f'Email: {user.email}')
        
        # Fetch user's posts
        posts = fetcher.fetch_user_posts(user.id)
        print(f'\nUser has {len(posts)} posts')
        
        if posts:
            print(f'First post: {posts[0]["title"]}')

if __name__ == '__main__':
    main()
