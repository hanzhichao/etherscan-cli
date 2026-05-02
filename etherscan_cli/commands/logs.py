import click
from ..utils import get_api_client, print_table, console

@click.group()
def logs_group():
    """Event logs related commands"""
    pass

@logs_group.command(name="get")
@click.option("--address", help="Contract address")
@click.option("--from-block", default="0", help="From block number or 'latest'")
@click.option("--to-block", default="latest", help="To block number or 'latest'")
@click.option("--topic0", help="Topic 0")
@click.pass_context
def get_logs(ctx, address, from_block, to_block, topic0):
    """Get event logs"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        logs = api.get_logs(address=address, from_block=from_block, to_block=to_block, topic0=topic0)
        print_table("Event Logs", logs)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
