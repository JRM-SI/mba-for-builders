# Experiments

## Core idea

**Before you commit to an idea, test it in a small way, and decide what result would change your mind before you look.**

A useful experiment has five parts:

1. **A guess** you can state in one sentence, including why.
2. **The smallest test** that could prove it wrong.
3. **One number** to watch.
4. **A rule**, set in advance: carry on if this happens, stop if that happens.
5. **An end date.**

The rule matters most. If you look at the results first and decide what counts as success afterwards, you'll nearly always find a reason to say it worked.

You may have heard of an **A/B test**, where half your visitors see one version and half see another. It's a good method when you have a lot of people. With a few dozen a month, it rarely tells you anything. Small projects need bigger changes, simpler tests and more conversations.

## Builder analogy

It's like writing the test before the code. You say what should happen, then you see whether it does. If you write the test afterwards, it's easy to write one that passes whatever the code does.

Your rule is the assertion. Write it first.

**Where this stops working:** a test gives the same answer every time you run it. People don't. A good result can be luck, so an experiment only makes you more or less sure. It never goes green for good.

## Worked example

**Made-up example.** The people and numbers here are invented.

Only 40% of new people send a reminder in their first week with your invoice tool. In [week 5](../05-marketing/03-visitor-to-customer.md), three of them told you why: none of their invoices were late that day, so there was nothing to do.

**Step 1: the guess**

> If new people can send a test reminder to themselves in the first minute, more of them will send a real one in their first week, because they'll have seen how friendly it sounds.

**Step 2: the smallest test**

You add one button to the first screen: "Send yourself an example." It takes a day.

Should you show it to half the people and compare? You get 20 sign-ups a month, so each half would be 10 people. One or two people behaving differently would swing the result. Instead, you show it to everyone and compare with the last three months.

This has a weakness. If something else changes at the same time, you won't know which one made the difference. So you change nothing else on that screen, and you note anything unusual.

**Step 3: the number**

First-week reminder rate, as you defined it in [Useful metrics](01-useful-metrics.md). Test messages don't count. Today it's 40%.

**Step 4: the rule**

You'll wait for 40 sign-ups, which is about two months. If nothing has changed, you'd expect 40 × 0.4 = 16 of them to send a real reminder. You write down:

| If this many send one | You will |
| --- | --- |
| 24 or more (60%) | Keep the button and build on the idea |
| 21 to 23 | Run it for another 40 people |
| 20 or fewer (50%) | Remove it and try something else |

Why 24? If the true rate were still 40%, you'd see 24 or more in fewer than 1 in 100 tries. So 24 would be hard to put down to luck. But 20 or more would turn up by chance about 1 time in 8, so 20 isn't good enough.

You don't have to do that sum. The habit that matters is asking for a big change when you have few people.

**Step 5: wait, then look**

After two weeks, 8 of the first 10 have sent a reminder. That's 80%, and you want to announce it. But you said 40 people, so you wait.

After two months, it's 25 of 40. 25 ÷ 40 = **62.5%**. You keep the button.

If you'd stopped at 10 people, you'd have believed in 80%. Early results often look better, or worse, than they turn out to be.

**Step 6: check the thing you care about**

The point was never the button. It was more customers. Of those 40 people, 14 became customers. At the old rate of 15 in 60, you'd have expected 40 × 0.25 = 10. That's a good sign, but too few people to be sure. You'll look again after the next 40.

**What if it hadn't worked?** You'd have spent one day and learned that seeing a friendly message isn't enough. That's much cheaper than spending two months on a new first-week experience built on the same guess.

## Exercise

Plan one experiment you can start this week. Allow about 45 minutes to plan it.

1. **Choose the guess** your next piece of work depends on most.
2. **Write it like this:** "If I [change], then [number] will go from [now] to [target], because [reason]."
3. **Find the smallest test.** Could you do it by hand, with a sketch, or with five people instead of building it?
4. **Write your rule** for keep, extend and stop.
5. **Set the end:** a date or a number of people. Don't decide before then.
6. **Tell someone your rule**, so you can't quietly change it.

**No project yet?** Test something about your own habits for two weeks, such as "If I leave my phone in another room, I'll read more". Set the number and the rule first.

Keep the plan. It's the second thing you'll have at the end of this week.

## Best resource

**[p-Hacking your A/B tests](https://longform.asmartbear.com/p-hacking/) by Jason Cohen** (free essay, November 2024)

"p-hacking" means running or stopping tests until one happens to look good. The essay explains why that fools people, using coin flips instead of heavy maths. Read "How to stop fooling yourself" and the section after it, on testing a theory instead of random changes. It assumes you have enough visitors to run A/B tests. The advice on deciding in advance, and on looking for large effects, matters even more when you don't. There's some swearing.
