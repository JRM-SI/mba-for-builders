# Deciding with uncertainty

## Core idea

**When you can't know the answer, ask how bad it would be to be wrong and how easily you could undo it. Then choose the option that lets you learn cheaply.**

Most business decisions come without enough information. Waiting feels safe, but it has a cost too.

Start by sorting the decision:

- **Easy to undo:** decide quickly. You'll learn more by doing it than by thinking about it.
- **Hard to undo:** slow down, and look for a way to make it smaller or reversible.

For the harder ones, write down what might happen, roughly how likely each outcome is and what each would be worth. Multiply and add, and you get the **expected value**: what you'd make on average if you could take the same bet many times.

You can't take it many times, though. So also look at the worst case. Never take a bet you couldn't survive losing, however good the average looks.

Then write down what you chose and why. Later, you'll want to know whether you decided well or just got lucky.

## Builder analogy

You already sort changes this way. A copy change behind a feature flag goes straight out, because you can turn it off in seconds. A migration that deletes a column gets a review, a backup and a trial run.

The same team moves fast on one and slowly on the other. The difference is how hard it is to go back.

**Where this stops working:** you can rehearse a migration on a copy of the data. You can't rehearse most business decisions. A small real trial is the nearest you'll get.

## Worked example

**Made-up example.** The offer and numbers here are invented.

A design podcast offers to feature your invoice reminder tool. You have two options:

- **Three episodes for $1,500**, paid up front, no refunds.
- **One episode for $600**, and you can buy the other two later at $600 each.

Three separate episodes would cost 3 × $600 = $1,800, so the bundle saves you $300.

**Step 1: can you undo it?**

No. The money's gone either way. So it's worth half an hour of thinking.

**Step 2: what might happen?**

You ask two people who've sponsored podcasts, then make your best guess about all three episodes together. From [week 8](../08-finance/01-profit-per-customer.md), each customer is worth about $500 over time.

| Outcome | How likely | New customers from three episodes | Worth |
| --- | --- | --- | --- |
| It works | 30% | 10 | 10 × $500 = $5,000 |
| It's so-so | 40% | 3 | 3 × $500 = $1,500 |
| It flops | 30% | 0 | $0 |

**Step 3: the bundle**

| Outcome | How likely | Worth minus cost | Share of the total |
| --- | --- | --- | --- |
| It works | 30% | $5,000 − $1,500 = $3,500 | 0.3 × $3,500 = $1,050 |
| It's so-so | 40% | $1,500 − $1,500 = $0 | $0 |
| It flops | 30% | $0 − $1,500 = −$1,500 | 0.3 × −$1,500 = −$450 |
| **Expected value** | | | **$600** |

It's a good bet on average. But there's a 30% chance of losing $1,500.

**Step 4: one episode first**

Now you can stop. You buy one, see what happens and only buy the other two if it's working. Assume one episode brings about a third of the customers, and is enough to show you which case you're in.

| Outcome | How likely | What you do | Worth minus cost | Share of the total |
| --- | --- | --- | --- | --- |
| It works | 30% | Buy the other two | $5,000 − $1,800 = $3,200 | 0.3 × $3,200 = $960 |
| It's so-so | 40% | Stop after 1 customer | $500 − $600 = −$100 | 0.4 × −$100 = −$40 |
| It flops | 30% | Stop | −$600 | 0.3 × −$600 = −$180 |
| **Expected value** | | | | **$740** |

The average is better, and the worst case is a loss of $600 instead of $1,500. The bundle looked cheaper. But paying full price buys you the right to stop, and here that's worth more than the $300 discount.

**Step 5: check the shaky part**

The percentages are guesses. What if it only works 10% of the time, and flops 50% of the time?

- **Bundle:** 0.1 × $3,500 + 0.4 × $0 + 0.5 × −$1,500 = $350 − $750 = **−$400**
- **One first:** 0.1 × $3,200 + 0.4 × −$100 + 0.5 × −$600 = $320 − $40 − $300 = **−$20**

If you're too hopeful, the bundle hurts and the trial barely matters. That settles it.

**Step 6: write it down**

> **Decision:** buy one episode for $600.
> **Why:** it could bring 10 customers, but I'm not sure, and I can stop after one.
> **I expect:** 3 customers within a month if it works.
> **I'll buy the other two if:** I get 3 or more.
> **I'll look at this again on:** 1 October.

If the episode flops, that doesn't mean the decision was bad. You took a sensible bet and lost. If you only judge decisions by how they turned out, you'll learn the wrong lessons.

## Exercise

Make one decision you've been putting off, and write it down. Allow about 45 minutes.

1. **Write the decision** as a question with two or three options. Include "do nothing".
2. **Ask whether you can undo it.** If it's easy to undo, choose now and skip to step 6.
3. **List three outcomes** for each option: good, so-so and bad. Give each a rough chance and a rough value.
4. **Look at the worst case.** Could you live with it? If not, cross that option out.
5. **Look for a smaller version** you could try first, even if it costs a bit more.
6. **Write a five-line record:** what you decided, why, what you expect, what would change your mind and when you'll check.

**No project yet?** Use a decision from your own life, such as whether to take a course or change jobs.

You now have one number to watch, one test to run and one decision written down. Put the check date in your calendar before you close the page.

## Best resource

**[When should a decision be fast, or slow?](https://longform.asmartbear.com/decisions-fast-slow/) by Jason Cohen** (free essay, September 2018)

It gives you a list of signs that a decision deserves more time, such as "can't undo" and "huge effort". Keep it open while you do step 2 of the exercise. The best part is near the end, where it shows how to change a decision so that it stops being a slow one. Some signs are about large teams, and you can skip those.
