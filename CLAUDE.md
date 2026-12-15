# CLAUDE.md

This repo is a personal notes site. Notes are Markdown files in `mds/`, and `index.yaml` is the site's navigation.

## Rules

1. **Every new note goes into `index.yaml` in the same change.** When you add, rename or move a file under `mds/`, add or update its entry under the matching section of `index.yaml`. The path must match the filename exactly, including capital letters, because the published site is case-sensitive. A note missing from `index.yaml` does not appear on the site.

2. **Write titles and notes like a good textbook, not a pep talk.** The reader is an intelligent adult learning the topic.
   - Titles name the subject plainly: "How Income Tax Slabs Work", not "Taxes Made Super Easy!" or "Don't Worry, You've Got This".
   - Explain *why* things work, not only *what* to do, so the reader can reason about new cases on their own.
   - Leave out reassurance, praise, hype and filler ("Don't worry!", "It's easy!", "Great question", "Simply...", "Just..."). State the facts and the reasoning.
   - Define a technical term the first time you use it, then use it normally. Don't avoid real terminology or talk down to the reader.

3. **Work on one topic per session.** Each session covers a single topic, which matches one folder in `mds/` (for example `mds/guitar/` or `mds/diet/`). Once the topic is clear from the request, read, search and edit only inside that folder, plus that topic's entries in `index.yaml`. Don't open, reword or "fix" notes in other topic folders, even if you notice problems there; mention them at the end instead. If the topic is unclear, or a task seems to need another folder, ask before going outside the current one.
