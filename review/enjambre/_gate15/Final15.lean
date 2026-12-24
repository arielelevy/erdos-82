import Conjectures.Erdos.P82.Part036
-- Se compila contra arbol/ (Part009..036 rehechos con el testigo nuevo), no contra ~/howe82.
#check @Bounty.target
#print axioms Bounty.target
-- El testigo es el nuevo: la prueba de `choose_sparse` menciona `Real.log`.
open Lean Elab Command in
run_cmd do
  let some c := (← getEnv).find? ``Bounty.Regular82.Support82.choose_sparse | throwError "no está"
  let some v := c.value? (allowOpaque := true) | throwError "sin valor"
  logInfo m!"choose_sparse usa Real.log: {v.getUsedConstants.contains ``Real.log}"
