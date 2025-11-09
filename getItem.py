import boto3, json
def lambda_handler(event, context):
    table = boto3.resource("dynamodb").Table("t_menu")
    tenant_id = event["pathParameters"]["tenant_id"]
    item_id = event["pathParameters"]["item_id"]
    
    response = table.get_item(
        Key={
            "tenant_id": tenant_id,
            "item_id": item_id
        }
    )
    
    return {
        "statusCode": 200,
        "body": json.dumps({"menu": response.get("Item")})
    }