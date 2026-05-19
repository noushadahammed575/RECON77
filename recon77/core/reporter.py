import os
from jinja2 import Environment, FileSystemLoader
from recon77.utils.logger import log_info, log_error

def generate_html_report(results, output_path):
    try:
        # Setup Jinja environment
        template_dir = os.path.join(os.path.dirname(__file__), '..', 'templates')
        env = Environment(loader=FileSystemLoader(template_dir))
        template = env.get_template('report.html')
        
        # Render HTML
        html_content = template.render(
            target=results['target'],
            timestamp=results['timestamp'],
            recon=results['recon'],
            crawler=results['crawler'],
            vulnerabilities=results['vulnerabilities']
        )
        
        # Write to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
    except Exception as e:
        log_error(f"Failed to generate HTML report: {e}")
