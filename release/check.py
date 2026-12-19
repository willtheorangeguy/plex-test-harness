from pathlib import Path
import subprocess
import json

output = Path("/client/result.json")
output.unlink(missing_ok=True)
subprocess.run(["python", "/export.py"], check=True)
assert (
    json.loads(output.read_text())
    == json.loads(Path("/client/input.json").read_text())["expected"]
)
print(output.read_text())
