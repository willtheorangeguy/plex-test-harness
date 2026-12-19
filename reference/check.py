import json
from pathlib import Path

assert Path("/client/alternate").read_text() == "ran"
assert (
    json.load(open("/client/result.json"))
    == json.load(open("/client/input.json"))["expected"]
)
