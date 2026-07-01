# OpenFOAM Droplet Impact Validation

This repository presents a validation study of droplet impact on a smooth solid surface using OpenFOAM. The objective of this work is to reproduce a published benchmark case and establish a reliable CFD workflow for multiphase flow simulations.

The entire simulation setup, numerical implementation, post-processing workflow, and validation presented in this repository were developed independently as part of my M.Tech research in Fluid & Thermal Engineering at IIT Guwahati.

# Background
Droplet impact is one of the fundamental problems in multiphase Computational Fluid Dynamics (CFD). It involves several coupled physical phenomena, including interface deformation, surface tension, inertia, viscosity, and liquid-solid interaction.

Because of its complexity and the availability of well-documented benchmark cases, droplet impact is widely used to verify and validate numerical methods before investigating more advanced multiphase flow problems.
This repository documents my effort to reproduce one such benchmark case using OpenFOAM and evaluate the numerical solution through comparison with published reference data.

# Objectives

The objectives of this study are to:

- Develop a complete OpenFOAM case for droplet impact simulations.
- Understand the numerical implementation of the Volume of Fluid (VOF) method.
- Reproduce a published validation case.
- Compare simulation results with reference literature.
- Develop automated Python scripts for post-processing.
- Build a validated numerical framework for future multiphase flow research.

# Numerical Model

The simulation models the impact of a single liquid droplet on a smooth horizontal solid surface.

The multiphase flow is solved using the `interFoam` solver based on the Volume of Fluid (VOF) method for incompressible immiscible two-phase flow.

### Simulation Details

| Parameter | Description |
|-----------|-------------|
| Solver | interFoam |
| Numerical Method | Volume of Fluid (VOF) |
| Geometry | Axisymmetric Wedge |
| Phases | Air & Water |
| Platform | OpenFOAM |

***Simulation parameters such as Reynolds number, Weber number, droplet diameter, impact velocity and contact angle will be added after completing the parametric study.

# Repository Structure
```
OpenFOAM-Droplet-Impact-Validation
│
├── case/
│
├── data/
│
├── figures/
│
├── scripts/
│
├── results/
│
└── README.md
```

### case

Contains the complete OpenFOAM case setup including the initial conditions, mesh, physical properties, and numerical settings.

### data/

Reference data extracted from the literature together with simulation results used for quantitative comparison.

### scripts/

Python scripts developed for extracting droplet spreading diameter and generating validation plots.

### figures/

Computational domain, mesh, and validation figures.

### results/

Processed numerical results obtained after post-processing.

---

# Validation Methodology

The numerical solution is validated by comparing the droplet spreading diameter obtained from OpenFOAM with the published benchmark data.

The comparison focuses on:

- Time evolution of spreading diameter
- Maximum spreading
- Overall droplet deformation behaviour

The purpose of this validation is not only to reproduce published results but also to verify the numerical setup before extending the work to more complex multiphase flow simulations.

---

# Skills Developed

This project provided practical experience in:

- OpenFOAM case development
- Multiphase CFD simulations
- Volume of Fluid (VOF) modelling
- Numerical validation
- Scientific data processing using Python
- CFD post-processing
- Engineering documentation
- Research methodology

---

# Current Progress

- ✔ Literature survey completed
- ✔ OpenFOAM case developed
- ✔ Validation against published benchmark completed
- ✔ Python-based post-processing implemented
- ☐ Mesh independence study
- ☐ Dynamic contact angle modelling
- ☐ Partial wetting surface simulations

# Acknowledgement

The benchmark case used in this repository is based on published literature(Voltas et.al). All numerical simulations, OpenFOAM case development, Python post-processing scripts, validation workflow, and repository documentation have been independently developed as part of my research work.
