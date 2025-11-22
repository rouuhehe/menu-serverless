import boto3, json
from decimal import Decimal

def to_native(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    if isinstance(obj, list):
        return [to_native(i) for i in obj]
    if isinstance(obj, dict):
        return {k: to_native(v) for k, v in obj.items()}
    return obj

def lambda_handler(event, context):
    table = boto3.resource("dynamodb").Table("dev-t_menu")

    tenant_id = event["path"]["tenant_id"]
    item_id = event["path"]["item_id"]

    response = table.get_item(
        Key={
            "tenant_id": tenant_id,
            "item_id": item_id
        }
    )

    item = response.get("Item")
    item = to_native(item)

    return {
        "statusCode": 200,
        "body": json.dumps({"menu": item})
    }
