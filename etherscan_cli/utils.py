import os
from rich.console import Console
from rich.table import Table
from etherscan_api import EtherScanApi
from .config import get_api_key, get_default_chain_id

console = Console()

def get_api_client(api_key=None, chain_id=None):
    api_key = api_key or get_api_key()
    chain_id = chain_id or get_default_chain_id()
    
    if not api_key:
        raise ValueError("Etherscan API key is required. Set ETHERSCAN_API_KEY env var or use --api-key option.")
    
    return EtherScanApi(api_key=api_key, chain_id=chain_id)

def print_table(title, data, columns=None):
    if not data:
        console.print("[yellow]No data found.[/yellow]")
        return

    table = Table(title=title)
    
    if columns:
        for col in columns:
            table.add_column(col)
    elif isinstance(data, list) and len(data) > 0 and isinstance(data[0], dict):
        # Auto-detect columns from first item
        for key in data[0].keys():
            table.add_column(key)
    elif isinstance(data, dict):
        table.add_column("Property")
        table.add_column("Value")
    
    if isinstance(data, list):
        for item in data:
            if isinstance(item, dict):
                table.add_row(*[str(v) for v in item.values()])
            else:
                table.add_row(str(item))
    elif isinstance(data, dict):
        for k, v in data.items():
            table.add_row(str(k), str(v))
            
    console.print(table)

def format_wei(wei_value):
    try:
        if wei_value is None:
            return "0"
        return str(float(wei_value) / 10**18)
    except (ValueError, TypeError):
        return str(wei_value)
