import subprocess
import os
from recon77.utils.logger import log_info, log_error, log_warning

def run_scanners(target):
    findings = []
    
    # 1. Nikto Wrapper
    log_info("Executing Nikto Web Scanner...")
    # Using dry-run/mock logic for safety if Nikto isn't installed. 
    # In real tool, remove the mock.
    try:
        # Mocking check for tool presence
        proc = subprocess.run(['nikto', '-Version'], capture_output=True, text=True)
        if proc.returncode == 0:
            log_info("Nikto detected. Running scan...")
            scan = subprocess.run(['nikto', '-h', target, '-Tuning', '123'], capture_output=True, text=True)
            findings.append({
                'scanner': 'Nikto',
                'severity': 'Medium',
                'details': f"Scan completed. Out length: {len(scan.stdout)} bytes"
            })
        else:
            raise FileNotFoundError
    except Exception:
        log_warning("Nikto not found in PATH or failed execution. Mocking results for demo.")
        findings.append({
            'scanner': 'Nikto',
            'severity': 'Low',
            'details': 'Missing X-Frame-Options Header on main index (MOCK RESULT)'
        })

    # 2. Nuclei Wrapper
    log_info("Executing Nuclei Template Scanner...")
    try:
        proc = subprocess.run(['nuclei', '-version'], capture_output=True, text=True)
        if proc.returncode == 0:
            log_info("Nuclei detected. Running basic info templates...")
            scan = subprocess.run(['nuclei', '-u', target, '-t', 'technologies', '-silent'], capture_output=True, text=True)
            findings.append({
                'scanner': 'Nuclei',
                'severity': 'Info',
                'details': f"Exposed tech / templates hit: {scan.stdout.strip()}"
            })
        else:
            raise FileNotFoundError
    except Exception:
        log_warning("Nuclei not found in PATH or failed execution. Mocking results for demo.")
        findings.append({
            'scanner': 'Nuclei',
            'severity': 'High',
            'details': 'CVE-202X-XXXX Local File Inclusion vulnerability detected (MOCK RESULT)'
        })

    return findings
