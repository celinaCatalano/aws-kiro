"""Lambda triggered by EventBridge on a schedule."""
import json
import logging
from datetime import datetime

import boto3

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    """Example: write a heartbeat record to DynamoDB."""
    table_name = "aws-kiro-heartbeats"
    ddb = boto3.resource("dynamodb")
    table = ddb.Table(table_name)

    item = {
        "id": datetime.utcnow().isoformat(),
        "source": event.get("source", "scheduled"),
        "detail": json.dumps(event),
    }

    table.put_item(Item=item)
    logger.info("Heartbeat recorded: %s", item["id"])

    return {"statusCode": 200, "body": json.dumps({"recorded": item["id"]})}
