# Repeatable processes

## Core idea

**Write down how you do a job the first few times it goes well, so it goes well every time and someone else could do it.**

When you do everything yourself, the steps live in your head. That works until you're tired, busy or away. Then a step gets missed, and a customer notices.

A **process** is the agreed way to do a job. A short written version is often called a **standard operating procedure**. It needs only:

- **When** it starts, and what you need first.
- **The steps**, in order.
- **How you know it's done right.**
- **What to do** when something unusual happens.

Don't write one for everything. Choose jobs that happen often, or that hurt when they go wrong. And don't automate too early. Do it by hand, write it down, improve it, then automate the parts that never change.

## Builder analogy

You've met the setup that "works on my machine". One person knows the secret steps, and nobody else can get it running. Then someone writes a proper readme, and a new person is up in ten minutes. Later, some of those steps become a script.

A process is a readme for a job. Writing it shows you the steps you didn't know you were doing.

**Where this stops working:** a script does exactly what it says. People skip steps that seem pointless, and they meet cases you never thought of. So explain why each odd step is there, and let people use their judgement.

## Worked example

**Made-up example.** The people and numbers here are invented.

The spreadsheet import works for tidy files. About 8 people a month send you a messy one, and you fix it by hand.

**Step 1: what does it cost now?**

- Each one takes 45 minutes: 8 × 45 minutes = 6 hours.
- About 2 of the 8 go wrong. Last month, a reminder went to the wrong client. Each mistake takes 2 hours to put right: 2 × 2 = 4 hours.

That's 6 + 4 = **10 hours a month**, plus two unhappy customers.

**Step 2: watch yourself do it**

You do the next one slowly and write down every step, including the ones you do without thinking. You notice two things. You usually check for duplicate email addresses, but not when you're in a hurry. And nobody ever confirms the result with the customer.

Both of last month's mistakes would have been caught by one of those.

**Step 3: write it on one page**

> **Import a messy client list**
>
> **Starts when:** someone emails a file the importer rejects.
> **You need:** the file, and their account name.
>
> 1. Save a copy of the original. Never edit it.
> 2. Put names, emails and due dates into the template.
> 3. Sort by email and look for duplicates. *Two clients with the same email is how reminders reach the wrong person.*
> 4. Check that dates are the right way round. *3/4 can mean 3 April or March 4.*
> 5. Import with sending turned **off**.
> 6. Email the customer three sample rows and ask, "Do these look right?"
> 7. When they say yes, turn sending on.
> 8. Delete the original file.
>
> **Done when:** the customer has confirmed and sending is on.
> **If something's odd:** ask the customer. Don't guess.

**Step 4: see if it helped**

The extra checks add 5 minutes, so each import takes 50 minutes. Mistakes drop to about one every two months.

| | Before | After |
| --- | --- | --- |
| Imports | 8 × 45 minutes = 6 hours | 8 × 50 minutes = 6 hours 40 minutes |
| Fixing mistakes | 2 × 2 hours = 4 hours | 0.5 × 2 hours = 1 hour |
| **Total a month** | **10 hours** | **7 hours 40 minutes** |

Each import got slower, and the whole job got 2 hours 20 minutes faster.

**Step 5: automate one part**

After a month, you look for steps that never change. Finding duplicate emails is always the same, so you write a small script for it. Checking with the customer needs a person, so it stays.

If you'd automated on day one, you'd have automated the version without the checks.

## Exercise

Document one process. Allow about an hour.

1. **List five jobs you do again and again.** Include the ones that make you nervous.
2. **Choose one** that happens often or hurts when it goes wrong.
3. **Do it once, slowly,** and write each step as you go.
4. **Fill in the template:** starts when, you need, steps, done when, if something's odd.
5. **Add a "why"** to any step a stranger might skip.
6. **Give it to someone else** and watch them follow it without your help. Fix the page wherever they get stuck.

**No project yet?** Write the process for something you do at home, such as setting up a new laptop, and ask a friend to follow it.

Keep the page somewhere you'll find it. It's the first thing you'll have from this week, and you'll hand it to someone in [Delegating](../11-people/02-delegating.md).

## Best resource

**[Delegate or die: the self-employed trap](https://sive.rs/delegate) by Derek Sivers** (free article with audio, January 2011)

A founder was working from 7am to 10pm, answering the same questions all day. They got out by doing one thing: each time a question came up, they explained the answer and the thinking behind it, and had someone write it in a manual. After about two months, the questions stopped. It's a short, true story about why writing things down matters. The author already had staff, but the method works just as well for notes to yourself.
