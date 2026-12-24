# AIoT Paper Style Anchors and Rewrite Examples

Use this reference alongside [SKILL.md](../SKILL.md) whenever drafting or refining an Abstract, Introduction, or prose-heavy section. All examples below reflect authentic IEEE engineering style: broad-to-specific openings, plain subject-verb-object sentences, objective third-person and passive voice (zero first-person pronouns), strict fact preservation during polishing, and grounded practical impact.

> Note: Benchmarks A and B are verbatim published IEEE abstracts preserved as voice and opening anchors. Individual abstracts naturally depart from full-manuscript sentence-length ratios, and legacy wording (`utilizes`, `facilitate`, `Additionally,`) or single-use abbreviations (e.g., IoT, CBAM, NAM, AP, AIoT) appear verbatim as originally published; new drafts should apply the stricter plain-verb and acronym rules in [SKILL.md](../SKILL.md).

## 1. Accepted IEEE Abstract Benchmarks

### Benchmark A - Sports Science / Consumer Electronics (IEEE TCE)

> Digitalization is the trend in sports science that can visualize and record the training progress for performance improvement. Many existing sports training systems either fail to digitize the training process effectively and accurately or are not affordable for consumers. This research aims to develop an affordable visual-based sports training system that uses a deep learning algorithm with a cost-effective camera to achieve digitalization. To demonstrate the effectiveness of this method and address the great demand for a consumer-grade baseball training system, a deep learning-based solution for batting digitalization is proposed. This system utilizes a low-cost Internet of Things (IoT) camera node connecting with a smartphone to capture three-dimensional batting motion. The smartphone displays the visualized data from the proposed algorithm. A lightweight model named simpler-RepVGG-YOLOv4 (SimRepYOLOv4) is developed to detect baseball. This model is based on YOLOv4, which utilizes RepVGG as the backbone, augmented with the convolutional block attention module (CBAM) and normalization attention mechanism (NAM). Testing results show that the SimRepYOLOv4 can reach an Average Precision (AP) of more than 99.14% with the least parameters compared to other classical models. The accuracy of the system-calculated distance in the baseball field reaches 96.9%. By using this system, a sport with small, fast-moving objects like baseball batting can be digitalized and visualized for consumers' training in any place with a baseball practice net instead of a real baseball field.

### Benchmark B - Smart City / Wireless Monitoring (IEEE IoT-J)

> Promoting smart city applications can facilitate sustainable development to achieve carbon neutrality and solve existing problems, such as the frequent occurrence of extreme weather events caused by climate change. However, monitoring a large area in detail is very challenging, and there is currently no cost-effective solution. This research aims to design an artificial intelligence (AI) of Things (AIoT) LoRaWAN-based low-power, extensive coverage monitoring and alarm system at a low cost. Using the LoRaWAN communication system, it can provide point-to-point communication distances of more than 1 km, forming a low-cost remote network. Additionally, low-power consumption cameras and temperature and humidity sensors monitor the environment for a long time, then use the image compression and data transmission methods developed in this research to achieve stable and low data rate transmission of images and data. On the other hand, AI image analysis algorithms are used for image monitoring and object detection to provide alarm functions. Through this research, this system successfully monitored the environmental data and images under different extreme weather conditions in Hong Kong and provided effective warnings. Based on this research, a low-cost remote monitoring network can be further formed to automatically and effectively provide environmental monitoring and alerts to local governments over a long period.

### Shared Writing DNA Across Both Benchmarks

* **Broad-to-specific funnel opening**: Enter from a widely recognized domain trend (`sports science digitalization` / `smart city & climate change`), then narrow smoothly to the specific task and unresolved constraint.

* **Plain IEEE engineering prose**: Clear subject-verb-object sentences using everyday verbs and straightforward connectors (`However`, `This research aims to / proposes`, `Testing results show that`, `By using ...`, `Based on this research, ...`) without stacked abstract nouns or ornate vocabulary.

* **Objective, grounded impact**: Zero first-person pronouns (`we / our / I`), combining clear third-person active statements with passive voice, direct metric reporting, and a concrete operational closing tied to real users.

## 2. Synthetic Before vs. After Rewrite Examples (Strict Fact Preservation)

All examples in this section are synthetic AIoT examples designed to demonstrate **strict zero-fact-change polishing**: every number, unit, comparator, citation, and technical boundary in `After` comes strictly from `Before`.

### Case 2A - Abstract Polish (Broad-to-Specific Opening + De-AI + Same-Fact Invariant)

**Before (Abrupt Opening + AI-Heavy Prose):**

> Industrial motor bearing monitoring in smart manufacturing enables continuous fault tracking to curb unplanned downtime, yet high maintenance expenses and tight edge power budgets demand lightweight diagnostic pipelines grounded in real factory data. Existing industrial Artificial Intelligence of Things (AIoT) platforms focus primarily on passive telemetry or heavy cloud-offloaded inference. Consequently, routine vibration logs remain disconnected from interpretable, low-power local maintenance alerts. Supported by lightweight multi-node AIoT platform refinements, this paper proposes a hardware-agnostic Edge Fault Profile Framework (EFPF). EFPF executes a three-step data-driven pipeline. First, a low-power microcontroller extracts spectral band energy to detect early bearing wear. Second, six hourly operating indicators are summarized across shared drive-bay units and linked to Remaining Useful Life Index (RULI). Third, threshold rules output compact fault profiles for real-time alerts. Evaluated across 12 factory motors over 90 days, the AIoT platform achieves 94.2% archived hourly telemetry completeness and 14-month sensor battery endurance, while EFPF reaches 96.5% fault detection accuracy and reduces false alarms by 38.0% versus a fixed-threshold baseline. Benjamini-Hochberg false-discovery-rate testing confirms significant group differentiation across 5/6 operating indicators. By transforming routine vibration logs into auditable local alert configurations without cloud offloading, EFPF provides a plug-and-play data-to-knowledge pathway for energy-constrained factories.

**After (Broad-to-Specific Opening + Plain IEEE Prose, 100% Facts and Propositions Preserved):**

> Promoting smart manufacturing supports reliable industrial operation and helps reduce unplanned downtime. Continuous motor bearing monitoring allows early fault tracking, but high maintenance costs and tight edge power budgets require lightweight on-device diagnostics. However, existing industrial Artificial Intelligence of Things (AIoT) platforms mainly focus on sensor monitoring or heavy cloud-offloaded inference rather than practical low-power local alerts. This research proposes a data-driven Edge Fault Profile Framework (EFPF) built on a multi-node AIoT platform. EFPF operates in three steps. First, a low-power microcontroller extracts spectral band energy to detect early bearing wear. Second, six hourly operating indicators are summarized for each drive bay (shared motor unit) and linked to the Remaining Useful Life Index. Third, threshold rules output compact fault profiles for real-time alerts. Evaluated across 12 factory motors over 90 days, the AIoT platform achieves 94.2% hourly data completeness with 14-month sensor battery life. On the same deployment, EFPF reaches 96.5% fault detection accuracy and reduces false alarms by 38.0% compared with a fixed-threshold baseline. Statistical testing confirms significant differences across 5/6 operating indicators. By using EFPF, factories can turn routine vibration data into clear, low-power local maintenance alerts without cloud offloading.

*Invariant check*: Every proposition, number, unit, and comparator (`12`, `90 days`, `six`, `5/6`, `94.2%`, `14-month`, `96.5%`, `38.0%`, `fixed-threshold baseline`) is preserved; canonical names (`EFPF` and `AIoT platform`) stay consistent without synonym cycling; every sentence is <= 25 words; single-use custom acronym `(RULI)` is removed; granular statistical test name is deferred to Methodology/Evaluation.

### Case 2B - Results Paragraph Polish (Bidirectional Calibration + De-AI)

**Before (Defensive Over-Hedging + AI Filler + Superficial `-ing` Tail):**

> It is worth noting that the proposed framework leverages a lightweight encoder to delve into multi-sensor fusion, potentially achieving a significant 12.4% latency reduction compared to the baseline [12] under 20% packet loss, thereby highlighting its pivotal role. Moreover, it maintains stable accuracy. Furthermore, admittedly, while not without limitations under extreme interference, these results may possibly prove strong scalability.

**After (Plain Calibrated IEEE Prose, 100% Facts Preserved):**

> The proposed system uses a lightweight encoder for multi-sensor fusion, reducing latency by 12.4% compared with the baseline [12] under 20% packet loss while maintaining accuracy. Performance under extreme interference was not evaluated in this test, so scalability outside the tested packet-loss regime remains to be verified.

*Invariant check*: `12.4%`, `20%`, comparator `baseline [12]`, citation `[12]`, and the legitimate boundary under extreme interference stay intact; defensive hedge stacking (`potentially`, `admittedly`, `may possibly`), over-claiming (`prove`, unbacked `significant`), AI filler (`delve into`, `pivotal`, `thereby highlighting`), and consecutive connectives (`Moreover / Furthermore`) are removed.

## 3. Generic Phrase-by-Phrase De-AI Rewrite Table

| Issue Type | Before (AI-Heavy / Stiff) | After (Plain IEEE Engineering Prose) | Why It Works Better |
| :--- | :--- | :--- | :--- |
| **Abrupt narrow opening** | `Continuous motor bearing monitoring enables fault tracking, yet...` | `Promoting smart manufacturing supports reliable operation... Continuous motor bearing monitoring allows early fault detection, but...` | Enters from a familiar macro domain before narrowing to the specific engineering constraint. |
| **LLM verb + contrast** | `enables ... , yet ...` / `Consequently, ...` | `allows / supports ... , but ...` / `However, ...` or `As a result, ...` | Reads like natural engineering prose rather than stylized LLM rhetoric. |
| **Stiff formal verbs** | `utilizes` / `facilitates` / `in order to` / `prior to` | `uses` / `allows` or `helps` / `to` / `before` | Shorter, direct verbs improve readability without losing precision. |
| **Abstract jargon** | `passive telemetry` / `archived hourly telemetry completeness` / `battery endurance` | `sensor monitoring` / `hourly data completeness` / `battery life` | Standard, concrete IEEE engineering terminology. |
| **Wordy gap framing** | `remain disconnected from interpretable, low-power maintenance knowledge` | `rather than practical low-power fault alerts` | States the unmet practical need directly. |
| **Buzzword + noun stack** | `Supported by lightweight multi-node AIoT data-acquisition refinements, this paper proposes a hardware-agnostic ...` | `This research proposes a data-driven ... built on a multi-node AIoT platform.` | Breaks 5-word noun stacks and moves broad generality claims to the body where supported. |
| **Inflated pipeline phrasing** | `executes a three-step data-driven pipeline` | `operates in three steps` | Crisp, active, plain verb phrase. |
| **Single-use custom acronym** | `linked to Remaining Useful Life Index (RULI)` (never reused in Abstract) | `linked to the Remaining Useful Life Index` | Keeps the Abstract free of clutter from unused custom abbreviations. |
| **Unlayered statistical jargon** | `Benjamini-Hochberg false-discovery-rate testing confirms significant group differentiation` | `Statistical testing confirms significant differences` | Keeps the Abstract accessible; leaves specific test names to Methodology/Evaluation. |
| **Over-hedged + over-claimed mix** | `potentially achieving a significant 12.4% reduction ... may possibly prove scalability` | `reducing latency by 12.4% ... scalability outside the tested regime remains to be verified` | Removes hedge stacking on measured data while keeping genuine scope boundaries honest. |
| **Superficial `-ing` tail** | `..., thereby highlighting its pivotal role.` | Delete empty tail, or follow with a concrete evidence-backed sentence. | Prevents unearned claims tacked onto factual observations. |
| **Buzzword closing slogan** | `provides a plug-and-play data-to-knowledge pathway` | `can turn routine sensor data into clear, low-power maintenance alerts` | Grounds practical value in tangible user/operator outcomes. |

## 4. Plain Opening and Closing Skeletons

### Broad-to-Specific Funnel Opening (Abstract / Introduction)

* **Layer 1 - Broad Familiar Domain**: `Promoting [broad domain] supports [societal/industry goal] and helps address challenges such as [familiar challenge A] and [familiar challenge B].` or `[Broad trend] is the trend in [familiar field] that can [core benefit].`

* **Layer 2 - Specific Scenario & Constraint**: `[Specific application] allows [key capability], but [concrete cost/power/hardware/accuracy constraint] requires [target engineering capability].`

* **Layer 3 - Existing Shortcoming**: `However, existing [domain] systems mainly focus on [narrow capability] rather than [practical unmet need].` or `Many existing [domain] systems either fail to [requirement A] accurately or are not [cost/power/usability requirement B].`

### Plain, Grounded Impact Closing (Abstract / Conclusion)

* `By using [System/Framework], [target users/operators] can [concrete operational action] without [costly/destructive/impractical barrier], improving [tangible outcome].`

* `Based on this research, a low-cost [system/network] can be further deployed to [practical long-term capability] for [target stakeholders].`
