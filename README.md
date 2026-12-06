# Lenia Continuum Probe: Smooth Kernel Convolutions, Growth Thresholds, and Soliton Persistence

A research simulation in Java paired with Python analysis instrumentation investigating how continuous spatial kernels and nonlinear growth mappings give rise to coherent, self-propelling mesoscale structures (solitons) without discrete grid snapping or binary cell states.

This project is designed as a focused empirical probe into continuous dynamical systems: generating high-throughput deterministic lattice trajectories in Java while using Python to sweep growth parameters, classify phase regimes, and track structural persistence across continuous density fields.

---

## Research Thesis & The Continuous Emergence Bet

Discrete cellular automata like Conway's Game of Life rely on brittle binary state flips and rigid neighborhood counts, which often obscure how coherent structures survive smooth perturbations. By relaxing both state space and spatial neighborhoods into continuous fields—where cells hold scalar densities in $[0, 1]$ and integrate local activity through normalized radial kernels, nonlinear growth rules can stabilize localized waves that move, deform, and self-repair across a periodic lattice.

This repository treats Lenia not merely as a visual toy, but as a controlled testbed for **phase-boundary mapping**: testing how narrow the stability basin is for motile solitons, how growth bandwidth shapes persistence versus dissipation, and what macro-observables cleanly separate coherent locomotion from global explosion or extinction.

---

## Mathematical Formulation

### 1. Spatial Domain & Field State
The system evolves on a two-dimensional periodic torus lattice $\Lambda = \{0, \dots, N-1\}^2$ in discrete ticks $t \in \mathbb{N}$. At tick $t$, each lattice site $\mathbf{x} \in \Lambda$ holds a continuous scalar activation state:

$$A_t(\mathbf{x}) \in [0, 1]$$

### 2. Smooth Radial Kernel & Neighborhood Potential
Spatial coupling is governed by a radially symmetric, non-negative ring kernel $K$ with finite support radius $R > 0$. For Euclidean torus distance $r = \lVert \mathbf{x} - \mathbf{y} \rVert_{\Lambda}$, the unnormalized shell profile is:

$$\tilde{K}(r) = \begin{cases} \exp\!\left(-\dfrac{(r/R - \beta)^2}{2\alpha^2}\right) & \text{if } 0 < r < R \\ 0 & \text{otherwise} \end{cases}$$

where $\beta \in (0, 1)$ sets the shell peak radius and $\alpha > 0$ sets the shell width. The kernel is normalized so its discrete lattice weights sum to unity:

$$K(\mathbf{x}) = \frac{\tilde{K}(\lVert \mathbf{x} \rVert)}{\sum_{\mathbf{y} \in \Lambda} \tilde{K}(\lVert \mathbf{y} \rVert)}, \qquad \sum_{\mathbf{x} \in \Lambda} K(\mathbf{x}) = 1$$

At tick $t$, the local neighborhood potential $U_t(\mathbf{x}) \in [0, 1]$ is computed via periodic 2D convolution:

$$U_t(\mathbf{x}) = (K * A_t)(\mathbf{x}) = \sum_{\mathbf{y} \in \Lambda} K(\mathbf{x} - \mathbf{y})\, A_t(\mathbf{y})$$

### 3. Nonlinear Growth Mapping & State Integration
Neighborhood potential drives local density change through a smooth Gaussian growth function $G : [0, 1] \to [-1, 1]$:

$$G(u) = 2 \exp\!\left(-\frac{(u - \mu)^2}{2\sigma^2}\right) - 1$$

where:
- $\mu \in (0, 1)$ is the target neighborhood density maximizing growth ($G(\mu) = +1$).
- $\sigma > 0$ is the growth bandwidth controlling tolerance around $\mu$.

Cell states advance via forward Euler integration with temporal step scale $T > 0$, clamped to $[0, 1]$:

$$A_{t+1}(\mathbf{x}) = \operatorname{clip}\!\left(A_t(\mathbf{x}) + \frac{1}{T}\, G\big(U_t(\mathbf{x})\big),\; 0,\; 1\right)$$

---

## Core Experimental Observables

To evaluate whether a given parameter tuple $(\mu, \sigma, R, T)$ sustains coherent structure rather than trivial collapse or saturation, each run logs time-series telemetry for Python post-processing:

- **Total Field Mass:** $M(t) = \sum_{\mathbf{x} \in \Lambda} A_t(\mathbf{x})$, tracking conservation, slow dissipation, or runaway saturation.
- **Periodic Center of Mass & Drift Speed:** Torus-unwrapped centroid trajectory $\mathbf{x}_{\text{COM}}(t)$ and mean translation speed $\bar{v}_{\text{COM}}$ to distinguish stationary breathers from motile solitons.
- **Effective Radius of Gyration:** $R_g(t)$, measuring spatial localization versus diffusive spreading across the lattice.
- **Empirical Phase Classification:** Automated partitioning of $(\mu, \sigma)$ parameter sweeps into four regimes: *Extinction*, *Global Saturation*, *Stationary/Oscillating Breather*, and *Motile Soliton*.
