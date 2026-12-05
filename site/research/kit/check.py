"""Check the release files and a fresh calculation against two independent tests."""
import hashlib
import json
import math
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def verify(result_path):
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        if Path(name).name != name:
            raise ValueError("unexpected checksum path")
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError("file checksum differs: " + name)
    print("PASS: release file checksums match.")

    result = json.loads(result_path.read_text())["estimates"]
    reference = json.loads((ROOT / "expected.json").read_text())["estimates"]
    inputs = json.loads((ROOT / "inputs.json").read_text())
    exact_mass = 4 * math.pi * inputs["radius_m"]**3 * inputs["density_kg_m3"] / 3
    counts = inputs["shell_counts"]
    if [row["shells"] for row in result] != counts or [row["shells"] for row in reference] != counts:
        raise ValueError("unexpected shell counts")
    errors = []
    for observed, expected in zip(result, reference):
        mass = observed["mass_kg"]
        if not math.isclose(mass, expected["mass_kg"], rel_tol=1e-12):
            raise ValueError("mass differs from reference at " + str(observed["shells"]) + " shells")
        errors.append((exact_mass - mass) / exact_mass)
    if len(errors) != 2 or any(error <= 0 for error in errors):
        raise ValueError("expected two underestimates of the exact mass")
    if not math.isclose(errors[0] / errors[1], (counts[1] / counts[0])**2, rel_tol=1e-9):
        raise ValueError("discretization error failed the second-order convergence check")
    print("PASS: 2 shell estimates and their convergence agree with the reference.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py result.json")
    try:
        verify(Path(sys.argv[1]))
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit("FAIL: " + str(error))
