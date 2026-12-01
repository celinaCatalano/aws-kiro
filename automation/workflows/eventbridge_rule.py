#!/usr/bin/env python3
"""Create an EventBridge rule that triggers a Lambda on a cron schedule."""
import boto3
import click
from rich.console import Console

console = Console()


@click.command()
@click.option("--rule-name", required=True, help="EventBridge rule name")
@click.option("--schedule", default="rate(5 minutes)", help="e.g. rate(5 minutes) or cron(0 12 * * ? *)")
@click.option("--lambda-arn", required=True, help="Target Lambda ARN")
@click.option("--region", default="us-east-1")
@click.option("--profile", default=None)
def main(rule_name, schedule, lambda_arn, region, profile):
    """Create or update an EventBridge scheduled rule pointing to a Lambda."""
    session = boto3.Session(region_name=region, profile_name=profile)
    events = session.client("events")
    lam = session.client("lambda")

    events.put_rule(
        Name=rule_name,
        ScheduleExpression=schedule,
        State="ENABLED",
    )
    console.print(f"[green]✓[/green] Rule [bold]{rule_name}[/bold] set to: {schedule}")

    events.put_targets(
        Rule=rule_name,
        Targets=[{"Id": "lambda-target", "Arn": lambda_arn}],
    )

    try:
        lam.add_permission(
            FunctionName=lambda_arn,
            StatementId=f"eventbridge-{rule_name}",
            Action="lambda:InvokeFunction",
            Principal="events.amazonaws.com",
        )
    except lam.exceptions.ResourceConflictException:
        pass  # permission already exists

    console.print(f"[green]✓[/green] Target set to Lambda: {lambda_arn}")


if __name__ == "__main__":
    main()
