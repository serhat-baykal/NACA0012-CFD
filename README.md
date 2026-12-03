# NACA 0012 Airfoil – CFD Analysis

## Overview

This project investigates steady-state aerodynamic flow around a NACA 0012 airfoil using OpenFOAM and automated Python-based post-processing.

## Tools and Technologies

- OpenFOAM 14
- ParaView 5.10
- Python
- Ubuntu 22.04 (WSL)
- Visual Studio Code

## Methodology

- Computational mesh generation
- Steady-state CFD simulation
- PIMPLE pressure–velocity coupling
- Velocity and pressure field visualization
- Automated post-processing using Python

## Simulation Results

| Parameter | Value |
|---|---|
| Airfoil | NACA 0012 |
| Solver algorithm | PIMPLE |
| Convergence iterations | 1575 |
| Wall-clock time | 61 seconds |
| Image resolution | 1920 × 1080 |

## Velocity Magnitude

![Velocity Distribution](results/velocity.png)

## Pressure Distribution

![Pressure Distribution](results/pressure.png)

## Reproduction

Run the simulation:

```bash
./Allrun
```

Generate visualization outputs:

```bash
/usr/bin/python3 postprocess.py
```

## Future Improvements

- Mesh independence study
- Aerodynamic coefficient calculations
- Streamline visualization
- Experimental validation
- Angle-of-attack sensitivity analysis
- Three-dimensional wingtip vortex analysis

## Acknowledgements

This educational project is based on the OpenFOAM Foundation aerofoilNACA0012Steady tutorial. Python post-processing and visualization automation have been added as part of the learning workflow.

Numerical convergence has been achieved, but physical validation has not yet been performed.