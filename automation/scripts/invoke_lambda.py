#!/usr/bin/env python3
"""Invoke a Lambda function and print the response."""
import json
import boto3
import click
from rich.console import Console
from rich.syntax import Syntax

console = Console()


@click.command()
@click.option("--function", required=True, help="Lambda function name or ARN")
@click.option("--payload", default="{}", help="JSON payload string")
@click.option("--region", default="us-east-1")
@click.option("--profile", default=None)
@click.option("--async-invoke", is_flag=True, default=False, help="Fire-and-forget")
def main(function, payload, region, profile, async_invoke):
    """Invoke a Lambda function."""
    session = boto3.Session(region_name=region, profile_name=profile)
    client = session.client("lambda")

    invocation_type = "Event" if async_invoke else "RequestResponse"
    response = client.invoke(
        FunctionName=function,
        InvocationType=invocation_type,
        Payload=payload.encode(),
    )

    status = response["StatusCode"]
    console.print(f"[bold]Status:[/bold] {status}")

    if not async_invoke:
        body = response["Payload"].read().decode()
        try:
            parsed = json.dumps(json.loads(body), indent=2)
            console.print(Syntax(parsed, "json", theme="monokai"))
        except Exception:
            console.print(body)


if __name__ == "__main__":
    main()
