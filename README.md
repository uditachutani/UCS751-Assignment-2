# UCS751: Modeling and Simulation — Assignment 2

**Name:** Udita Chutani  
**Roll number:** 102303581

Complete worked solutions to Questions 1–5, with reproducible numerical calculations.

**Question paper:** [Assignment 2, course repository](https://github.com/psrana/Assignment-for-UCS751---Modeling-and-Simulation/blob/main/Assignment-2.pdf)

## Files and reproduction

- `README.md`: calculations, tables, derivations, and conceptual answers.
- `solution.py`: Python implementation and verification checks.
- `results/`: generated CSV tables and `summary.json` containing unrounded results.

Run with Python 3.10 or later; no external packages are required:

```bash
python solution.py
```

The script regenerates `results/` relative to its own location. All streams and demands are the supplied assignment data. Final displayed answers are rounded; calculations retain full precision.

## Question 1 — (M,N) periodic-review inventory

### (a) Twelve-day simulation

M = 12 units, N = 4 days. Deliveries arrive **before that day's demand**, and review takes place **after that day's demand**. An end-of-day order on day d arrives at the beginning of day d + L + 1. Beginning inventory in the table includes the day's receipt.

For each day:

- Beginning = previous ending + receipt.
- Satisfied demand = min(beginning, demand).
- Ending = max(0, beginning − demand).
- Lost sales = max(0, demand − beginning); they are not backlogged.
- On review days, order Q = max(0, M − inventory position), where inventory position = ending on-hand + outstanding orders. There are no earlier outstanding orders at any review in this trace.

| Day | Received | Beginning | Demand | Satisfied | Ending | Lost sales | Order Q | Lead L | Arrival day |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 12 | 4 | 4 | 8 | 0 | 0 | — | — |
| 2 | 0 | 8 | 2 | 2 | 6 | 0 | 0 | — | — |
| 3 | 0 | 6 | 3 | 3 | 3 | 0 | 0 | — | — |
| 4 | 0 | 3 | 2 | 2 | 1 | 0 | 11 | 1 | 6 |
| 5 | 0 | 1 | 3 | 1 | 0 | 2 | 0 | — | — |
| 6 | 11 | 11 | 4 | 4 | 7 | 0 | 0 | — | — |
| 7 | 0 | 7 | 1 | 1 | 6 | 0 | 0 | — | — |
| 8 | 0 | 6 | 2 | 2 | 4 | 0 | 8 | 2 | 11 |
| 9 | 0 | 4 | 5 | 4 | 0 | 1 | 0 | — | — |
| 10 | 0 | 0 | 3 | 0 | 0 | 3 | 0 | — | — |
| 11 | 8 | 8 | 2 | 2 | 6 | 0 | 0 | — | — |
| 12 | 0 | 6 | 1 | 1 | 5 | 0 | 7 | 0 | 13 |
| **Total** | **19** | | **32** | **26** | **46** | **6** | **26** | | |

The final order has zero lead time but arrives on **day 13**, since the specified rule is d + L + 1. It is pending at the end of the simulated horizon.

### (b) Inventory measures and cost

Mean ending inventory = 46/12 = **3.8333 units**.

Demand service level (unit fill rate) = satisfied units / total requested units = 26/32 = **0.8125 = 81.25%**. This is not the proportion of days without a stockout.

Charge holding cost on each day's ending stock and ordering cost when the order is placed:

| Cost component | Calculation | Cost |
|---|---|---|
| Ordering | 3 orders × ₹120 | ₹360 |
| Holding | 46 unit-days × ₹3 | ₹138 |
| Lost sales | 6 units × ₹25 | ₹150 |
| **Total over 12 days** | **360 + 138 + 150** | **₹648** |

The day-12 order is included because it is placed within the horizon, even though receipt is on day 13. No purchasing cost or day-13 holding cost is specified, so neither is added. A conservation check gives initial inventory 12 + receipts 19 = sales 26 + final on-hand 5.

### (c) Disadvantages versus inherent limitations

**Disadvantages** are practical burdens: developing and debugging a credible model takes time and expertise; collecting input data can be expensive; many replications may require substantial computation; explaining and maintaining the model adds effort. Better tooling, data, and computing resources can reduce these burdens.

**Inherent limitations** concern what simulation can establish. A simulation answers questions about its model and assumptions, not automatically about the real system. Finite stochastic runs produce estimates with uncertainty rather than exact universal answers. Running selected scenarios does not by itself prove that a policy is globally optimal. Unmodeled mechanisms and poor assumptions cannot be repaired simply by running the model longer. Validation and sensitivity analysis are therefore necessary when using results for decisions.

## Question 2 — Testing a pseudo-random sequence

### (a) Chi-square uniformity test

H₀: values have a Uniform(0,1) marginal distribution, so each of four bins has probability 0.25. H₁: the bin probabilities differ. With N = 20, each expected count is Eᵢ = 20/4 = 5.

| Interval | Values in bin | Observed Oᵢ | Expected Eᵢ | (Oᵢ−Eᵢ)²/Eᵢ |
|---|---|---|---|---|
| [0.00, 0.25) | 0.23, 0.14, 0.19 | 3 | 5 | 0.8 |
| [0.25, 0.50) | 0.32, 0.45, 0.38, 0.42, 0.28 | 5 | 5 | 0.0 |
| [0.50, 0.75) | 0.58, 0.74, 0.61, 0.67, 0.50, 0.71, 0.63 | 7 | 5 | 0.8 |
| [0.75, 1.00] | 0.89, 0.82, 0.91, 0.85, 0.77 | 5 | 5 | 0.0 |

**χ²₀ = 1.6**, with df = 4 − 1 = 3 because no distribution parameters are estimated. Since **1.6 < 7.815**, fail to reject H₀ at α = 0.05. The sample is consistent with the specified four-bin uniformity test. Expected counts are at the usual minimum of 5, so this is a coarse small-sample screen.

### (b) Runs up and down

Write '+' if the next value is greater and '−' if it is smaller. There are 19 comparisons and no ties:

```text
+ + + - + - - + + + - - + + - - + + -
```

Grouping consecutive identical signs gives:

```text
+++ | - | + | -- | +++ | -- | ++ | -- | ++ | -
```

Thus the observed number of runs is **a = 10**. For N = 20 observations, the runs-up-and-down normal approximation uses

**μₐ = (2N−1)/3 = 13**, and **σₐ² = (16N−29)/90 = 291/90 = 3.233333**.

Therefore **Z₀ = (a−μₐ)/σₐ = (10−13)/√3.233333 = −1.6684**.

H₀: successive observations are independent (under the identical continuous-distribution assumption used by the test). H₁: they exhibit dependence detectable through up/down runs. Since **|Z₀| = 1.6684 < 1.96**, fail to reject independence at α = 0.05 using the requested approximation, without a continuity correction.

The sample has fewer directional runs than expected, but the difference is not significant at the given cutoff. This is the **up/down runs test**, not the different runs-above/below-the-median test.

### (c) Interpretation and modern generators

Failure to reject means these statistics did not find sufficiently strong evidence against their null hypotheses. It does not prove the hypotheses: twenty observations have limited power, and these two tests cannot detect every form of nonuniformity or dependence. A deterministic finite-state PRNG eventually repeats and is not a source of mathematical independence for an unlimited sequence.

Compared with small-state classical LCGs, MT19937 has a very long period **2¹⁹⁹³⁷ − 1** and 623-dimensional equidistribution at 32-bit accuracy. These properties are useful for large simulation workloads, although they do not prove every application safe and MT19937 is not cryptographically secure. See the [Mersenne Twister authors' project](https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/emt.html).

## Question 3 — Special and transformation methods

### (a) Box–Muller normal generation

For independent uniforms U₁ = 0.25 and U₂ = 0.60:

**Z₁ = √(−2 ln U₁) cos(2πU₂)**,  
**Z₂ = √(−2 ln U₁) sin(2πU₂)**.

The radius is √(−2 ln 0.25) = 1.665109 and the angle is 1.2π radians. Hence:

- **Z₁ = −1.347102**.
- **Z₂ = −0.978727**.

For N(μ = 50, σ² = 64), σ = 8, so Xᵢ = 50 + 8Zᵢ:

- **X₁ = 39.223187**.
- **X₂ = 42.170187**.

Under independent uniform inputs, the transform produces two independent standard normal variates; the affine transformation preserves independence.

### (b) Poisson product method

For λ = 1.5 arrivals in one hour, set threshold L = e^(−1.5) = 0.22313016. Starting with product P = 1, multiply successive remaining uniforms until P ≤ L. If k uniforms were consumed, return **N = k − 1**.

| k | Uniform | Cumulative product | Decision |
|---|---|---|---|
| 1 | 0.45 | 0.450000 | Continue |
| 2 | 0.72 | 0.324000 | Continue |
| 3 | 0.90 | 0.291600 | Continue |
| 4 | 0.55 | 0.160380 | Stop: product < 0.22313016 |

Thus **N = 4 − 1 = 3 arrivals**. The final uniform represents the arrival interval crossing the hour boundary, so it is not counted as an arrival within the hour. Equivalently, sums of −ln(U) cross 1.5 at the fourth exponential increment.

### (c) Weibull inversion and Erlang convolution

For F(x) = 1 − exp[−(x/α)^β], x ≥ 0, with scale α > 0 and shape β > 0:

U = F(x) ⇒ −ln(1−U) = (x/α)^β ⇒ **X = α[−ln(1−U)]^(1/β)**.

For independent phase durations Eⱼ ~ Exp(λ), an Erlang-k variate is the sum X = Σⱼ₌₁ᵏ Eⱼ. Using Eⱼ = −ln(Uⱼ)/λ with independent Uⱼ gives:

**X = −(1/λ) Σⱼ₌₁ᵏ ln(Uⱼ) = −(1/λ) ln(∏ⱼ₌₁ᵏ Uⱼ).**

Thus the mathematical product formulation needs k independent uniforms and one logarithm. Using ∏(1−Uⱼ) instead is the equivalent direct inverse-CDF convention. For large k, summing logarithms is numerically safer because the product can underflow. Erlang-k has mean k/λ and variance k/λ²; k is a positive integer.

## Question 4 — Automata, Petri nets, and traffic

### (a) Parking-ticket Moore machine

A DFA defines state transitions and acceptance; a Moore machine additionally defines a state-output map. Use the requested DFA five-tuple **M = (Q, Σ, δ, q₀, F)** and attach output map λₒ:

- Q = {q₀, q₅, q₁₀, q₁₅, q₂₀, q₂₅}.
- Σ = {5, 10}, representing coin denominations in rupees.
- Initial state q₀; accepting/dispensing states F = {q₂₀, q₂₅}.
- δ and λₒ are given in the complete table below.

States below ₹20 record current credit. q₂₀ emits one pass with no change; q₂₅ emits one pass and ₹5 change. Distinct terminal states are necessary because a Moore output depends only on the state.

**Reset convention:** dispensing output is acted on once when entering a dispensing state. Its credit is then cleared; the next coin starts the next transaction. Accordingly, terminal-state transitions below behave like transitions from q₀. This defines all transitions over Σ without adding an unspecified reset symbol.

| State | Meaning | Next on ₹5 | Next on ₹10 | Pass output | Change output |
|---|---|---|---|---|---|
| q₀ | ₹0 credit | q₅ | q₁₀ | 0 | ₹0 |
| q₅ | ₹5 credit | q₁₀ | q₁₅ | 0 | ₹0 |
| q₁₀ | ₹10 credit | q₁₅ | q₂₀ | 0 | ₹0 |
| q₁₅ | ₹15 credit | q₂₀ | q₂₅ | 0 | ₹0 |
| q₂₀ | Dispense; payment ₹20 | q₅ | q₁₀ | 1 | ₹0 |
| q₂₅ | Dispense; payment ₹25 | q₅ | q₁₀ | 1 | ₹5 |

Example: ₹10, ₹5, ₹10 takes q₀ → q₁₀ → q₁₅ → q₂₅, dispensing a pass and returning ₹5. ₹10, ₹10 takes q₀ → q₁₀ → q₂₀ and returns no change. The five-tuple's final-state set records dispensing states; the output map describes the machine's actual pass/change behavior over repeated transactions.

### (b) Petri-net behavioral properties

- **k-boundedness:** for every reachable marking M and every place p, M(p) ≤ k. A net is bounded if some finite global k exists.
- **Safeness:** 1-boundedness; every place has at most one token in every reachable marking.
- **Liveness:** from every reachable marking, for each transition t there exists some future firing sequence that enables t. A live transition never becomes permanently impossible. This is stronger than merely having some transition enabled.
- **Deadlock:** a reachable marking at which no transition is enabled. A net is deadlock-free if no such marking is reachable; deadlock-freedom alone does not imply every transition is live.

**Concurrency** means transitions can occur independently with enough input tokens for their joint occurrence. **Conflict** means alternatives compete for insufficient shared tokens: firing one may disable the other. For example, two entry transitions competing for a single mutex token are in conflict, although each is individually enabled before either fires. Merely sharing a place does not always imply conflict if sufficient tokens are available.

### (c) Nagel–Schreckenberg update

There are 12 cells indexed 0–11 with periodic boundaries. Initial vehicles are at positions 1, 5, 9 with speeds 3, 2, 4. Each has **three empty cells ahead**, including the wraparound gap from 9 through 10, 11, 0 to the vehicle at 1.

Use the old positions for all gaps and apply these stages synchronously:

1. Acceleration: v ← min(v+1, 4).
2. Braking: v ← min(v, number of empty cells ahead).
3. Randomisation: if selected to dawdle, v ← max(v−1, 0). Only vehicle 2 is selected in the supplied realization, with p = 0.25.
4. Motion: x ← (x+v) mod 12.

| Vehicle | Old cell | Old v | Empty gap | Accelerated v | Braked v | After randomisation | New cell |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3 | 3 | 4 | 3 | 3 | **4** |
| 2 | 5 | 2 | 3 | 3 | 3 | 2 | **7** |
| 3 | 9 | 4 | 3 | 4 | 3 | 3 | **0** |

The updated labeled positions are **(4, 7, 0)** with speeds **(3, 2, 3)**. Sorted by road position, occupied cells are **0, 4, 7**.

Randomisation represents driver fluctuations and hesitation even without a fixed obstacle. A small random slowdown can propagate backward as following vehicles brake, producing stop-and-go waves or phantom jams. It provides the stochastic mechanism for spontaneous breakdown of otherwise regular flow in this model. The specified dawdling outcome is applied directly; there is no need to draw extra random numbers for this trace.

## Question 5 — Batch means, antithetic variates, and V&V

### (a) Batch-means confidence interval

The 5,000-minute warm-up has already been removed. Use the eight remaining batch means as observations; the degrees of freedom are 8 − 1 = 7, not the number of minutes simulated.

**x̄ = (3.1 + 2.7 + 3.4 + 2.9 + 3.6 + 2.8 + 3.2 + 3.1)/8 = 3.1 minutes.**

The squared deviations sum to 0.64. Therefore:

- Sample variance sᵦ² = 0.64/7 = **0.09142857 min²**.
- Sample standard deviation sᵦ = **0.30237158 minutes**.
- Standard error = sᵦ/√8 = **0.10690450 minutes**.
- Half-width = 2.365 × 0.10690450 = **0.25282913 minutes**.

The approximate **95% CI is 3.1 ± 0.252829 = [2.8472, 3.3528] minutes**.

This Student-t procedure assumes the post-warm-up batch means are approximately independent and normally distributed with common variance. Long enough batches and adequate warm-up are necessary; these cannot be verified from eight reported means alone. Under repeated experiments meeting the assumptions, the procedure covers the fixed true steady-state mean approximately 95% of the time.

### (b) Antithetic variates

Let X⁽¹⁾ and X⁽²⁾ each have variance σ² and correlation ρ. Their covariance is ρσ². For their pair average Y:

**Var(Y) = Var[(X⁽¹⁾+X⁽²⁾)/2]**  
**= (1/4)[Var(X⁽¹⁾) + Var(X⁽²⁾) + 2Cov(X⁽¹⁾,X⁽²⁾)]**  
**= (1/4)[2σ² + 2ρσ²] = (σ²/2)(1+ρ).**

Two independent runs have pair-average variance σ²/2. Thus antithetic sampling strictly improves precision at the same two-run cost when **ρ < 0**; ρ = 0 gives no change, and ρ > 0 is worse.

Construct X⁽¹⁾ = f(U₁,…,U_d) and X⁽²⁾ = f(1−U₁,…,1−U_d), with independent uniform coordinates and finite second moments. A sufficient condition for **non-increasing variance** is that f is coordinatewise monotone, with a fixed monotonic direction in each coordinate. Then the responses move in opposite directions as each input changes, giving Cov(X⁽¹⁾,X⁽²⁾) ≤ 0. Strict reduction additionally requires genuinely negative covariance; a constant response, for example, yields equality. For a nonmonotone response, pairing U with 1−U is not a guarantee of reduction.

### (c) Verification versus validation

**Verification asks whether the simulator correctly implements the intended model.** Two concrete techniques are:

1. Trace a small deterministic example event by event and compare its event times, state transitions, and outputs with an independently calculated hand simulation.
2. Run assertions and component tests for conservation and logic: inventory received must equal sales plus change in stock, queue length cannot be negative, and event times cannot move backward. Exercise boundary cases such as zero demand and simultaneous events.

**Validation asks whether the model is sufficiently accurate for its intended real-world use.** Two concrete techniques are:

1. Compare predictions with held-out observations from the real system under matching conditions, using uncertainty intervals and prespecified accuracy tolerances rather than tuning and evaluating on the same data.
2. Conduct structured face-validation with domain experts: review assumptions, distributions, routing rules, and event animations/traces for realism, including unusual but plausible operating conditions.

Passing verification does not establish realism. Validation is purpose-specific: a model adequate for average daily demand may be inadequate for rare extreme shortages.

## Verification

The script checks daily and horizon-wide inventory conservation, demand conservation, complete allocation of observations to bins, collision-free traffic motion, and payment/change conservation on every possible one-transaction coin path. All checks pass with the supplied inputs. No real-world validation data are claimed.
