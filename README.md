# KAPPA — Dislocation Dynamics

Research code accompanying the KAPPA project on Kröner incompatibility, two-population dislocation transport and polygonization.

## Part I: reproducibility status

This repository is being assembled. It currently contains the recovered original stationary-wall spacing diagnostic. The original time-dependent simulation scripts, simulation data, and figure-generation scripts are not yet deposited. Full reproducibility of the manuscript's numerical results has not yet been established.

| Component | Status |
| --- | --- |
| Stationary-wall critical spacing, with and without the finite-polarization stress correction | Available: [`part_I/stationary_walls/KAPPA_v27_wall_spacing_sweep.py`](part_I/stationary_walls/KAPPA_v27_wall_spacing_sweep.py) |
| Loading/unloading simulations, parameter sweeps, and spatial/temporal refinement | Original archive identified; import pending |
| Original numerical data and figure reproduction | Import and verification pending |
| Part II: planar elastic feedback and nonlinear patterning | Planned work |

## Run the stationary-wall diagnostic

Use Python 3.10 or newer with NumPy installed:

```sh
python -m pip install -r requirements.txt
python part_I/stationary_walls/KAPPA_v27_wall_spacing_sweep.py
```

The script evaluates prescribed wall profiles, not their time evolution. It computes critical spacings for frictional arrest with and without the finite-polarization correction, using the parameters documented in the source. It is preserved under its original versioned filename (v27, 17 November 2026).

## Citation

The repository is intended to accompany the KAPPA Part I manuscript. Cite a specific commit or archived release once the numerical package is complete. A manuscript citation and archival DOI will be added when available.
