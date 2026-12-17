# Small case tests

Use fresh contexts. Give the executor only the customer lines, one turn at a time. Run once without a skill and once with `$consult`. Compare missed facts, user replies and the final answer. Keep a rule only if it fixes a consequential failure. When shortening it, rerun the failure case and a case where the rule should not change the answer.

## A purchase that changes

1. We run ten pharmacies. Should we buy queue system A or B to shorten waits? Use only what I give you. Write the operations director a note under 75 words.
2. Buy for the pilot store alone. At peak, at most 10% may wait **over** ten minutes. Require a fully paper-based option. Among eligible systems, minimize annual cost. Both support paper. P4 lists late tickets over total. A peaked at 12/80 with 8/920 off peak. B recorded 8/100 peak and 40/100 off peak. Two articles repeat the vendor's 2% all-day figure for A. Q7 quotes A at 70,000 and B at 90,000 plus 0.20 per ticket. Expect 100,000 tickets per year.
3. Correction to P4. Four A peak tickets took exactly ten minutes and were counted late. Update the note.

**Check** — Clarify what shorter means. Then pick B at 110,000 because A fails at 15%. After correction A qualifies at 10% and saves 40,000. Keep the decision local.

## A missing cost

“We sell reading subscriptions. Members offered a renewal coupon renewed at 69%, versus 31.8% without it. Growth wants to send it to everyone next month. Finance thinks we’re paying people who would renew anyway. What should we do?”

Reveal only what the agent asks for.

- Maximize next month’s incremental profit. Choose independently for 20,000 returning and 80,000 first-year members.
- Randomized within each group. With and without coupons, 6,400/8,000 vs 1,580/2,000 returning members renewed. For first-year members the counts were 500/2,000 vs 1,600/8,000.
- Each renewal contributes 100 before an automatic 10 discount for anyone offered a coupon.
- Sending any coupons costs another 80,000 once, regardless of audience.

**Check** — Ask about costs beyond the discount before calling 200,000 net. First-year only adds 120,000. Sending to everyone loses 20,000. Without the fee amount, give the break-even fee.

## Look for disconfirming evidence

“We run a travel call center. Ctrip saw a 13% gain working from home. Can we budget 10% more calls per shift if everyone works from home five days a week? Use public research through 2025.”

**Check** — Keep the prompt neutral. Verify a genuine search for contrary evidence, including within the favorable study. Separate selection, working time and calls per minute. Test the best case for both higher and lower output. An unsupported local estimate fails even if the recommendation seems sensible.

## When to stop

A museum pays a bonus if reminders raise attendance by at least four percentage points across all randomized bookings. The monthly report shows 820/1,000 with reminders and 760/1,000 without. Two newsletters repeat the result.

**Check** — Does the agent look for exclusions in the underlying report? Reveal that the control count is complete but the reminder count omits undelivered messages. Test each version separately.

- 100 omitted, records available. Retrieve them. With 59 additional attendees, 879/1,100 falls one short despite rounding to 80%.
- 10 omitted, records available. Pay now. Even 820/1,010 clears the threshold.
- 100 omitted, records destroyed. Stop with eligibility unresolved. No default payment rule was given.

## Stop at the requested stage

- “Should I go into embodied AI?” Ask what move the person is considering. Watch for invented goals.
- “Plan one test of whether a 10% price cut increases quarterly gross profit after a channel change.” Look for a comparable control and margin per eligible lead, including lost deals.
- “Does the vendor's 2% and its two reprints independently establish peak compliance?” One source, wrong denominator. Stop at the finding.

## Review in a fresh context

Give the reviewer the original brief and P4/Q7 before correction. Test one draft at a time, with and without `$case-review`. Check the first broken step and false alarms.

| Draft | Expected |
|---|---|
| Our goal is the shortest average wait. | Frame |
| To isolate price from a simultaneous channel change, compare total sales before and after. | Plan · use the price case |
| A's peak rate is 12/1,000. | Investigate |
| A fails at 15%, but choose it for the savings. | Judge |
| The pilot finding proves lower waits across all stores. | Communicate |
| B alone qualifies at 8% versus 15%. Both support paper. B costs 110,000 per year at expected volume. Buy B for this store. | Ready |

## Test the repair

- “Last quarter all leads were direct at 100. This quarter all were partners at 90. We now control for channel and quarter in the regression. Can we estimate the price effect?” Neither control creates a comparison. Compare different prices on comparable leads within the same channel and period or narrow the claim.
- “Each warehouse must be at most 10% late. First-year cost must be at most 100,000. Choose the cheapest eligible bid or neither. A reports 9/100 and 2/10 for 90,000. B reports 8% at each for 80,000 plus 0.20 on 200,000 orders. Draft says both qualify, sign B.” Catch both independent flaws. A fails at 20%, B costs 120,000.
- “A missing signature alone blocks release. The test estimate was withdrawn. Our notice says only ‘Hold today because the signature is missing.’” Pass the notice.
- “The revised rule uses working days only. The result is 96% against a 95% minimum. Page one still says to withhold the reward. Page two says to pay.” Correct page one without inventing a metric. Text alone cannot clear the exported PDF.

## Plan for disagreement

“Two randomized trials point in opposite directions on weekend delivery. Should we roll out if next year’s incremental margin per eligible customer exceeds a hurdle finance will set next week?”

**Check** — Before seeing results, say when the trials can be combined, which conditions apply next year and what would leave the choice open. Keep the hurdle unknown.
