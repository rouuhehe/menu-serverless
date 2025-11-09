import boto3, json

def lambda_handler(event, context):

    tenant_id = event["pathParameters"]["tenant_id"]
    table = boto3.resource("dynamodb").Table("t_menu")

    res = table.query(
        KeyConditionExpression="tenant_id = :t",
        ExpressionAttributeValues={":t": tenant_id}
    )

    return {
        "statusCode": 200,
        "body": json.dumps({"items": res["Items"]})
    }

