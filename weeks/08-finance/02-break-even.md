# Break-even

## Core idea

**Divide your monthly running costs by what each customer leaves you. That's how many customers you need before you stop losing money.**

This point is called **break-even**. Below it, you lose money each month. Above it, you make some.

You need to split your costs into two kinds:

- **Fixed costs** stay about the same however many customers you have: hosting, tools, your accountant.
- **Variable costs** go up with each customer: card fees, sending messages.

Each customer pays their own variable costs, and what's left goes towards the fixed ones. So:

**Break-even customers = fixed costs ÷ (price − variable cost)**

Work it out twice. First use only the bills. Then add what you need to pay yourself. The first tells you when the business stops costing you money. The second tells you when it can be your job.

## Builder analogy

Setting up automated tests has a cost before it saves you anything. Say it takes 10 hours to set up and saves you half an hour on every release. After 20 releases, you're even: 10 ÷ 0.5 = 20. After that, every release is a gain.

Break-even is the same sum. The fixed cost is the setup, and each customer is a release.

**Where this stops working:** the setup is done once. Fixed costs come back every month. If customers leave, you can drop back below break-even.

## Worked example

**Made-up example.** The business and numbers here are invented, and figures are before tax.

The invoice reminder tool has 40 customers. You want to know what it would take to do this for a living.

**Step 1: gather the numbers**

From your [March P&L](../07-accounting/01-profit-and-loss.md) and [Profit per customer](01-profit-per-customer.md):

- Fixed costs: $500 a month
- Each customer leaves you $30 − $5 = $25 a month

**Step 2: break-even on the bills**

$500 ÷ $25 = **20 customers**

You have 40, so you're past it. The other 20 bring in 20 × $25 = $500, which is the profit you saw in March.

**Step 3: break-even including you**

You'd need $2,000 a month to leave your job.

($500 + $2,000) ÷ $25 = $2,500 ÷ $25 = **100 customers**

**Step 4: what moves the number?**

| Change | Sum | Customers needed |
| --- | --- | --- |
| Nothing | $2,500 ÷ $25 | 100 |
| Back to the old $20 price | $2,500 ÷ ($20 − $5) = $2,500 ÷ $15 | 167 |
| Price goes up to $35 | $2,500 ÷ ($35 − $5) = $2,500 ÷ $30 | 84 |
| Cut $100 of fixed costs | $2,400 ÷ $25 | 96 |

You round up, because you can't have part of a customer.

Your price moves the answer far more than cutting costs does. Raising it from $20 to $30 in week 4 took 67 customers off the target.

**Step 5: can you get there?**

You win about 5 new customers a month and lose about 5% of the ones you have. At 40 customers, you lose 2, so you grow by 3.

But as you grow, 5% becomes a bigger number:

| Customers | Leave each month | Join each month | Change |
| --- | --- | --- | --- |
| 40 | 2 | 5 | +3 |
| 60 | 3 | 5 | +2 |
| 80 | 4 | 5 | +1 |
| 100 | 5 | 5 | 0 |

Growth slows down and stops at 100. You'd creep towards the number you need and never quite pass it.

That's the real finding. You don't have a costs problem. You need to win more people each month or lose fewer. If you won 10 a month instead of 5, growth wouldn't stop until 200, because 5% of 200 is 10.

**What do you decide?**

You're not ready to leave your job on these numbers. Your next goal is to find a way to win 10 customers a month without spending much more on each one. You'll come back to that in [week 12](../12-funding-and-next-steps/02-negotiation.md).

## Exercise

Work out your two break-even points. Allow about 30 minutes.

1. **Add up your fixed costs** for a month, using your P&L from [week 7](../07-accounting/README.md).
2. **Write what each customer leaves you** a month, from the last module.
3. **Divide the first by the second**, and round up. That's break-even on the bills.
4. **Add what you need to pay yourself**, then divide again. Remember that you may owe tax on it.
5. **Compare with what you have now.** At the rate you win and lose customers, will you get there? Try the table in step 5 with your own numbers.
6. **Finish this sentence:** "I need [number] customers to cover the bills and [number] to pay myself. The change that would help most is [change]."

**If you sell one-off products**, use sales a month in place of customers.

**No project yet?** Try it for a coffee stall. Guess the monthly rent and wages, the price of a cup and what a cup costs to make. How many cups a day is that?

Keep both numbers. They're the second thing you'll need for the end of the week.

## Best resource

**[How to calculate the break-even point and use it to guide business decisions](https://stripe.com/resources/more/how-to-calculate-the-break-even-point) by Stripe** (free article, updated August 2025)

It covers the same sum and then goes further: what to do if you sell several products, and how to set it up in a spreadsheet so you can try different prices. Read those two parts. It doesn't deal with customers who leave, so keep the table from this module beside it. Stripe sells payment and billing tools, but this article is mostly free of selling.
