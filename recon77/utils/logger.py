from rich.console import Console

console = Console()

def print_banner():
    banner = """
    [bold green]
    ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗███████╗███████╗
    ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║╚════██║╚════██║
    ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║    ██╔╝    ██╔╝
    ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║   ██╔╝    ██╔╝ 
    ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║   ██║     ██║  
    ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝     ╚═╝  
                                            [bold cyan]by 0x1lh3m[/bold cyan]
    [/bold green]
    """
    console.print(banner)

def log_info(msg):
    console.print(f"[bold blue][*][/bold blue] [white]{msg}[/white]")

def log_success(msg):
    console.print(f"[bold green][+][/bold green] [white]{msg}[/white]")

def log_error(msg):
    console.print(f"[bold red][-][/bold red] [red]{msg}[/red]")

def log_warning(msg):
    console.print(f"[bold yellow][!][/bold yellow] [yellow]{msg}[/yellow]")
