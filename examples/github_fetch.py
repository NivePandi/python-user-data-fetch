#!/usr/bin/env python3
"""
Example: Fetch GitHub user data
"""

from src.github_fetcher import GitHubUserFetcher
from src.logger import setup_logger

logger = setup_logger(__name__)

def main():
    """Main example function"""
    
    # Initialize GitHub fetcher
    fetcher = GitHubUserFetcher()
    
    # Fetch specific GitHub user
    username = 'octocat'  # GitHub's sample user
    print(f'Fetching GitHub user: {username}...')
    
    user = fetcher.fetch_user(username)
    
    if user:
        print(f'\nUser Details:')
        print(f'  ID: {user.id}')
        print(f'  Name: {user.name}')
        print(f'  Email: {user.email}')
        print(f'  Username: {user.username}')
        print(f'  Website: {user.website}')
        print(f'  Company: {user.company}')
        
        # Fetch repositories
        print(f'\nFetching repositories...')
        repos = fetcher.fetch_user_repos(username)
        print(f'User has {len(repos)} repositories')
        
        if repos:
            print(f'\nFirst 5 repositories:')
            for repo in repos[:5]:
                print(f'  - {repo["name"]}')
                print(f'    Description: {repo["description"]}')
                print(f'    Stars: {repo["stargazers_count"]}')
                print()
        
        # Fetch followers
        print(f'\nFetching followers...')
        followers = fetcher.fetch_user_followers(username)
        print(f'User has {len(followers)} followers')
    else:
        print(f'User {username} not found')

if __name__ == '__main__':
    main()
