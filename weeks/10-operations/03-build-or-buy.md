# Build or buy

## Core idea

**Build the things that make customers choose you. Buy the rest, unless it costs far too much.**

Builders like building. That makes this decision harder, because "I could make that in a weekend" is often half true. The weekend is the first version. Then come the bugs, the updates and the edge cases, for as long as you use it.

Two questions help:

1. **Is it the reason people pick you?** If yes, keep it in your own hands. You'll want to improve it faster than any supplier would.
2. **What does each option really cost over a year or two?** Count setup, upkeep, fees and your time.

The first question matters more. If it's something every business needs and no customer notices, such as payroll or a support inbox, buying is nearly always right.

When you buy, check how you'd leave. If you can take your data with you, a wrong choice is only an annoyance.

## Builder analogy

You do this every time you add a dependency. You wouldn't write your own date library or your own encryption. But you'd be wary of importing a package for the core logic of your product, because then someone else decides how it works and when it changes.

**Where this stops working:** most packages are free to use. Bought tools send a bill every month, and prices go up. And you can often fork a package if its owner disappears. You can't fork a company.

## Worked example

**Made-up example.** The tools and numbers here are invented.

You have two jobs to sort out for the invoice reminder tool. You value your time at $40 an hour.

**Decision 1: a shared support inbox**

You answer customers from your own email, and things get lost.

- **Build it:** 40 hours, then about 2 hours a month to look after it.
- **Buy it:** $30 a month, and 4 hours to set up.

| First year | Sum | Cost |
| --- | --- | --- |
| Build | (40 + 12 × 2) hours = 64 × $40 | **$2,560** |
| Buy | 12 × $30 + 4 × $40 = $360 + $160 | **$520** |

And after the first year?

| Each later year | Sum | Cost |
| --- | --- | --- |
| Build | 12 × 2 hours × $40 | **$960** |
| Buy | 12 × $30 | **$360** |

Buying is cheaper at the start and stays cheaper. And has any customer ever picked you because of your inbox? No. You buy it.

There's another cost that isn't in the table. You have 30 hours a month, so 40 hours of building is more than a month of improving the product. That's the opportunity cost you met in [Saying no](../03-strategy/03-saying-no.md).

**Decision 2: the reminder wording**

A company sells a service that writes payment reminders. You could plug it in and stop writing your own.

- **Build it:** 30 hours for a better version of yours, then about 1.5 hours a month.
- **Buy it:** $25 a month, and 6 hours to connect.

| First year | Sum | Cost |
| --- | --- | --- |
| Build | (30 + 12 × 1.5) hours = 48 × $40 | **$1,920** |
| Buy | 12 × $25 + 6 × $40 = $300 + $240 | **$540** |

Buying is cheaper again, by $1,380. But now ask the first question. Why do designers choose you? Because your wording sounds friendly, and you know what works for them.

If you buy it in, your rival can buy the same thing tomorrow. The reason to pick you is gone. So you build it, and you treat the extra $1,380 as money spent on the thing that keeps you in business.

**The two decisions side by side**

| | Support inbox | Reminder wording |
| --- | --- | --- |
| Cheaper to buy? | Yes | Yes |
| Is it why people choose you? | No | Yes |
| Decision | **Buy** | **Build** |

The sums said the same thing both times. The first question is what separated them.

**Before you buy the inbox,** you check three things: you can export all your messages, you can pay monthly, and it's allowed to hold your customers' details under the privacy rules where you are.

## Exercise

Make one build-or-buy decision. Allow about 45 minutes.

1. **List three things** you've built, are building or plan to build that aren't your main product. Think of billing, email, forms, analytics and admin pages.
2. **Choose the one** that takes up the most time.
3. **Ask the first question:** would a customer notice if a good outside tool did this instead? Would it change why they pick you?
4. **Work out both costs** for the first year and for each later year. Double your first guess for upkeep.
5. **Write the decision** in three lines: what you'll do, why, and what would make you change your mind.
6. **If you're buying,** check how you'd get your data out before you sign up.

**No project yet?** Do it for something at home: a meal, a shelf or a website for a friend. Count your time.

You now have a written process, a view of your limits and a decision. Together, that's what you'll take away from week 10.

## Best resource

**[In Defense of Not-Invented-Here Syndrome](https://www.joelonsoftware.com/2001/10/14/in-defense-of-not-invented-here-syndrome/) by Joel Spolsky** (free essay, October 2001)

"Not-invented-here syndrome" is the habit of refusing to use anything you didn't make yourself. Most people treat it as a mistake. This essay argues that it's the right instinct for one kind of work: if it's a core business function, do it yourself. It's a good push back against "always buy". The examples are more than twenty years old, so read it for the rule, and remember that it only covers half of the decision.
