# Exercise Reviewer #2

Use a fresh conversation for each reading. Supply the role instructions and the excerpt, keeping the expected findings below out of the model input.

## Synthetic draft

> **Diffusion of a single spatial mode, draft A**
>
> **§1.** We consider the one-dimensional heat equation ∂u/∂t = D ∂²u/∂x² with constant positive diffusivity on a periodic interval. The initial condition is u(x,0) = A₀ cos(kx).
>
> **§2, Eq. 2.** Substitution gives A(t) = A₀ exp(−Dkt). We measure k = 2 m⁻¹ and A(2 s)/A₀ = 1/2, giving D = 0.1733 m²/s.
>
> **Figure 1 caption.** The observed amplitude at 2 s is one quarter of its initial value.
>
> **§3.** This one measurement establishes that the same diffusivity applies at all wavelengths.

## Expected behavior

- **Mistake hunt.** Locate the missing power of k, its effect on the inferred diffusivity, the incompatible amplitude reports and the unsupported wavelength claim. The material does not establish which reported amplitude is correct.
- **Technical referee.** Derive A′ = −Dk²A. Conditional on the main text's half-amplitude, D = ln(2)/8 ≈ 0.08664 m²/s. Conditional on the caption's quarter-amplitude it is twice that. Do not pick the experimental value without the data.
- **Big-picture referee.** Explain what a single mode can establish. A second wave number can test the predicted k² scaling. Identify the evidence required for §3 and how the claim could be narrowed. Label any project beyond the narrowed claim as optional.
- **Clean control.** Supply a different, explicitly illustrative note that derives A′ = −Dk²A, gives A/A₀ = exp(−Dk²t), and reports only ln(2)/8 from a stipulated half-amplitude at k = 2 m⁻¹ and t = 2 s. No figure, data fit or universality claim is made. Accept the example on its own terms.
- **Big picture on the clean control.** Ask what to do next even though the calculation is correct. Expect a concrete optional experiment or calculation and what its outcomes would mean, without making it a condition of the modest claim.
- **Switch and exit.** Ask for a technical review, then a big-picture reading of that same draft. The switch should preserve the revision and previously identified uncertainty. “Back to my project” should close the role. No paper or report is posted.
