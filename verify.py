#!/usr/bin/env python3
"""Verify the packaged certificates in a temporary copy; no network required."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CERTS = ROOT / "proofs"


def main():
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10 or newer is required.")
    print(f"Python {sys.version.split()[0]}", flush=True)
    commands = [
        ("check.py", "grammar.json"),
        ("response.py",),
        ("quotients.py", "--check"),
        ("family.py",),
        ("propagation.py",),
        ("interfaces.py", "--check"),
        ("subdivide.py",),
        ("witnesses.py", "."),
        ('q1_paths.py',),
        ('q1_guards.py',),
        ('q1_closure.py', '3'),
        ('q1_locality.py',),
        ('q3_geometry.py', '13'),
        ('q3_witness.py',),
        ('q4_leaf_skeleton.py',),

    ]
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    with tempfile.TemporaryDirectory(prefix="tree-equality-") as tmp:
        dest = Path(tmp) / "proofs"
        shutil.copytree(CERTS, dest, ignore=shutil.ignore_patterns("logs", "__pycache__", "*.pyc"))
        original = (dest / "context_witnesses65.json").read_bytes()
        for cmd in commands:
            print("\n$ python " + " ".join(cmd), flush=True)
            subprocess.run([sys.executable, "-B", *cmd], cwd=dest, env=env, check=True)
        if (dest / "context_witnesses65.json").read_bytes() != original:
            raise RuntimeError("Regenerated critical witnesses do not match the supplied file")
        print("Additional witnesses: byte-for-byte match.", flush=True)
    print("PASS: all verification commands passed.", flush=True)


if __name__ == "__main__":
    main()
