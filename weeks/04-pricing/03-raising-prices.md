# Raising prices

## Core idea

**Raise your price when the product is worth more than you charge, and test the new price on new customers before you touch existing ones.**

Early prices are guesses, and builders often guess low. Signs that yours is too low include:

- Nobody ever hesitates at the price.
- The product does much more than it did when you set it.
- Customers tell you it's worth far more than they pay.

New customers have never seen the old price, so trying a higher one with them is low risk. If it goes badly, you change it back.

Existing customers are different. They agreed to something and planned around it. Tell them early, explain why, and give them a choice. You can also let them keep the old price, for a while or for good. This is called **grandfathering**.

Some people will leave. That's not always a failure. What matters is whether you're better off overall.

## Builder analogy

Treat a price change like a breaking change to an API. You put it in a new version, and new users start there. Existing users get a notice, a date and a way to move over. You don't change the old version under them on a Friday night.

The announcement does the same job as a changelog: what's changing, when, why, and what they need to do.

**Where this stops working:** an API version is a technical matter, and nobody takes it personally. A price rise can feel like a broken promise. How you say it counts as much as what you do. Rules on changing the price of a running subscription also vary by country, so check yours before you send anything.

## Worked example

**Made-up example.** The people and numbers here are invented.

You have 30 customers paying $20 a month for the invoice reminder tool. That's 30 × $20 = $600 a month. You've decided the right price is $30.

**Step 1: test it on new customers**

You compare the last 20 sign-ups at the old price with the next 20 at the new one.

| Price | Sign-ups | Became customers | Sum | Each month |
| --- | --- | --- | --- | --- |
| $20 | 20 | 6 | 6 × $20 | $120 |
| $30 | 20 | 5 | 5 × $30 | $150 |

One fewer person bought, but you bring in more. With numbers this small, one person either way could be luck. It's enough to say that $30 didn't scare everyone off, so you keep it for new customers.

**Step 2: work out how many existing customers you could lose**

To bring in the same $600 at $30, you need $600 ÷ $30 = 20 customers. You have 30, so you could lose 10 and still bring in as much as before.

That's your safety margin. If you think more than 10 would leave, don't do it.

**Step 3: write the message**

You give people two months' notice and a choice:

> Hi Priya,
>
> From 1 June, the reminder tool will cost $30 a month instead of $20.
>
> When you joined, you had to type in each client by hand. Since then I've added the spreadsheet import, a preview of every reminder and more ways to word them. The new price lets me keep improving it.
>
> You don't need to do anything. If you'd rather keep paying $20, reply before 1 June and I'll hold your price for another six months. If it's no longer worth it for you, you can cancel at any time and take your data with you.
>
> Thank you for being one of the first people to use this.

It says what, when and why. It doesn't apologise, and it doesn't hide the change in the last paragraph.

**Step 4: count what happens**

Three people cancel. Four ask to keep the old price for six months.

| | Sum | Each month |
| --- | --- | --- |
| Before | 30 × $20 | $600 |
| From June | (23 × $30) + (4 × $20) = $690 + $80 | $770 |
| After six months, if everyone stays | 27 × $30 | $810 |

You serve three fewer people and bring in $210 a month more than before: $810 − $600.

**Step 5: ask the three who left**

You send each of them one question: "What made you decide to stop?" Two had only one or two clients. They were never your group. The third had stopped using the tool months ago, and the email reminded them. That third answer is worth more attention than the price. It tells you some people pay without getting value, and you'd want to know that sooner.

## Exercise

Write a plan for your next price change. Allow about 45 minutes.

1. **Write your current price and your new one.** Use your answer from [Pricing on value](01-pricing-on-value.md).
2. **Plan a test on new customers.** Say how many sign-ups you'll wait for, and what result would make you go back.
3. **Work out your safety margin.** Divide what you bring in today by the new price. That's how many customers you need to stand still.
4. **Draft the message** to existing customers: what, when, why and their choices.
5. **Write down what would stop you**, such as "more than [number] people cancel in the first month".

**No customers yet?** Plan the test for your first price instead. Write the price you'll show the first ten people, and what you'd need to see before you raise or lower it.

**No project yet?** Find a price rise email you've received. Rewrite it so it covers what, when, why and your choices.

Together with your price and your plans, this is what you'll take away from week 4. You'll use all three in [week 12](../12-funding-and-next-steps/README.md).

## Best resource

**[Pricing review framework: How to review, adapt, and improve pricing strategies](https://stripe.com/resources/more/pricing-review-framework) by Stripe** (free article, updated October 2025)

Go to the section "How do you implement and communicate pricing changes?" and then the one on measuring what happened. They cover trying a change on new customers first, exempting existing ones and being open about the reasons. It's written for companies with several teams, so where it says "brief your teams", that may just be you. Stripe sells billing software, so skip the product section at the end.
