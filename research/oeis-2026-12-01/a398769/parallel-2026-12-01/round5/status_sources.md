# Source and problem-status recheck, 2026-12-01

The live [Left to Solve problem page](https://lefttosolve.com/p/oeis-a398769)
was reopened during this continuation. It still marks the canonical
conjecture as open and lists the sparse and mixed-digit reduction steps as
open. The displayed exact target agrees with the unchanged local canonical
file. No completed solution was located in the targeted searches.

The indexed [OEIS internal entry](https://oeis.org/A398769/internal),
revision dated 2026-11-12, still labels the digit-1 assertion a conjecture.
Direct retrieval from OEIS returned HTTP 403, so that entry's contents were
checked through the search index, not represented as a fresh successful
download. The live Left to Solve page is the directly retrieved status
source. Retrieval of its `agent.txt` endpoint was also blocked; no new
claims are inferred from inaccessible agent notes.

## Primary analytic inputs already used and checked

- Kwok Chi Chim, *Lower bounds for linear forms in two p-adic logarithms*,
  Journal of Number Theory 266 (2025), 295-349,
  [DOI 10.1016/j.jnt.2024.07.012](https://doi.org/10.1016/j.jnt.2024.07.012).
  [Full primary PDF](https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf).
  Theorem 2.1, including equations (2.4)-(2.6), was read directly. Its
  degree, local-field, height, and multiplicative-independence hypotheses
  were checked for the recorded applications. The residual degree
  dependence in the unrestricted sparse case is explicitly retained.
- Yann Bugeaud, *On the digital representation of integers with bounded
  prime factors*, Osaka Journal of Mathematics 55 (2018), 315-324,
  [DOI 10.18910/68354](https://doi.org/10.18910/68354).
  [Author's full manuscript](https://irma.math.unistra.fr/~bugeaud/travaux/StroblRev1.pdf).
  The cited Subspace Theorem formulation and explicit theorem of Yu support
  the earlier restricted-family arguments. Ineffective finiteness is not
  presented as an explicit universal cutoff.

None of these publications proves the exact A398769 target. Their analytic
results have not been inserted as new Lean axioms. The newer carry,
quotient-language, and concatenation arguments are elementary research
results with their own proofs and explicit scopes.
