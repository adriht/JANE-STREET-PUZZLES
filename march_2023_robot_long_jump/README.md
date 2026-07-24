# Robot Long Jump (March 2023) - Game Theory Solution

This document details the computational solution for the "Robot Long Jump" puzzle, a classic **Game Theory** problem modeling sequential competition between two robots (`A` and `B`) under stochastic uncertainty.

## 🎯 Problem Definition
Each robot must decide on a threshold ($x$) within the interval $[0, 1]$ at which to stop advancing and jump:
1. The **Robot A** selects its strategy (threshold).
2. **Robot B**, reacting to `A`'s move, also selects a threshold.
3. Both "advance" randomly from $0$ until their respective thresholds, adding a second stochastic distance upon landing.

The objective is to maximize the probability that one's final position exceeds the opponent's. This scenario models a **sequential game** (Stackelberg type), where optimal strategy depends on conditional probabilities given by the rival's threshold.

## 💻 Numerical Approach
Given that calculating the exact analytical equilibrium in this stochastic context can be non-trivial or computationally expensive, a purely **numerical approach** was adopted:

1.  **Strategy Grid:** A grid $N \times N$ is defined where axes represent Robot `A`'s and Robot `B`'s thresholds.
2.  **Massive Simulation (`large_sim`):** For each pair $(x_A, x_B)$ on the grid:
    *   A loop of $N_{games} = 10^5$ independent simulations is executed (using fixed seeds for reproducibility).
    *   Each iteration generates complete stochastic trajectories using **NumPy** accelerated by `Numba` (`@njit`).
3.  **Visualization:** Heatmaps are generated where the tone indicates Robot A's win probability ($P_A(x_A, x_B)$).

## ⚠️ Analysis of Results: Numerical vs Theoretical

It is crucial to note that obtained results are statistical approximations. **The final numerical result closely aligns with the theoretical solution (Nash equilibrium) but rarely reaches it exactly.**

*   **Why?**
    *   Due to inherent noise in Monte Carlo simulations, especially when $x_A \approx x_B$ and games enter recurrent states or ties.
    *   Convergence to the exact theoretical solution is asymptotic; with finite samples ($10^5 - 10^7$), there will always be dispersion around purely analytical solutions.
    *   At boundaries where robots choose extreme or symmetric thresholds, small rounding errors and stochastic variance can slightly deviate results from theoretically predicted exact values like $P_A=0.5$.

## 📦 Code Structure
- `long_jump()`: Simulates a single stochastic move up to a given threshold and generates the final position.
- `single_game()`: Decision logic for determining the winner in A vs B, handling ties with equiprobable probability ($0.5$).
- `large_sim()`: Aggregates results over the complete grid using fixed random seeds.

> **Note:** Scripts utilize Numba to compile critical functions (`long_jump`, `single_game`) and significantly reduce execution time for simulation loops compared to pure Python.