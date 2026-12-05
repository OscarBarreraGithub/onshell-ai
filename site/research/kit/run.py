"""Estimate the mass of a uniform sphere by midpoint integration over its radius."""
import json
import math
from pathlib import Path


def calculate(inputs):
    radius = inputs["radius_m"]
    density = inputs["density_kg_m3"]
    estimates = []
    for count in inputs["shell_counts"]:
        width = radius / count
        shell_radii = ((index + 0.5) * width for index in range(count))
        total = math.fsum(4 * math.pi * r**2 * density * width for r in shell_radii)
        estimates.append({"shells": count, "mass_kg": total})
    return {"estimates": estimates}


if __name__ == "__main__":
    inputs = json.loads(Path(__file__).with_name("inputs.json").read_text())
    print(json.dumps(calculate(inputs), indent=2, allow_nan=False))
