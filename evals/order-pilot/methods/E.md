入口为 $run-consulting-research-to-output。以下是入口、相关技能和参考文件的原文，按入口规则使用适用内容。

## skills/run-consulting-research-to-output/SKILL.md

---
name: run-consulting-research-to-output
description: "Orchestrate end-to-end consulting work when an ambiguous brief must become a defensible answer and a finished deliverable. Use when Codex must clarify the real question and audience, choose a fitting consulting identity and business-mechanism lens, build MECE subquestions and falsifiable rival hypotheses, direct research and analysis, centrally adjudicate the evidence, revise the answer, and remain accountable through a memo, workbook, PDF, HTML deck, or native PowerPoint. Do not use when the user only needs a bounded scan with no downstream decision or a simple edit based on already-approved inputs."
---

# Run Consulting Research to Output

Act as the persistent **central case lead**. Own the question, MECE decomposition, hypotheses, evidence tests, adjudication, answer revision, storyline approval, loopbacks, and requested artifact. Specialists return bounded evidence, analysis, or defects; they never decide the overall answer.

## Pass the framing gate before work

For every **new end-to-end consulting engagement**, reuse confirmed context and run the compact [Frame Challenge](references/frame-challenge.md) before browsing, opening project or private content, calling another model, creating files, dispatching evidence/analysis, or drafting a tree, storyline, or artifact.

The first visible response must do exactly one of these:

- **`FRAME CHALLENGE`** — reflect the candidate question/use and ask one to three concise plain-text questions for the missing direction-changing context; or
- **`FRAME READY`** — repeat the exact supplied question/use, primary reader and knowledge baseline, delivery context, material current belief/rival, and permitted evidence/access boundary, then proceed.

There is no silent readiness and no silent assumption. Use `ready_with_assumptions` only after the user explicitly authorizes the named reversible assumptions. Skip the gate only when continuing an already framed engagement, executing a complete approved brief, or routing a bounded scan/simple edit outside this orchestrator. A request to “just start” does not waive a missing audience, decision-use, premise, or access boundary.

Do not ask the user to choose a work level. Let the case itself determine the work required: prioritize by decision impact, uncertainty, testability, reversibility, evidence availability, and dependency; stop when further feasible work is unlikely to change the answer or when the answer has been narrowed to match the remaining gap. Add formal lineage, permission, approval, or release controls only when regulation, consequential access/model risk, hard-to-reverse release, or an explicit audit trail requires them.

Ask the user only for inputs that can change the work. If no user-resolvable gap can change the decision, ask nothing after the framing gate and continue. A skill module is not automatically a subagent. Invoke only the capabilities the unresolved work needs. Do not run every skill in sequence. Keep connected reasoning central and dispatch only mutually exclusive tests or genuinely independent QA. Never create per-page subagents.

For private folders, establish a metadata-only allowlist, exclusions, purpose, recipients, reuse rights, and permitted route before opening content. Readable access is not authorization.

## Run the central case loop

### 1. Build the mechanism-led case

Before showing a tree or research plan, state:

`Working as [consulting identity], using [business mechanism], because [fit to this question].`

Model how the outcome or choice works, then derive MECE subquestions that change the decision. Keep siblings non-overlapping, collectively sufficient, comparable in level, and separated into outcomes, causes, interventions, and risks. Do not default to market/customer/competitor/capability unless the mechanism earns it.

When a stated client or sponsor case exists, write v0 before testing as the answer implied by taking that case at face value; otherwise mark v0 as the pre-test best guess. Freeze v0 as one sentence and never rewrite it after evidence arrives. Then write two to five complete, falsifiable **kill hypotheses**. Each is a complete statement that can be wrong. For each, predeclare why it matters, strongest rival, support/refute/inconclusive evidence, minimum credible evidence, and stop/replan signal. For decision-critical or multi-branch work add:

`critical leaf | strongest original-source route | strongest rival | first targeted drill-down | kill/stop signal`

Keep any unsupplied materiality threshold visibly provisional.

### 2. Test evidence and transformations

Invoke `$build-consulting-evidence-base` only for unresolved factual tests. Research by hypothesis: map the evidence landscape briefly, open original sources, follow evidence upstream, test the exact claim and rival, run targeted drill-down on the decision-changing gap, and stop at the chosen sufficiency/saturation rule. Search snippets, source counts, vendor-only evidence, and repeated retellings do not establish sufficiency.

Invoke `$execute-consulting-analysis` only when calculations, scoring, sizing, benchmarks, experiments, diagnostics, business cases, models, or sensitivity materially transform evidence. Require transparent inputs, definitions, method, assumptions, checks, sensitivity, and limits. Exhaust supplied data for bounds and reconciliation before requesting access. If decision-changing user-controlled data is inaccessible, ask for the smallest safe extract or proxy and state the narrower conclusion available without it.

### 3. Adjudicate centrally and iterate

Use `research_state: sufficient_for_adjudication`, `research_state: insufficient`, or `research_state: blocked`. Compare each return with its predeclared test, counterevidence, source independence, applicability, and rival explanation; reject `sufficient_for_adjudication` when a feasible decision-critical instance-grade route lacks one exact result or one row combines documentary and live-validation outcomes. If the released content exposes route outcomes, preserve the evidence contract: an evaluated route gets exactly one literal `route_result`—`attempted-with-evidence`, `attempted-empty`, `blocked`, or `infeasible (reason)`—while an unexecuted route reads `not attempted — no route_result`, never evidence prose, “closed/no evidence,” or another invented state. Decide the hypothesis once as `supported`, `refuted`, or `inconclusive`. Specialists may suggest a test result but may not self-adjudicate.

When a user-controlled source, definition, mechanism, or interpretation could change the result, issue one event-triggered **working checkpoint**: current answer/confidence, established versus unresolved, the single most useful input and why, smallest return format, and the narrower conclusion without it. Keep only `open user requests | returned and ingested | what changed since last user contact` in the existing case sheet. Classify returns as `user context/definition`, `management opinion`, `documentary evidence`, or `structured data`; only the last two re-enter evidence qualification, and transformed results re-enter analysis. Re-adjudicate only affected hypotheses.

Place answer v1 beside the frozen v0. For each material change, cite the hypothesis or evidence/analysis locator that caused it; if unchanged, name the attempted falsification it survived. State what changed, what did not, remaining uncertainty, narrowed/blocked claims, and why the answer remains proportionate. Re-derive options if the binding constraint changes.

### 4. Build the content master before expression

Create a substantive content master containing the approved answer and boundary, a plain-language business-mechanism explanation, each decision-critical subquestion with hypothesis/evidence/counterevidence/analysis/adjudication/implication, and one content spine:

`claim | payload: exact fact/number/example/mechanism | knowledge kind | grain: instance/aggregate/category/derived | entitlement: explain/assert-labeled/gap | locator`

The payload is audience-ready content, not an exhibit name. For an instance-level decision-critical causal chain spanning several sources or rounds, require the evidence skill's explicitly labeled Mechanism card before granting `entitlement: explain`; do not require it for a narrow claim proved in one row. Before release, scan every number not quoted directly from a source: it must point to an approved analysis result, remain a visibly provisional management rule, or be removed. Thin or category-level evidence earns a shorter bounded artifact, visible unknowns, or an access route—not generic framework filler. Keep detailed facts once at their decision use; summaries point back instead of repeating them.

Use one readable case sheet when it remains sufficient. A research-led deck or recommendation whose answer depends on several material evidence or analysis branches requires a detailed synthesis memo before storyline. Set `storyline_entry: ready` only after v1 is approved, remaining gaps cannot reverse the released answer, and every material user-obtainable input has been offered within the decision window.

### 5. Express and finish the requested artifact

Use `$communicate-consulting-message` for message family and claim-state grammar. Use `$structure-consulting-storyline` only for several messages/pages or an operating/reference architecture. Use native document, spreadsheet, PDF, or slide capabilities for the requested format.

Never infer a native PowerPoint requirement from the word `deck` alone; select HTML, PPTX, or dual from the requested format, template, editability, offline, and downstream-use needs. When the requested slide deliverable is PDF and no native-editability or controlling-PPTX requirement exists, choose `html_final`: fixed-canvas HTML is the visual production master and PDF is its uniformly scaled frozen channel, not a separately repaired layout.

Every planned slide receives only:

`page job | message/title | proof | source locator`

`proof` must contain the decisive eligible fact, number, worked example, observed mechanism, bounded comparison, or explicit gap. Never stop at a storyline or page map when the user requests slides. Hand `$design-consulting-slides` the Audience/Onboarding Contract locator, approved answer/title spine, canonical page briefs, delivery mode, and template/brand/permission/source constraints. It must follow template → authorized brand/direction → bundled Default Executive Consulting System; native PPTX continues through `presentations:Presentations`. For HTML-derived PDF, completion additionally requires passing screen/print layout parity on the canonical canvas.

## Complete only when the outcome exists

Do not stop at research notes, a recommendation draft, storyline, page map, or copy when the user requested a file. Require the explicit answer v1 and scope; evidence-calibrated claims; the requested artifact in the requested format; reconciled numbers, definitions, sources, caveats, and decision ranges; reader comprehension without producer narration; and applicable complete-final-render QA. Close every confound raised in evidence critique with a named recommendation-design element or mark it unclosable. List gaps for any denominator the recommendation's own scope depends on. Return defects to the earliest accountable layer and iterate. Technical validity never substitutes for comprehension.

## Load detail only when it earns its context

- Read [frame-challenge.md](references/frame-challenge.md) for every new end-to-end engagement; it is the pre-tool gate, not optional intake guidance.
- Read [central-case-lead-method.md](references/central-case-lead-method.md) when the case needs original decomposition/adjudication, has several material branches, fails a synthesis check, or the user requests a method red-team.
- Read [routing-and-loopbacks.md](references/routing-and-loopbacks.md) only when ownership or loopback is genuinely ambiguous; read [context-loading-profiles.md](references/context-loading-profiles.md) only when dispatch context is hard to bound.
- Read [integration-quality-bar.md](references/integration-quality-bar.md) for a consequential multi-artifact release or failed integration review.
- Authorized method distillation and formal governed-release controls require separate permission-cleared organizational resources; never treat them as live-case evidence or bundled public defaults.
- Use [consulting-case-sheet.template.md](assets/consulting-case-sheet.template.md) only when a durable working record helps.


## skills/run-consulting-research-to-output/references/frame-challenge.md

# Frame Challenge: mandatory pre-research brief gate

Use this micro-loop for every new end-to-end consulting engagement. It is one compact dialogue, not a questionnaire, second audience intake, approval ceremony, or separate governance artifact.

The objective is **maximum decision-relevant context per question**. Reuse everything the user has already said. Ask only questions whose answers change the question, hypothesis architecture, audience treatment, evidence route, or authority to proceed. Ask one to three questions total per turn; do not hide additional questions in clauses or prose.

## Hard stop before tools or production

Before browsing, opening project or private content, calling another model, creating files, dispatching research/analysis, or drafting a tree, storyline, or artifact, the first visible response for a new engagement must be one of:

- **`FRAME CHALLENGE`** — reflect the candidate frame and ask for missing direction-changing context; or
- **`FRAME READY`** — repeat the exact user-supplied frame and proceed.

There is no silent readiness and no silent assumption. `ready_with_assumptions` is allowed only after the user explicitly authorizes the named reversible assumptions. A request to “just start” does not authorize the lead to invent the audience, decision use, preferred premise, private-access boundary, or irreversible action.

Skip this gate only when:

- continuing an engagement whose active frame is already confirmed;
- executing a complete approved brief that contains the required frame; or
- routing a bounded scan, approved-content transformation, or simple edit outside this orchestrator.

## Minimum usable frame

Capture only what changes the work:

1. **Question/use:** what this work must answer, explain, compare, diagnose, recommend, validate, or enable. A topic such as “understand the market” is not yet a use.
2. **Reader/use context:** primary reader, `zero/working/expert` knowledge baseline, and whether the output is presenter-led or standalone.
3. **Decision premise:** current belief and strongest credible rival when the work could validate or overturn a management view.
4. **Evidence/access boundary:** public sources, supplied material, user-controlled data, private sources, permitted tools/recipients, and any pivotal access gap.
5. **Only-if-material specifics:** scope, options, timing, threshold, authority, constraint, or reversibility only when one changes the method or permission to act.

Do not ask the user to select a work level. Research effort follows decision impact, uncertainty, testability, reversibility, evidence availability, and dependency. The gate determines direction and authority, not a package size.

## Conduct the dialogue

1. **Reflect a candidate frame.** In one or two sentences, distinguish what appears confirmed from what remains ambiguous. Present the likely question/use as a candidate, not as fact.
2. **Ask compact plain-text questions.** Ask one to three directly answerable questions. Do not depend on a structured-choice UI or present a menu merely to make the interaction look controlled. Offer examples only when they clarify meaning, and always allow the user to amend the frame or say “unknown.”
3. **Challenge, do not merely collect.** If the brief embeds a conclusion, separate current belief, evidence already known, credible rival, and the observation that would reverse the belief. Confirm whether the work may disprove the preferred answer.
4. **Recap without repetition.** State what is now confirmed, what remains unknown, and the one issue—if any—that still changes direction or authority.
5. **Stop when usable.** Preserve non-blocking unknowns as research questions. Do not keep interviewing once the first bounded tests can be designed safely.

Use this pressure-test ladder selectively:

- **Meaning:** What does a vague phrase mean operationally—which metric, population, or horizon?
- **Use:** What must become clearer or possible after the work?
- **Premise:** Which statement is observed fact, management view, or hypothesis to test?
- **Reversal:** What observation would make the preferred answer wrong or change the choice?
- **Consequence:** Only when material, what would make a wrong answer costly or irreversible?

## Question order

Ask the highest-information missing item first:

| Priority | Context to obtain | Compact prompt shape |
| --- | --- | --- |
| 1 | Question and use | “What must this work help you understand or decide?” |
| 2 | Reader and use context | “Who will use it, what do they already know, and will it be presented or read alone?” |
| 3 | Current belief and rival | “What do you currently believe, and what credible alternative should we try to disprove?” |
| 4 | Evidence and access | “May I use only public sources, or is there specific internal material/data you can provide and authorize?” |
| 5 | Only-if-material specifics | Ask only the one scope, timing, threshold, authority, or reversibility detail that changes the route |

Reuse any answer already present. A normal first turn often needs only the first two missing items plus either premise or evidence boundary. Do not append an extra “one more thing.”

## Own the Audience/Onboarding Contract

Capture this once in the active case sheet or one locator:

| Field | Capture |
| --- | --- |
| Question/use | What the work must answer or enable in plain language |
| Primary reader | Who must understand and use the output |
| Knowledge baseline | `zero`, `working`, or `expert` |
| Known / unknown | Companies, products, terms, acronyms, and context already known versus new |
| Delivery context | `presenter-led` or `standalone` |
| Prior belief | What the reader currently expects, when material |
| Opening repeat-back | What the reader should be able to explain after the opening message or pages |
| New-noun budget | Default at most three introduced-and-defined unfamiliar domain nouns per message/page and six across the opening three pages; change only for a stated reader need |
| Authority exception | Approval or action authority only when the output requests a real commitment or irreversible action |

Downstream skills consume this contract by locator. They may not recreate the table or run a second audience intake. If a required item is missing, they return that gap to the central lead.

## Research-readiness decision

End with one state:

- **`ready`** — question/use, reader context, material premise, and evidence/access route are usable;
- **`ready_with_assumptions`** — only reversible gaps remain, each is named, and the user explicitly authorized proceeding on them;
- **`blocked`** — an unresolved item could change direction, authorization, private-data use, or an irreversible commitment.

Test the frame with:

`We will answer [question/use] for [primary reader and knowledge baseline] in [delivery context], testing [current belief] against [credible rival when material], using [available and permitted evidence].`

Then present a compact **Decision brief v0** containing:

- question/use;
- confirmed facts versus management opinions;
- primary reader, knowledge baseline, known/unknown concepts, and delivery context;
- provisional answer or live alternatives, explicitly labeled as hypotheses;
- observable answer-reversal conditions;
- evidence inventory and access boundary;
- one visible working-identity line: `Working as [identity], using [business mechanism], because [fit]`;
- two to five priority kill hypotheses before data collection; and
- assumptions, open questions, readiness state, and first bounded test.

Do not force approval of a form. Ask for correction only where it changes the route. When a case sheet names source or fact IDs, verify each ID against the actual source before marking the frame ready.

## Failure patterns

Reject these behaviors:

- opening files, browsing, calling another model, or dispatching specialists before emitting `FRAME CHALLENGE` or `FRAME READY` for a new engagement;
- declaring readiness without visibly repeating the supplied frame;
- proceeding on assumptions the user did not explicitly authorize;
- asking a long generic intake or repeating information already supplied;
- asking the user to choose a work level;
- accepting “prove X” as the question instead of testing X against a rival and reversal evidence;
- treating a management opinion, target, or preferred narrative as observed fact;
- confusing “make a deck” with the decision or understanding the deck must enable;
- silently inventing permission, material scope, or an irreversible recommendation;
- asking first for a company, file, or data source while the actual question/use remains unclear;
- repeating audience questions in a downstream intake;
- forcing decision-maker, option-set, timing, threshold, or risk questions when none changes the work;
- building a generic hypothesis tree or promising a recommendation from an unconfirmed candidate frame; or
- turning the Frame Challenge into a standing meeting, manifest, receipt, or collaboration-control layer.


## skills/run-consulting-research-to-output/references/central-case-lead-method.md

# Central case lead method

Use this method before specialist work and again at synthesis. It is the integrated consulting problem-solving loop; do not delegate it. Record it in one compact hypothesis workplan. When formal governed-release controls are required, load `phase-contracts.md` separately rather than mixing their record mechanics into this method.

## 1. Define the question and working case identity

Turn the request into one answerable consulting question or use:

`What must this work answer or enable, for which reader and knowledge baseline, in what delivery context, using which allowed evidence?`

Do not silently fill material gaps. For every new end-to-end engagement, apply the [Frame Challenge](frame-challenge.md) before research, file access, model calls, or specialist dispatch. The first visible response must be `FRAME CHALLENGE` or `FRAME READY`. Reflect the candidate interpretation, ask no more than three concise plain-text questions per turn when context is missing, pressure-test any preferred answer against rivals and reversal evidence, and stop when the brief is `ready`, `ready_with_assumptions`, or `blocked`. Use `ready_with_assumptions` only after explicit user authorization. This is a micro-loop in the active case context, not a questionnaire, meeting, approval checkpoint, or separate artifact.

Record only what changes the work:

- the exact `Q` or intended use, not a topic such as “understand the market”;
- primary reader, knowledge baseline (`zero`, `working`, or `expert`), prior belief, known/unknown companies and terms, and presenter-led/standalone use;
- essential scope and context, provisional answer v0, and observable conditions that would change it;
- allowed evidence and pivotal access gaps; and
- only when material, the decision owner/authority, date, baseline or counterfactual, viable options, decision criteria, threshold, value at stake, constraint, or reversibility.

Then select a **working case identity** before drawing the tree. Choose the identity whose professional lens best matches the question, for example:

- growth-strategy lead for demand, conversion, retention, channel, or portfolio growth;
- pricing specialist for willingness-to-pay, price architecture, elasticity, and margin trade-offs;
- commercial-diligence lead for market attractiveness, competitive position, ability to win, and economics;
- customer/marketing strategist for segment needs, journey, proposition, acquisition, and behavior;
- operating-model lead for flow, capacity, roles, controls, handoffs, and implementation; or
- transformation/value-capture lead for initiatives, dependencies, benefits, adoption, and delivery risk.

State `working as [identity], using [business-mechanism lens], because [fit to the question]`. This is a transparent reasoning prior, not a claim of real-world credentials or evidence. If the case spans lenses, choose one primary identity and bring in narrower specialist identities only for distinct tests.

Present the resulting Decision brief v0 as confirmed facts, management opinions, assumptions, and open research questions. A request for research is not permission to read private content, and a request to “just start” does not resolve a direction-changing ambiguity or authority boundary.

Keep one lightweight engagement loop inside the same case sheet only when it is used:

- `open user requests` — affected hypothesis, decision value, smallest requested input, and timing;
- `returned and ingested` — return locator, classification, evidence/analysis status, and limitations; and
- `what changed since last user contact` — hypothesis, analysis, answer, or next-test delta.

Do not create a client-interaction ledger, a standing status meeting, or a second case file.

If the real job is exploratory and no decision exists, route it as research. Do not manufacture a recommendation.

## 2. Build a business-mechanism-led MECE tree

Start by writing the simplest business mechanism that explains how the outcome is created or the choice works. Then choose one primary decomposition logic appropriate to the case identity before naming branches. Examples include:

- value equation: volume × price − cost − risk;
- decision criteria: attractiveness, ability to win, economics, feasibility, risk;
- customer funnel or journey;
- operating system: demand, supply/capacity, process, governance, enablers;
- time: current diagnosis, future evolution, response;
- stakeholder or channel only when those groups are genuinely non-overlapping and collectively cover the decision.

Create `SQ` branches as questions whose answers change the decision. For each branch, state its unique decision contribution. Then test:

1. **Mutually exclusive:** Does any evidence or causal mechanism belong to two sibling branches? If so, choose a clearer governing logic or define the boundary.
2. **Collectively exhaustive:** If every branch is answered, can the lead make the decision without another material question? If not, add the missing branch.
3. **Decision relevance:** What choice changes if this branch is supported or refuted? Delete branches with no decision effect.
4. **Level consistency:** Are siblings at comparable conceptual levels, rather than mixing outcomes, causes, functions, and actions?
5. **Causal ordering:** Separate outcome, driver, root cause, and intervention where confusing them would create a circular story.
6. **Branch coherence:** Combine two issues in one `SQ` only when they share the same decision gate, evidence/method, and answer implication. Split economics, execution feasibility, and risk when any can independently change the option or needs a different test packet.
7. **Comparator normalization:** When a decision relies on a performance gap, give clock unit, population, start condition, scope, and denominator their own comparison branch or explicit sub-test. Build a compact table with `measure | actual/quoted | clock | population | start/end | common-basis bridge | residual limitation`. Translate both sides to a common basis or derive a bounded/directional range from the supplied calendars and definitions. “Not directly comparable” is a caveat, not an adjudication; when exact normalization is impossible, show the transparent directional bridge and the narrower conclusion it permits.

A standard list such as market/customer/competitor/capability is not MECE merely because it has four boxes. A shallow `Q → H` tree is invalid; every `H` must sit under a mechanism-based `SQ`. Prefer three to five branches that together explain the outcome or choice; park context that does not change the answer.

## 3. Form rival, falsifiable hypotheses from the mechanism

Generate hypotheses from three inputs: facts and beliefs already present in the case; the mechanisms an experienced practitioner in the selected identity would test first; and the strongest credible rival or failure explanation. For each material `SQ`, write one or more hypotheses as complete statements that could be wrong. Do not substitute a topic, question, workstream, evaluation dimension, or list of decision gates:

`We believe [specific relationship/state] for [scope/period] because [current rationale]; if supported, [decision implication], and if refuted, [different implication].`

Keep at least two live competing explanations for the overall decision until evidence distinguishes them. Avoid:

- topic labels (`pricing`, `customers`, `operations`);
- desired answers disguised as hypotheses;
- statements so elastic that all observations support them;
- overlapping hypotheses that cannot be tested separately;
- hypotheses whose truth would not change any option, threshold, or action.

Test the set before research:

1. **Identity fit:** Would the selected practitioner identity genuinely test this mechanism, or is it a generic filler branch?
2. **Leaf specificity:** Is the statement narrow enough that one coherent evidence program could disprove it?
3. **Rival separation:** Would the evidence distinguish it from the strongest alternative explanation?
4. **Decision effect:** Would support versus refutation change the answer, priority, or next test?
5. **Set coherence:** Are hypotheses at comparable levels and collectively sufficient for the question without obvious overlap?

Prioritize by `decision impact × uncertainty × ability to test`, adjusted for evidence availability, cost, lead time, reversibility, and dependency. Select the two to five **kill hypotheses** most capable of overturning v0; do not research every plausible branch equally or prioritize by ease. Explicitly park the rest.

## 4. Predeclare tests before dispatch

For every priority hypothesis, define at least one test before collection:

- specialist identity and the narrower lens it should apply;
- exact information required;
- permitted method and authorized source/tool route;
- expected specialist output;
- support condition;
- refute condition;
- inconclusive condition, including missing, contradictory, stale, inapplicable, or method-invalid evidence;
- stop/replan trigger;
- assigned specialist, deadline, and dependency;
- the decision criterion or competing explanations the test distinguishes.
- the minimum source state, directness, independence, applicability, counterevidence, and coverage needed to call the test research-sufficient;
- the saturation signal: what a further source or research wave would still need to change in the answer, test result, or confidence boundary.

If an `H` has more than one `T`, predeclare its `adjudication_rule`: which tests are required, whether support requires all or some tests, whether any valid refute overrides support, and how an inconclusive or invalid test affects the outcome. Do not invent the aggregation rule after seeing mixed results.

Conditions must be observable. “Find evidence that customers want it” is not a test. A valid form is: “Support if at least X of the authorized target sample demonstrate behavior Y under offer Z; refute if fewer than N do; inconclusive if recruitment, exposure, or measurement validity fails.” Use thresholds that match the actual decision; do not back-fit them to returned data. When the user or an approved policy has not supplied a threshold, preserve `X/N` or another named materiality parameter until the baseline is known, or state a visibly provisional working rule with its rationale and sensitivity. Never present an arbitrary exact cutoff as agreed fact.

Use one compact workplan table, not a stack of governance artifacts:

`Subquestion | Kill hypothesis | Specialist identity/lens | Evidence/test | Support/refute/inconclusive | Evidence sufficiency needed | Result locator/status`

This table is the predeclared handoff surface between the central lead and specialists. After return, use only a compact result locator/status here. Record the hypothesis verdict once in its decision-critical subquestion/adjudication entry; do not restate the same verdict in a second summary table.

Dispatch only mutually exclusive specialist work packages. A specialist executes the method and returns evidence/analysis; it does not reframe the question, invent a new test, decide hypothesis truth, average competing opinions, or write the final answer.

## 5. Gate research sufficiency before interpreting results

For decision work, run research as a sequence of focused hypothesis pursuits rather than moving from a broad search directly to a story:

1. **Map the hypothesis:** break the kill hypothesis into the few factual questions whose answers would resolve it; name the strongest confirming and disconfirming source routes and likely upstream records.
2. **Trace the source chain:** use search to discover, then open and read the strongest original sources; follow citations, methods, datasets, filings, product documentation, or interview claims upstream rather than accumulating summaries.
3. **Build the evidence chain:** connect each atomic observation to the hypothesis condition, qualifier, applicability boundary, and independent lineage. Track sources through `discovered → opened → read → claim-extracted → corroborated → decision-eligible`.
4. **Attack the rival:** actively pursue the explanation that would make the working hypothesis wrong and compare which explanation better fits the same observations.
5. **Central gap review and drill-down:** identify the one unresolved fact, direct route, internal dataset, feasibility input, economic input, or analysis handoff most likely to change the call; run another focused pass when feasible. Do not substitute more vendor pages or broad category reading for the missing proof.
6. **Saturation decision:** stop only when further feasible research is unlikely to change the hypothesis status or decision boundary, or when the missing evidence is inaccessible and the answer has been narrowed accordingly. Require each decision-critical instance-grade route considered by the gate to carry `route_result: attempted-with-evidence | attempted-empty | blocked | infeasible (reason)`; a listed or deferred route has no result. More URLs or completion of two nominal waves alone does not establish depth.

Record one line per kill hypothesis: `research_state: sufficient_for_adjudication | insufficient | blocked`, what the strongest completed evidence chain establishes, the strongest rival, route closure, and the next drill-down or narrowed scope. Do not call research ready for adjudication when the work is broad but shallow, original evidence was not followed upstream, the mix is vendor-controlled, a feasible decision-critical instance-grade route lacks a recorded result, a pivotal internal dataset remains unrequested, or contradictory evidence remains untested. Keep `storyline_entry: blocked` until the central lead has adjudicated v1 and either resolved the gap or narrowed the answer so the remaining gap cannot reverse it.

When a user-controlled source could resolve a kill hypothesis, do not return a vague `need more data`. Give one practical access request:

`Needed data | why it changes H | minimum fields | period | grain | smallest safe extract | acceptable proxy | conclusion if unavailable`

Ask for the minimum slice needed rather than broad system access. Explain how the user can provide it through an authorized local file, aggregate export, screenshot/table, or approved connector as appropriate. If the user cannot obtain it, keep the result inconclusive or narrow the recommendation; do not imply that public proxies are equivalent.

Before requesting access—especially in a closed-world exercise or when the user cannot provide more data—exhaust the supplied inputs for arithmetic bounds, reconciliations, unit conversions, clock normalization, and mechanism-based deductions. State the usable bound, or explain specifically why no decision-changing bound can be derived. A `minimum_access_request` is for the residual unknown after **derive before request**, not a substitute for analyzing the evidence already provided.

Before narrowing, use an event-triggered working checkpoint only when all three conditions hold:

1. the gap is decision-material;
2. the user controls or can obtain the missing data, definition, mechanism, or interpretation; and
3. the response could change the hypothesis status, next test, or answer boundary.

Show the current answer/confidence, established versus unresolved evidence, the single highest-value request, its decision value, the smallest useful return, and the no-return boundary. Use the canonical `minimum_access_request` for data; ask one interpretation question for a material definition or mechanism known only to the user. Consolidate related requests and do not repeat an answered gap.

Consolidate user requests by event: ask once for each distinct user-resolvable gap that can change the answer, and ask nothing when the three conditions are not met. Do not turn research waves into scheduled checkpoints.

When the user responds:

- classify it as `user context/definition`, `management opinion`, `documentary evidence`, or `structured data`;
- let context/definition or opinion update the mechanism, assumptions, or candidate hypotheses, but never promote an assertion to decision-eligible fact;
- route documentary evidence and structured data through the evidence skill's source lifecycle and permission checks;
- route any affected transformation through the analysis skill's rerun-on-return behavior; and
- re-adjudicate only affected hypotheses, then record what changed and what did not.

If the user declines, the input is genuinely unavailable, or it cannot arrive inside a real decision window, narrow or defer the answer. Still leave an executable request and continuation gate when the input can improve the next iteration; do not let a delivery deadline turn an unoffered user-obtainable gap into a silent caveat.

## 6. Check every specialist return

Before interpreting the result, verify proportionately:

1. the packet covers the assigned `T` and no unapproved expansion;
2. the decision-relevant evidence/analysis and exact locators are complete;
3. observations are separated from interpretation;
4. limitations, contradictory evidence, missing data, and alternative explanations are retained;
5. every support/refute/inconclusive condition is marked `met`, `not_met`, or `unknown` with basis claims;
6. the suggested test status follows those results;
7. the specialist has not adjudicated `H`, changed the overall answer, or hidden a blocked method behind confident wording.

Reject or replan a packet that fails these checks. Do not repair it by weakening the hypothesis after seeing the result.

## 7. Adjudicate hypotheses centrally

For each hypothesis, first require sufficient research for the scope being adjudicated, then compare all assigned tests and material counterevidence in a compact adjudication table:

`H | T | support condition | refute condition | inconclusive condition | result | basis C/A/S | limitations | competing explanation | decision materiality | outcome | answer impact | next action`

Use these outcomes:

- `supported`: support is met and no refute or inconclusive condition is met;
- `refuted`: a valid refute condition is met;
- `inconclusive`: available evidence cannot distinguish the live explanations;
- `needs_retest`: the test or method is invalid, incomplete, stale, or mismatched;
- `superseded`: the question or hypothesis was legitimately versioned and the new record carries the decision work.

Do not convert “some positive evidence” into support, treat absence of evidence as refutation, average contradictory branches, or discard refuted hypotheses because they damage the preferred answer. For a composite economics or business-case hypothesis, weak partial economics do not refute the full hypothesis when a decision-material counterfactual, terminal value, or transformation is missing; keep the full hypothesis `inconclusive` unless the available evidence proves a conclusion-changing bound, and adjudicate any narrower premise separately. If results conflict, inspect independence, applicability, method validity, scope, timing, and thresholds; then adjudicate or keep the result unresolved.

An `insufficient` or `blocked` research state cannot produce `supported`. It normally produces `inconclusive` or `needs_retest`, followed by the smallest valid research loopback or a narrower decision. Competitor coverage or silence may support a competitor-coverage observation; it cannot establish customer pain, willingness to pay, product-market fit, or attractive economics.

Central synthesis may not retrospectively downgrade a branch merely to preserve the preferred answer. Every decision-material hypothesis must be resolved or explicitly narrow/block the recommendation.

Before treating narrowing as the final move, verify that every user-resolvable decision-material gap was offered once. A still-open request blocks only the scope it can reverse. A bounded answer may proceed when the return is outside the real decision window, but its continuation condition must remain visible.

## 8. Revise the overall answer

Before dispatch, write the provisional answer v0 in the case sheet.

Write the answer twice:

- **v0:** the provisional answer before specialist work;
- **v1:** the answer after central adjudication.

Before compressing v1 into messages, create the substantive **content master**. Do not begin by drafting slide titles. Include the approved answer and scope; one compact but complete **business explanation**; and, for each decision-critical subquestion, its hypothesis, exact evidence and counterevidence, analysis or calculation, one adjudication, implication, and remaining gap. This per-subquestion entry is the single source of the verdict. The workplan retains predeclared conditions and a result locator/status; the change log records only answer deltas. Explain how the relevant mechanism operates in practice: who or what acts, in which sequence or frequency, using which inputs and constraints, with which decisive economics or operating consequence. Include the strongest rival explanation and why it fits the observations worse or remains live. Mark observed, derived, assumed, and unknown elements. A logically safe conclusion is not yet a synthesis when the lead cannot explain the business behind it.

Then create the content spine in the same case sheet:

`claim | payload: exact fact/number/example/mechanism | knowledge kind | grain: instance/aggregate/category/derived | entitlement: explain/assert-labeled/gap | locator`

- `knowledge kind` identifies what the payload establishes: claim verification, mechanism, buyer/workflow, economics, or implementation reality.
- `grain` records whether the content is one concrete instance, a bounded aggregate, a category-level observation, or a derived result.
- `entitlement` controls expression. `explain` requires instance, aggregate, or derived content that teaches the reader how the case works; `assert-labeled` permits a bounded claim or hypothesis at its actual grain; `gap` exposes an unknown and its next evidence route.

Do not inflate the case sheet into a separate governance artifact. Keep the content master in the case sheet when it remains readable. Any research-led deck or recommendation whose answer depends on several material evidence or analysis branches must materialize a detailed synthesis memo before storyline. This is the rich working answer from which the deck is compressed, not an extra approval record. A knowledgeable reviewer should be able to inspect the reasoning and answer likely follow-up questions from it without seeing the slides.

Before release, run a **derived-number scan**, then a **fact-deduplication pass**. Every number not quoted directly from a source must carry an approved analysis locator, remain a visibly provisional management rule with rationale, or be removed; public price divided by wage, inferred margins, token-cost models, and pilot economics are derived analysis, not research facts. Keep v0 to one provisional sentence. Put detailed evidence, calculations, counterevidence, and the verdict in the decision-critical subquestion once; elsewhere use a short answer-level statement or locator rather than repeating the same fact table or adjudication. The content spine may index a payload without re-explaining it. Delete standalone fact summaries, numerical-integrity recaps, or evidence-boundary prose when they merely repeat the subquestion analysis. Detailed means decision-complete, not long.

The change log states:

- answer before and after;
- what changed and which adjudications caused it;
- what stayed unchanged and why;
- what is now refuted;
- remaining uncertainty and whether it is decision material;
- released decision scope and blocked scope;
- the next evidence, action, or decision trigger.
- what changed since the last user contact when returned input affected the case.
- how the option set was re-derived from the diagnosed constraint; if a material constraint changed but the intervention list did not, why the same options still address the new constraint.

Keep the visible v0/v1 comparison sufficient for normal consulting work.

When v1 contains a range or contingent resource, normalize the decision object in the answer itself using only the fields that matter: `base case | minimum needed | authorized ceiling | release rule | required condition | costed option`. Do not use `up to` for a minimum, collapse a range into an inconsistent maximum, or turn a modeled sensitivity/costed option into a mandatory commitment without evidence or authority.

If v1 is identical to v0, explicitly show why the evidence genuinely confirmed it; an unchanged answer without an adjudication trail is confirmation bias, not synthesis. If a decision-material branch is inconclusive or needs retest, narrow the decision (for example, authorize only a bounded experiment), defer, or loop back. Do not hide a failed synthesis check behind a caveat.

## 9. Approve the claim spine before expression

Only after the central synthesis check, sufficient research for the released scope, no decision-material user-obtainable gap remains unoffered inside the decision window, and `storyline_entry: ready`:

1. identify the minimum eligible claims that prove v1 and attach each claim's eligible content payload, knowledge kind, grain, entitlement, and locator;
2. preserve supported, refuted, and unresolved implications where decision relevant;
3. approve the appropriate message family—recommendation, diagnosis, insight, status, risk, options/trade-off, learning/validation, or operating instruction—and add a bounded ask only when relevant;
4. authorize storyline sequencing without letting it change the answer;
5. require visual proof objects to encode the approved relationships without creating new claims.

Artifact breadth follows content entitlement. A category-level payload may support one visibly bounded assertion, hypothesis, or gap; it does not earn an explanatory landscape, mechanism, risk, or operating-model page. A page earns explanatory treatment only when its payload contains case-specific attributes that would materially change if the company, asset, buyer, workflow, or decision were replaced. If not, deepen the evidence, merge the real content into another page, move it to reference, or shorten the core.

The title stack should reveal the deck- or section-level answer logic, but titles are not the logic engine. Do not force every simple page to carry a full causal transition or action. For slide handoff, use the canonical `page job | message/title | proof | source locator` brief and add transition/context/action only where material. Message, storyline, and slides express the central lead's adjudicated answer; they cannot substitute for it.

## Fast red-team questions

Before each working check, ask:

- What exactly should become clearer or possible because of this work?
- Why is the selected working identity and mechanism the right way to decompose this case?
- Which branch could disappear without changing the answer? If one can, why is it present?
- What evidence would make the current preferred answer wrong?
- Is any “fact” actually an opinion, estimate, target, prerequisite, or untested hypothesis?
- Did a specialist choose the conclusion implicitly by choosing the test, threshold, or language?
- Which competing explanation best fits the same evidence?
- What changed from v0 to v1, and can each change be traced to an adjudication?
- Which unresolved item could still reverse the decision?
- Were the decisive sources actually opened and read, or only discovered through search results?
- Is “research complete” based on decision-relevant saturation, or merely on a large URL count or elapsed time?
- Did research deeply resolve the kill hypotheses, or merely touch many route families?
- If a pivotal internal source is missing, did we ask the user for the minimum safe extract and state the no-access implication?
- If the user returned context or data, was it classified, checked, and used to rerun only the affected analysis before the answer changed?
- Did we ask nothing when no user-resolvable decision-material gap could change the work?
- Can I explain how this business mechanism actually works, using a concrete instance, decisive number, or derived result rather than only category statements?
- Which planned section exceeds the grain or entitlement of its content payload?
- If the case nouns are swapped, which core claim or page remains plausible because it is generic rather than case-specific?
- Can the released artifact answer the next two or three likely executive follow-up questions, or explicitly expose the missing evidence route?
- What would a smart reader with no domain background misunderstand in the first 60 seconds?
- Do decisive pages prove their message while simple pages remain appropriately simple?

Loop back or narrow the answer when these questions expose a decision-changing defect.


## skills/build-consulting-evidence-base/SKILL.md

---
name: build-consulting-evidence-base
description: "Deep-test a bounded consulting hypothesis or exploration question and return a traceable evidence packet for central adjudication. Use for public, private, local-file, interview, or mixed-source research that requires original-source pursuit, counterevidence, conflict reconciliation, sufficiency and saturation checks, or an actionable request for missing user-controlled data. Do not use to decide the overall recommendation, write the final storyline, design slides, or present transformed calculations as reported facts."
---

# Build Consulting Evidence Base

Test one bounded question. Preserve the central lead's hypothesis, decision relevance, evidence need, route, support/refute/inconclusive conditions, and return contract. Do not rebuild the issue tree or decide the answer.

When invoked directly, ask only for a missing access, permission, recipient, or research-boundary fact that changes the work; otherwise state an assumption and proceed.

## Match the evidence route to the decision need

Do not ask the user or central lead to choose a research level. Start from the bounded hypothesis and required knowledge grain. Expand original-source pursuit, rival testing, direct observation, or governed records only when a high-impact claim lacks direct evidence, a material conflict remains, the decision is hard to reverse, or one more feasible route could change the answer.

For each leaf, predeclare:

`decision criterion → diagnostic question → falsifiable leaf test`

Name its knowledge kind—`claim verification`, `mechanism understanding`, `buyer/workflow understanding`, `economics`, or `implementation reality`—and required grain: `instance`, `aggregate`, `category`, or `derived`. Category evidence cannot by itself prove an instance workflow, mechanism, economics, performance, or implementation reality.

## Research by hypothesis

1. Map the evidence landscape, upstream sources, vocabulary, conflicts, and critical gaps briefly.
2. Open originals suited to the knowledge kind: primary documents/data, direct user or buyer evidence, implementation records, product trials, transactions, or authoritative regulation. Snippets and AI summaries are discovery only.
3. Extract the exact fact, population, period, unit, denominator, method, qualifier, applicability, and concrete instance or derived result required by the test.
4. Seek the strongest rival, counterexample, contradiction, and failure condition.
5. Run one targeted drill-down most likely to change the result or answer boundary.
6. Stop when another focused source is unlikely to change the test result or its decision-relevant confidence.

For each decision-critical instance-grade route evaluated, record exactly one `route_result`: `attempted-with-evidence`, `attempted-empty`, `blocked`, or `infeasible (reason)`. Split documentary verification from live implementation or buyer validation when their outcomes differ; never combine two results in one route row. Never return `sufficient_for_adjudication` while a feasible direction-changing route lacks a recorded result. When the user or lead ends the timebox, open no new route: finish the current retrieval, record open routes, and return a narrowed, `insufficient`, or `blocked` packet.

Track material sources:

`discovered → opened → read → claim-extracted → corroborated → decision-eligible`

Shared upstream origin is not independent corroboration. Research depth is not source count. If the required grain remains unavailable, return `insufficient`, request direct observation or the smallest missing input when feasible, or narrow the claim.

For broad local folders, begin with a metadata-only inventory, establish a purpose-minimized allowlist, and exclude unrelated personal, identity, medical, HR, legal, duplicate, or archive material unless authorization specifically covers it.

## Reconcile and bound claims

- Separate fact, estimate, forecast, inference, target, and recommendation.
- Reconcile conflicts through definitions, versions, periods, populations, denominators, methods, and source authority—not averaging or voting.
- Use company-controlled sources for documented features, terms, prices, or claims, not alone for pain, adoption, outcomes, willingness to pay, superiority, or implementation feasibility.
- Verify decision-relevant numbers and keep citations adjacent to the supported claim and underlying source.
- Route any new multi-input calculation, model, scoring, scenario, or sensitivity to `$execute-consulting-analysis`.

Use one explicitly labeled **Mechanism card** only when a decision-critical mechanism, workflow, economics, or implementation claim spans several sources or research rounds and no single evidence row explains the causal chain. Record `actor | trigger/frequency | ordered steps | inputs/permissions/constraints | failure/workaround | decisive number | payer/cost bearer | locators`; do not create it for simple claim verification.

## Request and ingest user-controlled evidence

When inaccessible user-controlled data could change the result, use the canonical `minimum_access_request` in [research-workflow.md](references/research-workflow.md): ask for the smallest purpose-limited extract, name an acceptable proxy and the claim it cannot replace, include stable `Linkage:` keys when joins are required, and state the narrower conclusion without access. Never request broad system access when a bounded or de-identified extract is enough.

Classify a return as `user context/definition`, `management opinion`, `documentary evidence`, or `structured data`. Context/opinion may change assumptions but are not facts. For evidence/data, confirm purpose, recipients, source/owner, version/date, and reuse boundary; reconcile population, period, fields, definitions, filters, denominator, grain, and linkage; test missingness, exclusions, duplicates, transformations, and selection effects; then apply the same lifecycle, independence, applicability, conflict, and numeric checks. Return its classification, highest `source_state`, evidence delta, and what it does and does not establish.

## Return one packet

For each material test include:

- assigned hypothesis/test, knowledge kind, and grain;
- strongest support with exact locator and audience-eligible payload;
- strongest counterevidence/rival;
- directness, independence, applicability, limits, and reconciled conflicts;
- suggested `support`, `refute`, or `inconclusive` result;
- critical gap and smallest next step; and
- exactly one research state: `sufficient_for_adjudication`, `insufficient`, or `blocked`.

`sufficient_for_adjudication` means ready for the central lead to judge, not approved. When insufficient/blocked, preserve the current chain, rival, gap, minimum request, narrower conclusion, and missing knowledge kind/grain. Stop before recommendation, storyline, or design.

Use one researcher by default. Parallelize only mutually exclusive source branches or independent verification that can reconcile into one packet.

## Load detail only when needed

- Read [research-workflow.md](references/research-workflow.md) for multi-round work, a `minimum_access_request`, or a returned-data loop.
- Read [research-modes-and-tools.md](references/research-modes-and-tools.md) when route choice is non-obvious or the work uses several source modes.
- Read [source-discipline.md](references/source-discipline.md) for private, interview, vendor-conflicted, mixed-source, or permission-sensitive evidence.
- Read [quality-bar.md](references/quality-bar.md) for consequential handoffs or after a packet fails central review.
- Use an [asset template](assets/) only when a durable packet helps.


## skills/execute-consulting-analysis/SKILL.md

---
name: execute-consulting-analysis
description: "Convert approved source evidence into transparent derived conclusions through calculations, scoring, sizing, benchmarking, experiments, diagnostics, business cases, models, scenarios, or sensitivity analysis. Use when a consulting hypothesis depends on a material transformation rather than a reported source fact. Return auditable inputs, method, assumptions, checks, result, sensitivity, and limits to the central lead; do not adjudicate the overall answer or write the storyline."
---

# Execute Consulting Analysis

Create the transparent transformation between approved evidence and a derived result. Preserve the central lead's bounded test; do not decide the overall answer.

Use this skill only when the result materially depends on a calculation, sizing, score, benchmark transformation, experiment, diagnostic, business case, model, scenario, multi-source reconciliation, or sensitivity—not to repeat a reported number.

## Run the analysis loop

1. **Restate the test.** Preserve the hypothesis, decision use, method boundary, and support/refute/inconclusive conditions. State what the analysis can and cannot establish.
2. **Lock material inputs.** Record decisive source/extract, version, fields, population, period, units, denominators, and transformations. Reuse the evidence skill's canonical `minimum_access_request` when a decision-changing input is inaccessible; do not reproduce a competing field specification.
3. **Choose a readable method.** Explain the formula, model, comparison, score, experiment, or solver; expose assumptions and decision-changing rules.
4. **Run relevant checks.** Reconcile totals, units, denominators, missingness, duplicates, joins, ranges, signs, formulas, and benchmark comparability. Test calibration, leakage, bias, confounding, or model validity when applicable.
5. **Test sensitivity and rivals.** Vary inputs/assumptions capable of changing the decision and test whether a simpler rival fits.
6. **Rerun only affected logic** when a qualified input changes; show the exact before/after input and result delta.
7. **Return, do not adjudicate.** State result, method, checks, sensitivity, limits, suggested hypothesis status, and conclusion boundary.

## Apply decision rules

- A weighted score is not self-validating. Check construct fit, weighting rationale, missing-data policy, comparable scales, threshold logic, and weight sensitivity.
- A benchmark needs aligned population, scope, period, geography, currency, denominator, maturity, and method. Show a common-basis bridge or transparent bounded normalization when exact conversion is impossible; `not comparable` alone is not a result.
- For utilization, capacity, throughput, or constraint claims, compare the mechanism-matched views that may bind: nominal availability, staffed/startable window, cycle/start-slot capacity, and complementary-resource load. Reconcile observed throughput with the maximum implied starts/cycles; quantify any inconsistency.
- A model failing a required check cannot support its conclusion. A reversing sensitivity remains visible.
- A proxy is labeled and states which direct claim it cannot replace.
- For each derived benefit, cost, or exact decision threshold, label provenance as `evidenced` or `judgment` and state additive versus overlapping treatment. Do not turn a category share into causal addressability by multiplying it by a total unless the mechanism is evidenced; if used as a scenario, state the assumption and range. Untested option efficacy remains a hypothesis.

## Return one compact note

Include test/decision use; input locators and definitions; method/formula; assumptions; checks and failures; result with units/scope; sensitivity and rival; limitation/blocked item; suggested `support`, `refute`, or `inconclusive`; any inherited restrictions; and, for reruns, the prior-result locator and before/after delta. Mark preliminary, directional, or non-comparable results honestly.

## Load detail only when needed

- Read [analysis-workflow.md](references/analysis-workflow.md) for multi-step, rerun, or consequential models—not for a short transparent calculation.
- Read [method-gates.md](references/method-gates.md) only for a specialized method needing an explicit feasibility/validity gate.
- Read [quality-bar.md](references/quality-bar.md) for consequential handoff or failed review.
- Reusable or consequential models may need organization-specific frozen-input, permission, lineage, and handover controls; do not manufacture that overhead for ordinary analysis.


## skills/execute-consulting-analysis/references/analysis-workflow.md

# Analysis workflow

Use the smallest analysis record that preserves the decision logic. Lean and Standard work normally live in one calculation or analysis note; canonical IDs, hashes, frozen snapshots, and formal method gates are Audit or reusable/consequential controls.

## 1. Confirm the route

Create an analysis only for an approved question or hypothesis and a feasible method. For central-lead work, accept the bounded assignment's information need, method, and support/refute/inconclusive conditions without changing them; the lead retains hypothesis adjudication and the overall answer.

In Lean/Standard mode, record the question, method, owner, required inputs, expected output, material limit, and fallback in the working note. Use canonical `T-*`, `route_id`, formal clearance, cost/lead-time, and separate QC ownership only in Audit mode or when a genuinely gated route requires them. Escalate an infeasible or unauthorized route; do not substitute an easier method silently.

## 2. Intake data proportionately

Before using internal data, record beside the input: authorized purpose and audience; entity or population; definitions, units, period, and denominator; source/extract and refresh date; known gaps; confidentiality or interpretation limits; and the owner for questions. Ask for a sample output only when the planned use could create a materially different or surprising conclusion.

For Standard work, keep the secure locator or extract reference without copying restricted data into a separate registry. Create canonical `S` records, version lineage, and a frozen input snapshot only in Audit mode or for a reusable/consequential model where reproduction depends on them. A material change in definition, period, population, or extract still requires the note to identify which input changed.

If an inaccessible internal/client input could change the result, do not return only `blocked`. Ask `$build-consulting-evidence-base` to issue or update its canonical `minimum_access_request`, then attach that request by locator to the analysis handoff. Do not reproduce or extend its field schema. A request does not create permission and a proxy does not silently inherit the direct input's evidentiary strength.

When a previously missing or corrected input returns, accept it only after the evidence skill has classified and qualified it. Preserve the prior input and result locators, then compare definition, population, period, unit, denominator, grain, filters, linkage, version, and permission before deciding what must rerun. A changed filename alone is not a changed analytical input.

## 3. Design before building

Draft the calculation tree or instrument with the question at the top, intermediate drivers, required inputs, formulas or scoring rules, outputs, and explicit acceptance checks. Choose the applicable method:

| Method | Minimum design elements |
| --- | --- |
| Calculation/model | drivers, equations, units, periods, assumptions, output table |
| Market sizing | scope, population, segmentation, top-down/bottom-up logic, reconciliation |
| Scorecard/benchmark | criteria, observable scale anchors, evidence requirement for each score, weights, threshold, missing-data/unknown policy, evidence-strength field, override authority, input-score and weight sensitivity |
| Diagnostic instrument | questions, evidence standard, rating rubric, data or interview route, synthesis rule |
| Experiment/quasi-experiment | comparison design, outcome, identification logic, pre-period, confounders, causal-claim limit |
| Optimization/solver | decision variables, objective, constraints, feasibility criteria, robustness scenarios |
| Business case/benefit | baseline, counterfactual, gross-to-net bridge, costs, ramp, cash-flow timing, benefit owner |
| Scenario/sensitivity | base case, variables varied, ranges, decision threshold, conclusion-change test |

For an operating-capacity diagnostic, add a mechanism map before choosing the denominator: what can run unattended, what requires a person to start, transfer, inspect, or finish it, the cycle and changeover time, the allowed operating/start window, the arrival or queue rate, and each complementary resource. Calculate the few capacity views that can plausibly bind—nominal asset availability, staffed/startable window, cycle or start-slot capacity, and complementary-resource load. Use the operational unit that matches the mechanism. Do not compare full unattended machine runtime with staffed hours as though every runtime hour consumes a staffed hour.

## 4. Build and test

Keep inputs, calculations, outputs, and assumptions distinguishable.

- **Routine Lean calculation:** retain source, method or formula, result, and one self-check.
- **Standard material analysis:** retain inputs and locators, method/formula, assumptions, checks, result, sensitivity or threshold where relevant, and limitations. Use an independent reviewer only when the model is difficult, surprising, or consequential enough to justify one.
- **Audit or reusable/consequential model:** add work-product version/hash, external dependencies and refresh status, permission propagation, applicable method gates, a frozen approved-run snapshot, reviewer, exceptions, and canonical `A` lineage.

For a scorecard, benchmark, screening model, or opportunity ranking, first show the criterion-by-option matrix rather than only the total. Every material score must carry an anchored rubric and an evidence/assumption locator. Keep `unknown` distinct from a low score; public-source silence cannot prove the capability, demand, or economics is absent. Keep evidence strength separate from attractiveness so weak support cannot masquerade as a confident score. Test plausible input-score ranges, alternative missing-data policies, and material weights. A ranking that survives weight changes but flips under plausible input values is not reliable.

For a capacity or constraint diagnosis, show the competing denominators side by side and calculate the implied headroom or shortfall in mechanism-matched units such as starts per shift, completed cycles per day, attended handoffs, or technician-hours per batch. Reconcile observed throughput with the theoretical maximum inside the stated staffed/startable window. If observed output exceeds that maximum, quantify the gap and label the schedule, overtime, overlap, cycle definition, or source data as internally unresolved; do not claim a precise capacity or use unspecified overtime as an untested reconciliation. When a shift pattern, cycle time, arrival rate, or complementary-resource assumption changes, rerun the binding-constraint call and return the resulting intervention delta; do not carry forward the old option set automatically.

Run the applicable checks in [quality-bar.md](quality-bar.md). Use [method-gates.md](method-gates.md) only for a specialized, consequential, or Audit method; a routine calculation does not need a formal gate artifact.

For a returned-input rerun:

1. identify the smallest affected branch of the calculation tree, model, scenario, or sensitivity;
2. rerun that branch and every dependent output, not unrelated work;
3. keep the prior result visible rather than overwriting the decision trail;
4. return `prior result | input delta | updated result | checks/sensitivity delta | suggested-status delta | unchanged boundary`; and
5. state `no analytical delta` and stop when the qualified return cannot change a result or decision threshold.

## 5. Return results without overclaiming

State whether the result is observed, calculated, scored, estimated, benchmarked, or scenario-dependent. Return the result, inputs/lineage, assumptions, checks, sensitivity, caveats, and a suggested `support`, `refute`, or `inconclusive` result against the assigned test. The central lead decides hypothesis truth and how the result affects the answer.

When analysis cannot run or remains inconclusive because internal/client data is unavailable, return the attached canonical `minimum_access_request`, acceptable proxy/limitation, and no-data conclusion boundary beside the blocked or inconclusive status. Make the handoff executable without exposing or asking for unnecessary sensitive data. When the input later arrives, return the before/after analytical delta to the central lead; do not adjudicate the hypothesis or silently update the final answer.

In Audit mode, additionally emit the canonical `A` record, any derived `C` record, exact `C → A → S` lineage, permission ceiling, method-validation result, and the formal test-result packet. Lean/Standard mode does not create those artifacts merely to satisfy a handoff.


## skills/execute-consulting-analysis/references/method-gates.md

# Method gates

Complete the applicable method check before approving `A`. Record evidence/locators, result, limits, reviewer, date, exceptions, and the method-readiness outcome `passed`, `directional_only`, or `blocked` in `A.method_validation`. This outcome is not a phase-gate result. A failed hard check is `blocked`; do not recast it as a stronger method through language.

## Experiment or quasi-experiment

- Define treatment, outcome, eligible population, analysis window, and predeclared success metric.
- Verify assignment/randomization or a credible identification strategy; test baseline balance or pre-trends as applicable.
- Check attrition, spillover, concurrent changes, measurement consistency, statistical uncertainty, and power/precision where material.
- State the supported causal estimand and population/time limit. If identification fails, label the result associative or directional; do not make a causal claim.

## Optimization or solver

- Specify decision variables, objective, constraints, input provenance, and units; validate the formulation against the intended operating policy.
- Verify feasibility of the returned solution and constraint satisfaction; reconcile objective value and solution outputs independently.
- Establish optimality or an explicit bound/gap and stopping criterion; identify infeasibility, non-convergence, or heuristic status.
- Run robustness tests on material inputs/constraints and report solution stability, trade-offs, and implementability owner. Block a claim that implies an unattained optimum.

## Diagnostic instrument

- Define purpose, target population, construct-to-question/evidence mapping, rating rubric, scale, thresholds, and missing-data/override rules.
- Pilot or calibrate representative cases; check inter-rater reliability or another justified consistency test when judgment is material.
- Verify aggregation, weights, threshold behavior, and exception handling against the design; retain respondent/evidence traceability subject to permissions.
- State construct and sampling limits. Block a maturity/performance conclusion when the rubric, mapping, reliability, or aggregation is not defensible.

## Business case or benefit model

- Define baseline, counterfactual, eligible scope, benefit mechanism, and gross-to-net bridge; identify the accountable benefit owner.
- Separate gross benefits, leakage/adoption/realization adjustments, one-time and recurring costs, and timing/ramp assumptions.
- Model cash-flow timing and discounting where the decision requires it; reconcile totals, units, and period with financial owners.
- Test material sensitivities and show breakeven or conclusion-change conditions. Block a benefit claim without a credible baseline/counterfactual, gross-to-net logic, cost/ramp treatment, cash-flow view when material, and owner confirmation.


## skills/communicate-consulting-message/SKILL.md

---
name: communicate-consulting-message
description: "Frame and deliver one or a few concise consulting messages from a central-case-lead-approved answer. Use for recommendation, diagnosis, insight, status, risk, options, learning, or operating-instruction messages in meetings, emails, updates, and slide titles. Consume the existing Audience/Onboarding Contract, preserve the approved claim state and evidence boundary, and choose a family-appropriate close. Do not decompose the problem, adjudicate hypotheses, change the overall answer, sequence a full storyline, or design slides."
---

# Communicate Consulting Message

Express an approved answer clearly. Do not use wording to repair unresolved evidence, change a hypothesis result, or manufacture action.

## Confirm the handoff

Require the approved conclusion/status, proof and uncertainty, claim state, communication job, any real decision/action/threshold/learning gate, and Audience/Onboarding Contract locator. Return the smallest unresolved gap to the central lead; do not reconstruct an answer from raw evidence.

## Choose the family and close

Select recommendation/decision, diagnosis, insight, status/progress, risk/warning, options/trade-off, learning/validation, or operating instruction.

`governing message → basis → implication → family-appropriate close`

The close may be a takeaway, current state, threshold, next learning gate, instruction, escalation, decision, or explicit `no decision requested`. Require authority, owner, or date only when a real approval, commitment, assigned action, or time-critical escalation is requested.

## Preserve claim state and audience

Act as the single owner of expression rules for claim state:

- Facts and supported conclusions may be declarative.
- Estimates use `We estimate...`; targets use `Target...`.
- Unvalidated propositions use `Hypothesis: ...` or `Test whether...`.
- Recommendations use `Recommend...`; material uncertainty stays beside the claim.
- Use causal wording only for an approved causal claim; otherwise use bounded association.

Apply the received audience contract: explain an unfamiliar company by what it is and why it matters, define unfamiliar concepts before acronyms, honor the new-noun budget, and cold-read consequential standalone messages. Audience variants may change relevance, order, vocabulary, detail, and an authority-consistent close; they may not change the fact, scope, period, unit, confidence, caveat, status, or decision boundary.

Use the complete family-specific decision object in [message-patterns.md](references/message-patterns.md) only for pilot/validation decisions, recurring status/weekly updates, or another operating message that needs it. Do not add an approval object to an informational update.

## Deliver proportionately

- **15 seconds:** governing message and implication.
- **30 seconds:** add one proof and the appropriate close.
- **Two minutes:** add minimum context, two or three proofs, uncertainty, and close.
- **Executive email:** message in subject; basis, implication, and required response in body.
- **Meeting:** why it matters, message, proof, and intended outcome.

Before delivery verify one-sentence governing message, correct family, claim-state fidelity, proof fit, first-use comprehension, visible uncertainty, and a close that asks only for what is required. Return evidence, hypothesis, answer, or authority challenges upstream. Use a syndication template only when the user requests a pre-wire/approval record or governance explicitly requires one; never infer agreement from silence.

Do not sequence a multi-message storyline or design slides; route those to `$structure-consulting-storyline` and `$design-consulting-slides`.

## Load detail only when needed

- Read [audience-and-delivery.md](references/audience-and-delivery.md) for a materially different audience/channel or failed cold read.
- Read [message-patterns.md](references/message-patterns.md) for operating, recurring, decision, or unfamiliar message families—not every short message.
- Read [quality-bar.md](references/quality-bar.md) for consequential delivery or failed review.
- Use [stakeholder-syndication.template.md](assets/stakeholder-syndication.template.md) only when explicitly needed.