# De-AI, Polishing, and Calibration Guide for AIoT Papers

Load this reference alongside [SKILL.md](../SKILL.md) whenever running `polish`, `de-ai`, or `audit` tasks. Every edit must obey **Rule 1 (zero first-person)** and **Rule 2 (strict fact, comparator, citation, and equation invariants)**.

## 1. Bidirectional Evidence-to-Verb Calibration

Good IEEE prose sits neither below its evidence (defensive over-hedging) nor above its evidence (over-claiming). Choose the verb that matches the exact level of evidence supplied in the manuscript:

| Supplied Evidence | Appropriate Objective Verbs / Phrasing | Avoid |
| :--- | :--- | :--- |
| Controlled comparison or direct measurement with numbers | `reduces`, `increases`, `reaches`, `achieves`, `outperforms` (with exact value + comparator) | `may potentially improve`, `proves universal superiority` |
| Statistical hypothesis test reported (with p-value, FDR, or CI) | `shows / confirms significant differences (p < ...)`, `significantly higher / lower (p < ...)` | `significantly` with no statistical test |
| Isolating ablation showing component effect | `removing X lowers Y by Z, indicating that X contributes to ...` | `proves X is the sole cause` (without full control) |
| Observational comparison or correlation (no isolating test) | `is associated with`, `co-occurs with`, `is consistent with` | `causes`, `drives`, `is due to` (when untested) |
| Plausible physical or algorithmic explanation not directly tested | `may`, `suggests`, `is a plausible explanation (untested here)` | `confirms`, `demonstrates`, `proves` |
| Controlled experiment ruling out main alternative explanations | `demonstrates`, `confirms` (scoped to tested conditions) | `guarantees in all cases`, `universally solves` |

### Six Legitimate Hedges You Must Preserve (Do Not Over-Correct)

* **Correlation vs. causation**: Keep `is associated with` or `is consistent with` when no controlled intervention or ablation exists.

* **Untested mechanism hypotheses**: Keep `may` or `suggests` when explaining a plausible physical cause not directly measured.

* **Real generalization boundaries**: Keep single-stated limits (e.g., indoor testbed only, fixed device count, tested illumination range) in Methodology, Discussion, or Limitations.

* **Statistical uncertainty**: Preserve all confidence intervals, standard deviations, p-values, and non-significant outcomes verbatim.

* **Fair scoping of prior work**: Keep condition qualifiers when comparing against cited studies (e.g., `under static-node assumptions`).

* **Limitations section content**: Keep concrete technical limitations specific and intact; never delete the only copy of a real boundary to sound decisive.

## 2. Defensive Writing Triage and Adverse Results

Before deleting a qualifier or caveat, classify its function:

| Defensive Pattern | Typical Signal | Action |
| :--- | :--- | :--- |
| **Hedge stacking** | `may potentially`, `could possibly`, `appears to possibly`, `to some extent ... somewhat` | Keep at most one qualifier matched to evidence, or drop if directly measured. |
| **Pre-emptive self-defense** | `this paper does not claim...`, `this is not to say...`, `it should be noted that this does not imply...` | Delete if nobody raised that objection; otherwise convert to one positive scope statement. |
| **Repeated disclaimer suffix** | `although further research is needed`, `under the tested experimental settings` repeated in every paragraph | Delete generic suffixes; state concrete scope once in Experimental Setup or Limitations. |
| **Concessive boilerplate** | `Although the proposed method has certain limitations, overall...`, `Admittedly, ... nevertheless...` | Cut vague concessions; if a limitation is specific, state it plainly after the claim. |
| **Pre-emptive denial of unmade inference** | Closing a result paragraph with `this does not isolate each module's contribution` when no isolation was claimed | Delete unless omitting it would actively mislead a reader. |
| **Source-deferral modesty** | `following the original formulation`, `retaining the reported parameters` when describing the paper's own setup | State the method and parameter values directly and cite the source normally (`[X]`). |
| **High-impact position violation** | Opening an Abstract, contribution item, paragraph topic sentence, or Conclusion with a caveat or disclaimer | Move the claim or finding first; place each real limitation once in Methodology or Limitations. |

### Handling Unfavorable or Trade-Off Results Neutrally

* Lead comparisons with the **strongest relevant baseline**, not only a weak baseline.

* State the exact condition, metric, and numbers (prefer ranges such as `2.1%-4.8%` over unexplained single averages when results span regimes).

* Never switch evaluation criteria mid-analysis to hide a weaker metric, and never inflate a localized trade-off into a global failure verdict.

* State trade-offs as measurements rather than apologies (e.g., `The proposed model runs in 37 ms compared with 11 ms for Baseline A while reducing parameters by 72.7%`, not `Regrettably, the model is slower`).

## 3. English Academic AI-Tell Catalog and Plain Substitutions

| Category | Signals to Flag | Fix |
| :--- | :--- | :--- |
| **AI signature vocabulary** | `delve`, `underscore`, `showcase`, `pivotal`, `intricate`, `tapestry`, `testament`, `realm`, `landscape` (abstract), `seamless(ly)`, `foster`, `harness`, `unlock`, `unveil`, `multifaceted`, `holistic`, `cutting-edge`, `synergy`, `paradigm shift`, `meticulous(ly)` | Replace with a plain engineering verb or concrete technical noun, or delete. |
| **Boilerplate emphasis** | `It is worth noting that`, `It should be noted that`, `It is important to note`, `Notably,`, `Importantly,`, `Crucially,` | Delete the filler; let the factual statement carry the emphasis. |
| **Significance hype** | `paves the way`, `opens new avenues`, `sheds light on`, `bridges the gap`, `of paramount importance`, `plays a vital/crucial/key role`, `lays a solid foundation` | State the concrete engineering consequence, or delete. |
| **Empty intensifiers** | `significantly` (no test), `substantially`, `dramatically`, `remarkably`, `extensive/comprehensive experiments`, `a wide range of`, `superior performance` | Replace with an existing number and comparator from the source, or drop the intensifier. Never invent missing numbers; route them to `Author Queries`. |
| **Nominalization & light verbs** | `perform an analysis of`, `conduct an investigation into`, `achieve an improvement in`, `make a comparison`, `in order to`, `with the aim of` | Use direct verbs: `analyze`, `investigate`, `improve`, `compare`, `to`. |
| **Copula avoidance** | `serves as`, `stands as`, `acts as`, `boasts`, `features` (when meaning `is` or `has`) | Replace with `is` or `has` unless denoting a true technical proxy/role. |
| **Formulaic openers / closers** | `In recent years, X has attracted increasing attention`, `With the rapid development of...`, mid-paper `In summary,` / `Overall, these results demonstrate the effectiveness of...` | Use a concrete domain need (Broad-to-Specific Funnel) at openings; cut pure restatement closers. |
| **Unbacked priority / novelty** | `to the best of our / the authors' / current knowledge`, `for the first time`, `the first study to`, repeated `novel` | State the exact architectural, constraint, or evaluation distinction compared with close prior work. |
| **Connective chains** | Two or more consecutive sentences opening with `Moreover`, `Furthermore`, `Additionally`, `In addition`, `Also`, `Consequently` | Keep connectives only for real causal or contrastive turns; otherwise let sentence order carry the logic. |
| **Superficial `-ing` tails** | Main clause + `, highlighting / underscoring / showcasing / demonstrating / ensuring ...` adding unearned claims | Delete the unearned tail, or turn an evidence-backed point into its own sentence. |
| **Figure-reference filler** | `As can be seen from Fig. X, it can be observed that ...` | Lead with the finding and put `(Fig. X)` in parentheses. |
| **Negative / reflexive contrast** | `not only X but also Y`, `rather than X, this paper Y` when X is a strawman nobody claimed | State the positive claim directly; keep `rather than` only against a real documented alternative. |
| **Synonym cycling** | Referring to the same method as `system`, `framework`, `approach`, `model`, `scheme` in one paragraph | Pick one canonical name and keep it consistent across the manuscript. |
| **Em-dash overuse & rule-of-three padding** | Em-dashes (`---`) used for reveals; three-item praise lists where one item has no evidence | Recast em-dashes with commas, parentheses, or separate sentences; retain only supported list items. |
| **Citation dumping** | `Many methods exist [1]-[8].` | Group by comparison axis and tie each citation to the specific assumption or method it represents. |

### Result-Reporting Completeness (Five Anchors)

Whenever a sentence claims experimental effectiveness or superiority, verify that the source supplies:

1. Dataset, testbed, or real-world scenario.
2. Specific baseline (leading with the strongest competitor).
3. Evaluation metric.
4. Exact numerical value (or range) and units.
5. Operating condition or constraint under which the result holds.

If any anchor is missing from the source text, do not invent it; keep the wording bounded and add an item to `Author Queries`.

## 4. Chinglish and Second-Language Engineering Grammar Fixes

Fix grammar and phrasing without altering any technical term, number, or claim (default to US IEEE spelling: `-ize`, `modeling`, `behavior`):

| Pattern | Fix |
| :--- | :--- |
| Empty openings (`There is a method that...`, `It has high accuracy`) | Put the concrete technical subject first (`The proposed method achieves...`). |
| Noun stack of 4+ nouns (`low-power edge multi-sensor fusion routing design problem`) | Keep <= 3 modifiers before the head noun; unpack the rest with `of` or `for`. |
| Dangling modifier (`Using the model, latency is reduced by 15%`) | Name the true actor or use a direct subject (`The model reduces latency by 15%`). |
| Bare `This` / `These` as subject (`This shows that...`) | Add the referent noun (`This latency drop shows that...`). |
| Article before acronym chosen by spelling (`a IoT node`, `an UAV`) | Match spoken sound (`an IoT node`, `a UAV`, `an SNR threshold`). |
| Pluralized uncountable nouns (`informations`, `equipments`, `softwares`, `feedbacks`, `researches`) | Use singular uncountable form or a countable noun (`two studies`, `equipment`). |
| `compared to` (for quantitative comparison) / `different than` / `is comprised of` | Use `compared with` / `different from` / `comprises` or `consists of`. |
| Subject-verb count agreement (`the number of nodes are`) | `The number of nodes is`; `a number of studies report`. |
| `which` vs. `that` | Restrictive clause: `that` (no comma); nonrestrictive: `, which`. |
| `respectively` with mismatched lists | Use only when both lists share identical length and order; otherwise split clauses. |
| Over-smoothing loss of author detail | Never erase specific hardware models, parameter settings, failure regimes, or constraints just to make a sentence sound smoother. |

## 5. Structural Checks (Reverse-Outline and First-Reading)

Run these two rapid checks on revised sections before finalizing:

* **Reverse-outline check**: Write the section's controlling claim in one line, then extract each paragraph's topic sentence. Cut or relocate any paragraph that serves no section claim, split paragraphs carrying two unrelated claims, merge redundant adjacent paragraphs, and delete pure restatement wrap-up lines.

* **First-reading check**: Re-read linearly as an IEEE engineer outside the project. Confirm that every symbol, acronym, and custom term is defined before first use, that every equation is introduced by the question it answers, and that paragraph lengths vary naturally rather than following an identical template across every section.
