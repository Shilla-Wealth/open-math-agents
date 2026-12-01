# Independent review of the decimal-carry feasibility model

The implementation reviewed is `../computation/carry_milp.py`. Its exact
mathematical model is equivalent to the stated fixed-count divisibility
problem, subject to the recorded necessary suffix. The numerical solver's
negative answers do not constitute proofs of infeasibility.

Let M=P*S (or P for the calibration), with m decimal digits, and let the
candidate N have L digits. Since N<10^L and M>=10^(m-1), its positive
quotient must satisfy Q<10^(L-m+1). Thus the program's L-m+1 quotient
positions, allowing leading zeroes, are sufficient.

Writing the digits of M and Q as M_i and Q_j, column k imposes

    sum_(i+j=k) M_i*Q_j + c_k = N_k + 10*c_(k+1),

with c_0=c_L=0. All convolution columns are covered: the greatest
possible i+j is (m-1)+(L-m)=L-1. Multiplication by 10^k and summation
telescopes the carries, giving M*Q=N exactly. Conversely, ordinary
decimal multiplication supplies these equations for every valid word.

Put r=min(m,L-m+1). Every convolution sum has at most r terms, each at
most 81. If c_k<=9r, then

    c_(k+1) <= floor((81r+9r)/10)=9r.

Induction from c_0=0 proves the program's carry upper bound. It does not
silently exclude a valid quotient.

One-hot indicators enforce every allowed digit and the fixed counts.
The full suffix uses the exponent of 5 in P*S. The coefficients of the
linear system are all small integers; nevertheless the solver remains
numerical, so this fact alone does not certify a negative answer.

For a returned assignment, the program checks rounded integer bounds,
every integer row equation, all reconstructed counts, and the complete
integer multiplication N=M*Q. The independent witness auditor separately
reconstructs each reported quotient and column carry from the JSON.
Thus a positive candidate is exactly checkable. The successful calibration
is the already known 15-digit P-divisible word; it fails P*S divisibility.

No numerical infeasibility, timeout, or solution-limit report is promoted
to an exclusion in this audit. A proof of a new negative result would
require a separate exact certificate, such as the verified lattice
certificates for the explicitly named fixed-position profiles.
