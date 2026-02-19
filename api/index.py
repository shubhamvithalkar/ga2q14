import json
import numpy as np

# Load telemetry data
with open("telemetry.json") as f:
    DATA = json.load(f)


def handler(request):

    # ✅ Handle CORS preflight
    if request.method == "OPTIONS":

        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "POST, OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type",
            },
            "body": ""
        }


    # ✅ Handle POST request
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
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Content-Type": "application/json"
            },
            "body": json.dumps(result)
        }
