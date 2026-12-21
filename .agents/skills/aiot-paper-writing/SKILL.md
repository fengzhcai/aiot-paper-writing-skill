---
name: aiot-paper-writing
description: Draft, structure, and refine English academic papers (especially IEEE journals and conferences) in the AIoT domain, covering embedded/IoT systems, edge intelligence, wireless communication, and real-world deployments. Use when the user asks to write, outline, polish, review, or extend an AIoT paper, convert a conference paper into a journal manuscript, or draft specific sections such as Abstract, Introduction, Related Work, System Architecture, Methodology, Evaluation, or Conclusion.
---

# AIoT Paper Writing

## Summary

Produce publication-grade English AIoT academic manuscripts (or individual sections) that follow a rigorous six-section engineering architecture, objective passive/third-person voice, constraint-driven problem framing, disciplined sentence rhythm, progressive bottom-up experimental validation, and end-to-end logical consistency.

## When to Use

* Drafting a full AIoT journal or conference paper in English from experiment notes, system diagrams, tables, or outlines.

* Writing or revising individual paper sections (Title, Abstract, Introduction, Related Work, System Architecture, Methodology, Evaluation, Conclusion).

* Extending a previously published conference paper into a full-length journal manuscript with explicit incremental contributions.

* Refining academic English for strict passive/third-person objectivity, topic-sentence clarity, sentence rhythm, and cross-section logical coherence.

* Designing comparative literature matrices, figure/table allocation plans, or reference screening criteria.

## Steps

1. **Input Check and Scope Confirmation**

   Before drafting, verify the available context from the user:

   * Target venue type, focus, and peer-review model (single-blind vs. double-blind; e.g., IEEE IoT Journal, IEEE Transactions on Consumer Electronics, IEEE Sensors Journal, or an IEEE conference).

   * Core system scope, target application scenario, and main constraints (cost, power, bandwidth, latency, edge compute, environmental factors).

   * Available materials (experimental metrics, baselines, hardware specs, equations, prior conference paper and the target journal's conference-to-journal extension policy if applicable).

   * Requested scope (full outline, specific section, or full draft).

   If critical factual inputs (e.g., experimental numbers, hardware models, baseline results) are missing, ask concise clarifying questions first or mark missing values explicitly as `[TBD: ...]` rather than inventing them.

2. **Enforce Non-Negotiable Hard Rules**

   Apply these five hard rules across every section without exception:

   * **Rule 1 - Objective Passive / Third-Person Voice**: Use passive voice and objective third-person subjects (`the proposed system`, `this research`, `this paper`, `the model`, `experimental results`). Never use first-person pronouns (`we`, `I`, `us`, `our`, `my`). Reason: maintains formal, objective engineering tone expected in IEEE system papers.

     * Replace `We propose...` with `In this paper, ... is proposed.` or `A ... is developed to ...`
     * Replace `Our system uses...` with `The proposed system utilizes...`
     * Replace `We conducted experiments...` with `Experiments were conducted to evaluate...`
     * Replace `We found that...` with `Experimental results demonstrate that...`

   * **Rule 2 - Reference Quality Gate**: Aside from opening statements that motivate the problem with industry statistics, market reports, standards, or official bulletins, all academic citations must come from cited textbooks or peer-reviewed papers. Prioritize **high-impact journals (IF > 5)** and **well-known conferences**. Avoid very short papers, zero-citation articles, university theses/dissertations, and low-quality conferences unless the topic is directly and uniquely aligned for comparison.

   * **Rule 3 - Conference-to-Journal Extension Transparency and Review-Model Compliance**: When extending a prior conference paper into a journal manuscript, first check the target journal's specific conference-to-journal policy (e.g., minimum required percentage of new technical content, allowed text/figure overlap, mandatory difference summary or prior-paper upload, and citation/anonymization rules) and its peer-review model:

     * **Single-blind review**: Explicitly cite the prior conference paper and clearly enumerate the incremental contributions achieved **after** the conference version (especially in the Introduction contribution list, e.g., `Building upon the preliminary work in [X], specific contributions after [X] are summarized as follows:`). Reference unchanged baseline modules concisely and focus depth and visual emphasis on the new extensions.
     * **Double-blind review**: Never mention or imply authorship of the prior conference paper inside the manuscript (do not reveal the extension relationship in the paper text if prohibited by the venue's anonymization policy). Disclose the prior conference paper and incremental differences solely through the journal's designated confidential submission channel (e.g., cover letter, submission form, or anonymized supplementary file) according to the journal's official instructions.

   * **Rule 4 - No Defensive or Over-Hedged LLM Writing**: Avoid defensive, self-undermining phrasing typical of language models. Do not weaken evidence-backed results with excessive hedges (`may`, `might`, `could potentially`, `appears to suggest`, `to some extent`), pre-emptive apologies (`admittedly`, `while not without limitations`, `it should be noted that`, `one possible concern is`), or hollow AI filler (`delve into`, `it is important to note that`, `pivotal`, `comprehensive landscape`). State empirically verified findings directly and confidently (`achieves`, `demonstrates`, `confirms`, `reduces`, `maintains`). When scoping accuracy or applicability, state exact tested operating bounds and conditions instead of vague disclaimers, and present engineering trade-offs or future extensions constructively.

   * **Rule 5 - Final Full-Manuscript Logical Consistency Check**: Never treat a multi-section draft as finished until running Step 5 (end-to-end logical self-consistency verification).

3. **Apply Core Writing Standards and Sentence Rhythm**

   * **Topic Sentence and Sentence-Level Progression**: Start every paragraph with a clear topic sentence stating what the paragraph covers. Ensure every sentence logically advances the previous sentence, and keep all content strictly anchored to the paper title and core research scope.

   * **Precision Problem Framing**: Across the Introduction and overall narrative, follow a tight causal chain: (1) clearly define what the problem is, (2) demonstrate with evidence that it remains unsolved, (3) explain why it remains unsolved and identify the core technical bottlenecks, and (4) explain why the proposed solution resolves them. Keep the problem boundary precise - neither too broad/vague nor too narrow/trivial.

   * **Constraint-Driven Inevitability**: Derive design choices causally from real-world constraints (cost, power, memory/thermal limits, RF/bandwidth regulations, environmental noise) and eliminate alternatives step by step so every component choice feels justified.

   * **Venue Alignment**: Mirror the priorities and vocabulary of the target journal (e.g., regulatory compliance, network capacity, and low-power endurance for IoT networking journals; affordability, accessibility, on-device efficiency, and user experience for consumer-electronics journals).

   * **Explicit Impact Articulation**: Clearly surface and articulate the paper's broader engineering, practical, economic, or societal impact rather than stopping at isolated technical metrics. Thread impact deliberately across four anchor points:

     * **Abstract**: Close with the concrete real-world deployment or user-level impact unlocked by the system.
     * **Introduction**: Show why solving the defined problem matters at scale and what practical barrier the proposed solution removes.
     * **Evaluation**: Translate headline metrics into operational meaning (e.g., lower hardware cost, longer unattended endurance, higher usability, or reliable field decision-making).
     * **Conclusion**: Synthesize real-world adoption value, cross-scenario generalizability, and full-circle alignment with the opening motivation.

   * **Sentence Rhythm Control**:

     * Target an average sentence length of **20-23 words**, balancing **15%-20% short sentences (<= 12 words)**, **50%-55% medium sentences (13-24 words)**, and **25%-35% long sentences (>= 25 words)**.
     * Alternate sentence lengths (aim for ~10-12 words average contrast between adjacent sentences). Avoid three or more consecutive long sentences; follow dense causal explanations with a crisp short takeaway sentence.
     * Adapt pacing by section: concise medium sentences in Abstract and System Architecture; denser analytical sentences in Methodology; higher short-sentence frequency in Evaluation to deliver headline metrics, causal links, and figure pointers cleanly.
     * Use three proven paragraph cadences: data reporting (`short topic sentence -> medium comparisons -> short figure pointer`), causal analysis (`medium overview -> long physical/algorithmic cause -> short punchy conclusion -> medium wrap-up`), and overview/abstract (`2-3 medium-long setup sentences -> 1-2 short sentences naming the core model or key metric -> medium-long mechanism/impact`).
     * Rotate syntactic openers across adjacent sentences to keep passive voice fluid and natural: purpose (`To evaluate / To address ...`), contrast (`However / Although / Unlike / Conversely / Despite ...`), additive (`Moreover / Furthermore / Additionally ...`), causal (`Based on / According to / Therefore ...`), temporal (`Before / After / During / Once ...`), scope (`In this work / Regarding / Specifically ...`), and visual pointers (`As shown in Table ... / Fig. X illustrates ...`).

   * **Figure and Table Allocation**: Add figures and tables strictly based on content needs so that key insights are clear at a glance.

     * **Figures** highlight the **proposed method, system architecture, workflows, and engineering designs** (combine clean block/schematic diagrams with real prototypes, field setups, or visual outputs; use clear reference lines, shaded event bands, visual-diff shading, and high-contrast annotations).
     * **Tables** highlight **quantitative experimental results and multi-angle comparisons** (place the `Proposed System` in the bottom row and bold winning metrics, compliant settings, or primary drivers).

4. **Draft Using the Six-Section AIoT Journal Blueprint**

   Structure full papers with a lean preamble (~18%-21% of main text: Sections I-II) and a balanced technical core (~75%-80%: Sections III-V). Follow these section-specific templates and standards:

   > **Title & Keywords**
   > Follow `[Technology Paradigm / Grade] + [System Entity] + [Core Algorithm / Acronym] + [High-Value Task / Scenario]`. Define a memorable acronym for the core algorithm/system and reuse it consistently. Provide 4-5 alphabetized Index Terms spanning paradigm, method, system, and domain.

   > **Abstract (Strict 3-Part Budget)**
   >
   > * **Part 1 - Problem (<= 1/3)**: State the macro trend/need and the unresolved pain point concisely.
   > * **Part 2 - Method (~1/3)**: Introduce the proposed AIoT system layers (edge/hardware, communication, AI/algorithm) and key technical mechanism.
   > * **Part 3 - Results & Impact (~1/3)**: Report 2-3 headline quantitative metrics and clearly state the practical real-world or domain impact unlocked by the system.

   > **I. Introduction (~10%-12%)**
   >
   > Progress smoothly paragraph by paragraph using clear topic sentences:
   >
   > 1. Macro context backed by authoritative external statistics or domain trends.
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
   > * **Explicit Design Rationale (`Why X over Y`)**: Justify every major architectural, algorithmic, protocol, and training choice (e.g., why a specific backbone, attention block, protocol parameter, or loss/augmentation strategy was selected under system constraints).

   > **V. Evaluation and Testing (~31%-40% - Progressive Bottom-Up Validation)**
   >
   > Advance experiments step by step from foundational feasibility to full system proof:
   >
   > 1. **Tier 1 - Foundational Feasibility & Baseline Comparison**: Validate the underlying theoretical/algorithmic feasibility and core advantages against representative baselines first.
   > 2. **Tier 2 - Stress & Robustness Testing**: Evaluate stability under challenging real-world perturbations (e.g., extreme weather, lighting shifts, noise, packet loss, motion blur).
   > 3. **Tier 3 - End-to-End Real-World Field Validation**: Verify complete hardware-software system accuracy, latency, communication, or endurance in real outdoor/operational environments, cross-validating analytical predictions against measured field data where applicable.
   > 4. **Tier 4 - Comprehensive Function & Application Value**: Demonstrate downstream tasks, visualization, alerts, or measurable end-user improvement.
   >
   > Write result-analysis paragraphs using `Pointer -> Quantitative Comparison -> Causal Mechanism / Honest Trade-off -> Practical Impact / Takeaway`. Explain physical or algorithmic causes behind performance variations and articulate what the numbers mean for real-world deployment rather than merely reading numbers off tables.

   > **VI. Conclusion (~3%-6%)**
   >
   > * Synthesize the proposed architecture and core algorithmic mechanism without copy-pasting the Abstract.
   > * Highlight decisive quantitative field results.
   > * State generalizability to related scenarios, note concrete future extensions, and bookend back to the opening real-world motivation.

5. **Run the Final Full-Manuscript Logical Consistency Check**

   Before delivering the final output, verify end-to-end coherence across five checkpoints:

   * **Title <-> Body**: Every subsection and claim directly serves the scope declared in the title.

   * **Problem <-> Method <-> Evaluation**: Every challenge defined in Section I is addressed in Sections III-IV and empirically verified in Section V.

   * **Cross-Section Consistency**: Numbers, units, metrics, acronyms, mathematical symbols, and figure/table references match identically across Abstract, Introduction, Methodology, Evaluation, and Conclusion.

   * **Extension Alignment (if applicable)**: Every incremental contribution claimed after the prior conference paper is substantiated in the body and experiments, complies with the target journal's specific conference-to-journal policy, and preserves strict anonymity if the journal uses double-blind review.

   * **Voice, Tone, Impact, and Format Audit**: Zero first-person pronouns (`we`, `I`, `us`, `our`), zero defensive over-hedging or hollow AI filler, clear topic sentences, balanced sentence rhythm, explicit impact articulation across Abstract/Intro/Evaluation/Conclusion, and compliant reference quality standards.

## Gotchas

* **Never fabricate facts or citations**: Do not invent experimental numbers, hardware specifications, ablation results, or references. Mark any missing empirical data as `[TBD: insert measured value]` and unverified references as `[Citation Needed: IF > 5 journal or top conference]`.

* **Never slip into first-person voice**: Even in transitions, trade-off explanations, or contribution lists, avoid `we`, `I`, `us`, and `our`; use passive constructions or `the proposed system / this study`.

* **Do not dump generic textbook equations**: Only place equations in Methodology when they directly motivate, formalize, or validate the proposed system.

* **Do not over-narrow Methodology to a single case**: Ensure physical models, communication settings, or algorithmic formulations handle general operating regimes rather than one hardcoded scenario.

* **Do not skip the bottom-up experimental order**: Always prove underlying algorithmic/theoretical feasibility against baselines before scaling to full-system and downstream application claims.

* **Never break double-blind anonymity**: When extending a conference paper to a double-blind journal, never disclose the conference-to-journal authorship link in the manuscript text; always verify the target journal's exact conference-to-journal extension policy first.

* **Never use defensive LLM writing**: Do not dilute solid, evidence-backed claims with `might / potentially / appears to`, pre-emptive apologies (`admittedly / while not without limitations`), or AI clichés (`delve into / it is important to note that`). Anchor claims with exact tested conditions instead of vague disclaimers.

* **Do not leave paper impact implicit**: Always connect quantitative achievements back to concrete engineering, deployment, user, or societal impact across Abstract, Introduction, Evaluation, and Conclusion.

* **Do not output unrequested fluff**: When drafting requested paper text, deliver clean, publication-ready academic prose directly matching the target section and venue tone.
