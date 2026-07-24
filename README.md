# Jane Street Puzzles Solutions: Advanced Game Theory & Optimization

This repository houses numerical solutions, theoretical analyses, and massive-scale simulations for advanced puzzles derived from **Jane Street** interview challenges. The primary focus is resolving sequential games (Stackelberg games), calculating Nash equilibria via Monte Carlo simulation using `Numba`, and optimizing strategies in stochastic environments.

## 🚀 Methodological Approach
The solution sets integrate:
-   **Game Theory:** Modeling decision sequences where players act with strategic foresight (e.g., *Robot Javelin*, *Capture the Flag*). This involves identifying Nash equilibria when opponents have partial information or react to your moves.
-   **Monte Carlo Simulation:** Extensive statistical sampling to approximate complex probability functions and map strategy spaces ($10^7 - 10^8$ iterations).
-   **Accelerated Numerical Computing:** Intensive use of the `Numba (njit)` compiler to minimize latency in critical loops.
-   **Numerical Derivative Optimization:** Finding extrema via numerical differentiation when analytical solutions are non-trivial or need empirical validation (e.g., Golden Section Search variants).

## 📂 Repository Structure & Problem Highlights

The project contains subdirectories for specific challenges:

| Subdirectory | Core Mechanism | Strategic Focus |
| :--- | :--- | :--- |
| **`march_2023_robot_long_jump/`** | Sequential games with thresholds ($U[0,1]$).<br>Goal: Maximize win probability given an opponent's threshold. | Simulating state trees accelerated by `Numba`. Visualizing 2D payoff surfaces to identify optimal response strategies and Nash reaction curves. |
| **`dec_2025_robot_javelin/`** | Games with partial information.<br>Goal: Define conditional mixed strategies (retoss vs. keep) and win probabilities. | Handling complex logic where a player observes the opponent's first move before acting. Analyzing asymmetric equilibria in re-tossing intervals. |
| **`april_2024_robot_capture_the_flag/`** | Spatial competition with variable radii ($r_A, e$) and angle ($\theta$).<br>Goal: Find optimal radius $e^*$. | Optimizing 1D functions via numerical bisection over stochastic win probabilities derived from polar/cartesian coordinate geometry. |

## ⚙️ Technical Requirements
To run simulations locally:
-   Python (>= 3.x)
-   NumPy, Matplotlib
-   Numba 

## 📖 How to Proceed
To explore specific solutions, navigate to their respective directories:
-   [Robot Long Jump (March 2023)](./march_2023_robot_long_jump/)
-   [Robot Javelin Throw (Dec 2025)](./dec_2025_robot_javelin/)
-   [Capture the Flag (April 2024)](./april_2024_robot_capture_the_flag/)

---
*Note: This repository is maintained for academic and professional preparation.*