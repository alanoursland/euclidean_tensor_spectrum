"""Regenerate all textbook figures across Units 0–4 and Appendices."""

import os
import subprocess
import sys

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = [
    "generate_unit0_and_appendix_figures.py",
    "generate_unit1_figures.py",
    "generate_unit2_figures.py",
    "generate_unit3_figures.py",
    "generate_unit4_figures.py",
]

for script in SCRIPTS:
    path = os.path.join(SCRIPTS_DIR, script)
    print(f"=== Running {script} ===")
    subprocess.run([sys.executable, path], check=True)

print("All textbook figures regenerated successfully!")
