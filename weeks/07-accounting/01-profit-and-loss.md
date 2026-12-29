# Profit and loss

## Core idea

**A profit and loss report adds up what you earned over a period, takes away what it cost you to earn it, and shows what's left.**

It's often shortened to **P&L**, and also called an **income statement**. It always covers a stretch of time, such as a month or a year. It has a few lines:

- **Revenue:** what you earned from customers in that time.
- **Direct costs:** what it cost to serve those customers, such as card fees.
- **Gross profit:** revenue minus direct costs.
- **Running costs:** what you pay to keep going, however many customers you have.
- **Net profit:** what's left at the end. If it's below zero, it's a loss.

Here's the part that surprises people. Revenue isn't the same as money arriving. If someone pays for a year today, you've earned only this month's share. The rest is earned as you deliver it. Costs work the same way: a bill counts in the month it belongs to, even if you pay it later.

Counting this way is called **accrual accounting**. It shows whether the business works, without the noise of who paid when.

## Builder analogy

A P&L is like a diff between two dates. It doesn't show you everything in the repo. It shows what was added and what was taken away in that period, and the net change.

And like a diff, the range matters. One week can look terrible because of a single big change. A longer range shows the direction.

**Where this stops working:** a diff is exact. A P&L includes judgement calls, such as how many months to spread a laptop over. Two honest people can get slightly different profits from the same receipts.

## Worked example

**Made-up example.** The business and numbers here are invented. Tax rules vary by country, so all the figures are before tax.

It's the end of March. The invoice reminder tool has 40 customers. To keep the sums simple in this week and the next, treat them all as being on the $30 plan.

**What happened in March**

- 36 customers paid $30 for the month.
- 4 customers paid for a whole year up front: 12 × $30 = $360 each.
- Card fees and sending messages cost $5 for each customer.
- Hosting cost $60, software tools $40 and your accountant $100.
- You sponsored the design community's newsletter for $250. The bill came in March, and you'll pay it in April.
- You bought a laptop for $1,200 and expect to use it for two years.

**Step 1: revenue**

All 40 customers used the tool in March, so you earned one month from each:

40 × $30 = **$1,200**

The four who paid for a year count as $30 each, not $360.

**Step 2: direct costs and gross profit**

40 × $5 = $200

$1,200 − $200 = **$1,000 gross profit**

**Step 3: running costs**

The laptop will last 24 months, so March takes one month's share: $1,200 ÷ 24 = $50. Spreading the cost of something over its useful life is called **depreciation**.

The newsletter counts in March, because that's when it ran.

**Step 4: put it together**

| March | |
| --- | --- |
| **Revenue** | **$1,200** |
| Direct costs | −$200 |
| **Gross profit** | **$1,000** |
| Hosting | −$60 |
| Software tools | −$40 |
| Accountant | −$100 |
| Newsletter | −$250 |
| Laptop, one month's share | −$50 |
| **Net profit** | **$500** |

Running costs come to $60 + $40 + $100 + $250 + $50 = $500, and $1,000 − $500 = $500.

**Step 5: read it**

- The business made $500 in March, before tax.
- Out of every $1 earned, about 83 cents was left after direct costs: $1,000 ÷ $1,200 = 0.83. Serving customers is cheap.
- The newsletter is half of your running costs. It had better work.

**What's missing?** You. This example assumes you run the business as yourself, not as a company. In many countries, money you take out for yourself is then not counted as a cost. So $500 isn't spare money. It's all there is to pay you for the month's work.

## Exercise

Write a P&L for your project for last month. Allow about 45 minutes.

1. **Write your revenue:** what you earned from the work you did that month, not what landed in the bank.
2. **List your direct costs**, the ones that go up with each customer. Take them away to get gross profit.
3. **List your running costs.** Go through your bank and card statements so you don't miss any. Use one-twelfth of anything you pay yearly.
4. **Take them away** to get your net profit or loss.
5. **Write two sentences:** what surprised you, and which line you'd look at first.

If you have no revenue yet, do it anyway. A loss of $43 a month is worth knowing.

**No project yet?** Do it for one month of your own life. Use your pay as revenue and leave out direct costs.

This is a tool for understanding your business, not for filing taxes. Check with an accountant before you use it for that.

Keep your P&L. It's the first of the three reports you'll have by the end of the week.

## Best resource

**[What is a profit and loss statement? A quick guide for businesses](https://stripe.com/resources/more/what-is-a-profit-and-loss-statement) by Stripe** (free article, updated October 2025)

Read "What's included in a profit and loss statement?" for the full list of lines, including a few this module left out, such as interest. Then read the section on common mistakes and check your own report against it. It's written for companies of all sizes, so some lines won't apply to you. Skip the product section at the end.
