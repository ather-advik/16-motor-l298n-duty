import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Estimate PWM duty needed to offset a motor voltage drop under a supply constraint.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
