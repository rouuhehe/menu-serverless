import boto3, json
from decimal import Decimal

def to_native(obj):
    if isinstance(obj, list):
        return [to_native(i) for i in obj]
    if isinstance(obj, dict):
        return {k: to_native(v) for k, v in obj.items()}
    if isinstance(obj, Decimal):
        return float(obj)
    return obj

def lambda_handler(event, context):

    path = event.get("path", {})
    tenant_id = path.get("tenant_id")

    if not tenant_id:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "tenant_id missing from path"})
        }

    table = boto3.resource("dynamodb").Table("dev-t_menu")

    res = table.query(
        KeyConditionExpression="tenant_id = :t",
        ExpressionAttributeValues={":t": tenant_id}
    )

    items = to_native(res["Items"])

    return {
        "statusCode": 200,
        "body": json.dumps({"items": items})
    }
