# Stability of a Cylindrical Tube Containing Spheres

This repository contains a numerical implementation developed to support the analytical study of the stability of a cylindrical tube containing a vertical chain of rigid spheres.

## Overview

The model considers a set of identical spheres confined within a vertical cylindrical tube. Due to geometric constraints, the spheres exert alternating lateral forces on the tube walls, generating a torque that may lead to tipping.

The goal of the simulation is to compute the **minimum tube weight** required to ensure stability, based on the analytical framework derived in the associated study.

## Objective

The code evaluates the critical weight of the tube \( W_c^{min} \) as a function of:

- Sphere weight \( W \)
- Sphere radius \( r \)
- Tube internal radius \( R \)
- Number of spheres \( n \)

This allows exploration of how physical and geometric parameters influence the stability of the system.

## Method

The implementation follows directly from the theoretical model:

- Forces between spheres are modeled as an arithmetic progression
- Horizontal forces on the tube walls are computed from force projections
- An alternating sign factor accounts for the staggered contact pattern
- The total torque is evaluated relative to the pivot point at the base
- The minimum tube weight is obtained from torque balance

## Usage

Run the script:

```bash
python simulation.py
```

Then input the required parameters:

- Number of spheres \( n \)
- Sphere radius \( r \)
- Tube radius \( R \)
- Sphere weight \( W \)

The program outputs the minimum tube weight \( W_c^{min} \) required for stability.

## Notes

- The model assumes frictionless contact between spheres and the tube walls
- The configuration satisfies \( r < R < 2r \), ensuring lateral contact
- The last sphere introduces a boundary effect, slightly modifying the force distribution

## Author

Developed as part of an independent research project on mechanical stability and force transmission in confined systems.
