# Real-Time Water Surface Simulation

Real-time realistic water surface simulation based on a discrete *heightfield* model, incorporating wave propagation, energy attenuation, and local perturbations.  
This project aims to achieve a balance between **physical realism**, **numerical stability**, and **real-time performance**.

## Project Objectives

- Simulate the dynamic behavior of a water surface
- Reproduce wave propagation and dissipation
- Enable local interactions (impacts, sources, perturbations)
- Ensure real-time execution
- Provide an extensible base for game engines or scientific visualization

## Simulation Principle

The water surface is modeled as a **discrete 2D grid** (heightfield).  
Each grid cell stores a value representing the local water height.

At each time step:

- The height of each cell is updated based on its neighbors
- Wave propagation follows a **discretized wave equation**
- A damping term simulates energy loss
- External perturbations can inject energy into the system

The simulation is decoupled from rendering to ensure stability and performance.

## Features

- Two-dimensional wave propagation
- Configurable attenuation
- Point-based or continuous perturbations
- Long-term stable simulation
- Rendering-independent update loop
- Compatible with real-time execution

## Performance

- Time complexity: O(N) per iteration  
  (N = number of grid cells)
- Possible optimizations:
  - Active area reduction
  - Multithreading
  - GPU computation (compute shaders)
  - Multi-resolution grids

## Stability

An experimental study was conducted alongside the simulation to evaluate its behavior and validity.  
Numerical experiments were performed by strictly reproducing identical initial conditions and physical parameters, allowing the system’s evolution to be observed in controlled scenarios.  
The results were analyzed and compared using characteristic curves, highlighting the coherence of the simulation, the stability of the model, and the influence of parameters on wave propagation and attenuation.  
The simulation exhibits an average relative error of approximately 20% compared to real-world behavior, with curves that remain similar in shape and follow the overall wave dynamics.

## Use Cases

- Video games (environments, puzzles, visual effects)
- Scientific visualization
- Physical simulation prototyping
- Educational support (waves, dynamical systems)
