import click
from ..utils import get_api_client, print_table, console

@click.group()
def transaction_group():
    """Transaction related commands"""
    pass

@transaction_group.command(name="send")
@click.argument("hex_data")
@click.pass_context
def send_tx(ctx, hex_data):
    """Send raw transaction"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        tx_hash = api.send_raw_tx(hex_data)
        console.print(f"Transaction sent! Hash: [green]{tx_hash}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@transaction_group.command(name="get")
@click.argument("tx_hash")
@click.pass_context
def get_tx(ctx, tx_hash):
    """Get transaction by hash"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        tx = api.get_tx_by_hash(tx_hash)
        print_table(f"Transaction {tx_hash}", tx)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@transaction_group.command(name="receipt")
@click.argument("tx_hash")
@click.pass_context
def get_receipt(ctx, tx_hash):
    """Get transaction receipt"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        receipt = api.get_tx_receipt(tx_hash)
        print_table(f"Receipt for {tx_hash}", receipt)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@transaction_group.command(name="status")
@click.argument("tx_hash")
@click.pass_context
def get_status(ctx, tx_hash):
    """Get transaction status"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        status = api.get_tx_status(tx_hash)
        console.print(f"Status: [green]{status}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@transaction_group.command(name="receipt-status")
@click.argument("tx_hash")
@click.pass_context
def get_receipt_status(ctx, tx_hash):
    """Get transaction receipt status"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        status = api.get_tx_receipt_status(tx_hash)
        console.print(f"Receipt Status: [green]{status}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
