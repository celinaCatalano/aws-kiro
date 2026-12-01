#!/usr/bin/env python3
"""Print AWS cost breakdown for the last N days."""
from datetime import date, timedelta
import boto3
import click
from rich.console import Console
from rich.table import Table

console = Console()


@click.command()
@click.option("--days", default=30, help="Number of days to look back")
@click.option("--profile", default=None)
def main(days, profile):
    """Show cost per service for the last N days."""
    session = boto3.Session(region_name="us-east-1", profile_name=profile)
    ce = session.client("ce")

    end = date.today().isoformat()
    start = (date.today() - timedelta(days=days)).isoformat()

    result = ce.get_cost_and_usage(
        TimePeriod={"Start": start, "End": end},
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"],
        GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}],
    )

    table = Table(title=f"AWS Costs — last {days} days", show_lines=True)
    table.add_column("Service", style="cyan")
    table.add_column("Cost (USD)", justify="right", style="yellow")

    rows = []
    for period in result["ResultsByTime"]:
        for group in period["Groups"]:
            service = group["Keys"][0]
            amount = float(group["Metrics"]["UnblendedCost"]["Amount"])
            if amount > 0.001:
                rows.append((service, amount))

    rows.sort(key=lambda x: x[1], reverse=True)
    for service, amount in rows:
        table.add_row(service, f"${amount:.4f}")

    total = sum(a for _, a in rows)
    table.add_row("[bold]TOTAL[/bold]", f"[bold]${total:.4f}[/bold]")
    console.print(table)


if __name__ == "__main__":
    main()
