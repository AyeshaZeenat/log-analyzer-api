import json

def lambda_handler(event, context):
    # Handle API Gateway input
    if "body" in event:
        try:
            event = json.loads(event["body"])
        except:
            return {"error": "Invalid JSON"}

    logs = event.get("logs", [])
    suspicious = []

    for log in logs:
        if log.get("status") == "failed":
            suspicious.append({
                "issue": "Failed login attempt",
                "ip": log.get("ip")
            })

        if log.get("requests", 0) > 100:
            suspicious.append({
                "issue": "Too many requests",
                "ip": log.get("ip")
            })

    return {
        "suspicious_activity": suspicious
    }
