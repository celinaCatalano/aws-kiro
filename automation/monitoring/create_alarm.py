#!/usr/bin/env python3
"""Create a CloudWatch alarm on a Lambda error rate."""
import boto3
import click
from rich.console import Console

console = Console()


@click.command()
@click.option("--function", required=True, help="Lambda function name")
@click.option("--threshold", default=1, type=int, help="Error count threshold")
@click.option("--sns-arn", default=None, help="SNS topic ARN for notifications")
@click.option("--region", default="us-east-1")
@click.option("--profile", default=None)
def main(function, threshold, sns_arn, region, profile):
    """Create a CloudWatch alarm for Lambda errors."""
    session = boto3.Session(region_name=region, profile_name=profile)
    cw = session.client("cloudwatch")

    alarm_name = f"{function}-errors"
    actions = [sns_arn] if sns_arn else []

    cw.put_metric_alarm(
        AlarmName=alarm_name,
        MetricName="Errors",
        Namespace="AWS/Lambda",
        Dimensions=[{"Name": "FunctionName", "Value": function}],
        Statistic="Sum",
        Period=60,
        EvaluationPeriods=1,
        Threshold=threshold,
        ComparisonOperator="GreaterThanOrEqualToThreshold",
        TreatMissingData="notBreaching",
        AlarmActions=actions,
        OKActions=actions,
    )

    console.print(f"[green]✓[/green] Alarm [bold]{alarm_name}[/bold] created (threshold={threshold})")


if __name__ == "__main__":
    main()
