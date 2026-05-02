import click
from ..utils import get_api_client, print_table, console

@click.group()
def block_group():
    """Block related commands"""
    pass

@block_group.command(name="get")
@click.argument("number", type=int)
@click.pass_context
def get_block(ctx, number):
    """Get block by number"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        block = api.get_block_by_number(number)
        print_table(f"Block {number}", block)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@block_group.command(name="no-by-time")
@click.argument("timestamp", type=int)
@click.option("--closest", default="before", help="Closest (before or after)")
@click.pass_context
def get_block_no_by_time(ctx, timestamp, closest):
    """Get block number by timestamp"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        block_no = api.get_block_no_by_time(timestamp, closest=closest)
        console.print(f"Block Number: [green]{block_no}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@block_group.command(name="reward")
@click.argument("number", type=int)
@click.pass_context
def get_reward(ctx, number):
    """Get block reward"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        reward = api.get_block_reward(number)
        print_table(f"Block {number} Reward", reward)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@block_group.command(name="countdown")
@click.argument("number", type=int)
@click.pass_context
def get_countdown(ctx, number):
    """Get block countdown"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        countdown = api.get_block_countdown(number)
        print_table(f"Block {number} Countdown", countdown)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
