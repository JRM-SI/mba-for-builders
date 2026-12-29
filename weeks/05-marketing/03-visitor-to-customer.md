# From visitor to customer

## Core idea

**Write down each step between arriving and paying, count how many people reach each one, and fix the step where the right people get stuck.**

Most visitors won't become customers. That's normal. What you want to know is where the people who should have bought gave up.

The set of steps is called a **funnel**, because fewer people make it to each stage. The share who move from one step to the next is called the **conversion rate**.

Counting shows you where people stop. It doesn't show you why. For that, watch someone go through it, or ask a person who left.

Don't assume the biggest drop is the one to fix. Most visitors to any site were only looking. A smaller drop later on can matter more, because those people already wanted what you offer.

## Builder analogy

This is like tracing a request through a system. You log each hop: received, validated, saved, response sent. When requests go missing, you find the last hop they reached and look there. You don't rewrite the whole service.

Your funnel is a trace for people. The last step they completed tells you where to look.

**Where this stops working:** a request that fails leaves an error message. A person who gives up leaves nothing. And unlike a request, a person might be right to stop, because your product isn't for them.

## Worked example

**Made-up example.** The people and numbers here are invented.

The design community now sends people to your site for the invoice reminder tool. Here's a typical month:

| Step | People | Share of the step before |
| --- | --- | --- |
| Visit the site | 500 | |
| Sign up for a free trial | 20 | 20 ÷ 500 = 4% |
| Send their first reminder | 8 | 8 ÷ 20 = 40% |
| Pay | 5 | 5 ÷ 8 = 62.5% |

**Step 1: where should you look?**

The biggest drop is at the top: 480 visitors leave without signing up. It's tempting to redesign the page. But many of them were curious, or don't have late invoices.

Now look at the 20 who signed up. They had a problem and gave you their email address. Yet 12 of them never sent a single reminder. Those are the right people, and they got stuck.

**Step 2: what would a fix be worth?**

You compare two improvements, leaving the other steps the same.

- **More sign-ups:** if 5% of visitors signed up instead of 4%, that's 500 × 0.05 = 25 sign-ups. Then 25 × 0.4 = 10 send a reminder, and 10 × 0.625 = **6.25 pay**.
- **More first reminders:** if 60% of sign-ups sent one instead of 40%, that's 20 × 0.6 = 12 people, and 12 × 0.625 = **7.5 pay**.

You can't have a quarter of a customer, but across a few months those fractions become real people. Neither improvement is guaranteed. The second is worth more, and it's a group you can talk to.

**Step 3: find out why**

You email the 12 people who stopped: "You signed up but didn't send a reminder. What got in the way?" Four reply. You also watch one new person sign up on a video call and say nothing while they do it.

You expected to hear that the import was confusing. Instead you hear the same thing three times: "None of my invoices were late that day, so there was nothing to do." They closed the tab and forgot about you.

**Step 4: choose one fix**

The problem isn't a bug. New people have no way to see the tool work on their first day. So you list ideas for the first five minutes:

- Let people send a test reminder to themselves.
- Ask which invoices are due soon, and set reminders ahead of time.
- Email them a week later.

You pick the first, because it's a day's work and shows off the thing that makes you different: the friendly wording. You'll find out whether it works in [Experiments](../09-data-and-decisions/02-experiments.md).

## Exercise

Map your path from visitor to customer. Allow about an hour.

1. **List your steps**, from arriving to paying. Four or five is enough. Include the moment people first get a real result.
2. **Add last month's number to each step.** If you don't track something, count by hand or mark a guess with a question mark.
3. **Work out the share** that moves from each step to the next.
4. **Circle one step** where people who clearly wanted your product gave up.
5. **Find out why.** Ask three people who stopped there, or watch one person go through it without helping them.
6. **Write a list of what got in the way**, and mark the one you'll fix first.

**No project yet?** Sign up for a tool you've never used and record yourself doing it. List each point where you hesitated, and the one that nearly made you quit.

With your message and your channel, this list is what you'll take away from week 5. You'll use it again in [Useful metrics](../09-data-and-decisions/01-useful-metrics.md).

## Best resource

**[How to convert more visitors into customers](https://www.ycombinator.com/library/KD-how-to-convert-more-visitors-into-customers) by Aaron Epstein and Pete Koomen, for Y Combinator** (free video with transcript, October 2023)

Two experienced founders open real startup websites and say out loud where they get confused. It's the nearest thing to watching a visitor think. Listen for the two questions they use: does the page convince me to sign up, and does the sign-up process talk me out of it? They only see the pages from the outside, so treat their fixes as ideas to test, not answers.
