import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from recon77.utils.logger import log_info, log_error

def crawl_target(target, threads=10):
    crawler_data = {
        'endpoints': set(),
        'js_files': set(),
        'forms_found': 0
    }
    
    target_url = f"http://{target}" if not target.startswith('http') else target
    domain = urlparse(target_url).netloc
    
    log_info(f"Crawling {target_url}...")
    try:
        res = requests.get(target_url, timeout=10)
        soup = BeautifulSoup(res.text, 'html.parser')
        
        # Extract Links
        for anchor in soup.find_all('a'):
            href = anchor.get('href')
            if href:
                full_url = urljoin(target_url, href)
                if urlparse(full_url).netloc == domain:
                    crawler_data['endpoints'].add(full_url)
                    
        # Extract JS
        for script in soup.find_all('script'):
            src = script.get('src')
            if src:
                full_url = urljoin(target_url, src)
                crawler_data['js_files'].add(full_url)
                
        # Count Forms (Attack Surface)
        crawler_data['forms_found'] = len(soup.find_all('form'))
        
        log_info(f"Found {len(crawler_data['endpoints'])} internal links, {len(crawler_data['js_files'])} JS files, {crawler_data['forms_found']} forms.")
        
    except Exception as e:
        log_error(f"Crawling failed: {e}")

    # Convert sets to list for JSON serialization in reporting
    crawler_data['endpoints'] = list(crawler_data['endpoints'])
    crawler_data['js_files'] = list(crawler_data['js_files'])
    
    return crawler_data
