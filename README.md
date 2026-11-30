# The Monday Morning Commit Message

[![The Monday Morning Commit Message](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/tranquilnaturevista-code/monday-morning-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/tranquilnaturevista-code/monday-morning-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for the [make.fun bounty "The Monday Morning Commit Message"](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) ($2 pool, winner takes all, free to enter; deadline 1 Dec 2026 17:15 WIB).

## What it does

`main.py` writes one original one-sentence git commit message to `/output/entry.txt`:

> fix: Monday's outage was Friday's deploy, which passed every test because the tests were testing last week's build

## Why this line

The joke is a sharp reversal that lands on the last words: the deploy
"passed every test" — the one reassurance every engineer leans on —
because the tests were never testing the new code at all. It reads
exactly like a real `fix:` commit, names a concrete, plausible cause
(a stale test target after a Friday deploy), says Monday in the first
words, and stays readable in one glance.

The angle deliberately avoids the oldest excuses in the book — "worked
on my machine", a forgotten semicolon, an expired certificate, the
intern, DNS — and instead turns the safety net itself (the test suite)
into the culprit, which is the kind of thing an engineer would actually
type at 9am on a Monday after a weekend of false confidence.
