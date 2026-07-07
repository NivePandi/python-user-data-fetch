#!/usr/bin/env python3
"""
Main entry point for the User Data Fetch application
"""

import click
from src.api_fetcher import APIUserFetcher
from src.github_fetcher import GitHubUserFetcher
from src.data_processor import DataProcessor
from src.logger import setup_logger
from config.config import Config

logger = setup_logger(__name__)

@click.group()
def cli():
    """User Data Fetch CLI"""
    pass

@cli.command()
@click.option('--format', type=click.Choice(['json', 'csv', 'txt']), default='json', help='Export format')
@click.option('--output', default=None, help='Output filename')
def fetch_api_users(format, output):
    """Fetch users from JSONPlaceholder API"""
    try:
        click.echo('Fetching users from JSONPlaceholder API...')
        fetcher = APIUserFetcher()
        users = fetcher.fetch_users()
        
        click.echo(f'Fetched {len(users)} users')
        
        processor = DataProcessor()
        
        if format == 'json':
            filepath = processor.export_to_json(users, output)
        elif format == 'csv':
            filepath = processor.export_to_csv(users, output)
        else:  # txt
            filepath = processor.export_to_txt(users, output)
        
        click.echo(f'Exported to: {filepath}')
        
    except Exception as e:
        click.echo(f'Error: {e}', err=True)

@cli.command()
@click.argument('username')
def fetch_github_user(username):
    """Fetch a GitHub user by username"""
    try:
        click.echo(f'Fetching GitHub user: {username}')
        fetcher = GitHubUserFetcher()
        user = fetcher.fetch_user(username)
        
        if user:
            click.echo(f'\nUser Details:')
            click.echo(f'  ID: {user.id}')
            click.echo(f'  Name: {user.name}')
            click.echo(f'  Email: {user.email}')
            click.echo(f'  Username: {user.username}')
            click.echo(f'  Website: {user.website}')
            click.echo(f'  Company: {user.company}')
            
            # Fetch repositories
            repos = fetcher.fetch_user_repos(username)
            click.echo(f'\n  Repositories: {len(repos)}')
            
        else:
            click.echo('User not found')
        
    except Exception as e:
        click.echo(f'Error: {e}', err=True)

@cli.command()
@click.argument('username')
def fetch_github_user_repos(username):
    """Fetch repositories for a GitHub user"""
    try:
        click.echo(f'Fetching repositories for GitHub user: {username}')
        fetcher = GitHubUserFetcher()
        repos = fetcher.fetch_user_repos(username)
        
        click.echo(f'\nFound {len(repos)} repositories:\n')
        for repo in repos[:10]:  # Show first 10
            click.echo(f'  - {repo["name"]}: {repo["description"]}')
        
        if len(repos) > 10:
            click.echo(f'  ... and {len(repos) - 10} more')
        
    except Exception as e:
        click.echo(f'Error: {e}', err=True)

if __name__ == '__main__':
    cli()
