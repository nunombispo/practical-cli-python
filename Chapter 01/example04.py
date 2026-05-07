# With Rich
from rich.console import Console
from rich.table import Table

console = Console()
table = Table(title="Server Status")
table.add_column("Property", style="dim")
table.add_column("Value", style="green")

data = {"name": "web-01", "cpu": "24.5%", "status": "ok"}
for key, value in data.items():
    table.add_row(key, value)

console.print(table)