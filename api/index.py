import json
import numpy as np

with open("telemetry.json") as f:
    DATA = json.load(f)


def handler(request):

    # CORS headers
    headers = {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
        "Content-Type": "application/json"
    }

    # Handle preflight
    if request.method == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": headers,
            "body": ""
        }

    # Handle POST
    if request.method == "POST":

        body = json.loads(request.body)

        regions = body["regions"]

        threshold = body["threshold_ms"]

        result = {}

        for region in regions:

            records = [r for r in DATA if r["region"] == region]

            latencies = [r["latency_ms"] for r in records]

            uptimes = [r["uptime_pct"] for r in records]

            result[region] = {
                "avg_latency": sum(latencies)/len(latencies),
                "p95_latency": float(np.percentile(latencies,95)),
                "avg_uptime": sum(uptimes)/len(uptimes),
                "breaches": len([l for l in latencies if l > threshold])
            }

        return {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(result)
        }

    return {
        "statusCode": 405,
        "headers": headers,
        "body": json.dumps({"error": "Method not allowed"})
    }
