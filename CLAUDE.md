# CLAUDE.md

Instructions for anyone, human or AI, writing in this repo.

## What this is

A free, open source, 12-week MBA written in Markdown. There is no app and nothing to build: the writing is the product. The one script, `scripts/check.py`, only looks for mistakes.

GitHub Pages turns the same Markdown files into a website, so people can find lessons through search. The files stay the only source. Never copy a lesson into a separate web page.

## Who it is for

Developers, founders and indie hackers. Assume they can build and ship software but have never studied business. They are short on time and want something they can use on their own project this week.

## Tone

- Plain and practical. Write as if explaining it to a smart friend.
- No jargon. If a business term is worth knowing, explain it in everyday words first, then name it.
  - No: "Optimise your contribution margin."
  - Yes: "Work out what you keep from each sale after the costs that sale creates. This is called contribution margin."
- Short sentences. Talk to the reader as "you".
- No hype, motivational filler or business-school padding.
- Software terms are fine when most developers would know them. Explain niche ones.

## Every module needs these five parts

Use these headings, in this order:

1. **Core idea**: one idea, stated in one or two sentences and then explained. If you need a second idea, write a second module.
2. **Builder analogy**: link the idea to something builders already know, such as technical debt, caching or version control. Say where the analogy stops working if it could mislead.
3. **Worked example**: a small, realistic case from start to finish. Show every step of any maths.
4. **Exercise**: exactly one. The reader applies the idea to their own project and ends up with something concrete, such as a number, a decision or a one-page note. Include a fallback for readers without a project.
5. **Best resource**: exactly one, with a sentence on why it is worth the time. Not a reading list.

### Template

```markdown
# Module title

## Core idea

## Builder analogy

## Worked example

## Exercise

## Best resource
```

## Never invent links or statistics

This rule has no exceptions.

- **Links:** only add a URL after opening it and confirming it is the right page. Never guess one or write it from memory.
- **If you can't open it:** give the title and author without a link, and add `TODO: verify link`. If you are not sure the resource exists, leave it out.
- **Statistics:** every real-world number needs a source you have checked, linked next to it. No source, no number. Make the point without it.
- **Made-up examples:** invented companies and numbers are fine in worked examples, but label them clearly: "Made-up example". Never present them as real.
- **Real companies, people and quotes:** the same rule applies. Check the source or leave it out.

`TODO: verify` notes are for drafts. Resolve them before a module counts as finished.

## Before you call a module finished

- [ ] All five parts are there, in order
- [ ] One core idea, one exercise, one resource
- [ ] Every business term is explained on first use
- [ ] The maths has been rechecked
- [ ] Every link has been opened and every statistic has a source
- [ ] Invented examples are labelled
- [ ] No `TODO: verify` notes remain

## Working in this repo

- Agree changes to the course outline or folder structure with the maintainer before making them.
- Use lowercase, hyphenated file and folder names, such as `unit-economics.md`.
- When you add, rename or remove a module or week, update its entry in `_data/pages.yml`. That file holds the title and description search engines show. The same rules apply there: plain words, and nothing the page doesn't deliver.
- When an exercise changes, update its section in `workbook.md`. If the sums change, update `assets/workbook.xlsx` too.
- Run `python3 scripts/check.py` before you open a pull request. It finds missing parts, broken links between files and missing search descriptions.
- Avoid renaming files once they're published. The file name is part of the page's web address, so a rename breaks links from other sites.
- Use relative links between files in the repo, and check that they work.
- Taxes, law and fundraising rules vary by country. Say which country an example assumes, and tell readers to check with a professional before acting.
