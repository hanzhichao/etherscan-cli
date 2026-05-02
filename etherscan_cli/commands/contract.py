import click
import json
from ..utils import get_api_client, console, print_table

@click.group()
def contract_group():
    """Contract related commands"""
    pass

@contract_group.command(name="abi")
@click.argument("address")
@click.pass_context
def get_abi(ctx, address):
    """Get contract ABI"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        abi = api.get_contract_abi(address)
        if isinstance(abi, str):
            abi = json.loads(abi)
        console.print_json(data=abi)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@contract_group.command(name="source")
@click.argument("address")
@click.pass_context
def get_source(ctx, address):
    """Get contract source code"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        source = api.get_contract_source_code(address)
        if source and isinstance(source, list):
            for i, s in enumerate(source):
                console.print(f"--- Source Code {i+1} ---")
                console.print(f"Contract Name: [cyan]{s.get('ContractName')}[/cyan]")
                console.print(f"Compiler Version: [cyan]{s.get('CompilerVersion')}[/cyan]")
                console.print(s.get("SourceCode", "No source code available"))
        else:
            console.print("[yellow]No source code found or unexpected format.[/yellow]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@contract_group.command(name="creation")
@click.argument("addresses", nargs=-1)
@click.pass_context
def get_creation(ctx, addresses):
    """Get contract creation info"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        data = api.get_contract_creation(",".join(addresses))
        print_table("Contract Creation Info", data)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")

@contract_group.command(name="query")
@click.argument("address")
@click.argument("method")
@click.argument("args", nargs=-1)
@click.pass_context
def query_contract(ctx, address, method, args):
    """Read contract (Query contract method)"""
    api = get_api_client(ctx.obj.get("api_key"), ctx.obj.get("chain_id"))
    try:
        result = api.query_contract(address, method, *args)
        console.print(f"Result: [green]{result}[/green]")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
