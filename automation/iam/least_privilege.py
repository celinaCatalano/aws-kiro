#!/usr/bin/env python3
"""Create a least-privilege IAM role for a Lambda function."""
import json
import boto3
import click
from rich.console import Console

console = Console()

LAMBDA_TRUST = {
    "Version": "2012-10-17",
    "Statement": [{
        "Effect": "Allow",
        "Principal": {"Service": "lambda.amazonaws.com"},
        "Action": "sts:AssumeRole",
    }],
}


@click.command()
@click.option("--role-name", required=True)
@click.option("--actions", required=True, multiple=True, help="e.g. s3:GetObject dynamodb:PutItem")
@click.option("--resources", default=["*"], multiple=True)
@click.option("--profile", default=None)
def main(role_name, actions, resources, profile):
    """Create a Lambda IAM role with only the specified actions."""
    session = boto3.Session(region_name="us-east-1", profile_name=profile)
    iam = session.client("iam")

    try:
        role = iam.create_role(
            RoleName=role_name,
            AssumeRolePolicyDocument=json.dumps(LAMBDA_TRUST),
        )
        console.print(f"[green]✓[/green] Role created: {role['Role']['Arn']}")
    except iam.exceptions.EntityAlreadyExistsException:
        console.print(f"[yellow]Role already exists:[/yellow] {role_name}")

    policy = {
        "Version": "2012-10-17",
        "Statement": [{
            "Effect": "Allow",
            "Action": list(actions),
            "Resource": list(resources),
        }],
    }

    iam.put_role_policy(
        RoleName=role_name,
        PolicyName=f"{role_name}-inline",
        PolicyDocument=json.dumps(policy),
    )

    # Basic Lambda execution (logs)
    iam.attach_role_policy(
        RoleName=role_name,
        PolicyArn="arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole",
    )

    console.print(f"[green]✓[/green] Policy attached: {list(actions)}")


if __name__ == "__main__":
    main()
