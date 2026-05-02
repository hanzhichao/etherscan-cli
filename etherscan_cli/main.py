import click
from .utils import console
from .commands import account, contract, transaction, stats, block, token, logs

from .config import get_default_chain_id

@click.group()
@click.option("--api-key", help="Etherscan API Key")
@click.option("--chain-id", type=int, help=f"Chain ID (default: {get_default_chain_id()})")
@click.pass_context
def cli(ctx, api_key, chain_id):
    """Etherscan CLI - A command line interface for Etherscan API v2."""
    ctx.ensure_object(dict)
    ctx.obj["api_key"] = api_key
    ctx.obj["chain_id"] = chain_id

@cli.command()
def chains():
    """List supported chains and their IDs"""
    from etherscan_api import EtherScanApi
    from .utils import print_table
    chains = EtherScanApi.chain_list()
    # Filter and format for display
    display_chains = []
    for c in chains:
        display_chains.append({
            "ID": c.get("chainid"),
            "Name": c.get("chainname"),
            "Explorer": c.get("blockexplorer")
        })
    print_table("Supported Chains", display_chains)

# Register commands
cli.add_command(account.account_group, name="account")
cli.add_command(contract.contract_group, name="contract")
cli.add_command(transaction.transaction_group, name="tx")
cli.add_command(stats.stats_group, name="stats")
cli.add_command(block.block_group, name="block")
cli.add_command(token.token_group, name="token")
cli.add_command(logs.logs_group, name="logs")

if __name__ == "__main__":
    cli()
