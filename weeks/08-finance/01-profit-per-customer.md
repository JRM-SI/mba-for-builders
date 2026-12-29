# Profit per customer

## Core idea

**Before you try to grow, check that each customer brings in more than they cost to win and to serve.** If they don't, more customers means bigger losses.

You need four numbers for a typical customer:

1. **What they pay** each month.
2. **What it costs to serve them** each month. Take this from what they pay, and you have your **contribution margin**: what each customer adds towards everything else.
3. **How long they stay.**
4. **What it cost to win them**, called the **customer acquisition cost**.

Multiply the monthly margin by how long they stay, and you get roughly what a customer is worth to you over time. That's their **lifetime value**.

The most useful question for a small business is simpler: how many months until a new customer has paid back what they cost to win? This is the **payback period**. Until then, you're out of pocket. Together, these numbers are often called **unit economics**.

## Builder analogy

Before you scale a service, you check what one request costs. If each request leaks a little memory, running ten times as many doesn't fix it. You just crash ten times sooner. So you fix the leak, then scale.

A customer you lose money on is a leak. Growth makes it worse.

**Where this stops working:** every request costs about the same. Customers don't. Some need help every week and some never write in. An average can hide a group you should stop chasing.

## Worked example

**Made-up example.** The business and numbers here are invented.

The invoice reminder tool has 40 customers on the $30 plan. You want to spend more on finding customers. Should you?

**Step 1: what does each customer leave you each month?**

$30 − $5 for card fees and sending messages = **$25**

**Step 2: how long do they stay?**

About 2 of your 40 customers cancel each month. 2 ÷ 40 = 5%. The share who leave each month is called the **churn rate**.

If 5% leave each month, a customer stays for about 1 ÷ 0.05 = **20 months** on average.

That's a rough guide. Your business is young, so nobody can be sure yet.

**Step 3: what's a customer worth over that time?**

$25 × 20 = **$500**

**Step 4: what does it cost to win one?**

You compare the two channels from [week 5](../05-marketing/02-choosing-a-channel.md), counting only the money you spend:

| Channel | Spent | New customers | Cost for each | Payback |
| --- | --- | --- | --- | --- |
| Newsletter | $250 | 5 | $50 | $50 ÷ $25 = **2 months** |
| Search adverts | $200 | 1 | $200 | $200 ÷ $25 = **8 months** |

Both cost less than the $500 a customer is worth. So both make money in the end. But the newsletter gives you your money back in two months, so you can spend it again. With adverts, your money is stuck for eight, and you're trusting your guess that people stay that long.

**Step 5: count your own time**

Each customer needs about 15 minutes of support a month. At $40 an hour, that's $10 of your time.

$25 − $10 = **$15 a month**

| Channel | Payback without your time | Payback with your time |
| --- | --- | --- |
| Newsletter | 2 months | $50 ÷ $15 = 3.3 months |
| Search adverts | 8 months | $200 ÷ $15 = 13.3 months |

Now the adverts look poor. If you ever pay someone else to do support, this second column becomes the real one.

**Step 6: test the shakiest number**

What if customers stay for 10 months, not 20? Then each is worth $25 × 10 = $250. The newsletter, at $50, is still a good deal. The adverts, at $200, leave you only $50, and nothing at all once you count your time: $15 × 10 = $150, which is less than $200.

**What do you decide?**

You keep the newsletter and leave the adverts off. You also spot where the biggest gain is. If you could cut the number who cancel each month from 2 to 1, customers would stay about 1 ÷ 0.025 = 40 months, and each would be worth twice as much.

## Exercise

Work out what one customer is worth to you. Allow about 45 minutes.

1. **Write what a typical customer pays** each month, or for each purchase.
2. **Take away what it costs to serve them.** Use the direct costs from your [P&L](../07-accounting/01-profit-and-loss.md), divided by your number of customers.
3. **Estimate how long they stay.** Divide 1 by the share who leave each month. If nobody has left yet, use 12 months and mark it as a guess.
4. **Work out what it costs to win one.** Divide what you spent on finding customers by the number you won.
5. **Work out the payback in months.** Then do it again with your own time included.
6. **Finish this sentence:** "Each customer leaves me [amount] a month and pays back in [number] months, so I should [spend more, spend less or fix something first]."

**If you sell one-off purchases**, skip step 3 and count how many times a typical customer buys.

**No project yet?** Use a small business you know, such as a café or a gym. Guess the four numbers for one regular customer.

Keep the amount each customer leaves you. It's the first of your three numbers for this week, and you need it for [Break-even](02-break-even.md).

## Best resource

**[Why I don't like the LTV metric (LifeTime Value)](https://longform.asmartbear.com/ltv/) by Jason Cohen** (free essay, October 2013)

It argues against one of the numbers in this module, which is why it's worth reading. Lifetime value multiplies several guesses together, so it looks more certain than it is. The author suggests relying on the payback period instead, and gives rough guides for what's good and bad. The essay is full of abbreviations: CAC is the cost of winning a customer, MRR is monthly recurring revenue and GPM is the share of revenue left after the cost of serving customers.
