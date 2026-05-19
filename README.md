# Recon 77
<img width="616" height="172" alt="image" src="https://github.com/user-attachments/assets/528e7304-1159-4a17-83b6-d2223b5de162" />


**Author:** 0x1lh3m
**Description:** Automated Reconnaissance & Vulnerability Scanner

## Requirements
- Python 3.8+
- System Dependencies: `nmap`, `nikto`, `nuclei` must be installed and available in PATH.

## Installation
```bash
git clone https://github.com/0x1lh3m/RECON77.git
cd recon77
pip install -r requirements.txt
python setup.py install
```

## Usage
```bash
recon77 target.com -o report.html -t 10
recon77 --help
```

## Features
- Subdomain enumeration (mocked APIs for demonstration)
- Port scanning via nmap
- Technology detection (via headers and meta tags)
- Link & Endpoint crawling
- Vulnerability scanning integration (nikto & nuclei wrappers)
- Slick CLI output and Cyberpunk HTML Report generation
