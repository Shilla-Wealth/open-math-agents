# Primary-source follow-up on A277439

Checked 1 December 2026, after reading `RESEARCH_STATE.md` and the recorded H1, kernel, parity, global-alias, and quadratic-family results.

**No applicable external theorem or current complete proof was found.** This is a report of the sources checked, not a proof that no such result exists anywhere.

## Exact problem and current upstream status

The current [OEIS source for A277439](https://github.com/oeis/oeisdata/blob/main/seq/A277/A277439.seq) explicitly states the conjecture for the **ratio** A277439/A277440. The companion [A277440 source](https://github.com/oeis/oeisdata/blob/main/seq/A277/A277440.seq) supplies the denominators and the same recurrence. Their internal revision records are dated 16 December 2019. Both files were retrieved directly from the OEIS data repository, avoiding the 403 responses from the ordinary OEIS pages.

Replacing the indexed array factors by proper divisors gives exactly our canonical `c(n)=n/[D(n−1)D(n+1)]`, with `c(1)=1`. This is not a claim about equality of the numerator alone; for example, numerator equality already occurs at 3 while `c(3)=3/2`.

The current [upstream statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a277439.lean) still ends with `sorry`, and fetching `proofs/oeis-a277439.lean` from upstream main returned 404. [Merged PR 88764](https://github.com/lefttosolve2/open-math-agents/pull/88764) added the statement only. [Open PR 131095](https://github.com/lefttosolve2/open-math-agents/pull/131095) supplies the H1/H2 reduction and explicitly discharges neither hypothesis. The current PR search returned these two relevant submissions; an indexed search is not guaranteed to list every pending development.

## Closest primary literature and applicability

| Source | Relevant content | Why it does not close H2 |
| --- | --- | --- |
| [OEIS A276835](https://oeis.org/A276835), Granvik's related construction | Another rational modification of the exponentiated von Mangoldt recurrence, using indices `n` and `n−2`; its fixed-point characterization remains labeled a conjecture. | It is a different recurrence. The informal uniqueness argument for ordinary divisor products does not establish noncancellation after the modification. |
| [Merca–Schmidt, *Factorization Theorems for Generalized Lambert Series and Applications*](https://arxiv.org/abs/1712.00611), especially Corollaries 4.4–4.5 | Exact inverse and convolution formulas for generalized Lambert series. Published in *The Ramanujan Journal* 51 (2020), 391–419, [DOI](https://doi.org/10.1007/s11139-018-0095-7). | These give transformations and inverses, not a pointwise nonvanishing theorem for this signed neighboring-divisor recurrence. Their conclusions do not remove the even-coefficient cancellation already exhibited here. |
| [Daniel B. Shapiro, *Divisibility Properties for Integer Sequences*](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/c/5162/files/2023/02/Divisibility_Properties.pdf), Definitions 11–12 and Lemmas 13–14 | Multiplicative Möbius inversion gives a unique rational sequence of divisor atoms. Strong divisibility consequences require integer atoms. | Our atoms are `c(d)`, already nonintegral at `c(3)=3/2`. Uniqueness of the full inverse sequence does not preclude a particular neighboring product from being 1. |
| [Pollack–Sanna, *Uncertainty principles connected with the Möbius inversion formula*](https://arxiv.org/abs/1211.0189), *Bull. Aust. Math. Soc.* 88 (2013), 460–472 | Nonzero Möbius pairs cannot both have suitably sparse support; the paper gives quantitative support/density conclusions. | These are global support statements, not exclusion of an individual zero or reciprocal pair. They do not imply `D(n−1)D(n+1)≠1` for each non-twin index. |

The searches covered the exact sequence identifiers, their exact titles, the author's name with the modified von Mangoldt recurrence, divisor-product uniqueness, neighboring divisor products, Lambert-series inverses, and Möbius support principles. Recent-date searches did not reveal a matching 2026 theorem. Primary papers were inspected beyond their abstracts where a potentially relevant inverse or divisibility claim appeared.

## Separate mathematical follow-up

The remaining effort produced an exact elimination of quotient-2 paths, recorded in the separate `dyadic_elimination.md` with its executable check. It exposes offset-3 divisor terms and the elementary identity `gcd(n²−1,n²−9)∣8`. This is an internal mathematical derivation, not a result attributed to the papers above. Its current limitation is explicit: descendants of the offset-3 terms can reacquire prime factors of the original neighbors, so the gcd identity alone does not produce the required noncancellation or descent.

No external messages, submissions, or pull requests were made in this follow-up. Existing research files were not changed.
