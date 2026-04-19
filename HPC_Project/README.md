# HPC Optimization Project

## Overview
This project demonstrates how data structure optimization and memory access patterns impact performance in High-Performance Computing (HPC).

It is based on concepts from:
*“An Empirical Study of HPC Performance Bugs”*

---

## What It Tests
The program compares three approaches:

- **Random Access** – Slowest (poor cache usage)
- **Sequential Access** – Faster (better memory locality)
- **NumPy Optimized** – Fastest (contiguous memory + vectorization)

---

## Results

| Method             | Time (seconds) |
|-------------------|---------------|
| Random Access     | 0.8481        |
| Sequential Access | 0.0224        |
| NumPy             | 0.0025        |

---

## Key Takeaway
Performance is heavily affected by how data is accessed in memory.  
Better memory locality and optimized libraries lead to significant speed improvements.

---

## How to Run

1. Install NumPy:
pip install numpy

2. Run the script:
python optimization_test.py