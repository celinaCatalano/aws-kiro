"""Starter Lambda handler — replace with your logic."""
import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    logger.info("Event: %s", json.dumps(event))
    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Hello from aws-kiro!", "event": event}),
    }
