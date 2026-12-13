"""One text-only call to a trusted local Ollama daemon."""

import json
import sys
import http.client

a = json.load(sys.stdin)
conn = http.client.HTTPConnection("127.0.0.1", 11434, timeout=115)
conn.request(
    "POST",
    "/api/generate",
    json.dumps(
        dict(
            model=a["model"],
            prompt=a["prompt"],
            stream=False,
            options=dict(temperature=0, num_predict=768),
        )
    ),
    {"Content-Type": "application/json"},
)
r = json.load(conn.getresponse())
if not r["done"] or r.get("done_reason") == "length":
    sys.exit(1)
print(
    json.dumps(
        dict(
            answer=r["response"],
            model=r["model"],
            tokens=r["prompt_eval_count"] + r["eval_count"],
            usd=0,
        )
    )
)
