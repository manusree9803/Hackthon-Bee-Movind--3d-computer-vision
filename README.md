
# Bee Path 3D Animation

## Overview
Indha Python script, **Lorenz system** equations use panni oru "bee path" 3D space-la simulate pannuthu.  
3D space-la bee oda motion visualize panna `matplotlib` animation use pannirukom.

## Features
- Lorenz system differential equations implementation  
- 3D path plot of bee movement  
- Real-time animation of bee position along the path  

## Requirements
- Python 3.x  
- numpy  
- matplotlib  

## Installation
```bash
pip install numpy matplotlib
```

## How to Run
```bash
python lorenz.py
```
`bee_path_3d.py` is the filename of the script.

## Code Explanation
- **Parameters:** `a=10, b=28, c=2.667` - constants for Lorenz system  
- **Initial conditions:** starting point `(0, 1, 1.05)`  
- **Integration:** Euler's method with small time step `dt=0.01` over `5000` steps  
- **Plotting:** 3D plot with full path (blue line) and moving red point (bee) animated along the path  
- **Animation:** `FuncAnimation` updates the bee's position frame-by-frame

## Output
- Opens a window showing a 3D animated plot of the bee's trajectory based on Lorenz attractor dynamics.
