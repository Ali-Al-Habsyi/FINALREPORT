\clearpage

# Summary

The Prime proposal asks how a machine can decide where to look, represent what it observes, and use the result to choose its next measurement. The research repository provides a finite starting model with a camera, a changing scalar field, a convolutional–recurrent observer, and a reinforcement-learning navigation policy. This report solves several finite versions of that problem and states the assumptions that make the results possible.

| Problem | Result |
|:---|:---|
| Single-camera active observation | A model-informed finite-horizon rollout gained **0.0690** in mean return over the strongest stationary Fourier baseline in 2D. The 3D interval included zero. |
| Coordinated observation | Two cameras making joint choices reduced loss by **39.7%** in the nominal 2D simulator relative to independent choices with the same shared observer. The nominal 3D comparison was inconclusive. |
| Representation selection | With the scene family hidden, an online mixture cut loss on a calibrated shift from **0.06156 to 0.00431** in 2D and **0.04916 to 0.000719** in 3D relative to the fixed nominal model. A different unmodeled shift remained difficult. |
| Cyclic networks | Linear equilibria, gradients for contractive nonlinear graphs, and a partial-observation rank criterion have explicit solutions. The experiments show both an identifiable sparse graph and an ambiguous dense graph. |
| StarSystem and continuum | Validation-selected interlinks improved wide-lens inference in three of four runs. Full column rank gives recovery within a finite-dimensional continuum model. Smooth fields without a model restriction can agree at every sampled point and differ elsewhere. |

The finite solutions depend on the tested sensing, field, and graph assumptions. The original program’s general Omni-Intelligence objective and the open mathematical conjectures referenced in the proposal remain unresolved.

# Inputs and scope

The inputs are the tracked files at four pinned revisions. [SOURCES.md](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/SOURCES.md) records each file path, byte count, and Git blob hash. The research snapshot includes the 32-page proposal, four supporting PDFs, and the simulator, learning code, and tests. The website’s proposal is byte-identical to the research copy.

| Repository | Revision | Role |
|:---|:---|:---|
| [CREATION-CONSTRUCTION-CYCLE-2-PRIME](https://github.com/Ali-Al-Habsyi/CREATION-CONSTRUCTION-CYCLE-2-PRIME/tree/91bf3f655f70fdc24821dd93e531914dd456beb6) | `91bf3f6` | Original problem, observation loop, cyclic graph notes and first simulation |
| [Ali-Al-Habsyi.github.io](https://github.com/Ali-Al-Habsyi/Ali-Al-Habsyi.github.io/tree/0d0f17c149e93ed54046209737f7a9dd72abc8a2) | `0d0f17c` | Public architecture and roadmap, plus the published policy comparisons |
| [TESTTEST3001](https://github.com/Ali-Al-Habsyi/TESTTEST3001/tree/5b8bfa84d2d365d245bc96519bb896d3f3956e1a) | `5b8bfa8` | Single-camera rollout, cyclic derivatives and weight recovery, StarSystem routes, mathematical corrections |
| [TESTTEST3002](https://github.com/Ali-Al-Habsyi/TESTTEST3002/tree/7b719a24a76a752c0e554bf8aa6f26b6b183772e) | `7b719a2` | Coordinated camera decisions, fitted representations, supervised transfer, partial graph recovery |

Proposal pp. 1–9 define the preliminary learning and navigation loop. Pages 10–12 give the elementary examples. Pages 13–16 describe multiple observers, extensions to simulation, and the five-domain StarSystem. Pages 16–32 develop the continuum motivation and list the mathematical agenda. The companion notes develop the graph equations and repeated substitutions. The archived [single-camera and graph derivations](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/BASELINE.md) and [coordination derivations](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/COORDINATION.md) retain the fuller source mappings.

# The single-camera observation problem

## Original CrossDL and WalkerDRL

A virtual camera receives a time and position, a visibility mask, a noisy reading, and interference telemetry. It can move or change between a wide and a focused lens. A CNN–GRU encodes recent frames, reconstructs the local patch, and predicts the next value at the current center. The PPO actor–critic receives the observer’s latent features and predictions. Training and evaluation use simulator labels. The policy receives no clean field.

The four fresh CPU reruns in TESTTEST3001 retain the published pattern that PPO beats random actions. PPO tied or trailed the best stationary control in each rerun. Returns differed numerically from the website values. The precise comparison, chosen architectures, and observer MSEs appear in the numerical appendix. It records the two seeds and both dimensions.

## A finite observation and planning solution

The simulator’s three known sinusoidal modes have episode-specific phases. Expanding the sine and cosine addition formulas gives six unknown coefficients $\theta$ and a fixed feature row $h(x,t)$ with $f(x,t)=h(x,t)^\top\theta$. The reference Gaussian prior matches the zero mean and variance $A^2/2$ of the coefficients for a mode of amplitude $A$. The true coefficient pairs are constrained to circles by their fixed amplitudes.

Let $H$ contain the feature rows for visible cells, $y$ the readings, and $R$ their diagonal noise covariance from the observed interference and lens. With precision $P$ and information vector $\eta$, every synchronized batch gives
\[
P^+=P+H^\top R^{-1}H,\qquad
\eta^+=\eta+H^\top R^{-1}y,\qquad
\hat\theta=(P^+)^{-1}\eta^+.
\]
The posterior stays well defined because the prior precision is positive definite. Reconstruction and the next-center forecast evaluate the same basis at the required positions and times. A separate fit from interference telemetry estimates the candidate noise level. The agent receives the geometry and trained or calibrated model and relies on past readings for hidden episode parameters.

The source reward with weighted error reduction, absolute loss, and action fees telescopes over the episode into
\[
\sum_{t=1}^T r_t=a(L_0-L_T)-b\sum_{t=1}^T L_t-\sum_{t=1}^T c_t.
\]
The rollout computes expected costs for each legal first action and both possible stationary tail lenses, averaging over motion slip. It executes one action then replans. The target is the local patch plus a quarter-weighted next-center forecast. The remaining-horizon objective gives a precise solution within the chosen candidate family. The one-step policy and all fixed baselines use the same Fourier observer.

## Held-out outcomes

Each seed and dimension used 24 held-out scenarios. The paired estimates use 48 episodes per dimension and 4,000 percentile bootstrap resamples. Positive values favor the rollout.

| Dimension | Comparison | Mean return gain | Paired 95% interval |
|:---|:---|---:|---:|
| 2D | Stationary wide | 0.06901 | [0.03940, 0.10266] |
| 2D | One-step | 0.02353 | [0.00879, 0.04025] |
| 3D | Stationary wide | 0.00349 | [−0.00051, 0.01030] |
| 3D | One-step | 0.00085 | [−0.00073, 0.00277] |

The best matched stationary policy used the wide lens. Mean gains over random were 0.30149 in 2D and 0.29556 in 3D. Gains over stationary focused were 0.19052 and 0.18751. Depth changed on about 0.26% of 3D rollout steps in each seed group. The matched comparisons isolate a policy change within the Fourier observer family. The published PPO scores come from a different representation. [Raw single-camera data](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/results/active-episodes.csv)

# Learned representations and joint sensing

## Calibration

TESTTEST3002 learns the representation from complete simulator training trajectories. The centered trajectory matrix has singular value decomposition $U\operatorname{diag}(s)V^\top$. For $n$ training episodes, the columns of $H=V_k\operatorname{diag}(s_k)/\sqrt{n-1}$ scale the retained directions to match the empirical covariance. The reference model is $f=\mu+H\theta$ with $\theta\sim\mathcal N(0,I)$. A relative singular-value cutoff of $10^{-6}$ finds rank six in nominal training and rank eight in training with a fourth sinusoid. Hidden test scenes are evaluated from noisy local views. The scene geometry and interference law are supplied.

## Coordinated actions

Two cameras share pre-generated sensor noise. If they see the same cell at the same tick through the same lens, they see the same noisy value. The belief uses the union of (tick, lens, cell) keys. Independent lens channels can both contribute at the same cell. Add information for both camera windows and subtract the intersection, which prevents the covariance from becoming falsely narrow.

Let $A(a)$ be the candidate joint information increment and let $Q$ be the target Gram matrix over all cells in the next and following frames. With the same frame size $N$ and forecast weight $0.25$,
\[
Q=(H_{t+1}^\top H_{t+1}+0.25H_{t+2}^\top H_{t+2})/N,\qquad
\mathcal L(a)=\operatorname{tr}\bigl(Q(P+A(a))^{-1}\bigr).
\]
The coordinator enumerates 100 planar or 196 volumetric action pairs, weights each of the four independent slip outcomes, and adds requested move and focus costs. Enumerating the finite set attains the minimum expected one-step cost under the estimated noise model. The independent control uses the same belief and fuses both readings after the action. Each camera chooses its action using its own anticipated marginal measurement. Four fixed controls cover all ordered stationary lens pairs. Lower loss is better for these team studies.

When sensing time can be allocated continuously across independent views, let $t_i$ be the time assigned to view $i$ and $A_i$ its information per unit time. A stationary budget $\sum_i t_i \le B$ with $t_i\ge0$ gives precision $P=P_0+\sum_i t_iA_i$. For $Q=CC^\top$, the objective $\operatorname{tr}(QP^{-1})$ is convex in the allocation. Introduce $Z$ and require the block matrix with rows $(P,C)$ and $(C^\top,Z)$ to be positive semidefinite. By the Schur complement, minimizing $\operatorname{tr}(Z)$ gives the original objective. Discrete travel and slip enter the sequential problem separately.

## Results and transfer

In each dimension, two disjoint calibration sets had 32 episodes each. Forty-eight held-out scenarios ran for ten measurement steps, half with forced same-start cameras. In the nominal 2D field, mean joint loss was 0.002449 and independent loss was 0.004060. The difference of 0.001611 has interval [0.000599, 0.002796]. Mean duplicate fraction fell from 29.0% to 9.8%. Most of the 2D improvement came from the forced same-start subgroup. The nominal 3D difference was −0.00000329, with interval [−0.0000877, 0.0000786], despite fewer duplicate readings.

The expanded basis lowered joint loss on the specified shift by 94.4% in 2D and 98.6% in 3D when compared to supplying the nominal basis. This uses **supervised access to separate shifted calibration scenes**. On the nominal family, the expanded basis raised the measured loss. Under a mismatched nominal basis on shifted 3D scenes, a stationary wide pair scored 0.045169 and joint planning scored 0.050630. The results expose the dependence on model fit. [Team data and graph results](https://github.com/Ali-Al-Habsyi/FINALREPORT/tree/main/results/team)

![Joint coordination by starting condition and the effect of a calibrated field shift. The left panel shows paired 95% bootstrap intervals.](results/team/coordination-and-transfer.png){width=100% fig-pos=H}

# Online selection of a calibrated representation

## Sequential evidence

The new exercise removes the supplied family label at run time. Start with equal weights on independently calibrated nominal and expanded Gaussian field models. Within each model $m$, keep its own $(P_m,\eta_m)$. For a deduplicated batch with diagonal $R$, define the whitened basis $G=R^{-1/2}H$, old latent mean $\hat\theta=P^{-1}\eta$, residual $e=R^{-1/2}(y-\mu)-G\hat\theta$, and $P^+=P+G^\top G$. The predictive covariance of the measurement is $R+HP^{-1}H^\top$. The determinant lemma evaluates its log determinant using only latent-sized matrices,
\[
\log\det(R+HP^{-1}H^\top)=\log\det R+\log\det P^+-\log\det P .
\]
Set $\delta=(P^+)^{-1}G^\top e$. Completing the square gives the predictive Mahalanobis term $\|e-G\delta\|^2+\delta^\top P\delta$. The implementation agrees with direct observation-space Gaussian evaluation in the numerical unit test.

Add each predictive log density to the old log model weight, normalize across models, then use the within-model posteriors for predictions. The weighted prediction is the mixture mean. The shared measurements are deduplicated before either likelihood is evaluated. Each likelihood conditions on the known action and the observed noise telemetry. No test labels enter filtering or action selection.

The joint-action planner minimizes the posterior-weighted sum of the component-specific action scores. Its predictions average the model means. The law of total covariance adds a between-model term to the within-component uncertainty. The sum of component risks is therefore a lower bound on expected full mixture risk under the reference model. It becomes exact when one model has all the weight or the conditional target means coincide. The planner minimizes this surrogate over the same one-step action pairs. A separate fixed wide-pair experiment uses identical sensing actions for each observer and isolates the representation effect.

## New held-out results

Both dimensions use 32 nominal and 32 shifted calibration scenes and 48 new paired test scenarios. Test seeds are distinct from the earlier studies. The calibrated shift repeats the training family on unseen episodes. The unseen shift adds a different sinusoid of the same amplitude, 0.25, with phase argument $3.35x-1.6y+0.7z+0.51t+\phi$. Neither model was trained on that family. All scoring uses ten decision steps, the whole-grid objective, and the same requested fees of 0.0002 each for movement and focus.

| Field | Dimension | Fixed nominal | Fixed expanded | Online mixture |
|:---|:---|---:|---:|---:|
| Nominal | 2D | 0.002734 | 0.003679 | 0.002806 |
| Nominal | 3D | 0.000512 | 0.000721 | 0.000565 |
| Calibrated shift | 2D | 0.061556 | 0.004112 | 0.004309 |
| Calibrated shift | 3D | 0.049155 | 0.000711 | 0.000719 |
| Unseen shift | 2D | 0.084069 | 0.087429 | 0.087144 |
| Unseen shift | 3D | 0.054613 | 0.054577 | 0.054943 |

On the calibrated shift, the online mixture reduced joint loss from the fixed nominal model by 0.057246 in 2D and 0.048437 in 3D. The paired 95% intervals were [0.053850, 0.060948] and [0.046142, 0.051028]. Mean weight on the expanded model by tick 3 was 0.9980 in 2D and rounded to 1.0000 in 3D. The mean nominal 3D joint loss rose by about 10.4% against the family-informed nominal reference. The paired interval for that excess was [0.0000119, 0.0001040].

On the unseen shift, loss stayed high for every trained model. The mean final expanded weight under the joint policy nevertheless reached 0.623 in 2D and 0.764 in 3D. A posterior weight identifies a relative preference within the supplied family. It cannot establish that either candidate represents a new physical mode. The unchanged wide-pair schedule and all weights, errors, and intervals are recorded in the results. [Adaptation summary](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/results/adaptation/summary.json) · [Paired episode data](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/results/adaptation/episodes.csv)

![Joint-policy loss and posterior preference across the three field families.](results/adaptation/model-selection.png){width=100% fig-pos=H}

# Cyclic CrossDL equations and identification

## Equilibrium and gradients

Write the finite network as $x=Wx+b$, where entry block $W_{ij}$ maps from source $j$ to target $i$. There is a unique equilibrium if and only if $I-W$ is invertible. In the singular case, existence requires $b$ in its range, and an existing solution can be changed by a null vector. For retained states $S$ and auxiliary states $A$, eliminating $A$ gives
\[
\begin{aligned}
S_c &= I-W_{SS}-W_{SA}(I-W_{AA})^{-1}W_{AS},\\
b_c &= b_S+W_{SA}(I-W_{AA})^{-1}b_A,\qquad S_c x_S=b_c .
\end{aligned}
\]
The required auxiliary block must be invertible for this elimination. Direct solves avoid that pivot requirement.

For $F(x)=\tanh(Wx+b)$ with $q=\|W\|_\infty<1$, contraction gives a unique fixed point and a residual certificate $\|\tilde x-x^*\|_\infty\le\|F(\tilde x)-\tilde x\|_\infty/(1-q)$. Put $D=\operatorname{diag}(1-(x^*)^2)$ and $J=DW$. If the objective has state gradient $g$, implicit differentiation gives
\[
(I-J^\top)\lambda=g,\qquad
\nabla_W L=(D\lambda)(x^*)^\top,\qquad
\nabla_b L=D\lambda .
\]
Explicit dependence on parameters can be differentiated separately. This equation evaluates the cyclic chain rule without repeated symbolic substitution. The Neumann expansion $\lambda=\sum_{k\ge0}(J^\top)^k g$ sums directed graph walks. With $q_J=\|J\|_\infty$, the omitted 1-norm tail after depth $K$ is at most $q_J^{K+1}\|g\|_1/(1-q_J)$. This certifies convergence of the fixed-point and adjoint calculations under contraction.

The nine-node check used 36 directed blocks. Its linear residual was $1.11\times10^{-16}$ and Schur agreement error $2.08\times10^{-17}$. The nonlinear residual was $1.15\times10^{-13}$ and certified state-error bound $3.29\times10^{-13}$. Central-difference discrepancies were $1.03\times10^{-11}$ for weights and $3.74\times10^{-11}$ for drives. At 16 graph edges the adjoint error was $8.22\times10^{-12}$ with bound 0.00441.

With full observation of equilibrium and drive, applying $\operatorname{arctanh}$ gives rowwise linear regressions. Supported weights are identifiable when each parent design has full column rank. With 48 training inputs the numerical example recovered weights to $1.55\times10^{-13}$ maximum error and achieved $4.95\times10^{-14}$ test-state RMSE on 24 drives. [Equilibrium and gradient measurements](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/results/equilibrium.json)

## Partial observations

Suppose $y=Cx$ is measured, the support of $W$ and the full input drive $b$ are known, drives span the state space, and data are noiseless. Fit the transfer $T$ from $y=Tb$. Since $T=C(I-W)^{-1}$, the support-restricted equation for each source column $j$ is
\[
T_{:,S_j} W_{S_j,j}=T_{:,j}-C_{:,j},
\]
where $S_j$ is the receiver set. The weights are unique exactly when each $T_{:,S_j}$ has full column rank. Sufficiency follows from uniqueness in every column. For necessity, select a supported column null vector and perturb that column. The transfer equation remains satisfied. Invertibility is an open condition, so small perturbations preserve the same measured transfer. Strict row-sum contraction is also open.

The sparse five-node example used two measured nodes, 20 calibration drives and 12 test drives. Maximum weight error was $1.67\times10^{-15}$ and test-output RMSE $4.59\times10^{-16}$. In the dense example, a supported weight perturbation of norm 0.1 changed the measured transfer by at most $5.55\times10^{-17}$. Both networks stayed contractive. Noise and small singular values limit numerical recovery in measurements. [Partial graph data](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/results/team/identification.json)

# DL-StarSystem inference routes

Five synchronized domains give 20 directed links. Between two fixed distinct domains, 16 simple paths are available. TESTTEST3001 fits every link on training scenes, scores all simple routes on validation scenes, and scores the selected route and direct link on test scenes. A composed route passes its prediction to the next link. It has no access to a true intermediate test value.

| Setting | Selected wide-lens route | Direct D1 MSE | Selected D1 MSE | Direct D2 MSE |
|:---|:---|---:|---:|---:|
| 2D, 7 | D1 → D4 → D2 → D5 | 0.14523 | 0.12815 | 0.02441 |
| 2D, 23 | D1 → D4 → D2 → D5 | 0.13676 | 0.10597 | 0.02582 |
| 3D, 7 | D1 → D4 → D2 → D5 | 0.07469 | 0.06373 | 0.01976 |
| 3D, 23 | D1 → D4 → D2 → D5 | 0.08130 | 0.08254 | 0.02615 |

D1 is the wide-lens reading domain and D2 the focused reading domain. Direct D2 → D5 was selected in all four runs when D2 was available. Given link Lipschitz constant $L_i$ and single-link error $\delta_i$ on true inputs, the composed error obeys $e_{i+1}\le L_i e_i+\delta_i$. Adding links can magnify prior errors. If each directed edge becomes a vertex of a new complete directed graph, the node count obeys $n_{k+1}=n_k(n_k-1)$. This counting construction gives no guarantee about inference or stability. [Complete validation route scores](https://github.com/Ali-Al-Habsyi/FINALREPORT/blob/main/results/routing.json)

# Elementary examples and continuum limits

For the proposal’s $y''=y$ example, $y(t)=y_0\cosh t+v_0\sinh t$. The corresponding $2\times2$ first-order matrix with off-diagonal ones squares to the identity, so the exponential splits into the even and odd series. The Fibonacci matrix has characteristic polynomial $r^2-r-1$, distinct roots $\phi=(1+\sqrt5)/2$ and $\psi=(1-\sqrt5)/2$, and eigenvectors $(\phi,1)^\top$ and $(\psi,1)^\top$. For initial state $x_0=(1,0)^\top$, the coefficients are $\pm1/\sqrt5$. Matrix powers give $(F_{k+1},F_k)^\top$ with $F_k=(\phi^k-\psi^k)/\sqrt5$, and the continuous-time exponential multiplies the two coefficients by $e^{\phi t}$ and $e^{\psi t}$.

For $A=\lambda I+N$ with $N^m=0$, commutation yields
\[
e^{tA}=e^{\lambda t}\sum_{j=0}^{m-1}t^jN^j/j!.
\]
With a two-by-two Jordan shift the upper-right entry is $t e^{\lambda t}$. For the block structure $I_m\otimes B+N\otimes I$, the two terms commute and $e^{tA}=e^{tN}\otimes e^{tB}$. These formulas correct and delimit the matrix examples on pp. 10–12.

For a continuum model $f(x)=h(x)^\top\theta$ with linearly independent basis functions, noiseless recovery from fixed samples is unique exactly when their evaluation matrix has full column rank. Rank deficiency produces distinct parameter vectors with identical observations. For unrestricted smooth functions on an open domain, any fixed deterministic adaptive rule making finitely many point samples has a worst-case obstruction. Run it on the zero field and choose a nonzero smooth bump away from all queried points. The rule sees the same data and produces the same estimate on both fields. The triangle inequality gives error at least half the bump norm on one of them. Both results apply under their stated sensing assumptions.

# Reproduction and remaining questions

The result repository contains the full output files, the original experimental code and tests, the follow-on solvers, the exact source inventory, and the sources for this PDF. The recorded experiments used Python 3.12.14, NumPy 2.3.5, and CPU PyTorch 2.15.0. The final suite passes 28 tests. The team rerun reproduced its three numerical outputs byte for byte, and the 1,728 new policy-by-scenario records were reproduced independently. [Reproduction instructions and repository index](https://github.com/Ali-Al-Habsyi/FINALREPORT)

The Poincaré conjecture appears in the proposal as an example and is a solved result. The other six Millennium Prize Problems listed by the Clay Mathematics Institute remain open, as does the general Collatz conjecture. The experiments treat specified finite fields, modeled sensing costs, and virtual agents. Open-ended feature discovery, robust monitoring for out-of-family observations, physical deployment, and a general specification of Omni-Intelligence remain research questions. [Clay Mathematics Institute](https://www.claymath.org/millennium-problems/)

\clearpage
