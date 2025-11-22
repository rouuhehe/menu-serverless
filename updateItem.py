import boto3, json
from time import time
from decimal import Decimal

def lambda_handler(event, context):
    raw = event.get("body", {})
    body = json.loads(raw) if isinstance(raw, str) else raw

    path = event.get("path", {})
    tenant_id = path.get("tenant_id")
    item_id = path.get("item_id")

    if not tenant_id:
        return {"statusCode": 400, "body": json.dumps({"error": "tenant_id missing"})}

    if not item_id:
        return {"statusCode": 400, "body": json.dumps({"error": "item_id missing"})}

    now = str(int(time()))
    table = boto3.resource("dynamodb").Table("dev-t_menu")

    update_expr = "SET updatedAt = :u"
    values = {":u": now}
    names = {}

    if "name" in body:
        update_expr += ", #n = :n"
        values[":n"] = body["name"]
        names["#n"] = "name"

    if "stock" in body:
        update_expr += ", stock = :s"
        values[":s"] = Decimal(str(body["stock"]))

    if "price" in body:
        update_expr += ", price = :p"
        values[":p"] = Decimal(str(body["price"]))

    params = {
        "Key": {"tenant_id": tenant_id, "item_id": item_id},
        "UpdateExpression": update_expr,
        "ExpressionAttributeValues": values,
    }

    if names:
        params["ExpressionAttributeNames"] = names

    table.update_item(**params)

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Item updated", "item_id": item_id})
    }
