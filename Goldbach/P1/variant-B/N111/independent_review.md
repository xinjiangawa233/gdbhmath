# N111 partial independent review (2026-12-12)

Verdict: PARTIAL / conditional candidate; not P1 closure. The complete Astra deliverable was retrieved from the library. This review is limited to the submitted materials; no new literature survey or Lean verification was performed.

## Actual independent checks
- Outer archive SHA256 matches the separately supplied manifest. All 67 internal manifest entries pass.
- Executed checks.py: 1,139 exact finite integer singleton model checks and exact ledger replay. Output agrees with submitted check.log.
- Recompiled reach.cpp with signed-overflow and bounds sanitizers and executed `1 10 76 269`: pilot_mass.log byte-identical.
- Recompiled energy.cpp and strata.cpp using GCC 14.2, C++20, -O3 -fno-fast-math -ffp-contract=off -fopenmp; OMP_NUM_THREADS=5. Both complete 35-cell outputs byte-identical, using submitted mass tables and merged kernel.
- Recompiled unique.cpp with -DSTEP=64 and the same flags; all 2,288 singleton density entries and header byte-identical.
- Original N111 reports regeneration of 1,920 used kernel rows (21,120 pairs). This review did not independently regenerate those rows, full mass.log or submass.log. Replay agreement does not prove all enclosures. Reproduction uses IEEE-754 binary64 and stated compiler settings.

## Paper review, preliminary
- The failure-intersection lower bound follows from the union bound on the SAME residual slice, with max-coordinate marking canceling the factorial. At the symmetric root only one failure event is required. The grid's common window for lower bounds and covering window for upper bounds have the correct direction in the inspected recurrence; the subset cap for the residual slice is used only to lower-bound failure, not reduce total mass.
- Forced-block singleton construction: the new block terms exceed all earlier terms, the terminal anchor exceeds every terminal block term because at least two terms occur and each exceeds the opposite slack. Descending decoding is forced, up to exchange of the two boxes. The block-label factorials cancel, and the slack-coordinate change of variables has unit Jacobian. No obvious paper error found in this restricted construction. Finite tests are not the proof.
- Uniform slack density q is a submeasure; removing it subtracts q L in mass and 4q J in energy, and charges 2q H once. Thus the residual Cauchy–Schwarz is not subtraction of two upper bounds. Removing 2q from the E/2 low-frequency multiplier, clamping negative multipliers, and retaining the original upper high-frequency tail has the correct direction. It removes a subset of K=1, NOT all K=1. The residual includes unrecognized singletons and all multiple hits.
- Joint subdomain partitions have dyadic endpoints, include the binomial and off-diagonal multiplicities, and select minima on whole cells; no new double counting apparent. Full rigorous code-to-math audit of the inherited kernel/outer-wing/tail interfaces and complete mass tables remains outstanding. No patch to the submitted numerical sources was justified on the checks performed.

## Exact ledger
- Hard 35 cells: 25247985510586287445/147573952589676412928 <= 0.171087004635.
- Old hard 35 cells: 0.180137644124; improvement about 0.009050639489.
- Current hard threshold: 0.158715482; conservative excess 0.012371522635.
- Conditional overall: 0.512078991452889. P1 threshold 0.499707469.
- Frozen outer: 213339078818763/1000000000000000; easy 20 cells: 4031/3906250 (still dependent on upstream audit); current m1,m2: 31655243/250000000.
- Exact admissible m1,m2 limit: 514533778407652516870436442927/4503599627370496000000000000000 (strict). A sufficient decimal target is m1,m2 < 0.114249449. For usable rounding/review margin, aim <=0.113000000.
- All N111 numbers remain candidate until full audit. Do not add gains to the threshold or charge easy cells twice.

## Next decision
Conserve Astra quota. Gemini N91 should optimize only m=1,2, with N89 per-cell fallback; aim to release more than 0.012371523. Prioritize j=11,13,15; investigate support reachability and efficient condition partitions with m=1,2-specific scaling, not direct reuse of the m>=3 triple-box normalization. Keep independent certification and checkpoint outputs. Do not disturb frozen outer/easy/hard ledger in the same task.
