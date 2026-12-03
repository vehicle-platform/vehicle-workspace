#!/usr/bin/env python3
"""Generate the combined moto-bike project and one standalone project per board (kicad-projects/boards/)."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KP = os.path.join(HERE, "..")
JOBS = [("moto-bike", "", os.path.join(KP, "moto-bike"), "../../kicad-lib")]
for proj, sheet in (("system-overview", "S0 System"), ("board-a-power", "S1 Power"), ("rt-core-h743", "S2 rt-core"), ("board-b-anomaly", "S3 Anomaly"),
                    ("safety-g474", "S4 Safety"), ("pi5-box", "S5 Pi 5")):
    JOBS.append((proj, sheet, os.path.join(KP, "boards", proj), "../../../kicad-lib"))
for proj, only, out, rel in JOBS:
    env = dict(os.environ, PROJECT=proj, ONLY=only, REL=rel)
    subprocess.run([sys.executable, os.path.join(HERE, "gen_moto_bike.py"), out], check=True, env=env)

import upgrade_all  # noqa: E402

upgrade_all.main()
