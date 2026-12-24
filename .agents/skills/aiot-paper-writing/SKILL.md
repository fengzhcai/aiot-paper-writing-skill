---
name: aiot-paper-writing
description: Draft, structure, polish, de-AI, and audit English academic papers (especially IEEE journals and conferences) in the AIoT domain, covering embedded/IoT systems, edge intelligence, wireless communication, and real-world deployments. Use when the user asks to write, outline, polish, humanize, de-AI, review, or extend an AIoT paper, convert a conference paper into a journal manuscript, or draft and refine sections such as Abstract, Introduction, Related Work, System Architecture, Methodology, Evaluation, or Conclusion.
---

# AIoT Paper Writing

## Summary

Produce and refine publication-grade English AIoT academic manuscripts (or individual sections) written in plain, direct IEEE engineering prose, enforcing strict fact preservation, objective third-person/passive voice, bidirectional evidence-verb calibration, broad-to-specific openings, disciplined sentence rhythm, progressive bottom-up validation, and end-to-end logical consistency.

## When to Use

* Drafting a full AIoT journal or conference paper in English from experiment notes, system diagrams, tables, or outlines.

* Writing or revising individual paper sections (Title, Abstract, Introduction, Related Work, System Architecture, Methodology, Evaluation, Conclusion).

* Polishing, humanizing, or de-AI editing existing drafts while strictly preserving every number, unit, comparator, citation, and equation.

* Extending a previously published conference paper into a full-length journal manuscript in compliance with the target venue's review model and policy.

* Designing comparative literature matrices, figure/table allocation plans, reference screening criteria, or manuscript-level consistency audits.

## Steps

1. **Input Check, Mode Selection, and Reference Loading**

   Before editing or drafting, confirm the available context from the user:

   * Requested mode: `draft` (write from materials), `polish` / `de-ai` (refine existing prose), `audit` (diagnose issues read-only), or `extend` (conference-to-journal extension). For `polish` / `de-ai`, confirm depth: `light` (grammar and clarity only), `standard` (default: logic flow, de-AI, and plain IEEE prose), or `structural` (rebuild paragraph logic).

   * Target venue type, focus, and peer-review model (single-blind vs. double-blind; e.g., IEEE IoT Journal, IEEE Transactions on Consumer Electronics, IEEE Sensors Journal, or an IEEE conference).

   * Core system scope, target application scenario, and main constraints (cost, power, bandwidth, latency, edge compute, environmental factors).

   * Available materials (experimental metrics, baselines, hardware specs, equations, prior conference paper and the target journal's conference-to-journal extension policy if applicable).

   * Requested scope (full outline, specific section, or full draft).

   If critical factual inputs (e.g., experimental numbers, hardware models, baseline results) are missing, ask concise clarifying questions first. Never insert `[TBD]` placeholders into submission-ready prose; keep the manuscript wording conservatively bounded and list missing items outside the prose under `Author Queries`.

   Load references progressively as needed:

   * Read [references/style-examples.md](./references/style-examples.md) when drafting or refining an Abstract, Introduction, or prose-heavy section.

   * Read [references/deai-polish-guide.md](./references/deai-polish-guide.md) for any `polish`, `de-ai`, or `audit` task.

2. **Enforce Non-Negotiable Hard Rules**

   Apply these six hard rules across every section without exception:

   * **Rule 1 - Objective Third-Person and Passive Voice (Zero First-Person)**: Use clear objective third-person active sentences (`This research proposes...`, `The proposed system operates...`, `Testing results show...`) together with passive voice where appropriate (`Experiments were conducted...`). Never use first-person pronouns (`we`, `I`, `us`, `our`, `my`). Reason: maintains objective IEEE engineering tone while keeping sentences direct and readable.

     * Replace `We propose...` with `In this paper, ... is proposed.` or `This paper proposes...`
     * Replace `Our system uses...` with `The proposed system uses...`
     * Replace `We conducted experiments...` with `Experiments were conducted to evaluate...`
     * Replace `We found that...` with `Experimental results show that...`

   * **Rule 2 - Strict Fact, Evidence, and Disclosure Invariants**: Never fabricate, delete, or alter numbers, units, percentages, comparators, citations (`\cite`), cross-references (`\ref`/`\label`/`\eqref`), equations, symbols, dataset names, or method names during drafting or polishing. Keep every relative gain anchored to its comparator in the same or adjacent sentence. Never introduce a causal explanation (`due to`, `because of`, `attributable to`) absent from supplied measurements, derivations, or isolating ablations. This skill improves clarity and engineering rigor; it does not claim to evade AI detectors and never replaces or weakens venue-mandated generative-AI disclosures.

   * **Rule 3 - Reference Quality Gate**: Aside from opening statements that motivate the problem with industry statistics, market reports, standards, or official bulletins, all academic citations must come from cited textbooks or peer-reviewed papers. Prioritize **high-impact journals (IF > 5)** and **well-known conferences**. Avoid very short papers, zero-citation articles, university theses/dissertations, and low-quality conferences unless the topic is directly and uniquely aligned for comparison.

   * **Rule 4 - Conference-to-Journal Extension Transparency and Review-Model Compliance**: When extending a prior conference paper into a journal manuscript, first check the target journal's specific conference-to-journal policy (minimum required percentage of new technical content, allowed text/figure overlap, mandatory difference summary or prior-paper upload, and citation/anonymization rules) and its peer-review model:

     * **Single-blind review**: Explicitly cite the prior conference paper and clearly enumerate the incremental contributions achieved **after** the conference version (especially in the Introduction contribution list, e.g., `Building upon the preliminary work in [X], specific contributions after [X] are summarized as follows:`). Reference unchanged baseline modules concisely and focus depth and visual emphasis on the new extensions.
     * **Double-blind review**: Never mention or imply authorship of the prior conference paper inside the manuscript if prohibited by the venue's anonymization policy. Disclose the prior conference paper and incremental differences solely through the journal's designated confidential submission channel (e.g., cover letter, submission form, or anonymized supplementary file).

   * **Rule 5 - Natural IEEE Engineering Prose, Bidirectional Calibration, and Anti-AI-Style Gate**: Write plain, direct, authentic engineering prose whose certainty strictly matches its evidence. Enforce five controls (full catalogs in [references/deai-polish-guide.md](./references/deai-polish-guide.md)):

     * **Bidirectional evidence calibration (no over-hedging, no over-claiming)**: Cut defensive hedge stacking (`may potentially`, `could possibly`), pre-emptive apologies (`admittedly`, `it should be noted that this does not imply`), and repeated generic disclaimers (`although further research is needed`). Equally, never over-correct into over-claiming: match verbs to evidence (`outperforms / reduces / reaches` for direct measurements; `significantly` only with a statistical test; `indicates X contributes` for ablations; `is associated with / consistent with` for correlations; `may / suggests` for untested mechanisms; reserve `demonstrates / confirms` for controlled tests that rule out main alternatives). Preserve legitimate hedges encoding real uncertainty, statistical intervals, and single-stated scope boundaries.
     * **Claim-first positioning and neutral adverse results**: In high-impact positions (Abstract, contribution list, topic sentences, Conclusion opening), lead with the claim or finding rather than a caveat; state each real limitation once in Methodology or Limitations/Conclusion. Report unfavorable comparisons neutrally with exact metrics, conditions, and strongest-baseline context without hiding them or turning a local trade-off into a global flaw.
     * **No abstract noun stacking or synonym cycling**: Break up 4-6 word abstract noun chains into direct verbs and concrete physical/engineering terms. Keep one canonical name per system, module, or dataset throughout the paper instead of cycling synonyms (`system / framework / approach / model`).
     * **Replace high-frequency LLM clichés and stiff constructions**: Prefer plain IEEE phrasing over recurring AI-style expressions:

       | Avoid (AI-Heavy / Stiff) | Prefer (Plain IEEE Prose) |
       | :--- | :--- |
       | `enables` / `..., yet ...` / `Consequently,` | `allows` or `supports` / `..., but ...` / `However,` or `As a result,` |
       | `utilizes` / `facilitates` / `in order to` / `prior to` / `subsequently` | `uses` (keep noun `utilization`) / `allows` or `helps` / `to` / `before` / `then` |
       | `serves as` / `perform an analysis of` / `As can be seen from Fig. X` | `is` / `analyze` / `... (Fig. X)` |
       | `executes a ... data-driven pipeline` | `operates in [N] steps` / `uses a [N]-step method` |
       | `passive telemetry` / `battery endurance` | `sensor monitoring` / `battery life` |
       | `auditable`, `plug-and-play`, `pathway`, `landscape`, `delve into`, `pivotal`, `holistic` | concrete plain words (`clear`, `practical`, `guidelines`, `solution`, `method`) |
       | Overused trailing participles (`..., leaving ...` / `..., thereby ...` / `..., highlighting ...`) | clean follow-up or coordinate clauses (`This ...`, `As a result, ...`, `Testing results show that ...`) |

     * **Information layering and acronym hygiene**: Keep high-level sections (Abstract and Introduction) immediately readable to cross-disciplinary IEEE reviewers. Highlight concrete, intuitive quantitative gains grounded in supplied evidence; defer granular statistical test names and narrow buzzwords to Methodology and Evaluation. Briefly gloss custom or domain-specific terms in plain words on first mention. Avoid defining acronyms in the Abstract for custom or one-off terms that are not reused later in the Abstract (standard widely recognized IEEE abbreviations or the paper's primary system/model acronym may be kept per venue convention; never define single-use Abstract acronyms for secondary metrics or sub-modules).

   * **Rule 6 - Final Full-Manuscript Logical Consistency Check**: Never treat a multi-section draft or revision as finished until running Step 5 (end-to-end logical self-consistency and invariant verification).

3. **Apply Core Writing Standards and Sentence Rhythm**

   * **Topic Sentence and Sentence-Level Progression**: Start every paragraph with a clear topic sentence stating what the paragraph covers. Ensure every sentence logically advances the previous sentence, and keep all content strictly anchored to the paper title and core research scope.

   * **Broad-to-Specific Funnel Opening (Abstract and Introduction)**: Never jump abruptly into a narrow sub-scenario, niche device, or specialized technique in sentence 1, and avoid hollow cliché openers (`In recent years, X has attracted increasing attention`, `With the rapid development of technology`). Open through a smooth three-layer funnel: (1) a concrete, familiar domain or societal need every reader immediately recognizes, (2) one bridging sentence narrowing to the specific operational scenario and its real engineering/economic constraint (e.g., cost, power, coverage, latency), and (3) a clear `However,` pivot stating what existing systems focus on versus what practical capability they fail to deliver.

   * **Precision Problem Framing**: Across the Introduction and overall narrative, follow a tight causal chain: (1) clearly define what the problem is, (2) demonstrate with evidence that it remains unsolved, (3) explain why it remains unsolved and identify the core technical bottlenecks, and (4) explain why the proposed solution resolves them. Keep the problem boundary precise - neither too broad/vague nor too narrow/trivial.

   * **Constraint-Driven Inevitability**: Derive design choices causally from real-world constraints (cost, power, memory/thermal limits, RF/bandwidth regulations, environmental noise) and eliminate alternatives step by step so every component choice feels justified.

   * **Venue Alignment**: Mirror the priorities and vocabulary of the target journal (e.g., regulatory compliance, network capacity, and low-power endurance for IoT networking journals; affordability, accessibility, on-device efficiency, and user experience for consumer-electronics journals).

   * **Explicit Impact Articulation**: Clearly surface and articulate the paper's broader engineering, practical, economic, or societal impact rather than stopping at isolated technical metrics. Thread impact across four anchor points:

     * **Abstract**: Close with a plain, grounded impact sentence (`By using [System/Framework], ...` or `Based on this research, ...`) stating what real users or operators can achieve, rather than abstract buzzword slogans.
     * **Introduction**: Show why solving the defined problem matters at scale and what practical barrier the proposed solution removes.
     * **Evaluation**: Translate headline metrics into operational meaning (e.g., lower hardware cost, longer unattended battery life, higher usability, or reliable field decision-making).
     * **Conclusion**: Synthesize real-world adoption value, cross-scenario generalizability, and full-circle alignment with the opening motivation.

   * **Sentence Rhythm Control**:

     * As a **full-manuscript soft guideline**, aim for an average sentence length of **20-23 words** (~15%-20% short <= 12 words, ~50%-55% medium 13-24 words, ~25%-35% long 25-30 words; short standalone paragraphs and Abstracts may naturally depart from these ratios). Keep individual sentences generally at or under ~30 words (avoid overlong > 30-word clause stacks) and avoid monotonous lengths (target length CV >= 0.35).
     * Alternate sentence lengths (aim for ~10-12 words average contrast between adjacent sentences). Avoid three or more consecutive long sentences; follow dense causal explanations with a crisp short takeaway sentence.
     * Adapt pacing by section: concise medium sentences in Abstract and System Architecture; denser analytical sentences in Methodology; higher short-sentence frequency in Evaluation to deliver headline metrics, causal links, and figure pointers cleanly.
     * Use three proven paragraph cadences: data reporting (`short topic sentence -> medium comparisons -> short figure pointer`), causal analysis (`medium overview -> long physical/algorithmic cause -> short punchy conclusion -> medium wrap-up`), and overview/abstract (`2-3 medium-long setup sentences -> 1-2 short sentences naming the core model or key metric -> medium-long mechanism/impact`).
     * Vary sentence openings naturally across concrete technical subjects, purpose (`To evaluate / To address ...`), contrast (`However / Although / Unlike / Conversely / Despite ...`), causal (`Based on / According to / Therefore ...`), temporal (`Before / After / During / Once ...`), and scope (`In this work / Regarding / Specifically ...`). **Never start two or more consecutive sentences with additive/transition connectives** (`Moreover`, `Furthermore`, `Additionally`, `In addition`, `Consequently`); use connectives only when a genuine logical shift requires one, and prefer direct content subjects with parenthetical figure/table pointers (`... (Fig. X)`).

   * **Figure and Table Allocation**: Add figures and tables strictly based on content needs so that key insights are clear at a glance.

     * **Figures** highlight the **proposed method, system architecture, workflows, and engineering designs** (combine clean block/schematic diagrams with real prototypes, field setups, or visual outputs; use clear reference lines, shaded event bands, visual-diff shading, and high-contrast annotations).
     * **Tables** highlight **quantitative experimental results and multi-angle comparisons** (place the `Proposed System` in the bottom row and bold winning metrics, compliant settings, or primary drivers).

4. **Execute the Matching Workflow (Drafting vs. Polishing / De-AI)**

   **4A. Drafting Mode - Six-Section AIoT Journal Blueprint**

   Structure full papers with a lean preamble (~18%-21% of main text: Sections I-II) and a balanced technical core (~75%-80%: Sections III-V). Follow these section-specific standards:

   > **Title & Keywords**
   >
   > Follow `[Technology Paradigm / Grade] + [System Entity] + [Core Algorithm / Acronym] + [High-Value Task / Scenario]`. Define a memorable acronym for the core algorithm/system and reuse it consistently. Provide 4-5 alphabetized Index Terms spanning paradigm, method, system, and domain.

   > **Abstract (Strict 3-Part Budget)**
   >
   > * **Part 1 - Problem (<= 1/3 - Broad-to-Specific Funnel)**: Open from a concrete, familiar domain/trend (1 sentence), narrow to the specific scenario and real constraint (1 sentence), and pivot with `However,` to the unresolved gap in existing systems (1 sentence).
   > * **Part 2 - Method (~1/3 - Plain Direct Architecture)**: State the proposed system/framework and core steps plainly (`This research proposes ...`, `operates in N steps`, `uses ...`). Briefly gloss custom terms in parentheses and avoid one-off custom acronyms or marketing buzzwords.
   > * **Part 3 - Results & Impact (~1/3 - Intuitive Metrics + Grounded Closing)**: Report 2-3 concrete, intuitive quantitative results (defer granular statistical test labels to Methodology/Evaluation) and close plainly (`By using [System], ...` or `Based on this research, ...`) with tangible real-world impact.

   > **I. Introduction (~10%-12%)**
   >
   > Progress smoothly paragraph by paragraph using clear topic sentences:
   >
   > 1. **Broad-to-Specific Funnel Opening**: Start from a broad familiar domain or societal/industry need backed by authoritative statistics, then narrow smoothly to the specific application scenario and practical constraints (never open abruptly with a narrow sub-system or with empty cliché openers).
   > 2. Existing limitations and barriers showing the problem remains unsolved.
   > 3. Technological opportunity and systematic elimination of unsuitable alternatives (optionally backed by a technology comparison table).
   > 4. Precise problem definition and core technical bottlenecks.
   > 5. Proposed system overview, practical significance, and **4-5 numbered contributions** progressing from complete system/deployment -> core algorithm/protocol -> key quantitative/robustness results -> end-to-end field validation and real-world impact. (If extending a conference paper under **single-blind** review, explicitly declare contributions after `[X]` here; under **double-blind** review, keep the manuscript anonymous and follow the journal's official extension policy.)

   > **II. Related Work (~7%-8%)**
   >
   > * Open with a scope boundary sentence avoiding overlap with Section I.
   > * Group literature into 2 orthogonal technical tracks and compare prior studies from **multiple angles** (e.g., sensing/comm modality, cost, real-time capability, power, robustness, compliance, usability).
   > * Synthesize comparisons in a **multi-column comparative matrix table** with `Proposed System` bolded in the final row.
   > * Close with a polite yet sharp transition acknowledging prior feasibility while highlighting the unresolved multi-dimensional gap.

   > **III. System Architecture Design (~9%-11% - Focus on WHAT)**
   >
   > * Decouple high-level architecture (`WHAT is built`) from algorithmic/mathematical details (`HOW and WHY` in Section IV).
   > * Open with a full-width system overview diagram (Fig. 1) integrating hardware, network, computation, and feedback flow.
   > * Present physical hardware modules, communication topology, and operational workflow cleanly (e.g., setup phase vs. working phase).

   > **IV. Methodology (~25%-33% - Focus on HOW and WHY)**
   >
   > * **Generalizable Problem Formulation**: Define the technical problem accurately - neither too broad nor too narrow. Never hardcode the formulation to only one special case at the expense of generality; cover relevant operating regimes explicitly.
   > * **Selective, Rigorous Equations**: Omit routine generic textbook formulas by default. Include equations only when they are essential to **derive constraints, formalize the proposed method, or validate performance**, written rigorously and concisely as the theoretical foundation.
   > * **Explicit Design Rationale (`Why X over Y`)**: Justify every major architectural, algorithmic, protocol, and training choice under stated system constraints.

   > **V. Evaluation and Testing (~31%-40% - Progressive Bottom-Up Validation)**
   >
   > Advance experiments step by step from foundational feasibility to full system proof:
   >
   > 1. **Tier 1 - Foundational Feasibility & Baseline Comparison**: Validate the underlying theoretical/algorithmic feasibility and core advantages against representative baselines (leading with the strongest competitor) first.
   > 2. **Tier 2 - Stress & Robustness Testing**: Evaluate stability under challenging real-world perturbations (e.g., extreme weather, lighting shifts, noise, packet loss, motion blur).
   > 3. **Tier 3 - End-to-End Real-World Field Validation**: Verify complete hardware-software system accuracy, latency, communication, or endurance in real outdoor/operational environments, cross-validating analytical predictions against measured field data where applicable.
   > 4. **Tier 4 - Comprehensive Function & Application Value**: Demonstrate downstream tasks, visualization, alerts, or measurable end-user improvement.
   >
   > Write result-analysis paragraphs using `Claim / Value + Comparator -> Causal Mechanism (only when evidence-backed) / Honest Trade-off -> Practical Impact / Takeaway`. Ensure every experimental claim reports the dataset/scenario, strongest baseline, metric, numerical value (or range), and operating condition. Explain physical or algorithmic causes only when backed by measurements, ablations, or derivations; label untested explanations clearly as hypotheses or move them to future work.

   > **VI. Conclusion (~3%-6%)**
   >
   > * Synthesize the proposed architecture and core algorithmic mechanism without copy-pasting the Abstract.
   > * Highlight decisive quantitative field results.
   > * State generalizability to related scenarios, note concrete future extensions, and bookend back to the opening real-world motivation.

   **4B. Polishing, De-AI, and Audit Mode (`polish`, `de-ai`, `audit`)**

   When revising existing prose rather than drafting from scratch, follow this four-step closed loop (see [references/deai-polish-guide.md](./references/deai-polish-guide.md)):

   1. **Scan and diagnose first**: When editing a file with Python available, run `python <skill-directory>/scripts/check_polish.py scan <file>` (e.g., `.agents/skills/aiot-paper-writing/scripts/check_polish.py`) to collect candidate AI tells, defensive hedges, over-claiming verbs, first-person slips, connective runs, and sentence-length CV; for pasted chat text or environments without Python, perform the same scan manually. Diagnose structural failure modes before changing any wording.
   2. **Lock protected invariants**: Inventory every number, unit, percentage, comparator, citation key, equation, symbol, technical entity, and evidence-bearing hedge; none may be altered, added, or dropped.
   3. **Rewrite in priority order**: (1) preserve facts -> (2) repair engineering logic and claim-first order -> (3) align with section function -> (4) remove AI tells, defensive shells, and Chinglish while preserving author-specific technical details -> (5) polish sentence rhythm and plain IEEE prose. Keep paragraph count and technical details intact unless `structural` depth is requested.
   4. **Verify and report**: When editing a file with Python available, re-run `scan` and run `python <skill-directory>/scripts/check_polish.py diffcheck <before> <after>` (otherwise verify every number, unit, comparator, citation, and equation manually) to confirm zero unauthorized changes. Deliver: (a) revised text, (b) grouped `Change Ledger` (`Category | Before | After | Reason`), (c) `Preserved Hedges & Invariants` (including diffcheck summary), and (d) `Author Queries` (only if evidence is missing; each item lists Missing item, Blocked wording, Action, and Fallback). For `audit` mode, return diagnosed findings without rewriting source text.

5. **Run the Final Full-Manuscript Logical Consistency Check**

   Before delivering the final output, verify end-to-end coherence across six checkpoints:

   * **Title <-> Body**: Every subsection and claim directly serves the scope declared in the title.

   * **Problem <-> Method <-> Evaluation**: Every challenge defined in Section I is addressed in Sections III-IV and empirically verified in Section V.

   * **Cross-Section Consistency**: Numbers, units, metrics, comparators, acronyms, mathematical symbols, and figure/table references match identically across Abstract, Introduction, Methodology, Evaluation, and Conclusion.

   * **Structure and Clarity Check**: Run a quick reverse-outline (verify each paragraph's topic sentence maps to the section claim; split dual-claim paragraphs and remove pure restatement wrap-ups) and first-reading check (symbols/terms defined before use; no unannounced jumps or monotonous paragraph templates).

   * **Extension Alignment (if applicable)**: Every incremental contribution claimed after the prior conference paper is substantiated in the body and experiments, complies with the target journal's specific conference-to-journal policy, and preserves strict anonymity if the journal uses double-blind review.

   * **Voice, Calibration, Invariants, and Format Audit**: Zero first-person pronouns (`we`, `I`, `us`, `our`), zero altered numbers/units/comparators/citations/equations, broad-to-specific openings in Abstract and Introduction, bidirectional verb-evidence calibration (neither defensive nor over-claimed), zero consecutive connective chains, no synonym cycling, plain IEEE prose, grounded practical impact, and compliant reference quality standards.

## Gotchas

* **Never fabricate or silently mutate facts, numbers, comparators, citations, or equations**: During drafting, place missing items in `Author Queries` rather than inventing values or leaving `[TBD]` inside submission-ready text. During polishing, preserve every source number, unit, comparator, citation key, and equation verbatim.

* **Never invent causal mechanisms during polishing**: Keep observed comparisons descriptive unless supplied measurements, derivations, or isolating ablations establish the cause.

* **Never slip into first-person voice**: Even in transitions, trade-off explanations, or contribution lists, avoid `we`, `I`, `us`, `our`, and `my`; use objective third-person active constructions or passive voice.

* **Never over-correct into over-claiming**: Removing defensive hedging does not mean deleting real uncertainty, statistical intervals, or scope boundaries; match verb strength strictly to evidence strength.

* **Never claim detector evasion or strip AI disclosures**: This skill improves clarity and academic rigor; always keep venue-required generative-AI disclosures intact.

* **Never open Abstract or Introduction abruptly or with empty clichés**: Enter through a concrete, familiar domain and narrow smoothly to the specific constraint and gap; avoid hollow openers such as `In recent years, X has attracted increasing attention`.

* **Never stack consecutive sentence-initial connectives or abstract noun chains**: Do not chain `Moreover / Furthermore / Additionally` across adjacent sentences, do not cycle synonyms for one technical entity, and replace stiff AI clichés (`enables`, `..., yet ...`, `Consequently,`, `utilizes`, `plug-and-play`, `pathway`, `delve into`) with plain IEEE engineering verbs and nouns.

* **Do not dump generic textbook equations or over-narrow Methodology**: Include equations only when they motivate, formalize, or validate the proposed method, and formulate models for general operating regimes rather than one hardcoded case.

* **Do not skip the bottom-up experimental order or leave paper impact implicit**: Prove underlying algorithmic/theoretical feasibility against strong baselines before scaling to full-system claims, and connect quantitative results to concrete practical impact (`By using ...` / `Based on this research, ...`).

* **Never break double-blind anonymity**: When extending a conference paper to a double-blind journal, never disclose the conference-to-journal authorship link in the manuscript text; always verify the target journal's exact extension policy first.
