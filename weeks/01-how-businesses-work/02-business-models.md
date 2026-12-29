# Business models

## Core idea

**The same product can be a good or bad business depending on who pays you, for what and how often.** Those three choices are the heart of your **business model**: the way your business brings in money.

- **Who pays?** It isn't always the person using the product. A manager might pay for a tool their team uses.
- **For what?** This could be a copy of the product, access to it, each use of it, or a share of a sale you help make happen.
- **How often?** Once, every month, or each time something happens.

Money that comes in again and again from the same customers, such as monthly subscriptions, is called **recurring revenue**. It can build up over time, but only if customers keep needing what you sell.

So match how you charge to how people get value. If your product solves a problem once, a single payment often makes sense. If it helps every month, a monthly payment can work. If the benefit grows with use, charging by use may be fairer.

## Builder analogy

Choosing a business model is like choosing a database schema. You could build the same features on several different schemas. But the one you pick makes some things easy and others painful, and it gets harder to change once real data depends on it.

A business model works the same way. Charging once means you need new buyers every month. Charging monthly means you must keep people happy after they sign up. Changing later means moving real customers who agreed to something else.

**Where this stops working:** you can test a schema with fake data. You can't test a business model that way. You only find out whether it works when real people pay.

## Worked example

**Made-up example.** The product, customers and numbers here are invented.

You have the invoice reminder tool from [Creating value](01-creating-value.md). You're choosing between three models. To keep the sums simple, leave out your costs and assume nobody cancels at first.

| Model | Who pays | For what | How often | New customers each month |
| --- | --- | --- | --- | --- |
| A | Freelancers | A copy of the tool, $60 | Once | 10 |
| B | Freelancers | Access, $20 | Monthly | 10 |
| C | Accountants | Access for all their clients, $100 | Monthly | 1 |

**What comes in during month 12?**

- **A:** only that month's new buyers pay. 10 × $60 = **$600**
- **B:** everyone who has joined pays. 12 months × 10 = 120 customers. 120 × $20 = **$2,400**
- **C:** 12 months × 1 = 12 accountants. 12 × $100 = **$1,200**

Model B looks like the winner. But it starts slowly:

| | Month 1 | Month 2 | Month 3 | Month 4 | Month 5 | Total |
| --- | --- | --- | --- | --- | --- | --- |
| A | $600 | $600 | $600 | $600 | $600 | **$3,000** |
| B | $200 | $400 | $600 | $800 | $1,000 | **$3,000** |

It takes B five months just to catch up with A.

**Now test the big assumption**

What if each freelancer cancels after three months? Each one pays 3 × $20 = $60 in total, the same as a single payment in model A.

From month 3 onwards, you only ever have three months' worth of customers: 3 × 10 = 30. They bring in 30 × $20 = $600 a month, and it stops growing. The subscription's advantage has gone.

**What should you choose?**

It depends on two things you don't know yet:

- **Do freelancers have this problem every month?** If so, B could work. If they only need help now and then, A is more honest and gets you paid sooner.
- **Can you reach accountants?** C needs one new customer a month instead of ten. That's attractive if you know some, and hard if you don't.

The sums don't make the decision for you. They show you which question to answer first.

## Exercise

Choose a business model to test for your project. Allow about 30 minutes.

1. **Fill in this sentence:** "[Who] pays [how much] for [what], [how often], because [the value they get]."
2. **Write a second version** that changes who pays, what they pay for or how often.
3. **Estimate month 12 for each.** Guess how many customers you could win each month, then work out what comes in during month 12. For repeat payments, also guess how many months people will stay.
4. **Pick one** and write down the guess that would sink it if you're wrong.

Use your value note from [Creating value](01-creating-value.md) to fill in the "because" part.

**No project yet?** Do this for a product you pay for. Write its current model, invent a second one and decide which you'd choose if you owned it.

Keep your sentence and your riskiest guess. You'll need them in the next module, [Finding the bottleneck](03-finding-the-bottleneck.md).

## Best resource

**[The SaaS business model](https://stripe.com/guides/atlas/business-of-saas) by Patrick McKenzie, for Stripe Atlas** (free guide)

It explains how subscription software makes money, from someone who has built and sold it. Read "The fundamental equation of SaaS" and "Implications of the SaaS business model" first. They show why growth stops when customers keep leaving, as in the example above. SaaS means software people pay to access online, usually by subscription. Stripe sells payment tools for these businesses, so expect a view that favours subscriptions.
