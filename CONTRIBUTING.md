# Contributing

Fixes, clearer explanations and new modules are all welcome.

## Before you start

Read [CLAUDE.md](CLAUDE.md). It covers the tone, the five parts every module needs, and the rule that matters most: never invent links or statistics.

## Fix something small

For typos, broken links or confusing sentences, open a pull request and say what was wrong.

## Write a module

1. Pick a module marked "not written yet" in the `weeks/` folder. If there are none, you can improve an existing module or suggest a new one, as described below.
2. Open an issue to say you're working on it, so two people don't write the same one.
3. Fill in the five parts. The headings are already there.
4. Work through the checklist in [CLAUDE.md](CLAUDE.md#before-you-call-a-module-finished).
5. Remove the status line and add any new business terms to the [glossary](glossary.md).
6. Add the module to `_data/pages.yml`, or check that its entry still fits. This sets the title and description search engines show.
7. Add a section for it to the [workbook](workbook.md), with a blank for each answer the exercise asks for.
8. Open a pull request.

## Automatic checks

Every pull request is checked for missing parts, broken links and missing search descriptions. To run the same check yourself, you need Python 3 and nothing else:

```sh
python3 scripts/check.py
```

It can't tell whether the writing is clear or a number is right, so the checklist still matters.

## Suggest a new module or a change to the outline

Open an issue first and explain what a builder would be able to do after reading it. Wait for a maintainer to agree before you write it. Then start from the [module template](templates/module.md) or the [week template](templates/week.md).
