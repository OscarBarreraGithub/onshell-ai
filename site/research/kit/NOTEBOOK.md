# Lab notebook

## 2026-12-05 UTC · OnShell AI example

**Question.** How accurately can radial midpoint integration recover the mass of a uniform sphere? Choose a radius of 0.5 m and density of 2400 kg/m³. The exact mass is density times volume, or 400π kg.

**Method.** Sample the shell area at each midpoint and sum density × area × width. Run `python3 run.py > result.json` with the inputs recorded in `manifest.json`. The exact mass is independent of the shell discretization. For a quadratic integrand, midpoint error scales as the square of the step size. Doubling the number of shells should reduce the error by a factor of four.

**Acceptance.** Compare the fresh estimates to the release reference with relative tolerance 10⁻¹². Compare the error ratio to four with relative tolerance 10⁻⁹. These bounds accommodate roundoff in comparing and subtracting double-precision values, while resolving the predicted integration error. The constants are illustrative and carry no measurement uncertainty.

**Result.** With 8 shells the mass is approximately 1251.728 kg. With 16 it is approximately 1255.410 kg. Both fall below 400π kg. The decrease in error agrees with the predicted factor of four. Exact program output lives in `expected.json`.

**Review.** The automated comparison is implemented in `check.py`. Human physics review is open. This example supports a statement about the numerical method under the stated assumptions. It supplies no evidence about the density of any measured object.

## Next entry

Record the date, author or agent, revision, question, input changes, command, result and next decision. Include failed attempts when they occur.
