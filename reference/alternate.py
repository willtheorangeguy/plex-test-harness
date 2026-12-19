import runpy
from pathlib import Path

runpy.run_path("export.py")
Path("/client/alternate").write_text("ran")
