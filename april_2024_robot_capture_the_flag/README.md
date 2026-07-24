# Robot Capture the Flag (April 2024) - Hybrid Optimization Solution

This document details the solution for the "Robot Capture the Flag" puzzle, a spatial competition problem where two agents (`Erin` and `Aaron`) compete to reach a randomly placed flag. The solution employs a **hybrid approach** combining analytical geometry with large-scale stochastic simulation.

## 🎯 Problem Definition
Two robots operate on a 2D plane:
1.  **The Flag:** Placed at a random location defined by polar coordinates $(r, \theta)$.
2.  **Erin (Player A):** Has a fixed radius $e$ and attempts to reach the flag from angle $\theta$. Her strategy involves moving along the angular coordinate.
3.  **Aaron (Player B):** Chooses an optimal starting position determined analytically based on Erin's radius $e$ to minimize his distance to the flag relative to hers.

The objective for Aaron is to maximize his win probability, while Erin seeks the radius $e^*$ that minimizes this probability (a Stackelberg game where Erin moves first).

## 🧮 Methodology: Analytical Geometry + Numerical Simulation
The solution bridges deterministic geometry with probabilistic simulation:

### 1. Analytical Derivation (Positioning)
Before running simulations, Aaron's optimal position is derived analytically to ensure the best possible chance of capture given Erin's fixed radius $e$:
-   **Coordinates:** The problem utilizes polar-to-Cartesian conversion to map random flag positions $(f_{polar})$ and player coordinates.
-   **Optimal Radius Formula ($a$):** Aaron computes his optimal distance parameter `a` using the formula:
    $$ a = \sqrt{2fe - e^2} $$
    (Valid only if $e < 2f$, otherwise he sets position to 0). This closed-form solution avoids searching for an optimal point computationally during every game instance.

### 2. Numerical Simulation (Probability & Optimization)
Since the flag location is stochastic, exact analytical calculation of win probability requires integrating arc where Aaron's probability is maximazed over all radii and then minimizing to obtain Erins optimal radius $e^*$. Instead:
-   **Monte Carlo Evaluation:** For a fixed Erin radius $e$, we simulate millions of games (`n_sims = 10^7`) to approximate the win probability function $P_A(e)$.
-   **Derivative Approximation via Bisection:** To find the optimal radius $e$ for Erin, we cannot simply differentiate an integral analytically in this context. Instead, we use a numerical derivative approach:
    -   Calculate central difference derivatives: $\frac{d P}{de} \approx \frac{P(e+h) - P(e-h)}{2h}$.
    -   Perform **Bisection Search** over the interval $[e_{min}, e_{max}]$ to find where the derivative changes sign (indicating a local minimum for Erin's opponent win rate).

## 💻 Code Structure
The implementation relies on `Numba` acceleration and coordinate geometry:
-   **Coordinate Transformations:** Efficient conversion between polar $(r, \theta)$ and Cartesian coordinates is handled by helper functions to calculate Euclidean distances ($d_{ef}, d_{af}$) rapidly.
-   **Stochastic Flag Placement:** Random generation of flag positions follows a uniform distribution in the unit disk (using $\sqrt{U[0,1]}$ for radius).
-   **Optimization Loop:** The `optimal_e_bis` function iteratively narrows down Erin's optimal size by sampling probabilities at small perturbations ($\pm h$) around the current estimate.

> **Note:** This approach demonstrates how analytical insight (fixing Aaron's position analytically) simplifies the simulation state space, allowing us to focus computational resources on optimizing only one variable: Erin's radius $e$.