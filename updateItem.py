import boto3, json
from time import time

def lambda_handler(event, context):
    body = json.loads(event.get("body", "{}"))

    tenant_id = event["pathParameters"]["tenant_id"]
    item_id = body["item_id"]
    now = str(int(time()))

    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("t_menu")

    update_expression = "SET updatedAt = :updatedAt"
    expression_attribute_values = {
        ":updatedAt": now
    }

    if "name" in body:
        update_expression += ", name = :name"
        expression_attribute_values[":name"] = body["name"]

    if "stock" in body:
        update_expression += ", stock = :stock"
        expression_attribute_values[":stock"] = int(body["stock"])

    if "price" in body:
        update_expression += ", price = :price"
        expression_attribute_values[":price"] = float(body["price"])

    table.update_item(
        Key={
            "tenant_id": tenant_id,
            "item_id": item_id
        },
        UpdateExpression=update_expression,
        ExpressionAttributeValues=expression_attribute_values
    )

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Item updated", "item_id": item_id}),
    }