from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='python-user-data-fetch',
    version='1.0.0',
    author='NivePandi',
    description='A comprehensive Python project for fetching and processing user data',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/NivePandi/python-user-data-fetch',
    packages=find_packages(),
    classifiers=[
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
    install_requires=[
        'requests>=2.31.0',
        'python-dotenv>=1.0.0',
        'pandas>=2.1.0',
        'click>=8.1.0',
        'pydantic>=2.5.0',
    ],
)
