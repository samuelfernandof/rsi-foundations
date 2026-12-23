# Evidence review · 17 December 2026

The survey draws on a selective review of research on recursive self-improvement, agent design, evaluation and transfer. Search dates refer to initial arXiv submissions. The most recent included submission dates to 16 December 2026. An arXiv posting alone does not establish peer review.

Version-specific readings include Duan et al. (v3), Hyperagents (v2), Harness Updating Is Not Harness Benefit (v2) and Self-Improvements in Modern Agentic Systems (v2). The Weco announcement and the authors’ subsequent arXiv report describe the same experiment.

## Scope of the checks

The [evidence ledger](data/evidence_ledger.csv) distinguishes 204 arXiv records (20 with selected full-text passages consulted in this update, 184 at record/abstract level), 31 DOI records checked through publisher or bibliographic search results, and ten source pages or opening pages of reports. A check of a DOI or arXiv entry does not certify every claim, every author in long bylines, or the operational availability of every direct download. If a version-specific link was unavailable, the base arXiv record was checked for title and version history. Prior consultation is shown in a separate column. The DOI check_url field is a supporting record; the primary_url field is the citation target. Percentages and intervals supplied by source papers are reported as such. No claim of independent experimental replication is made.

## Interpretation of results

- Sections 1 and 8: interpretation of the 4/26 common-start comparisons in Chen et al. (2610.27610v1), with the claim-specific denominator.
- Sections 9–12: optimizer policy inheritance, memory during revision versus execution, direct weight edits, and the interpretation of log-odds changes. The meta-analysis estimate quoted in Section 12 is the multi-round subgroup, not the pooled interval over all series.
- Section 13 and Appendix C: Hyperagents v2, PDF pp. 7, 10–11, 13 and 39. The new component experiment isolates transfer of the meta-agent. Figure 11 plots all 20 imp@50 values; the five observations in each condition are source runs. The 200-iteration endpoint figure preserves the previously transcribed values. The note on exact two-sided inference does not infer which variant the authors ran.
- Section 14: separate the AIDE² controller comparison from the quality of its inner research agent. For RSI4S-Bench (2612.10785v2, Table 3), the CSV retains the signs and units of L5 minus L4. In column order the favorable directions are +, −, +, +, +, −. For the first two columns the last four model rows are means over three repeated runs as marked by the source. Two settings share a project; the 42 contrasts are dependent.
- Sections 15–16: simulated transfer and fixed budgets; single proposals versus selection over multiple trials; a patch replay using 2612.16674v1, Table 1B, Eq. 1. Gain and loss are joint fractions, not conditional rates. The 8.1-point comparison is a difference between patch groups. The −1.5-point result is relative to the parent. The toy search calculation is an illustration, not a fit.
- Sections 18–20: oversight during delegation, the distinction between individual recall and union coverage in FalseLead, and an explicitly proposed four-condition extension of the RSI-Drift comparison.
- Section 23 and conclusion: repeated transfer with an equal-budget alternative and the option of keeping the parent.

## Analytical conventions

Appendix C distinguishes allocated rollouts from the point at which the best prompt was found. The value-of-computation expression conditions on the realized signal.
