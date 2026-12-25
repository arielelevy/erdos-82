# M_umbrales · Tabla única de los 249 `∀ᶠ` de `~/howe82/Conjectures/Erdos/P82/`

24/12/2026. Encargo 45 (`claude-fable-5-2`, un agente). **Sin gate. Lectura, no teorema.** Generada por script desde las tablas 20–33; cuentas y salvedades en `45_conciliacion_de_umbrales.md`.
«Altura» es cota superior en la convención del informe 16 (`exp_k(O(X))`, `X = C⁵log⁶C`; `≤ exp₂` incluye umbrales absolutos), con los recortes 02 y 03 y testigos mínimos en los `.exists`. Columnas a/b: clase leída por cada lector (2, 3, 4 = `exp_k`; NU = no es umbral propio en `n`; SD = sin decidir; ? = celda sin altura explícita).

| # | Archivo | Línea | Lema | Altura acordada | a | b | Quién la decidió |
|---|---|---|---|---|---|---|---|
| 1 | Part000 | 142 | `Exclusion` | exp₄ | NU | SD | 45, §2.5: máximo de 557 y 1371 |
| 2 | Part000 | 547 | `SplitLemma` | exp₃ | SD | SD | 45, §2.1 |
| 3 | Part000 | 557 | `PoolLemma` | exp₃ | SD | SD | 45, §2.5 (con 03; filtros propios de `Flat03` no releídos) |
| 4 | Part000 | 2136 | `strengthen` | no es umbral en `n` | NU | NU | a y b |
| 5 | Part000 | 2138 | `strengthen` | no es umbral en `n` | NU | NU | a y b |
| 6 | Part000 | 2141 | `strengthen` | no es umbral en `n` | NU | NU | a y b |
| 7 | Part001 | 1290 | `Rich.scales` | ≤ exp₂ | 2 | 2 | a y b |
| 8 | Part001 | 1325 | `Rich.reservoir` | ≤ exp₂ | 2 | 2 | a y b |
| 9 | Part001 | 1371 | `SampleConstruction` | exp₄ | SD | SD | 45, §2.5: hereda Part014:1526 |
| 10 | Part001 | 1612 | `Matrix82.eventually_scale B r` | ≤ exp₂ | 2 | 2 | a y b |
| 11 | Part002 | 404 | `grid_asymptotic c` | ≤ exp₂ | 2 | 2 | a y b |
| 12 | Part002 | 428 | `eventually_error b δ` | ≤ exp₂ | 2 | 2 | a y b |
| 13 | Part002 | 461 | `eventually_good b δ` | ≤ exp₂ | 2 | 2 | a y b |
| 14 | Part003 | 752 | `Scale.matrix` | ≤ exp₂ | 2 | 2 | a y b |
| 15 | Part003 | 795 | `Scale.bank h₀` | ≤ exp₂ | 2 | 2 | a y b |
| 16 | Part003 | 822 | `eventual_lift` | ≤ exp₂ | 2 | 2 | a y b |
| 17 | Part003 | 833 | `eventually_rounded δ` | ≤ exp₂ | 2 | 2 | a y b |
| 18 | Part003 | 859 | `bit_error δ` | ≤ exp₂ | 2 | 2 | a y b |
| 19 | Part003 | 872 | `eventually_rounded_balanced δ` | ≤ exp₂ | 2 | 2 | a y b |
| 20 | Part003 | 904 | `eventually_uniform_words δ` | ≤ exp₂ | 2 | 2 | a y b |
| 21 | Part003 | 915 | `scaled_words δ` | ≤ exp₂ | 2 | 2 | a y b |
| 22 | Part003 | 995 | `Scale.log_power_large p x` | exp₄ | 2 | 4 | a y b (paramétrica: `exp₄` por las llamadas de `tilt_window` y `prior_density`; propia `≤ exp₂`) |
| 23 | Part003 | 1094 | `Scale.budget_strict A c` | ≤ exp₂ | 2 | 2 | a y b |
| 24 | Part003 | 1134 | `Scale.budget A c` | ≤ exp₂ | 2 | 2 | a y b |
| 25 | Part003 | 1168 | `edit_scales` | ≤ exp₂ | 2 | 2 | a y b |
| 26 | Part003 | 1184 | `test_bound` | ≤ exp₂ | 2 | 2 | a y b |
| 27 | Part003 | 1215 | `variance_small M d` | ≤ exp₂ | 2 | 2 | a y b |
| 28 | Part003 | 1249 | `finish_budget A c` | ≤ exp₂ | 2 | 2 | a y b |
| 29 | Part003 | 1280 | `ordinary_balance A M` | ≤ exp₂ | 2 | 2 | a y b |
| 30 | Part003 | 1321 | `Post.fair` | ≤ exp₂ | 2 | 2 | a y b |
| 31 | Part003 | 1341 | `Post.eventually_numeric A` | ≤ exp₂ | 2 | 2 | a y b |
| 32 | Part004 | 1535 | `Bank.trial_estimates C` | ≤ exp₂ | 2 | 2 | a y b |
| 33 | Part004 | 1605 | `Scale.slots K` | ≤ exp₂ | 2 | 2 | a y b |
| 34 | Part004 | 1697 | `Bank.scaled` | ≤ exp₂ | 2 | 2 | a y b |
| 35 | Part004 | 1718 | `Bank.enlarged_sublinear C ε` | ≤ exp₂ | 2 | 2 | a y b |
| 36 | Part007 | 1075 | `Tilt.eventually_ordinary_counts A` | ≤ exp₂ | 2 | 2 | a y b |
| 37 | Part008 | 885 | `log_power p X` | exp₃ | 3 | 3 | a y b |
| 38 | Part008 | 892 | `cutoff_large A p X` | ≤ exp₂ | 2 | 2 | a y b |
| 39 | Part008 | 916 | `senders_large p X` | ≤ exp₂ | 2 | 2 | a y b |
| 40 | Part008 | 928 | `senders_upper` | ≤ exp₂ | 2 | 2 | a y b |
| 41 | Part008 | 940 | `log_count A` | ≤ exp₂ | 2 | 2 | a y b |
| 42 | Part008 | 946 | `sender_log_small C ε` | exp₄ | 4 | 4 | a y b |
| 43 | Part008 | 1033 | `tilt_window A η` | exp₄ | 4 | 4 | a y b |
| 44 | Part008 | 1049 | `moment_window A R` | ≤ exp₂ | 2 | 2 | a y b |
| 45 | Part008 | 1073 | `M_pos_uniform A` | ≤ exp₂ | 2 | 2 | a y b |
| 46 | Part008 | 1086 | `normalizer N` | ≤ exp₂ | 2 | 2 | a y b |
| 47 | Part008 | 1108 | `norm_power A N` | ≤ exp₂ | 2 | 2 | a y b |
| 48 | Part008 | 1137 | `prior_window δ` | exp₃ | 3 | 3 | a y b |
| 49 | Part008 | 1153 | `row_uniform A N` | ≤ exp₂ | 2 | 2 | a y b |
| 50 | Part008 | 1165 | `counts A` | ≤ exp₂ | 2 | 2 | a y b |
| 51 | Part008 | 1177 | `demand_range A` | ≤ exp₂ | 2 | 2 | a y b |
| 52 | Part008 | 1188 | `sender_range g` | exp₃ | 3 | 3 | a y b |
| 53 | Part008 | 1319 | `linear_log δ C` | exp₃ | 3 | 3 | a y b |
| 54 | Part008 | 1326 | `exp_linear δ N` | exp₃ | 3 | 3 | a y b |
| 55 | Part008 | 1332 | `exp_senders δ` | exp₃ | 3 | 3 | a y b |
| 56 | Part008 | 1340 | `pattern_uniform δ C` | exp₄ | 4 | 4 | a y b |
| 57 | Part008 | 1356 | `restoration_uniform A δ N C` | exp₄ | 4 | 4 | a y b |
| 58 | Part008 | 1390 | `support_decay A C N` | ≤ exp₂ | 2 | 2 | a y b |
| 59 | Part008 | 1400 | `tail_uniform A N C` | ≤ exp₂ | 2 | 2 | a y b |
| 60 | Part008 | 1948 | `many_regular C` | ≤ exp₂ | 2 | 2 | a y b |
| 61 | Part008 | 1965 | `arc_loss_small ε g` | exp₃ | 3 | 3 | a y b |
| 62 | Part008 | 1992 | `near_uniform δ` | exp₃ | 3 | 3 | a y b |
| 63 | Part008 | 2013 | `mid_uniform A δ D` | ≤ exp₂ | 2 | 2 | a y b |
| 64 | Part008 | 2046 | `integrated_uniform A δ D g N` | exp₃ | 3 | 3 | a y b |
| 65 | Part009 | 653 | `total_uniform A δ B g v N` | exp₄ | 4 | 4 | a y b |
| 66 | Part009 | 1164 | `linear_exp ξ B` | ≤ exp₂ | 2 | 2 | a y b |
| 67 | Part009 | 1176 | `eventually_poly A u` | exp₃ | 3 | 3 | a y b |
| 68 | Part009 | 1191 | `choose_budget` | exp₃ | 3 | 3 | a y b |
| 69 | Part009 | 1760 | `dominates_log σ C p` | exp₃ | 3 | 3 | a y b |
| 70 | Part009 | 1767 | `half_cutoff A C p` | ≤ exp₂ | 2 | 2 | a y b |
| 71 | Part009 | 1776 | `gap_window A δ σ u` | exp₃ | 3 | 3 | a y b |
| 72 | Part009 | 1834 | `parameter_window` | exp₄ | 4 | 4 | a y b |
| 73 | Part009 | 1890 | `uniform` | exp₄ | 4 | 4 | a y b |
| 74 | Part009 | 1902 | `choose` | exp₃ | 3 | 3 | a y b |
| 75 | Part009 | 1904 | `choose` | exp₄ | 4 | 4 | a y b |
| 76 | Part011 | 2046 | `Series.eventually_room {b c e}` | exp₃ | 3 | 3 | a y b |
| 77 | Part012 | 10 | `Series.eventually_scales {B c e}` | exp₃ | 3 | 3 | a y b |
| 78 | Part012 | 51 | `Tilt.eventually_qe {B}` | sin uso | NU | NU | a y b (0 usos; instanciada daría `exp₃`) |
| 79 | Part012 | 94 | `eventually_power hA a b` | ≤ exp₂ | 2 | 2 | a y b |
| 80 | Part012 | 117 | `eventually_class_count hA` | ≤ exp₂ | 2 | 2 | a y b |
| 81 | Part012 | 127 | `eventually_op hA` | ≤ exp₂ | 2 | 2 | a y b |
| 82 | Part012 | 190 | `eventually_select {A c e}` | exp₃ | 3 | 3 | a y b |
| 83 | Part012 | 229 | `Support82.eventually_window hA hξ` | ≤ exp₂ | 2 | 2 | a y b |
| 84 | Part012 | 280 | `eventually_tests hA hξ` | ≤ exp₂ | 2 | 2 | a y b |
| 85 | Part012 | 943 | `CBS.rounds {α}` | exp₃ | 3 | 3 | a y b |
| 86 | Part012 | 952 | `even_rounds {α}` | ≤ exp₂ | 2 | 3 | a y b en la cuenta (`L ≥ c/ξ`, `1/ξ` de altura 1); b rotula `exp₃` por la cota del lema 943 |
| 87 | Part012 | 961 | `budget {σ M}` | exp₃ | 3 | 3 | a y b |
| 88 | Part012 | 1070 | `far_global_cost` | exp₃ | 3 | 3 | a y b |
| 89 | Part012 | 1124 | `Tilt.eventual_suite` | exp₃ | 3 | 3 | a y b |
| 90 | Part012 | 1157 | `eventually_sampling` | exp₃ | 3 | 3 | a y b |
| 91 | Part012 | 1647 | `Condition.countWords_le hξ` | exp₃ | 3 | 3 | a y b |
| 92 | Part012 | 1666 | `ratio_lean hξ` | exp₃ | 3 | 3 | a y b |
| 93 | Part012 | 1739 | `sides_size {A σ}` | ≤ exp₂ | 2 | 2 | a y b |
| 94 | Part012 | 1764 | `nClass_bound` | ≤ exp₂ | 2 | 2 | a y b |
| 95 | Part012 | 1778 | `sender_bound` | ≤ exp₂ | 2 | 2 | a y b |
| 96 | Part012 | 1789 | `sum_penalty` | ≤ exp₂ | 2 | 2 | a y b |
| 97 | Part012 | 1797 | `gp_comparison hA` | ≤ exp₂ | 2 | 2 | a y b |
| 98 | Part012 | 1849 | `log_power_le c k` | ≤ exp₂ | 2 | 2 | a y b |
| 99 | Part012 | 1856 | `small_tiny` | ≤ exp₂ | 2 | 2 | a y b |
| 100 | Part012 | 1900 | `variance_fits` | ≤ exp₂ | 2 | 2 | a y b |
| 101 | Part012 | 2045 | `eventually_caps hξ` | ≤ exp₂ | 2 | 2 | a y b |
| 102 | Part012 | 2082 | `eventually_allowed {A σ ξ}` | exp₃ | 3 | 3 | a y b |
| 103 | Part013 | 22 | `Post.envelope hA hρ ξ` | exp₄ | 4 | 4 | a y b |
| 104 | Part013 | 216 | `CBS.prior_scalar_pow hδ N` | exp₃ | 3 | 3 | a y b |
| 105 | Part013 | 230 | `prior_scalar hδ` | exp₃ | 3 | 3 | a y b |
| 106 | Part013 | 236 | `prior_density hδ d a` | exp₄ | 4 | 4 | a y b |
| 107 | Part013 | 249 | `prior_depth` | exp₄ | 4 | 4 | a y b |
| 108 | Part013 | 266 | `prior_moment` | exp₄ | 4 | 4 | a y b |
| 109 | Part013 | 274 | `prior_cost` | exp₄ | 4 | 4 | a y b |
| 110 | Part013 | 399 | `Ent.eventually_row_bound` | exp₄ | 4 | 4 | a y b |
| 111 | Part013 | 414 | `Ent.eventually_prior_bound` | exp₄ | 4 | 4 | a y b |
| 112 | Part013 | 562 | `Condition.eventually_condition` | exp₃ | 3 | 3 | a y b |
| 113 | Part014 | 713 | `Trace.eventually_slack` | exp₃ | 3 | 3 | a y b |
| 114 | Part014 | 914 | `Trace.tuningB` | exp₃ | 3 | 3 | a y b |
| 115 | Part014 | 1147 | `Pool.local_splits` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 116 | Part014 | 1200 | `Pool.Extraction` | fuera del camino con 03; original SIN DECIDIR | 2 | 4 | 45, §2.4 (a: no calculada; b: `≤ exp₄` por fila) |
| 117 | Part014 | 1213 | `Pool.Reassembly` | exp₃ | 3 | 3 | a y b |
| 118 | Part014 | 1266 | `Pool.power_cost` | ≤ exp₂ | 2 | 2 | a y b |
| 119 | Part014 | 1338 | `Trace.tuningA` | exp₃ | 3 | 3 | a y b |
| 120 | Part014 | 1420 | `Trace.eventually_prepare` | exp₃ | 3 | 3 | a y b |
| 121 | Part014 | 1464 | `Trace.bank_preparation` | exp₃ | 3 | 3 | a y b |
| 122 | Part014 | 1526 | `Post.parameters` | exp₄ | 4 | 4 | a y b |
| 123 | Part014 | 1634 | `Condition.eventually_matrix` | exp₃ | SD | 3 | 45, §2.2: hereda Part013:562 |
| 124 | Part014 | 1681 | `Pool.step_cost` | ≤ exp₂ | 2 | 2 | a y b |
| 125 | Part014 | 1798 | `Pool.error_window` | ≤ exp₂ | 2 | 2 | a y b |
| 126 | Part014 | 1865 | `Pool.get_blocks` | fuera del camino con 03; original SIN DECIDIR | ? | 4 | 45, §2.4 (a: no calculada; b: `≤ exp₄` por fila) |
| 127 | Part014 | 1931 | `get_smalls` | fuera del camino con 03; original SIN DECIDIR | NU | ? | 45, §2.4 (a: no calculada; b: `≤ exp₄` por fila) |
| 128 | Part014 | 1933 | `Pool.get_smalls` | fuera del camino con 03; original SIN DECIDIR | ? | 4 | 45, §2.4 (a: no calculada; b: `≤ exp₄` por fila) |
| 129 | Part015 | 65 | `Pool.get_ordinary` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 130 | Part015 | 1472 | `Pool.piece_rich_scale` | ≤ exp₂ | 2 | 2 | a y b |
| 131 | Part015 | 1540 | `Pool.fixed_piece_rate` | fuera del camino con 03; original SIN DECIDIR | 2 | 4 | 45, §2.4 (a: no calculada; b: `≤ exp₄` por fila) |
| 132 | Part015 | 1564 | `Pool.piece_dichotomy` | ≤ exp₂ | 2 | 2 | a y b |
| 133 | Part015 | 1685 | `Pool.affine_tiles` | ≤ exp₂ | 2 | 2 | a y b |
| 134 | Part015 | 1838 | `Pool.reassembly_budget` | exp₃ | 3 | 2 | 45: cota mayor de las dos (a `exp₃`, b `≤ exp₂`) |
| 135 | Part017 | 516 | `Update.Trials` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 136 | Part032 | 1707 | `uniform_priority_cost` | no es umbral en `n` | NU | NU | a y b |
| 137 | Part032 | 1708 | `Packet.uniform_priority_cost` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 138 | Part032 | 1982 | `eventual_window_room` | no es umbral en `n` | NU | NU | a y b |
| 139 | Part032 | 1983 | `Packet.eventual_window_room` | exp₃ | NU | 3 | 45: a la da sin uso, b `exp₃`; tomo la cota de b |
| 140 | Part032 | 1985 | `have hz'` | no es umbral en `n` | NU | NU | a y b |
| 141 | Part033 | 446 | `DirectScale.packet_log` | no es umbral en `n` | NU | NU | a y b |
| 142 | Part033 | 483 | `DirectScale.packet_scale` | no es umbral en `n` | NU | NU | a y b |
| 143 | Part033 | 514 | `DirectScale.residue_scale` | no es umbral en `n` | NU | NU | a y b |
| 144 | Part033 | 578 | `Residue.prefix_packet` | no es umbral en `n` | NU | NU | a y b |
| 145 | Part033 | 597 | `Residue.packet_parameters` | no es umbral en `n` | NU | NU | a y b |
| 146 | Part033 | 1654 | `Residue.coset_scales` | exp₃ | 3 | 2 | 45: cota mayor de las dos (a `exp₃`, b `≤ exp₂`) |
| 147 | Part033 | 2014 | `Residue.eventual_nonbinary_free` | exp₃ | 3 | 2 | 45: cota mayor de las dos (a `exp₃`, b `≤ exp₂`) |
| 148 | Part033 | 2046 | `Residue.nonbinary_test` | exp₃ | 3 | 2 | 45: cota mayor de las dos (a `exp₃`, b `≤ exp₂`) |
| 149 | Part028 | 1508 | `Tiny` | exp₃ (hipótesis o filtro heredado) | NU | 3 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 150 | Part028 | 1528 | `Tiny.mono` | exp₃ (hipótesis o filtro heredado) | NU | 3 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 151 | Part028 | 1573 | `Tiny.absorb` | no es umbral en `n` | NU | NU | a y b |
| 152 | Part028 | 1582 | `original_bounds` | ≤ exp₂ | 2 | 2 | a y b |
| 153 | Part028 | 1592 | `Tiny.original_le` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 154 | Part028 | 1601 | `Tiny.original_absorb` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 155 | Part028 | 1645 | `Small.scale` | no es umbral en `n` | NU | NU | a y b |
| 156 | Part028 | 1654 | `control_power` | ≤ exp₂ | 2 | 2 | a y b |
| 157 | Part028 | 1694 | `cycles_large` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 158 | Part028 | 1695 | `cycles_large` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 159 | Part028 | 1705 | `cycles_small` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 160 | Part028 | 1707 | `cycles_small` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 161 | Part028 | 1720 | `cycles_error` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 162 | Part028 | 1721 | `cycles_error` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 163 | Part028 | 1979 | `ready_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 164 | Part028 | 1980 | `ready_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 165 | Part028 | 1981 | `ready_eventually` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 166 | Part028 | 2103 | `message_bound` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 167 | Part028 | 2104 | `message_bound` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 168 | Part028 | 2105 | `message_bound` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 169 | Part028 | 2130 | `tiny_cost` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 170 | Part028 | 2131 | `tiny_cost` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 171 | Part029 | 430 | `reserve_large` | no es umbral en `n` | NU | NU | a y b |
| 172 | Part029 | 550 | `tail_large` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 173 | Part029 | 551 | `tail_large` | ≤ exp₂ | 2 | 2 | a y b |
| 174 | Part029 | 560 | `tail_rows` | ≤ exp₂ | 2 | 2 | a y b |
| 175 | Part029 | 610 | `control_sizes` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 176 | Part029 | 651 | `scheduled_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 177 | Part029 | 652 | `scheduled_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 178 | Part029 | 653 | `scheduled_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 179 | Part029 | 654 | `scheduled_eventually` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 180 | Part029 | 663 | `have hl` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 181 | Part029 | 835 | `choices` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 182 | Part029 | 836 | `choices` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 183 | Part029 | 837 | `choices` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 184 | Part029 | 848 | `choices` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 185 | Part029 | 852 | `choices` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 186 | Part029 | 857 | `choices` | ≤ exp₂ | SD | 2 | 45: fuera del camino (`choices`); cota de b |
| 187 | Part029 | 861 | `choices` | ≤ exp₂ | 2 | 2 | a y b |
| 188 | Part030 | 64 | `prepared_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 189 | Part030 | 65 | `prepared_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 190 | Part030 | 66 | `prepared_eventually` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 191 | Part030 | 174 | `polynomial_le` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 192 | Part030 | 176 | `polynomial_le` | ≤ exp₂ | SD | 2 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 193 | Part030 | 186 | `budget_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 194 | Part030 | 188 | `budget_eventually` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 195 | Part030 | 199 | `mark_budget_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 196 | Part030 | 201 | `mark_budget_eventually` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 197 | Part030 | 203 | `mark_budget_eventually` | ≤ exp₂ | 2 | 2 | a y b |
| 198 | Part030 | 310 | `choices_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 199 | Part030 | 311 | `choices_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 200 | Part030 | 313 | `choices_eventually` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 201 | Part030 | 402 | `explicit_choices` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 202 | Part030 | 403 | `explicit_choices` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 203 | Part030 | 404 | `explicit_choices` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 204 | Part030 | 414 | `explicit_choices` | ≤ exp₂ | 2 | 2 | a y b |
| 205 | Part030 | 418 | `explicit_choices` | ≤ exp₂ | SD | 2 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 206 | Part030 | 423 | `explicit_choices` | ≤ exp₂ | SD | 2 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 207 | Part030 | 426 | `explicit_choices` | ≤ exp₂ | ? | 2 | 45: hereda la fila `hd`; cota de b |
| 208 | Part030 | 443 | `explicit_prepared` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 209 | Part030 | 444 | `explicit_prepared` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 210 | Part030 | 445 | `explicit_prepared` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 211 | Part030 | 582 | `probability_budget` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 212 | Part030 | 624 | `pretrial_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 213 | Part030 | 625 | `pretrial_eventually` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 214 | Part030 | 626 | `pretrial_eventually` | no es umbral en `n` | NU | NU | a y b |
| 215 | Part030 | 627 | `pretrial_eventually` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 216 | Part034 | 15 | `tau_extension` | ≤ exp₂ | 2 | 2 | a y b |
| 217 | Part034 | 36 | `sample_growth` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 218 | Part034 | 37 | `sample_growth` | ≤ exp₂ | 2 | 2 | a y b |
| 219 | Part034 | 52 | `eventual_binary_test` | no es umbral en `n` | NU | NU | a y b |
| 220 | Part034 | 102 | `eventual_fixed_test` | no es umbral en `n` | NU | NU | a y b |
| 221 | Part034 | 105 | `eventual_fixed_test` | exp₃ | 3 | 3 | a y b |
| 222 | Part034 | 175 | `rankRate_tiny` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 223 | Part034 | 188 | `cut_tiny` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 224 | Part034 | 201 | `lengthScale_tiny` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 225 | Part034 | 232 | `nonbinary_obstruction` | sin uso | NU | 3 | a y b (0 usos; b: instanciada `exp₃`) |
| 226 | Part034 | 294 | `eventual_fixed_bound` | no es umbral en `n` | NU | NU | a y b |
| 227 | Part034 | 297 | `eventual_fixed_bound` | exp₃ | 3 | 3 | a y b |
| 228 | Part034 | 320 | `eventual_binary_bound` | no es umbral en `n` | NU | NU | a y b |
| 229 | Part034 | 706 | `scale_ok_eventually` | no es umbral en `n` | NU | NU | a y b |
| 230 | Part034 | 774 | `type_priority_cost` | exp₃ | 3 | 3 | a y b |
| 231 | Part035 | 233 | `selection_record` | exp₃ | 3 | 3 | a y b |
| 232 | Part035 | 262 | `selection_poly` | ≤ exp₂ | 2 | 2 | a y b |
| 233 | Part035 | 293 | `selection_window` | exp₃ | 3 | 3 | a y b |
| 234 | Part035 | 1672 | `direct_for_types` | ≤ exp₂ (hipótesis o filtro heredado) | NU | 2 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 235 | Part035 | 1673 | `direct_for_types` | exp₃ (hipótesis o filtro heredado) | NU | 3 | a y b compatibles: uno la rotula «no es umbral propio», el otro la acota |
| 236 | Part035 | 1674 | `direct_for_types` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 237 | Part035 | 1694 | `direct_for_types` | no es umbral en `n` | NU | NU | a y b |
| 238 | Part035 | 1720 | `FixedTest` | exp₃ | 3 | 3 | a y b |
| 239 | Part035 | 1746 | `FixedOK.test` | exp₃ | 3 | 3 | a y b |
| 240 | Part035 | 1788 | `large_binary` | no es umbral en `n` | NU | NU | a y b |
| 241 | Part035 | 1795 | `hdom` | no es umbral en `n` | NU | NU | a y b |
| 242 | Part035 | 1830 | `BinaryOK.test` | ≤ exp₂ | 2 | 2 | a y b |
| 243 | Part035 | 1838 | `choose_binary` | no es umbral en `n` | NU | NU | a y b |
| 244 | Part035 | 1840 | `choose_binary` | ≤ exp₂ | 2 | 2 | a y b |
| 245 | Part035 | 1844 | `choose_binary` | ≤ exp₂ | 2 | 2 | a y b |
| 246 | Part035 | 1878 | `choose_types` | ≤ exp₂ | 2 | 2 | a y b |
| 247 | Part035 | 1879 | `choose_types` | exp₃ | 3 | 3 | a y b |
| 248 | Part035 | 1935 | `direct_strong` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |
| 249 | Part035 | 1965 | `direct` | exp₃ | SD | 3 | 45, §2.1 (a SIN DECIDIR; b la decide) |

## Recuento

- ≤ exp₂: 85
- exp₃: 76
- ≤ exp₂ (hipótesis o filtro heredado): 35
- no es umbral en `n`: 24
- exp₄: 19
- fuera del camino con 03; original SIN DECIDIR: 5
- exp₃ (hipótesis o filtro heredado): 3
- sin uso: 2
