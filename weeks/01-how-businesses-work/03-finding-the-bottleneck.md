# Finding the bottleneck

## Core idea

**At any moment, one step usually limits how much your whole business can do. Work on that step first, because improving the others changes little.**

A business is a chain of steps. People hear about you, try the product, get a result, pay and come back. You also have your own steps, such as setting customers up and answering questions.

The step that holds back the rest is the **bottleneck**. You may also see it called the **constraint**.

To find it, look for where things pile up: people waiting for a reply, a list of setups you haven't started, or work that always waits for you. If nothing is piling up and you could handle more, the limit is probably at the start: not enough people are arriving.

Once you fix a bottleneck, another step becomes the limit. That's normal. Look again and repeat.

## Builder analogy

Think of a build pipeline that runs its jobs side by side. Linting takes 1 minute, the build takes 3 and the tests take 20. The pipeline takes 20 minutes, because it has to wait for the tests.

Make linting twice as fast and you still wait 20 minutes. Cut the tests to 8 minutes and the whole pipeline takes 8. The tests are the bottleneck, so that's where your effort counts.

**Where this stops working:** your pipeline shows how long each job takes. A business rarely does. You may have to count things by hand, and the bottleneck may turn out to be your own time.

## Worked example

**Made-up example.** The product and numbers here are invented.

You're running the invoice reminder tool from [Creating value](01-creating-value.md). You haven't built the spreadsheet import yet, so you set up each new customer yourself. Each setup takes 3 hours, and you have 24 hours a month for it.

Here is last month:

| Step | Number | How you get it |
| --- | --- | --- |
| People who sign up | 40 | |
| People you can set up | 8 | 24 hours ÷ 3 hours |
| People who then pay | 6 | 3 in every 4 of those set up: 8 × 0.75 |

You want more paying customers. You have three ideas.

**Idea 1: get twice as many sign-ups**

Sign-ups go from 40 to 80. You can still only set up 8 people, so you still get 8 × 0.75 = **6 paying customers**. Now 72 people are waiting instead of 32.

**Idea 2: persuade more people to pay after setup**

Even if every single person paid, you'd get 8 × 1 = **8 paying customers**. That's 2 more, and it's the most this idea could ever do.

**Idea 3: let people set themselves up**

You build the spreadsheet import, so customers no longer wait for you. All 40 can get started. If 3 in every 4 still pay, that's 40 × 0.75 = **30 paying customers**.

Setup was the bottleneck. Fixing it takes you from 6 customers to 30, and the pile of waiting people was the clue.

**Then look again**

Nobody is waiting for setup now, so the limit has moved to sign-ups. Idea 1 was a waste of effort before. Now, 80 sign-ups would give you 80 × 0.75 = **60 paying customers**.

The idea didn't change. The bottleneck did.

## Exercise

Make a one-page picture of your business. Allow about 45 minutes.

1. **Write your business model at the top.** Use the sentence from [Business models](02-business-models.md).
2. **List the steps** from someone hearing about you to paying you and coming back. Aim for four to six. Include the work you do yourself.
3. **Add last month's number to each step.** Use real counts where you have them and mark guesses with a question mark. Zero is a useful answer.
4. **Circle the one step** that is holding back the rest. Look for a pile of waiting work, a step that depends on you, or a lack of people at the start.
5. **Finish these two sentences:** "This week I will work on that step by..." and "Until it's fixed, I will stop..."

**No project yet?** Map how you finish personal projects instead: idea, build, release, tell people. Count how many projects reached each step, then circle where they get stuck.

Keep this page. It's what you'll take away from week 1, and you'll use it again in [week 12](../12-funding-and-next-steps/README.md).

## Best resource

**[Theory of Constraints in Colour](https://hackernoon.com/theory-of-constraints-in-colour-187291015327) by Andrey Salomatin** (free article)

It starts from something you may already do: profile slow code, fix the worst part, then repeat. It applies that loop to a startup and a software team, and ends with a five-step routine for finding a bottleneck, fixing it and moving on to the next. It's part 4 of a series. The author suggests starting with part 1, but this part explains enough to read on its own. Two terms to know: "throughput" is how much gets finished in a given time, and "inventory" is work that's started but not finished.
