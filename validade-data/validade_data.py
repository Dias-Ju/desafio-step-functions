import json

def lambda_handler(event, context):
    data = event.get("body", event)
    required = ["name", "age"]
    
    for k in required:
        if k not in data:
            return {
                "status": "error",
                "message": f"missing field: {k}"
            }

    if not isinstance(data.get("age"), int) or data["age"] <= 0:
        return {
            "status": "error",
            "message": "age must be positive integer"
        }

    return {
        "status": "success",
        "data": {
            "name": data["name"],
            "age": data["age"],
            "validated": True
        }
    }

