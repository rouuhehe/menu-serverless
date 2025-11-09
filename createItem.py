import boto3, uuid, json
from time import time

def lambda_handler(event, context):
    body = json.loads(event.get("body", "{}"))

    tenant_id = event["pathParameters"]["tenant_id"]
    item_id = str(uuid.uuid4())
    now = str(int(time()))

    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("t_menu")

    menu_data = {
        "tenant_id": tenant_id,
        "item_id": item_id,
        "name": body["name"],
        "stock": int(body["stock"]),
        "price": float(body["price"]),
        "isActive": True,
        "createdAt": now,
        "updatedAt": now,
    }

    table.put_item(Item=menu_data)

    return {
        "statusCode": 201,
        "body": json.dumps({"message": "Item created", "item_id": item_id}),
    }