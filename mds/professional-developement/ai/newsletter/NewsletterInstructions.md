---
icon: clipboard-list
---

# Monthly AI Tooling Newsletter: Instructions for Agents

This file tells an agent how to produce the monthly newsletter when asked ("create the monthly newsletter", "make the newsletter for November", and similar). Follow it step by step. The goal is a single Markdown issue that collects every post from the tracked sources in one calendar month that is useful to a working engineer in the areas below, with each post distilled into a summary readable in about two minutes and a link to the original.

The reasoning behind the choice of sources is in [Following Practical AI Tooling for Developers](../FollowingAITooling.md). Read it once before the first run.

## 1. Scope

### Which month

- If the request names a month, use it.
- If it does not, use the most recent **completed** calendar month (a request made on 17 December covers November). State the month you chose in your first message so the user can correct it before you do the work.
- A post belongs to the month of its publication date as shown on the post itself, not the date an aggregator picked it up.

### What counts as relevant

Include a post if it gives a reader something concrete to understand, adopt or decide in at least one of these categories:

| Category | Includes |
|---|---|
| **Developer tooling** | AI coding assistants and agents (features, workflows, configuration), editor and CLI integrations, code review, testing and debugging with AI, prompting techniques for code, context and instruction files |
| **Backend, microservices and APIs** | Building services that call models (API design, streaming, structured output, tool calling, caching, rate limits, cost control), service architecture for AI features, retrieval and data pipelines, API design and development practices aided by AI |
| **DevOps and forward deployment** | Deploying, running and observing AI systems in production: inference serving, self-hosting open-weight models, CI/CD with agents, security and sandboxing, monitoring, evals in production. *Forward deployment* means taking an AI system into a specific customer's or team's environment and making it work there (integration, data access, reliability, handover), so include field reports of that kind |
| **Agentic workflows** | Designing and building agents and multi-step workflows: orchestration, tool and MCP server design, sub-agents, memory and state, human-in-the-loop review, failure handling, evaluation of agents |

Exclude, even when the source is on the list:

- Speculation about AGI, AI risk debates and research theory with no practical takeaway for an engineer.
- Press-style announcements (model launches, funding, partnerships, pricing tiers) unless the post includes hands-on testing or a concrete change to how a developer would work. A model launch post that measures the model on real coding tasks is in; a launch summary is out.
- Benchmark tables with no discussion of practical use.
- Link-only or one-line posts with nothing to summarise. If such a post points to a substantial article that is in scope, summarise that article instead and credit both.
- Posts primarily about non-engineering uses (art, writing, consumer apps).

When unsure, apply this test: *would a backend or platform engineer change something about their work, or understand a tool well enough to evaluate it, after reading this?* If yes, include it.

## 2. Sources

Check every source below for the chosen month. Feed URLs are given where known; if a feed fails or has moved, find the current feed or archive page from the site's home page, use it, and **update this table** in the same change so the next run works.

### Practitioner blogs

| Source | Home page | Feed |
|---|---|---|
| Simon Willison | https://simonwillison.net | https://simonwillison.net/atom/everything/ |
| Hamel Husain | https://hamel.dev | https://hamel.dev/index.xml |
| Eugene Yan | https://eugeneyan.com | https://eugeneyan.com/rss/ |
| Chip Huyen | https://huyenchip.com | https://huyenchip.com/feed.xml |
| Armin Ronacher | https://lucumr.pocoo.org | https://lucumr.pocoo.org/feed.atom |
| Mitchell Hashimoto | https://mitchellh.com | https://mitchellh.com/feed.xml |
| Thorsten Ball | https://registerspill.thorstenball.com | https://registerspill.thorstenball.com/feed |
| Harper Reed | https://harper.blog | https://harper.blog/index.xml |
| Geoffrey Litt | https://www.geoffreylitt.com | https://www.geoffreylitt.com/feed.xml |

Simon Willison posts many short items a month. Read his monthly archive (`https://simonwillison.net/<year>/<Mon>/`) rather than relying on the feed, which only holds recent entries. The archive is paginated (`?page=2` and onward).

### Newsletters

| Source | Home page | Feed |
|---|---|---|
| Latent Space | https://www.latent.space | https://www.latent.space/feed |
| AINews (smol.ai) | https://www.latent.space/news/ | Use the archive on the home page; older issues are at `?page=2` and onward |
| The Pragmatic Engineer | https://newsletter.pragmaticengineer.com | https://newsletter.pragmaticengineer.com/feed |

The Latent Space feed holds only recent items. For a past month, read the archives at https://www.latent.space/articles/, https://www.latent.space/podcasts/ and https://www.latent.space/news/.

AINews is a daily digest. Use it to *discover* items, then summarise the original post it links to, not the digest.

### Aggregators

| Source | How to query for the month |
|---|---|
| Hacker News | Search via https://hn.algolia.com with date range set to the month, sorted by popularity, for terms such as `LLM`, `agent`, `Claude Code`, `MCP`, `Cursor`, `coding assistant`, `inference`. Take stories above roughly 150 points, and all "Show HN" posts above roughly 75 points that are in scope |
| Lobsters | https://lobste.rs/t/ai and https://lobste.rs/t/vibecoding, paging back to the month |
| r/LocalLLaMA | https://www.reddit.com/r/LocalLLaMA/top/?t=month if run within the month after; otherwise search by date. Take substantial posts and linked articles, not questions or memes |

For aggregator finds, the newsletter entry links to the **original article**, with the discussion thread as a secondary link when the comments add something (corrections, counterarguments, experience reports).

### Tool changelogs and releases

Summarise notable changes released during the month, grouped into one entry per tool. Skip pure bug-fix releases.

| Tool | Where |
|---|---|
| Claude Code | https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md |
| Cursor | https://cursor.com/changelog |
| Aider | https://aider.chat/HISTORY.html |
| OpenAI Codex CLI | https://github.com/openai/codex/releases |
| GitHub Copilot | https://github.blog/changelog/ (filter to Copilot) |
| Model Context Protocol | https://github.com/modelcontextprotocol/modelcontextprotocol (spec releases) and https://modelcontextprotocol.io |

### Talks

| Source | Where |
|---|---|
| AI Engineer | https://www.youtube.com/@aiDotEngineer: talks uploaded during the month. Written versions of the talks are at https://ai.engineer/talks. Summarise from the transcript or write-up; include only talks in scope |

If the user adds or removes a source, edit these tables, and the companion note [Following Practical AI Tooling for Developers](../FollowingAITooling.md) where the change affects it.

## 3. Procedure

1. **Confirm the month** as described in section 1.
2. **Collect candidates.** For each source, list every post dated within the month: title, author, source, date, URL. Do this for all sources before judging relevance, so nothing is dropped through early fatigue. Large source sets can be split across parallel sub-agents, one per source group, each returning its candidate list.
3. **Screen for relevance** using section 1. Record a one-word reason for each exclusion (e.g. "announcement", "theory", "off-topic") in your working notes, not in the newsletter.
4. **Merge duplicates.** When several sources cover the same tool or event, make one entry. Use the most detailed first-hand post as the primary link and list the others as further reading.
5. **Read each included post in full** before writing about it. Never summarise from a title, a digest blurb or a social post. If a post is paywalled or unreachable, summarise only what is accessible and mark the entry *(partial: paywalled)* or drop it if too little is accessible.
6. **Write the summaries** using the template in section 4.
7. **Check every link** resolves to the intended post.
8. **Save and register the issue** as described in section 5.
9. **Report back** with the file path, the number of posts included per category, the number screened out, and any sources that failed or whose URLs you updated.

## 4. Writing the issue

### Style

Follow the repository's style rule: write like a good textbook, not a pep talk. State what the post says and why it matters; leave out hype, praise and filler ("game-changer", "must-read", "exciting"). Define a technical term the first time it appears in the issue. Report the author's claims as theirs ("Willison found that...") and include the limitations or caveats the post gives.

### Length

Each entry is a **two-minute read: about 250–400 words**. A short source post may need fewer; do not pad. A long post must be distilled to its core argument, the mechanism or technique, and the practical takeaway.

### Structure of the issue

```markdown
---
icon: newspaper
---

# AI Tooling for Engineers: <Month YYYY>

<One paragraph: the period covered, number of entries, and the two or three
themes that recurred across sources this month.>

## Contents

- Developer tooling
  - [<Entry title>](#anchor)
- Backend, microservices and APIs
  - ...
- DevOps and forward deployment
  - ...
- Agentic workflows
  - ...
- Tool releases

## Developer tooling

### <Descriptive entry title>

*<Author>, <Source>, <DD Mon YYYY>*

<Context: what problem or question the post addresses.>

<Substance: the technique, finding or argument, and *why* it works or what
causes the result. Include specifics: commands, configuration, numbers,
architectures.>

<Takeaway: what an engineer could do or evaluate differently, and under what
conditions it applies. Include limitations the author notes.>

**Read the full post:** [<Post title>](<url>)  
**Also:** [<Discussion or related post>](<url>)   (optional)

## Backend, microservices and APIs
...

## Tool releases

### <Tool name>

<Bullet list of notable changes in the month, each with one sentence on what
it enables.> **Changelog:** [link](<url>)
```

Rules for the structure:

- Place each entry under the single category it serves best; do not repeat entries across categories.
- Within a category, order entries by usefulness to the reader, not by date.
- Entry titles describe the content ("Running Sub-agents in Parallel for Large Refactors"), not the original headline when that headline is vague or clickbait.
- Omit a category heading if it has no entries that month.

## 5. Saving the issue

- Save as `mds/professional-developement/ai/newsletter/<YYYY>-<MM>.md` (e.g. `2026-11.md`). Note the folder spelling `developement`; the site is case- and spelling-sensitive.
- In the same change, add the issue to `index.yaml` under `Professional Development → AI → Newsletter`, newest first, with the label `<Month YYYY>`:

```yaml
  Professional Development:
    AI:
      Following AI Tooling: mds/professional-developement/ai/FollowingAITooling.md
      Newsletter:
        Instructions: mds/professional-developement/ai/newsletter/NewsletterInstructions.md
        November 2026: mds/professional-developement/ai/newsletter/2026-11.md
```

- If an issue for that month already exists, ask the user whether to replace it or add to it before writing.
- Do not commit unless the user asks.
