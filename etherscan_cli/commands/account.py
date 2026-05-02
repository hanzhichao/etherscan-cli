import click
from ..utils import get_api_client, print_table, console, format_wei

@click.group()
def account_group():
    """Account related commands"""
    pass

@account_group.command(name="balance")
@click.argument("address")
@click.pass_context
def get_balance(ctx, address):
    """Get ETH balance for an address"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        balance = api.get_balance(address)
        eth_balance = format_wei(balance)
        console.print(f"Address: [cyan]{address}[/cyan]")
        console.print(f"Balance: [green]{eth_balance} ETH[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@account_group.command(name="balances")
@click.argument("addresses", nargs=-1)
@click.pass_context
def get_balances(ctx, addresses):
    """Get ETH balances for multiple addresses"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        balances = api.get_balances(",".join(addresses))
        print_table("ETH Balances", balances)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@account_group.command(name="txs")
@click.argument("address")
@click.option("--limit", default=10, help="Number of transactions to show")
@click.pass_context
def get_transactions(ctx, address, limit):
    """Get normal transactions for an address"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        txs = api.get_tx_list(address, page=1, offset=limit)
        display_txs = []
        for tx in txs:
            display_txs.append({
                "hash": tx.get("hash")[:10] + "...",
                "block": tx.get("blockNumber"),
                "from": tx.get("from")[:10] + "...",
                "to": tx.get("to")[:10] + "...",
                "value": format_wei(tx.get("value")),
                "time": tx.get("timeStamp")
            })
        print_table(f"Last {limit} Normal Transactions for {address}", display_txs)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@account_group.command(name="internal-txs")
@click.argument("address")
@click.option("--limit", default=10, help="Number of transactions to show")
@click.pass_context
def get_internal_transactions(ctx, address, limit):
    """Get internal transactions for an address"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        txs = api.get_internal_tx_list(address, page=1, offset=limit)
        print_table(f"Last {limit} Internal Transactions for {address}", txs)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@account_group.command(name="token-txs")
@click.argument("address")
@click.option("--contract", help="Token contract address")
@click.option("--limit", default=10, help="Number of transactions to show")
@click.pass_context
def get_token_transactions(ctx, address, contract, limit):
    """Get ERC20 token transactions for an address"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        txs = api.get_token_tx_list(address, contract_address=contract, page=1, offset=limit)
        print_table(f"Last {limit} ERC20 Transactions for {address}", txs)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@account_group.command(name="nft-txs")
@click.argument("address")
@click.option("--contract", help="NFT contract address")
@click.option("--limit", default=10, help="Number of transactions to show")
@click.pass_context
def get_nft_transactions(ctx, address, contract, limit):
    """Get ERC721 NFT transactions for an address"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        txs = api.get_token_nft_tx_list(address, contract_address=contract, page=1, offset=limit)
        print_table(f"Last {limit} ERC721 Transactions for {address}", txs)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
