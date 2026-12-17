import json
import sys

json.load(sys.stdin)
print(json.dumps(dict(model="stub", answer="No answer attempted.", tokens=0, usd=0)))
