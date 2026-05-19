from setuptools import setup, find_packages

setup(
    name='recon77',
    version='1.0.0',
    description='Automated Reconnaissance & Vulnerability Scanner',
    author='0x1lh3m',
    packages=find_packages(),
    install_requires=[
        'click',
        'rich',
        'requests',
        'beautifulsoup4',
        'jinja2',
        'python-nmap',
        'json-log-formatter'
    ],
    entry_points={
        'console_scripts': [
            'recon77=recon77.cli:main',
        ],
    },
)
