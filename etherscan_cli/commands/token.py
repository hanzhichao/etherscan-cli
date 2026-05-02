import click
from ..utils import get_api_client, print_table, console

@click.group()
def token_group():
    """Token related commands"""
    pass

@token_group.command(name="supply")
@click.argument("contract")
@click.pass_context
def get_supply(ctx, contract):
    """Get total supply of a token"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        supply = api.get_token_supply(contract)
        console.print(f"Contract: [cyan]{contract}[/cyan]")
        console.print(f"Total Supply: [green]{supply}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@token_group.command(name="holders")
@click.argument("contract")
@click.option("--limit", default=10, help="Number of holders to show")
@click.pass_context
def get_holders(ctx, contract, limit):
    """Get token holders"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        # Note: get_token_holders might not be available on all chains or requires higher tier
        holders = api.get_token_holders(contract, page=1, offset=limit)
        print_table(f"Top {limit} Holders for {contract}", holders)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@token_group.command(name="balance")
@click.argument("contract")
@click.argument("address")
@click.pass_context
def get_balance(ctx, contract, address):
    """Get token balance for an address"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        balance = api.get_token_balance(address, contract)
        console.print(f"Contract: [cyan]{contract}[/cyan]")
        console.print(f"Address: [cyan]{address}[/cyan]")
        console.print(f"Balance: [green]{balance}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
