import socket
import requests
import nmap
from recon77.utils.logger import log_info, log_error, console

def perform_recon(target):
    recon_data = {
        'ip': 'Unknown',
        'ports': [],
        'headers': {},
        'technologies': []
    }
    
    # 1. DNS Resolution
    try:
        ip = socket.gethostbyname(target)
        recon_data['ip'] = ip
        log_info(f"Resolved IP: {ip}")
    except socket.gaierror:
        log_error("Failed to resolve target IP")
        return recon_data

    # 2. Port Scanning (Top 20 ports for speed)
    log_info("Scanning common ports...")
    try:
        nm = nmap.PortScanner()
        nm.scan(ip, '21-443,8080,8443', arguments='-T4 -sT -n')
        if ip in nm.all_hosts():
            for port in nm[ip].get('tcp', {}):
                state = nm[ip]['tcp'][port]['state']
                if state == 'open':
                    recon_data['ports'].append(port)
        log_info(f"Open ports found: {recon_data['ports']}")
    except Exception as e:
        log_error(f"Nmap scan failed. Is nmap installed? Error: {e}")

    # 3. HTTP Headers & Basic Tech detection
    log_info("Fetching HTTP Headers for Tech Stack...")
    target_url = f"http://{target}" if not target.startswith('http') else target
    try:
        res = requests.get(target_url, timeout=10, allow_redirects=True)
        recon_data['headers'] = dict(res.headers)
        
        server = res.headers.get('Server', '')
        if server:
            recon_data['technologies'].append(f"Server: {server}")
        x_powered_by = res.headers.get('X-Powered-By', '')
        if x_powered_by:
            recon_data['technologies'].append(f"Powered By: {x_powered_by}")
            
    except requests.exceptions.RequestException as e:
        log_error(f"HTTP Request failed: {e}")

    return recon_data
