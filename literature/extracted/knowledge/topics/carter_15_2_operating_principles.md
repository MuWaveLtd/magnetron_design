# Carter §15.2 — operating principles and analytical limits

**Source:** R. G. Carter, *Microwave and RF Vacuum Electronic Power Sources*, §15.2, printed pp. 566–580
(PDF pp. 601–615). **Status: extracted; not independently approved.**

## Role in Chapter 15

Section 15.2 provides the physical vocabulary used by the rest of the chapter: a rotating space-charge hub,
interaction between electrons and anode fields, a threshold for oscillation, and a first estimate of electronic
efficiency. Its results are organizing approximations. The anode design and operating behavior discussed later
depend on cavity modes, loading, nonlinear electron motion, and losses that are not resolved by this section
alone.

## 15.2.1 — Hub model

Carter introduces the hub as an idealized, approximately uniform rotating electron cloud whose outer edge is
inside the anode. It is a useful representation of the average space-charge distribution before a coherent
oscillation is established. The hub's boundary is not a physical electrode; its location follows from the
assumed DC field and the chosen operating conditions.

The model is deliberately economical: it treats the cloud as a background from which electrons can be drawn into
spokes, and it does not resolve the detailed distribution, fluctuations, or individual cycloidal trajectories.
Those omitted features matter when asking how a mode starts, how spokes evolve, or where electrons ultimately
deposit energy. [Carter, §15.2.1, printed pp. 568–569; related context: §8.5]

## 15.2.2 — Interaction field

The anode field can be understood as a periodic wave associated with the cavity structure. Carter first uses a
planar approximation to explain the field pattern, then treats the cylindrical geometry with a space-harmonic
description. The pi-mode is represented as a standing pattern assembled from oppositely travelling components.
The field is strongest near the anode and falls toward the cathode; this motivates a reduced harmonic description
for the interaction field.

The useful conceptual result is the spatial overlap: the electrons interact with the RF field in the region where
that field is appreciable. This explains why the anode geometry and field pattern matter to interaction, but it
does not determine the complete nonlinear orbit or output. The simplified field treatment inherits its
quasi-static and boundary-condition assumptions. [Carter, §15.2.2, printed pp. 569–573; eqs. (15.5)–(15.20);
figs. 15.4–15.8]

## 15.2.3 — Threshold for oscillation

Carter frames the Hartree threshold as a limiting electron-motion condition in a frame rotating with the
synchronous wave. In the ideal derivation, electrons start from the cathode and are just able to reach the anode;
the limiting trajectory is considered at the threshold. This gives a threshold line associated with a selected
wave, distinct from the diode cut-off boundary discussed in Chapter 8.

The threshold construction helps explain why operation is bounded on one side by lack of RF growth and on the
other by magnetic insulation. The section describes the possible operating region as lying between the threshold
line and the cut-off curve. Each mode has its own synchronous condition, so the threshold is mode-dependent; a
threshold calculation for one mode is not proof that this mode will dominate.

**Source limitation:** the derivation takes the RF field toward a limiting small-field condition and imposes
idealized arrival conditions in the rotating frame. Carter then discusses finite-RF trajectories that complicate
those assumptions. The text reports that the simplified threshold result can remain close to trajectory
calculations, but it should be interpreted as a boundary estimate, not a complete startup or stability theory.
[Carter, §15.2.3, printed pp. 573–580; eqs. (15.21)–(15.40); figs. 15.9–15.11]

## 15.2.4 — Electronic efficiency estimate

The section defines the RF output by balancing DC input against power deposited as heat on the anode and cathode.
For a first estimate, it relates anode impact energy to the electron motion synchronous with the rotating field,
then assumes operation near the oscillation threshold. This produces a trend with magnetic-field operating point;
it is not a full prediction of delivered RF power or wall-plug efficiency.

**Source limitation:** the estimate simplifies the radial energy of electrons reaching the anode and often
neglects cathode heating. Carter notes that cathode dissipation can be significant in some operating regimes.
Consequently, a value inferred from the electronic-efficiency argument should not be confused with efficiency
measured at the output port or with total system efficiency. [Carter, §15.2.4, printed p. 580; eqs. (15.45)–(15.49);
fig. 15.12]

## Relation to the rest of Chapter 15

* **Anodes (§15.3):** determine the resonant modes and field pattern with which the electron population can interact.
* **Properties (§15.4):** discuss operating behavior, mode selection, and sensitivity not established by threshold
  theory alone.
* **PIC and simplified models (§§15.5–15.6):** add detail to the field-particle interaction, while retaining
  model-specific assumptions.
* **Design chapter (§15.7):** uses simplified relations as part of a conceptual study. That study is source
  evidence about the author's method, not independent validation for a different device or operating regime.

## Source-to-note index

| Item | Source location | Why it matters |
|---|---|---|
| Space-charge hub | §15.2.1; eqs. (15.1)–(15.4); fig. 15.1 | Baseline picture for the rotating electron population |
| Interaction field | §15.2.2; eqs. (15.5)–(15.20); figs. 15.4–15.8 | Links the anode's spatial field pattern to electron interaction |
| Threshold argument | §15.2.3; eqs. (15.21)–(15.40); figs. 15.9–15.11 | Distinguishes oscillation threshold from diode cut-off |
| Efficiency estimate | §15.2.4; eqs. (15.45)–(15.49); fig. 15.12 | Clarifies the simplified energy balance and omitted losses |

This note explains concepts and limits only. It does not transcribe equations for computation, specify a geometry or
operating point, or assess attainable output.
