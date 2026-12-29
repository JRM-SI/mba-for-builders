# Plans and packages

## Core idea

**Offer more than one plan only when different customers get clearly different amounts of value.** Each plan should fit a kind of customer, not a pile of features.

With a single price, you lose at both ends. People who get a little value find it too expensive. People who get a lot would happily have paid more.

Plans fix that by letting people sort themselves. To make that work, find the one thing that goes up as customers get more value, such as clients, projects or messages sent. This is called a **value metric**. Use it as the main difference between plans.

How many plans do you need? Start with one or two. Add another only when you can name the people it's for. Every extra plan is one more thing to explain, build and support, and one more reason for a visitor to hesitate.

## Builder analogy

Server sizes work this way. You choose small, medium or large by how much memory and processing you need. You don't choose from forty tick boxes. The one thing that grows with your needs is also the thing that sets the price.

Now picture a config file with forty options and no defaults. It can do anything, and nobody wants to fill it in. Too many plans feel the same to a buyer.

**Where this stops working:** a developer picking a server often knows what it has to handle. Most customers don't know how much of your product they'll need. Name plans after the person or situation, so they can recognise themselves.

## Worked example

**Made-up example.** The people and numbers here are invented.

You've settled on $30 a month for the invoice reminder tool. Before you publish it, you check it against ten designers you've spoken to. You estimate what the tool is worth to each one, using the method from [Pricing on value](01-pricing-on-value.md).

| Group | Designers | Worth to each, a month |
| --- | --- | --- |
| A few clients (under 10) | 2 | $25 |
| Busy (10 to 20 clients) | 5 | $60 |
| Very busy (more than 20 clients) | 3 | $120 |

The value goes up with the number of clients. That's your value metric.

To keep the sums simple, assume people buy when the plan is worth more to them than it costs.

**Option 1: one plan at $30**

The two smaller designers don't buy. The other eight do.

8 × $30 = **$240 a month**

**Option 2: two plans**

- **Solo, $30:** up to 20 clients
- **Plus, $60:** more than 20 clients, and you import their client list for them

Five choose Solo and three choose Plus.

(5 × $30) + (3 × $60) = $150 + $180 = **$330 a month**

That's $90 more from the same ten people. The very busy designers are still far better off: each gets $120 of value for $60.

**Option 3: add a cheap third plan**

You could add Light at $15, for up to 10 clients. The two smaller designers would now buy: 2 × $15 = $30.

But two of the five busy designers have 10 clients exactly, so they'd fit in Light too. They'd move down from $30 to $15, and you'd lose 2 × $15 = $30.

$330 + $30 − $30 = **$330 a month**

You'd have two more customers to support and not a dollar more to show for it.

**What do you decide?**

You go with two plans. The names say who they're for, and one number tells people which to pick.

You also check what you've left out of Solo. The polite wording and the preview stay in both plans, because they're the reason people choose you. If you put your best feature only in the expensive plan, most visitors would never see what makes you different.

**How will you test it?**

Show the page to five designers and ask: "Which one is yours, and why?" If they answer quickly and pick the one you expected, the plans are clear. If they start comparing features line by line, they aren't.

## Exercise

Draft your plans on one page. Allow about 45 minutes.

1. **List five to ten people** you've spoken to, or could speak to, and guess what your product is worth to each.
2. **Look for groups.** If everyone gets about the same value, you need one plan. Skip to step 5.
3. **Find your value metric:** what goes up as the value goes up?
4. **Write one plan for each group**, with a name, a price and the limit that separates it from the next. Three plans at most.
5. **Work out what the list would bring in** with one plan, then with your new set. Check who might move down to a cheaper plan.
6. **Show the page to someone** who fits your group and ask, "Which one is yours, and why?"

**No project yet?** Find the pricing page of a tool you use. Name the value metric, say who each plan is for, and choose one plan you'd remove.

Keep this page. You'll use it in [Raising prices](03-raising-prices.md).

## Best resource

**[Pricing low-touch SaaS](https://stripe.com/guides/atlas/saas-pricing) by Patrick McKenzie, for Stripe Atlas** (free guide)

It reviews the real pricing pages of several small software companies and says what to change and why. "Low-touch SaaS" means online software people buy without talking to a salesperson. It's long, so start with the FormAPI case study, which cuts eight plans down to three. Then read "Don't sell unlimited anything". Some of the companies have changed since, and the advice leans towards charging businesses more, which won't suit every product.
