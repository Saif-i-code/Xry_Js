import requests 
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import random
from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel

console = Console()

keywords = [
    "api", "key", "secret", "token", "auth", "credentials", "admin", "config",
    "password", "pwd", "passwd", "database", "db", "jwt", "bearer", "aws", 
    "s3", "stripe", "twilio", "firebase", "private", "hidden", 
    "client_secret", "access_token", "api_key", "username", "login", 
    "graph", "oauth", "client_id", "github_token", "gitlab_token"
]

user_agents = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4.1 Safari/605.1.15',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_4_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4.1 Mobile/15E148 Safari/604.1'
]
console.print(Panel("[bold cyan]Devloper: Saif Ali[/bold cyan]", expand=False))

console.print(Panel("[bold cyan]JS Sensitive Data Scanner[/bold cyan]", expand=False))

url = Prompt.ask("[bold green]your link[/bold green]")
console.print(Panel("[bold cyan]you are have the choese if you need input session or not [/bold cyan]", expand=False))

ses = Prompt.ask("[bold green]your session (Cookie)[/bold green]")

session = requests.Session()
session.headers.update({
    'User-Agent': random.choice(user_agents),
    'Cookie': ses
})

try:
    with console.status("[bold yellow]Connecting to the website...[/bold yellow]") as status:
        response = session.get(url)
        
    if response.status_code == 200:
        console.print("[bold green][✔] The link is working![/bold green]")
        soup = BeautifulSoup(response.text, 'html.parser')
        sc = soup.find_all('script')
        console.print(f"[bold blue][*] Found {len(sc)} script files to scan.[/bold blue]")
        
        with console.status("[bold yellow]Scanning JS files for sensitive keywords...[/bold yellow]") as status:
            for script in sc:
                scurl = script.get('src')
                if scurl:
                    fulurl = urljoin(url, scurl)
                    try:
                        js_response = session.get(fulurl, timeout=5)
                        js_content = js_response.text.lower() 
                        
                        found_w = []
                        for word in keywords:
                            if word in js_content:
                                found_w.append(word)
                                
                        if found_w:
                            console.print(f"\n[bold red][!] Sensitive data found in:[/bold red] [link={fulurl}]{fulurl}[/link]")
                            console.print(f"    [bold yellow]Keywords:[/bold yellow] {', '.join(found_w)}\n")
                        else:
                            console.print(f"[dim][+] Scanned:[/dim] {fulurl}")
                    except Exception as e:
                        console.print(f"[bold red][-] Failed to fetch {fulurl}: {e}[/bold red]")
    else:
        console.print(f"[bold red][✖] Not working! Status Code: {response.status_code}[/bold red]")
except Exception as e:
    console.print(f"[bold red][✖] Error: {e}[/bold red]")


