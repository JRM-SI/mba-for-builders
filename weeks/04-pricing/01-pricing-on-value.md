# Pricing on value

## Core idea

**Set your price by what the result is worth to the customer, not by what it cost you to make.**

It's tempting to add up your costs and put a bit on top. But customers never see your costs. They compare your price with what they get, and with what they could do instead.

So a price has two edges:

- **The lowest you can charge** is what it costs you to serve one more customer. Below that, every sale loses money.
- **The highest you can charge** is what the result is worth to the customer. If they have another good option, the limit is lower, because you also have to beat that.

Your price goes somewhere between the two. Leave the customer clearly better off, or they have no reason to switch. Setting a price this way is called **value-based pricing**.

You'll never know the exact worth. A rough number you can explain is still far better than copying a rival or picking what feels polite.

## Builder analogy

Think about choosing a timeout for a request. You don't pick it by how long the code took to write. You look at both sides: how long the work needs, and how long the person waiting will put up with. Any sensible value sits between the two.

Pricing is the same kind of choice. Your cost sets one edge, the customer's patience for paying sets the other, and you pick a point in the gap.

**Where this stops working:** you can measure response times. You can't measure worth directly. You have to build it up from what customers tell you, and two customers can give you very different answers.

## Worked example

**Made-up example.** The people, products and numbers here are invented.

Your invoice reminder tool costs $20 a month. You picked that number in an afternoon. Is it right?

**Step 1: what does the result save in time?**

You learned in [week 2](../02-customers/02-customer-interviews.md) that Priya spends 2 hours a month chasing invoices, and your tool cuts that to 1. Priya values their time at $40 an hour.

1 hour × $40 = **$40 a month**

**Step 2: what else is it worth?**

You ask Priya what happens when chasing feels too awkward. About once a year, Priya gives up on an invoice worth around $240. Your polite wording would have got that one sent.

$240 ÷ 12 = **$20 a month**

So the result is worth about $40 + $20 = **$60 a month** to Priya.

**Step 3: what's the lowest price that makes sense?**

Card fees and sending messages cost you about $5 a month for each customer. Charging less than $5 would lose money on every one.

**Step 4: what's the next best option worth?**

The rival app costs $15 and saves Priya the same hour. But its messages are blunt, so Priya wouldn't use it with the awkward clients. It doesn't rescue the $240 invoice.

| | Worth each month | Price | Priya keeps |
| --- | --- | --- | --- |
| Rival app | $40 | $15 | $25 |
| Your tool at $20 | $60 | $20 | $40 |
| Your tool at $30 | $60 | $30 | $30 |
| Your tool at $35 | $60 | $35 | $25 |
| Your tool at $45 | $60 | $45 | $15 |

At $35, Priya does equally well with either. Above that, the rival is the better deal. So your real range is $5 to $35, not $5 to $60.

**Step 5: pick a price and explain it**

You choose **$30**. Priya still keeps $30 a month, which is more than the rival leaves them. You can say why in one sentence: "It saves you an hour a month and rescues the invoice you'd have given up on."

**What could be wrong?**

The $20 a month from the rescued invoice is the shakiest number. If Priya only gives up on an invoice every two years, it's worth $240 ÷ 24 = $10 a month. The total falls to $50, and Priya would keep $20 at your new price. That's less than the $25 the rival leaves. So ask other designers about invoices they gave up on before you lean on that number.

Don't change anything for your existing customers yet. That's a separate job, covered in [Raising prices](03-raising-prices.md).

## Exercise

Work out a price you can explain. Allow about 45 minutes.

1. **Choose one real customer** or someone you interviewed in [week 2](../02-customers/README.md).
2. **List what the result is worth to them each month:** time saved, money earned, money not lost. Put a rough number on each.
3. **Write down what it costs you** to serve one more customer for a month.
4. **Do the same sum for their next best option.** Use your page from [Understanding competitors](../03-strategy/01-understanding-competitors.md).
5. **Pick a price** that leaves them better off with you than with that option.
6. **Fill in this sentence:** "It costs [price] because it [result], which is worth about [amount] to [customer]."

Mark every guess with a question mark, then circle the one that would change your price the most.

**No project yet?** Do this for a tool you pay for. Work out what it's worth to you and the most you'd pay before you switched.

Keep your price and your sentence. You'll build plans around them in [Plans and packages](02-plans-and-packages.md).

## Best resource

**[How repositioning a product allows you to 8x its price](https://longform.asmartbear.com/more-value-not-save-money/) by Jason Cohen** (free essay, June 2018)

It takes one invented product and prices it twice: once as a way to save money and once as a way to grow. The product doesn't change, but the price does. It takes about four minutes to read. The example is a large marketing team, so your numbers will be much smaller, and "8x" is what happens in that example, not a promise.
