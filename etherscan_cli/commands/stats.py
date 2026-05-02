import click
from ..utils import get_api_client, print_table, console

@click.group()
def stats_group():
    """Stats related commands"""
    pass

@stats_group.command(name="price")
@click.pass_context
def get_eth_price(ctx):
    """Get current ETH price"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        data = api.get_eth_price()
        print_table("ETH Price", data)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@stats_group.command(name="supply")
@click.pass_context
def get_eth_supply(ctx):
    """Get total ETH supply"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        supply = api.get_eth_supply()
        console.print(f"Total ETH Supply: [green]{supply}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@stats_group.command(name="gas-price")
@click.pass_context
def get_gas_price(ctx):
    """Get current gas price"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        gas_price = api.get_gas_price()
        console.print(f"Current Gas Price: [green]{gas_price}[/green] wei")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
