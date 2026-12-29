# Balance sheet

## Core idea

**A balance sheet lists what your business owns and what it owes on one day. The difference is what's really yours.**

It has three parts:

- **Assets:** what the business owns, such as cash, equipment and money customers owe you.
- **Liabilities:** what it owes, such as unpaid bills, loans and work customers have already paid for.
- **Equity:** what's left when you take one from the other. It's the owner's share.

It always works out like this:

**Assets = liabilities + equity**

That's where the name comes from: the two sides balance.

A P&L covers a stretch of time. A balance sheet is a single moment, usually the last day of a month or year. You need both. A business can make a profit every month and still owe more than it can pay.

The line builders often miss is money paid in advance. If a customer pays for a year, you have the cash, but you owe them a year of service. That counts as a liability. It's called **deferred revenue**.

## Builder analogy

If a P&L is a diff, a balance sheet is a snapshot: the full state of the system at one commit. Take two snapshots, and the diffs between them should explain every change.

Accountants use this as a check. If the snapshot doesn't match the history, something was missed.

**Where this stops working:** a snapshot of code is complete. A balance sheet leaves out some of the most valuable things you have, such as your reputation or what you know about your customers. Nobody can put a reliable number on those.

## Worked example

**Made-up example.** The business and numbers here are invented, and figures are before tax.

It's 31 March, and you've just finished the P&L in [the last module](01-profit-and-loss.md). On 1 March, the business had $3,000 in the bank, owed nothing and owned nothing else. All $3,000 was yours.

**Step 1: what do you own?**

**Cash.** Start with $3,000 and follow the money through March:

| | Sum | Cash |
| --- | --- | --- |
| Start of March | | $3,000 |
| 36 monthly customers | 36 × $30 | +$1,080 |
| 4 yearly customers | 4 × $360 | +$1,440 |
| Direct costs | 40 × $5 | −$200 |
| Hosting, tools, accountant | $60 + $40 + $100 | −$200 |
| Laptop | | −$1,200 |
| **End of March** | | **$3,920** |

The newsletter isn't there, because you haven't paid it yet.

**The laptop.** You've used up one month of it: $1,200 − $50 = **$1,150**.

**Step 2: what do you owe?**

**The newsletter bill:** **$250**, due in April.

**Service you've been paid for but haven't delivered.** Four customers paid $360 each. You've delivered one month, worth $30, so you still owe each of them $360 − $30 = $330.

4 × $330 = **$1,320**

**Step 3: put it together**

| 31 March | |
| --- | --- |
| Cash | $3,920 |
| Laptop | $1,150 |
| **Total owned** | **$5,070** |
| Newsletter bill | $250 |
| Service owed to yearly customers | $1,320 |
| **Total owed** | **$1,570** |
| **Yours** ($5,070 − $1,570) | **$3,500** |

**Step 4: check it against the P&L**

You started March with $3,000 that was yours. The P&L says you made $500. $3,000 + $500 = **$3,500**. It matches, so nothing has been missed.

**Step 5: read it**

The bank says $3,920, and it's tempting to feel rich. But $1,570 of what you have is spoken for. If you closed tomorrow, you'd owe refunds and a bill before any of it was yours.

A useful question to ask each month is: "Could I pay everything I owe soon out of cash?" Here, $3,920 easily covers $1,570. If those two numbers were the other way round, you'd need a plan that week.

## Exercise

Write a balance sheet for your project as of today. Allow about 30 minutes.

1. **List what the business owns:** cash, money customers owe you, and equipment at roughly what's left of its value.
2. **List what it owes:** unpaid bills, card balances, loans, tax you've collected or expect to pay, and anything customers have paid for that you haven't delivered.
3. **Take one from the other.** That's your equity.
4. **Compare cash with what you owe in the next three months.** Is there enough?
5. **Write one sentence:** "If I stopped today, I would have [amount] left, and the first thing I'd have to pay is [bill]."

If your business money is mixed up with your own, do your best, and write "open a separate account" at the top of the page. It makes every report easier.

**No project yet?** Do it for yourself. List what you own and owe, and work out the difference.

This is a rough picture for your own use. Ask an accountant before you rely on it for tax, a loan or a sale.

Keep it with your P&L. You'll add the third report in [Cash flow](03-cash-flow.md).

## Best resource

**[Beginners' Guide to Financial Statements](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements) by the US Securities and Exchange Commission** (free guide, last reviewed February 2017)

The agency that oversees US public companies wrote this for people with no accounting background. Read "Balance Sheets" first, then "Bringing It All Together", which shows how the reports connect. It's written for people investing in large companies, so it talks about shareholders where you'd say "me". You can skip the parts on earnings per share.
