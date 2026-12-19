> 历史归档 · [顺序实验与 28 场答复](evals/order-pilot/README.md) · [上一轮基准复盘](evals/order-pilot/previous.md)

# AI Harness

Two prompts for consulting work. Use [consult](skills/consult/SKILL.md) to do the work and [case-review](skills/case-review/SKILL.md) when you want a second opinion.

```text
Use $consult to decide whether we should add a shift.
Use the attached order and machine logs. Write a short note for the plant manager.
```

```text
Use $case-review to check this note against the brief and logs.
Flag only issues that could change the decision.
```

For an independent review, give a fresh context the brief, relevant sources and result. Return any finding to the executor. Review is optional.

## Where to start and stop

| Stage | Move on when… | If it fails… |
|---|---|---|
| Frame | We know what the answer must enable. | Ask for missing intent. |
| Plan | A feasible test could change our view. | Reconsider the mechanism. |
| Investigate | The strongest challenge has been tested or the gap is explicit. | Change the test if it cannot discriminate. |
| Judge | We can defend an answer or explain why it depends. | Recheck only what could change the answer or confidence in it. |
| Communicate | The reader has the requested deliverable. | Fix wording here. Send unsupported claims back to Judge. |

Enter at any stage. “Judge these results” and “turn this decision into an email” both work with `$consult`. Skip settled work. If the goal changes, return to Frame. If evidence runs out, state what still holds.

## Standalone skills

- [problem-readiness](skills/problem-readiness/SKILL.md) asks a question or returns a frame.
- [workplan-synthesis](skills/workplan-synthesis/SKILL.md) stops at a testable plan.
- [evidence-research](skills/evidence-research/SKILL.md) returns findings, calculations and gaps.
- [design-readiness](skills/design-readiness/SKILL.md) checks an engineering plan before implementation.

## Install

From this checkout, run `npx skills add .` or copy individual folders from `skills/`. Each works alone. The five stages are instructions for the model. No runner or stored state is required.

[Design and ablation results (中文)](consulting-design.md) · [Method notes](methodology.md) · [Behavior checks](evals/cases.md) · [Original framing, planning and research prompts](https://github.com/wangfuco/ai-harness/tree/62685f82d3d91f317bff7cf78caf50544ff8dce0/skills)

Problem framing was adapted from Rkamirage’s [Frame Challenge](https://github.com/Rkamirage/consulting-research-to-output/blob/main/skills/run-consulting-research-to-output/references/frame-challenge.md). The wider [consulting suite](https://github.com/Rkamirage/consulting-research-to-output) inspired the case method.

[MIT](LICENSE)
