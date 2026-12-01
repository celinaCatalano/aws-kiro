#!/usr/bin/env python3
"""List all major AWS resources in a region."""
import boto3
import click
from rich.console import Console
from rich.table import Table

console = Console()


@click.command()
@click.option("--region", default="us-east-1", help="AWS region")
@click.option("--profile", default=None, help="AWS profile name")
def main(region: str, profile: str):
    """Print an inventory of key AWS resources."""
    session = boto3.Session(region_name=region, profile_name=profile)

    resources = {
        "EC2 Instances": _list_ec2(session),
        "S3 Buckets": _list_s3(session),
        "Lambda Functions": _list_lambda(session),
        "RDS Instances": _list_rds(session),
        "DynamoDB Tables": _list_dynamodb(session),
    }

    for service, items in resources.items():
        table = Table(title=service, show_lines=True)
        table.add_column("Name / ID", style="cyan")
        table.add_column("Status / Info", style="green")
        for name, info in items:
            table.add_row(name, info)
        console.print(table)
        console.print()


def _list_ec2(session):
    ec2 = session.client("ec2")
    instances = ec2.describe_instances()
    result = []
    for r in instances["Reservations"]:
        for i in r["Instances"]:
            name = next(
                (t["Value"] for t in i.get("Tags", []) if t["Key"] == "Name"), i["InstanceId"]
            )
            result.append((name, i["State"]["Name"]))
    return result or [("(none)", "")]


def _list_s3(session):
    s3 = session.client("s3")
    buckets = s3.list_buckets().get("Buckets", [])
    return [(b["Name"], str(b["CreationDate"].date())) for b in buckets] or [("(none)", "")]


def _list_lambda(session):
    lam = session.client("lambda")
    fns = lam.list_functions().get("Functions", [])
    return [(f["FunctionName"], f["Runtime"]) for f in fns] or [("(none)", "")]


def _list_rds(session):
    rds = session.client("rds")
    dbs = rds.describe_db_instances().get("DBInstances", [])
    return [(d["DBInstanceIdentifier"], d["DBInstanceStatus"]) for d in dbs] or [("(none)", "")]


def _list_dynamodb(session):
    ddb = session.client("dynamodb")
    tables = ddb.list_tables().get("TableNames", [])
    return [(t, "") for t in tables] or [("(none)", "")]


if __name__ == "__main__":
    main()
