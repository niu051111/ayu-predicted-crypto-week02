#!/usr/bin/env python3
"""Entry point: copy PREDICTED.json to /output for make.fun grading."""
import pathlib, shutil
src = pathlib.Path(__file__).with_name("PREDICTED.json")
out = pathlib.Path("/output"); out.mkdir(parents=True, exist_ok=True)
if src.exists():
    shutil.copyfile(src, out / "PREDICTED.json")
    print("PREDICTED.json copied to /output")
else:
    print("PREDICTED.json not present yet (bind pending)")
