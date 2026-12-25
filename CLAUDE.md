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

4. **Finish every note with a formatting pass using `AI-GUIDE.md`.** The site is rendered by a custom Markdown viewer, and `AI-GUIDE.md` is its reference. After the content of a new or edited note is written, and before calling the task done:
   - Read §4 (Markdown rules), §6 (custom tags), §7 (structuring pages) and §8 (tips) of `AI-GUIDE.md`. Don't write tags from memory: the viewer shows a malformed tag as plain text.
   - Format the note with the features that suit its content, for example `<steps>` for procedures, `<callout>` for warnings, `<chart>` for numeric data, and a flowchart or Mermaid diagram for processes. Use a feature only where it makes the content clearer than plain Markdown would; a note does not need to use many.
   - Check the result against the self-check list in §11 and fix anything that fails.
   - This pass changes presentation, not substance: keep the facts and reasoning intact, and keep rule 2's tone in any titles, labels and callouts you add.
