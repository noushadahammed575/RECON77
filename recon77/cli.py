import click
import json
from rich.console import Console
from rich.progress import Progress
from datetime import datetime

from recon77.utils.logger import print_banner, log_info, log_success, log_error
from recon77.core.recon import perform_recon
from recon77.core.crawler import crawl_target
from recon77.core.scanner import run_scanners
from recon77.core.reporter import generate_html_report

console = Console()

@click.command()
@click.argument('target')
@click.option('--output', '-o', default='recon77_report.html', help='Output HTML report file')
@click.option('--threads', '-t', default=10, help='Number of threads for crawling')
@click.option('--stealth', is_flag=True, help='Enable stealth mode (rate limits)')
def main(target, output, threads, stealth):
    """Recon 77 - Automated Reconnaissance & Vulnerability Scanner by 0x1lh3m"""
    print_banner()
    log_info(f"Target Acquired: {target}")
    log_info(f"Stealth Mode: {'Enabled' if stealth else 'Disabled'}")
    
    start_time = datetime.now()
    results = {
        'target': target,
        'timestamp': start_time.strftime("%Y-%m-%d %H:%M:%S"),
        'recon': {},
        'crawler': {},
        'vulnerabilities': []
    }
    
    try:
        # Recon Phase
        log_info("Initializing Phase 1: Reconnaissance (Subdomains, Ports, Tech)")
        results['recon'] = perform_recon(target)
        
        # Crawling Phase
        log_info("Initializing Phase 2: Web Crawling (Endpoints, JS, Params)")
        results['crawler'] = crawl_target(target, threads)
        
        # Scanning Phase
        log_info("Initializing Phase 3: Vulnerability Scanning (Nikto, Nuclei)")
        results['vulnerabilities'] = run_scanners(target)
        
        # Reporting Phase
        log_info("Initializing Phase 4: Data Compilation & Reporting")
        generate_html_report(results, output)
        
        end_time = datetime.now()
        duration = end_time - start_time
        log_success(f"Scan complete in {duration}! Report saved to [bold cyan]{output}[/bold cyan]")
        
    except KeyboardInterrupt:
        log_error("Scan interrupted by user (Ctrl+C). Saving partial data...")
        generate_html_report(results, output)
    except Exception as e:
        log_error(f"Critical System Failure: {str(e)}")

if __name__ == '__main__':
    main()
