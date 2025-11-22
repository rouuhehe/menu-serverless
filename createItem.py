import boto3, uuid, json
from time import time
from decimal import Decimal

def lambda_handler(event, context):
    
    raw = event.get("body", {})
    body = json.loads(raw) if isinstance(raw, str) else raw

    path_params = event.get("path", {})
    tenant_id = path_params.get("tenant_id")

    if not tenant_id:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "tenant_id is required in the URL path"}),
        }
        
    if 'name' not in body or 'stock' not in body or 'price' not in body:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "name, stock, and price are required in the body"}),
        }

    def dec(x): 
        return Decimal(str(x))

    item_id = str(uuid.uuid4())
    now = str(int(time()))

    # Usando el nombre de tabla harcodeado como en la versión anterior
    table = boto3.resource("dynamodb").Table("dev-t_menu") 

    data = {
        "tenant_id": tenant_id,
        "item_id": item_id,
        "name": body["name"],
        "stock": dec(body["stock"]),
        "price": dec(body["price"]),
        "isActive": True,
        "createdAt": now,
        "updatedAt": now,
    }

    table.put_item(Item=data)

    return {
        "statusCode": 201,
        "body": json.dumps({"message": "Item created", "item_id": item_id}),
    }
