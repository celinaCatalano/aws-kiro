#!/usr/bin/env python3
"""CDK app entry point."""
import aws_cdk as cdk
from stacks.api_stack import ApiStack
from stacks.storage_stack import StorageStack

app = cdk.App()

env = cdk.Environment(
    account=app.node.try_get_context("account"),
    region=app.node.try_get_context("region") or "us-east-1",
)

storage = StorageStack(app, "AwsKiroStorage", env=env)
ApiStack(app, "AwsKiroApi", storage_stack=storage, env=env)

app.synth()
