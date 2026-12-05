# OnShell AI reproducibility kit v1

A worked example you can replace with your own calculation. It estimates the mass of a uniform sphere by summing its mass in radial shells. An independent volume calculation supplies an exact value, so a reader can check both the units and the size of the integration error.

## Reproduce the result

Unzip `kit.zip`, open a terminal in its `onshell-kit-v1` directory and run these two commands with Python 3.8 or later. The example uses only the standard library and runs offline.

```sh
python3 run.py > result.json
python3 check.py result.json
```

The final line should read `PASS: 2 shell estimates and their convergence agree with the reference.` The checker also verifies the SHA-256 digests in `SHA256SUMS`. A discrepancy produces a nonzero exit status. `result.json` is yours to inspect or discard, and `expected.json` is the reference that ships with this release.

## Read the evidence

- `manifest.json` describes the inputs, environment and commands.
- `inputs.json` sets the radius in metres, the density in kilograms per cubic metre and the two shell counts.
- `NOTEBOOK.md` records the calculation and which checks still need a human.
- `CLAIMS.md` links the numerical claims to their evidence and limitations.

For your own project, write the question and an independent check first. Replace the sample inputs, code and reference with your own. Preserve the previous reference and record why a new one is justified. Freeze a fresh set of file digests when you tag a release. The [research protocol](https://onshell.ai/research/protocol-v1.md) describes the full handoff.
