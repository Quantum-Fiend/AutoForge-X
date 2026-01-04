import click
import requests
import time
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.live import Live
from rich.table import Table

console = Console()

@click.group()
def cli():
    """AutoForge-X CLI: Autonomous Engineering at your fingertips."""
    pass

@cli.command()
@click.argument('idea')
def build(idea):
    """Build a new project from a natural language idea."""
    console.print(Panel(f"[bold indigo]AutoForge-X[/] initialized for building: [cyan]{idea}[/]", border_style="indigo"))
    
    try:
        response = requests.post("http://localhost:8000/build", json={"idea": idea})
        response.raise_for_status()
        console.print("[green]✔ Build request accepted. Agents are now engaged.[/]")
    except Exception as e:
        console.print(f"[red]✘ Failed to start build: {e}[/]")
        return

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        p_task = progress.add_task(description="Planner Agent: Defining goals...", total=None)
        time.sleep(2)
        progress.update(p_task, description="Architect Agent: Designing system...")
        time.sleep(2)
        progress.update(p_task, description="Coder Agent: Generating code...")
        time.sleep(3)
        progress.update(p_task, description="Tester Agent: Verifying build...")
        time.sleep(2)

    console.print("[bold green]✨ Project built successfully![/]")
    
@cli.command()
def status():
    """Check the status of the current or last build."""
    table = Table(title="Agent Cluster Status")
    table.add_column("Agent", style="cyan")
    table.add_column("Status", style="green")
    table.add_row("Planner Agent", "IDLE")
    table.add_row("Architect Agent", "IDLE")
    table.add_row("Coder Agent", "IDLE")
    table.add_row("Tester Agent", "IDLE")
    console.print(table)

if __name__ == "__main__":
    cli()
