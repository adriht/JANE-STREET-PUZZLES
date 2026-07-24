# Robot Javelin Throw (Dec 2025) - Hybrid Analytical & Numerical Solution

This document details the solution for the "Robot Javelin" puzzle, a sophisticated **Game Theory** problem involving sequential moves with partial information. This challenge requires defining strategies based on specific intervals derived analytically to maximize winning probability against an informed opponent.

## 🎯 Problem Definition
Two robots (`A` and `B`) throw javelins randomly within the interval $U[0, 1]$. The game follows a **Stackelberg** dynamic where Robot `B` observes or reacts to specific aspects of Robot `A`'s strategy:
1.  If `A` rethrows after failing on its first attempt (below threshold), `B` knows this and adjusts their throw count accordingly.
2.  The optimal strategy for `A` involves mixed strategies defined by precise mathematical thresholds where the decision to "keep" or "rethrow" changes abruptly.

## 🧮 Methodology: Analytical + Numerical Hybrid
Unlike purely numerical approaches, this solution combines **analytical derivations** with computational simulation (`large_sim`).

### 1. Analytical Derivation (The Logic)
Prior to coding, the optimal thresholds were derived manually using calculus and game-theoretic reasoning:
-   **Threshold $t_{A1} = 7/12$:** The critical point where `A`'s strategy shifts from "always rethrowing" to a conditional mix. Below this value, `A` *must* rethrow to maintain equilibrium against optimal play from `B`.
-   **Threshold $t_{A2} = (\sqrt{5}-1)/2$:** The golden-ratio-related point where the cost of another throw outweighs the benefit of a higher score given `B`'s constraints.
-   **Threshold for B above threshold $t_{A2}:** Derived as half the expected value condition: $0.5 * (t_{A2}^2 + 1)$.

These analytical bounds define the logic inside the code (`if A1 < first_threshold...`). The simulation simply executes these deterministic rules under stochastic inputs.

### 2. Numerical Simulation
The `large_sim` function runs $10^8$ iterations to estimate the exact winning probability of Robot `A`. While the strategy structure is analytical, the *value* of the win probability ($P_{win} \approx 0.47...$) is computed numerically.

## 💻 Code Structure
The code relies on a single complex function `game_single` implemented with Numba (`@njit`) for speed:
-   **Random Generation:** Pure uniform distribution $U[0,1]$.
-   **Conditional Logic:** The core of the solution is the nested `if/elif/else` blocks that strictly follow the analytical thresholds derived earlier.
    -   If A rethrows $\rightarrow$ B knows and reacts optimally ($< 0.5$).
    -   If A keeps (and looks like a thrower) $\rightarrow$ B assumes optimal strategy based on misperception or correct inference depending on the threshold crossed.

> **Note:** This problem illustrates how analytical insight simplifies complex code structures by reducing state space complexity, while simulation provides the final metric of performance under uncertainty.