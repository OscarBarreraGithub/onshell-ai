# Claim-to-evidence table

| Claim | Evidence and independent check | Scope and review |
| --- | --- | --- |
| C1. Eight radial midpoint shells underestimate the mass of the example sphere. | `inputs.json` fixes the units and constants. Compare the eight-shell row in `expected.json` with ρ × 4πR³/3 = 400π kg. Run `python3 run.py > result.json`, then `python3 check.py result.json`. | Uniform density, fixed radius. Numerical comparison automated. Human review open. |
| C2. Increasing the shell count from 8 to 16 reduces the discretization error by a factor of four. | The two rows of `result.json` let the reader subtract each estimate from the exact mass. `check.py` compares the resulting ratio with four. | Radial midpoint integration of this quadratic integrand. See the tolerance and rationale in `NOTEBOOK.md`. Human review open. |
