# Ancillary files — code and data for the certified computations

All numerical claims in Section 5 of the paper are reproducible from these files.

## Protocol

1. Every fitness value is an **optimal, certified** value from the CP-SAT solver
   (OR-Tools). A timeout **discards the move** — it is never read as a small value.
2. All acceptance thresholds were **fixed before running**.
3. Every reported witness is **re-verified from the stored artifact** by an independent
   check.

## Scripts

```
adversarial_halving.py         the annealing that minimizes the certified one-halving
                               retention  max{|S| : spr(G[S]) <= floor(spr(G)/2)}/m
                               usage: python adversarial_halving.py --m 28 --pasos 400
adversarial_halving_resume.py  continues a run from the best graph stored in its JSON
                               (--prev-pasos records the provenance of the step count)
adversarial_spread1.py         adversarial minimization of exact F over graphs of
                               spread 1 (double edge swaps preserve the degree class)
seleccion_cuadratica.py        the two second-order mechanisms at m = 1024: the type
                               band (theta ~ beta^2) and the directed deletion on the
                               two-community host.  Writes seleccion_cuadratica_m1024.json
figuras_retencion.py           builds fig_retention.pdf and fig_band.pdf from the JSONs
```

Requires Python 3 with `numpy`, `ortools` and (for the figures) `matplotlib`.

## Data

```
adversarial_halving_m{20,24,28,32,36,40,44}.json      the canonical run per order
adversarial_halving_m{...}_s{7,19}.json               additional seeds
adversarial_halving_m{40,44}_esc.json                 budget scaled to ~1 move per pair
adversarial_halving_m{20,24}_norm.json                budget normalized downward
adversarial_spread1_m{24,28,32}_d{10,12,14}.json      the spread-1 series
seleccion_cuadratica_m1024.json                       the numbers behind Figure 2
```

Each halving JSON stores the best adversarial graph found (`upper`, the upper triangle of
its adjacency matrix), the certified retention (`mejor_retencion_halving`), the spread
before and after the halving, the step budget and the number of accepted moves. The graph
can be reloaded and re-certified with the `cargar` function of
`adversarial_halving_resume.py`.
