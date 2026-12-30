# Capacity

## Core idea

**Work out how much you can handle, then plan to use only about 80% of it.** The spare time is what stops a busy week from becoming a bad month.

Your **capacity** is the most work you can do in a given time. The share you're using is called **utilisation**.

It feels efficient to fill every hour. But work doesn't arrive evenly. You get two quiet weeks, then five urgent things on a Tuesday. If you were already full, those five things have nowhere to go. They wait, then hold up everything behind them.

The closer you are to full, the longer each surprise takes to clear. The effect is small at 50% and painful at 95%.

80% is a rule of thumb, not a law. It's close to the advice for computer systems: Greg Wilson's [short article on queues](https://third-bit.com/2026/06/01/nonlinearity/) says never to aim above 80 to 85% when quick responses matter. People aren't servers, so treat it as a starting point. If your work is very unpredictable, leave more room.

Once you know your limit, you can see it coming. Then you have three choices: take on less, make each piece of work smaller, or add help.

## Builder analogy

Nobody plans to run a server at 100%. At 60%, a spike in traffic is a blip. At 95%, the same spike means a growing queue, timeouts and retries that make it worse.

You're the server. A sick day or an angry customer is the spike.

**Where this stops working:** you can add a server in minutes, and it doesn't mind being busy for months. People slow down, make mistakes and burn out. Your own limit also drops when you're tired, just when you need it most.

## Worked example

**Made-up example.** The business and numbers here are invented.

You have 30 hours a month for the invoice reminder tool, alongside your job. You have 40 customers. Can you handle 60?

**Step 1: where does the time go now?**

| Everyday work | Sum | Hours a month |
| --- | --- | --- |
| Support | 40 customers × 15 minutes | 10 |
| Messy imports | From [the last module](01-repeatable-processes.md), rounded up | 8 |
| Design community | 1 hour a week | 4 |
| **Total** | | **22** |

22 ÷ 30 = 73%. The other 8 hours go on building.

**Step 2: what's the limit?**

80% of 30 hours is **24 hours** of everyday work. That leaves 6 hours for building and surprises.

Only support grows with each customer. Imports and the community stay about the same: 8 + 4 = 12 hours.

So support can take 24 − 12 = 12 hours. At 15 minutes each, that's 12 × 4 = **48 customers**.

At 60 customers, support would take 60 × 15 minutes = 15 hours, and the total would be 15 + 12 = 27 hours. That's 90%, so no, not comfortably.

**Step 3: what does "too full" look like?**

Compare one bad week at each level. You have about 30 ÷ 4 = 7.5 hours a week. Something breaks and adds 3.5 hours.

| | At 40 customers | At about 64 customers |
| --- | --- | --- |
| Everyday work each week | 5.5 hours | 7 hours |
| Spare each week | 2 hours | 0.5 hours |
| The bad week | 5.5 + 3.5 = 9 hours | 7 + 3.5 = 10.5 hours |
| Left over at the end | 9 − 7.5 = 1.5 hours | 10.5 − 7.5 = 3 hours |
| Time to catch up | Less than 1 week | 3 ÷ 0.5 = **6 weeks** |

The same problem costs you a few days in one case and a month and a half in the other. And you'd build nothing during that time.

**Step 4: choose what to do before you get there**

You're 8 customers away from the limit. At your current growth, that's about three months. Your options:

- **Take on less:** stop marketing until things calm down.
- **Make the work smaller:** cut the time each customer needs.
- **Add help:** pay someone.

You look at a month of support messages. A third of them are the same three questions. You write clear answers inside the product and expect support to drop from 15 minutes to 10.

12 hours × 60 ÷ 10 = **72 customers**

A day's work moves your limit from 48 to 72. After that, you'll need another idea, or another person. That's [week 11](../11-people/README.md).

## Exercise

Find your limit. Allow about 45 minutes, plus a week of keeping notes if you can.

1. **Write down the hours you really have** each month. Be honest about evenings and weekends.
2. **List your everyday work** and the hours each part takes. If you don't know, keep a simple log for a week.
3. **Mark each part** as "grows with customers" or "stays the same".
4. **Work out your limit** at 80% of your hours. How many customers is that?
5. **Estimate when you'll reach it**, at the rate you're growing.
6. **Choose one thing** to make smaller, and start on it now.

Finish this sentence: "I can handle about [number] customers. I'll reach that around [month], so before then I will [action]."

**No project yet?** Do it for your own week. List your commitments, add up the hours and work out what happens if you're ill for two days.

Keep your sentence. It's the second thing you'll have from this week.

## Best resource

**[Your non-linear problem of 90% utilization](https://longform.asmartbear.com/utilization/) by Jason Cohen** (free essay, December 2015)

It takes the server comparison further than this module does and then turns it on you and your team. It's a four-minute read. Look for the example of three servers at 70%, where one fails and the others can't cope. "Non-linear" just means that the last 10% hurts far more than the first. It's more about why this happens than what to do, so use the exercise for that.
