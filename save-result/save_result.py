import json

def lambda_handler(event, context):
    print("Recebido no save-result:", event)

    resultado = {
        "status": "saved",
        "record": event.get("data", {})
    }

    print("Resultado salvo:", resultado)
    return resultado

