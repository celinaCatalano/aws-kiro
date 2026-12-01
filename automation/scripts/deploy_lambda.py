#!/usr/bin/env python3
"""Package and deploy/update a Lambda function from a local folder."""
import io
import os
import zipfile
import boto3
import click
from rich.console import Console

console = Console()


def _zip_folder(folder: str) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(folder):
            for f in files:
                abs_path = os.path.join(root, f)
                arc_name = os.path.relpath(abs_path, folder)
                zf.write(abs_path, arc_name)
    return buf.getvalue()


@click.command()
@click.option("--function", required=True, help="Lambda function name")
@click.option("--src", required=True, help="Folder with Lambda code")
@click.option("--handler", default="handler.lambda_handler", help="handler module.function")
@click.option("--runtime", default="python3.11")
@click.option("--role", default=None, help="IAM role ARN (required only on first deploy)")
@click.option("--region", default="us-east-1")
@click.option("--profile", default=None)
def main(function, src, handler, runtime, role, region, profile):
    """Deploy or update a Lambda function."""
    session = boto3.Session(region_name=region, profile_name=profile)
    client = session.client("lambda")
    code = _zip_folder(src)

    try:
        client.get_function(FunctionName=function)
        exists = True
    except client.exceptions.ResourceNotFoundException:
        exists = False

    if exists:
        client.update_function_code(FunctionName=function, ZipFile=code)
        console.print(f"[green]✓[/green] Updated Lambda [bold]{function}[/bold]")
    else:
        if not role:
            console.print("[red]--role is required for first deploy[/red]")
            raise SystemExit(1)
        client.create_function(
            FunctionName=function,
            Runtime=runtime,
            Role=role,
            Handler=handler,
            Code={"ZipFile": code},
        )
        console.print(f"[green]✓[/green] Created Lambda [bold]{function}[/bold]")


if __name__ == "__main__":
    main()
