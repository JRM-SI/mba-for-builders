# Useful metrics

## Core idea

**A number is worth watching if a change in it would change what you do next.** If it wouldn't, it's just interesting.

A number you track over time is called a **metric**. Some look impressive and tell you nothing, such as total sign-ups ever, which can only go up. These are often called **vanity metrics**.

A useful metric passes four checks:

- **You'd act on it.** You can finish the sentence "If this falls, I will...".
- **It's tied to something that matters**, such as people getting a result, paying or staying.
- **It moves soon enough.** Yearly profit matters, but it can't tell you whether last week went well.
- **It's defined clearly.** "Active users" means nothing until you say active doing what, and how often.

Choose one main number for now. You can keep a few others in a drawer, but one number tells you where to put this month's effort.

## Builder analogy

Think about alerts. If every small event sets off an alarm, you learn to ignore them all, including the one that matters. Good alerts are few, and each one comes with an action.

Treat your numbers the same way. If a number has no action attached, it belongs in the logs, not on your screen.

**Where this stops working:** an alert usually has a known cause. A business number can move for ten reasons at once. It tells you where to look, not what happened. You still have to talk to people.

## Worked example

**Made-up example.** The business and numbers here are invented.

The dashboard for your invoice reminder tool shows 14 numbers. You look at it most mornings and never do anything differently.

**Step 1: put each number through the checks**

Here are four of them:

| Number | Would you act on it? | Tied to what matters? | Moves soon enough? |
| --- | --- | --- | --- |
| Total sign-ups ever | No, it only goes up | Weakly | Yes |
| Visits to the site | Not sure what you'd do | Weakly | Yes |
| Money received this month | Yes | Yes | Slowly |
| New people who send a reminder in their first week | Yes, you'd fix the first week | Let's check | Yes |

The last one looks promising. But is it really tied to paying?

**Step 2: check the link**

You take the last three months of sign-ups, 60 people, and split them into two groups:

| | People | Became customers | Share |
| --- | --- | --- | --- |
| Sent a reminder in week one | 24 | 14 | 14 ÷ 24 = 58% |
| Didn't | 36 | 1 | 1 ÷ 36 = 3% |

That's a huge difference. People who send a reminder early are far more likely to pay.

**Step 3: be careful what you conclude**

This doesn't prove that sending a reminder makes people pay. Perhaps people with a serious problem do both. If so, nudging everyone else to send one would change nothing.

You can't tell which from this table. You'd have to test it, and that's the [next module](02-experiments.md). For now, it's the best early sign you have.

**Step 4: define it exactly**

> **First-week reminder rate:** of the people who signed up in a given month, the share who sent at least one real reminder to a client within 7 days. Test messages to yourself don't count.

The last sentence matters. Without it, you could push the number up without helping anyone.

Right now it's 24 ÷ 60 = **40%**.

**Step 5: attach an action**

> If it falls below 30% for a month, I'll stop building features and watch three new people sign up. If it goes above 60%, I'll move my effort to getting more visitors.

**What happens to the other 13 numbers?**

You keep three to look at once a month: money received, customers who cancelled and cash in the bank. You hide the rest. You can bring one back when you have a question it would answer.

## Exercise

Choose your one number. Allow about 45 minutes.

1. **List every number you look at now**, even if it's only two or three.
2. **Finish this sentence for each:** "If this fell by a third, I would..." Cross out any you can't finish.
3. **Look at your steps** from [From visitor to customer](../05-marketing/03-visitor-to-customer.md). Which early step best separates the people who go on to pay from those who don't?
4. **Check the link** with a table like the one in step 2, if you have enough people. If you don't, write down why you believe it.
5. **Define the number** in one or two sentences, including what doesn't count.
6. **Write two actions:** one if it falls, one if it rises.

**No project yet?** Pick a number you track in your own life, such as steps or hours of sleep. Put it through the four checks, then define it or drop it.

Keep your definition and today's value. You'll try to move it in [Experiments](02-experiments.md).

## Best resource

**[Key Startup Metrics](https://www.ycombinator.com/library/KR-key-startup-metrics) by Tom Blomfield, for Y Combinator** (free video with transcript, December 2023)

A founder who built an online bank explains which numbers to track, which to ignore and why you should write down exactly what each one means. It suggests four or five numbers, not one. That's fine once you have a team. The most useful part for a small project is the warning near the start: with only a few hundred users, you can't make every decision with data. The second half covers terms for larger software businesses, so take what you need.
