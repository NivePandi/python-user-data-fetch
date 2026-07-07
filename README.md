# Python User Data Fetch Sample Project

A comprehensive Python project for fetching, processing, and managing user data from various sources.

## Features

- Fetch user data from GitHub API
- Fetch user data from JSONPlaceholder API (sample REST API)
- Local user data processing
- Data validation and error handling
- Logging and monitoring
- Unit testing
- Configuration management

## Project Structure

```
python-user-data-fetch/
├── README.md
├── requirements.txt
├── setup.py
├── config/
│   ├── __init__.py
│   └── config.py
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── user_fetcher.py
│   ├── github_fetcher.py
│   ├── api_fetcher.py
│   ├── data_processor.py
│   └── logger.py
├── data/
│   └── sample_users.json
├── tests/
│   ├── __init__.py
│   ├── test_user_fetcher.py
│   ├── test_data_processor.py
│   └── test_api_fetcher.py
└── examples/
    ├── basic_fetch.py
    ├── github_fetch.py
    └── process_data.py
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/NivePandi/python-user-data-fetch.git
cd python-user-data-fetch
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Example: Fetch from JSONPlaceholder API

```python
from src.api_fetcher import APIUserFetcher

fetcher = APIUserFetcher()
users = fetcher.fetch_users()
for user in users:
    print(user)
```

### Fetch GitHub User Data

```python
from src.github_fetcher import GitHubUserFetcher

fetcher = GitHubUserFetcher(token='your_github_token')
user = fetcher.fetch_user('octocat')
print(user)
```

### Process and Export Data

```python
from src.data_processor import DataProcessor
from src.api_fetcher import APIUserFetcher

fetcher = APIUserFetcher()
users = fetcher.fetch_users()

processor = DataProcessor()
processor.export_to_csv(users, 'output/users.csv')
processor.export_to_json(users, 'output/users.json')
```

### Run Examples

```bash
python examples/basic_fetch.py
python examples/github_fetch.py
python examples/process_data.py
```

## Configuration

Edit `config/config.py` to customize:

- API endpoints
- GitHub token
- Logging levels
- Data export formats

## Testing

Run tests with pytest:

```bash
pytest tests/
```

Run with coverage:

```bash
pytest --cov=src tests/
```

## API References

- [GitHub API](https://docs.github.com/en/rest)
- [JSONPlaceholder API](https://jsonplaceholder.typicode.com/)

## License

MIT License

## Author

NivePandi
