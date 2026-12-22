---
icon: rss
---

# Following Practical AI Tooling for Developers

This note covers where concrete, usable AI tools and techniques for software work first become visible, how to filter that stream, and how to turn awareness into working skill. It deliberately excludes research theory and corporate announcements; the focus is the layer of tools, workflows and patterns an engineer can adopt this week.

## Why mainstream sources lag

A new developer tool typically moves through a predictable sequence:

<steps>
<step title="Release">
The author pushes a repository, posts a changelog entry, or writes a short announcement on their own blog or social account.
</step>
<step title="Practitioner trial">
Engineers who try things early write about what worked, what broke and how they used it on real tasks.
</step>
<step title="Aggregation">
Link sites, forums and curated newsletters pick up the practitioner write-ups.
</step>
<step title="Mainstream coverage">
Tech press, general newsletters and conference keynotes mention it, usually weeks or months later and with less detail.
</step>
</steps>

Most people who feel "behind" are reading at stage 4. The useful position is stages 2–3: early enough to matter, but after someone has done the first round of filtering. Stage 1 on its own is too noisy, because most releases are demos that never become usable.

A second reason mainstream coverage is poor for this purpose: press is driven by companies and funding, while practical value is driven by workflow fit. A small open-source command-line tool can change how you work more than a heavily covered product launch.

## Source types, and what each is good for

### 1. Practitioner blogs

These are individual engineers who use AI tools daily on real work and write down specifics: prompts, configurations, failure cases, costs. They are the highest-signal source because the author has tested the claim.

- **Simon Willison** (simonwillison.net). The single most useful source in this category. He posts near-daily on new models, tools and techniques, almost always with a hands-on test, and maintains a newsletter version of the blog. His tag pages (e.g. "llm", "ai-assisted-programming", "prompt-injection") work as running indexes of a topic.
- **Hamel Husain** and **Eugene Yan**. Evaluation and applied LLM engineering. An *eval* (evaluation) is a repeatable test that measures whether an AI system's output is good enough for a task; this is the skill that separates working AI features from demos.
- **Chip Huyen**. Systems-level view of building AI applications.
- **Armin Ronacher**, **Mitchell Hashimoto**, **Thorsten Ball**, **Harper Reed**, **Geoffrey Litt**. Experienced engineers who write in detail about how they actually use coding agents in their own work, including where they stopped using them.

Why this works: these writers have reputations tied to accuracy, so they tend to report limitations as well as wins. Their posts also link to the tools and people they found useful, which lets you expand your list from a trusted seed.

### 2. Link aggregators and forums

- **Hacker News** (news.ycombinator.com). "Show HN" posts are where many developer tools first appear, and the comment threads often contain the best critique available anywhere. To avoid reading the whole front page, use filtered feeds from hnrss.org, for example new posts matching "LLM" or "agent" above a minimum score.
- **Lobsters** (lobste.rs), "ai" and "vibecoding" tags. Smaller, more technical, less hype than Hacker News.
- **r/LocalLLaMA**. Despite the name, the main venue for open-weight models (models whose trained parameters are published so you can run them yourself) and the tooling around running them locally: inference servers, quantization, coding assistants that work offline. Developments here often precede commercial equivalents.
- **Tool-specific subreddits and forums** (e.g. r/ClaudeAI, r/ChatGPTCoding, r/cursor). Useful for workflow tips and for learning a tool's failure modes from people hitting them.

Why this works: aggregators apply crowd filtering. A score threshold removes most noise, and comments surface counterarguments the author did not mention.

### 3. Curated newsletters

Newsletters are aggregation done by one editor. Pick two or three; more than that duplicates content.

- **Simon Willison's newsletter**. The blog, delivered weekly.
- **AINews** (by smol.ai, associated with Latent Space). A daily automated-plus-edited digest of discussions across Discord servers, Reddit and X. Long, but skimmable by headline, and it catches things before they reach blogs.
- **Latent Space** (swyx and Alessio). Newsletter and podcast aimed at "AI engineers", i.e. software engineers who build with models rather than train them. Interviews are often with the people building the tools.
- **The Pragmatic Engineer** (Gergely Orosz). Not AI-specific, but reports on how real engineering organisations adopt AI tools, with survey data. Good for calibrating what is actually in use versus what is merely discussed.

### 4. GitHub directly

- **GitHub Trending**, filtered by language and set to "this week". Shows repositories gaining stars quickly. Star counts are a weak signal by themselves, but sustained trending over several weeks usually means real use.
- **Release watching.** On the repository page of each tool you use, choose *Watch → Custom → Releases*. You then receive notifications only for new versions, not for every issue.
- **"Awesome" lists** (e.g. awesome-mcp-servers). Community-maintained catalogues. MCP (Model Context Protocol) is an open standard for connecting AI assistants to external tools and data sources; its server ecosystem is a good example of a fast-moving area best tracked through such lists and registries.

### 5. Changelogs of the tools you already use

This is the most underrated source. Coding assistants and agent tools (Claude Code, Cursor, Aider, Copilot, Codex CLI and others) ship features weekly, and most users never learn about them. Features such as custom commands, hooks, sub-agents, project instruction files and headless/scripted modes often matter more than switching to a new tool.

Why this works: the learning cost is low because you already have the tool installed and understand its model, and the payoff is immediate on work you are already doing.

### 6. Talks and conferences

- **AI Engineer** conferences (AI Engineer Summit, World's Fair). Talks are published free on YouTube and are given mostly by people building tools and products rather than researchers. Watching a selection after each event is an efficient way to catch up on a quarter of developments.
- **Local meetups**, particularly **AI Tinkerers**, which runs demo-focused chapters in many cities (including several in India). The format is short live demos of things people built, which exposes you to tools and techniques before anyone writes them up, and gives you people to ask.

### 7. Social media, used narrowly

X and Bluesky are where many tool authors announce releases first. The problem is the ranking algorithm, which favours engagement over usefulness. The mitigation is to build a **list** of tool builders and practitioners (not commentators or "AI influencers") and read the list chronologically rather than the home feed. Seed the list from the people the practitioner blogs above link to.

## Filtering: the real constraint

Access is not the bottleneck; volume is. Several habits keep it manageable:

- **Use an RSS reader** (e.g. Feedly, Inoreader, NetNewsWire, Miniflux). RSS is a format that lets a reader app pull new posts from many sites into one chronological list. Almost every blog above has a feed, hnrss.org produces feeds from Hacker News, and Reddit and GitHub releases have feeds too. A reader removes algorithmic ranking and lets you see everything from chosen sources in one place.
- **Fix a time budget**, for example 20 minutes a day of skimming plus one longer session a week for trying things. Without a budget, following AI news expands to fill any available time.
- **Apply adoption tests before investing time in a tool:**
  - Is there code or an installable product, or only a video demo?
  - Has a practitioner you trust used it on real work for more than a few days?
  - Does it fit a task you actually do, or is it impressive in general?
  - Can you get a first result in under 15 minutes?
- **Distinguish tools from techniques.** Tools churn quickly; techniques (writing good task specifications, giving agents project context files, writing evals, breaking work into reviewable steps, sandboxing agents) transfer across tools and keep their value. Prioritise learning techniques, and treat tools as interchangeable vehicles for them.

## Turning awareness into skill

Knowing that a tool exists does not make you better at using AI. Skill comes from repeated use on real tasks, with attention to where the tool fails. A workable loop:

1. **Keep a running note** of things worth trying, each with the source and a one-line reason.
2. **Each week, pick one item and use it on actual work**, not a toy example. Real tasks expose limits that demos hide.
3. **Write a short record** of the result: what you tried, what worked, what failed, and whether you will keep using it. Writing forces you to state the conditions under which it helps, which is the knowledge that transfers.
4. **Revisit dropped tools occasionally.** Capabilities change quickly enough that something unusable six months ago may now work.

On the question of being "behind": surveys of developer AI usage consistently show that most engineers use a small fraction of the features in the tools they already have. Depth with one or two tools, plus a reliable stream of practitioner reports, puts you ahead of most of the field; breadth across every new release does not.

## Minimal starting setup

A concrete configuration that covers the sources above without overload:

| Source | Frequency | Purpose |
|---|---|---|
| Simon Willison's blog (RSS) | Daily skim | Tested reports on new tools and models |
| hnrss.org filtered feed (AI/LLM keywords, min. score) | Daily skim | Early tool releases with critique |
| r/LocalLLaMA (top of the week) | Weekly | Open-weight models and local tooling |
| AINews or Latent Space | Weekly skim | Broad catch-all |
| Release watches on GitHub for your tools | As they arrive | Features in tools you already use |
| Changelogs of your main coding assistant | Each release | Same |
| AI Engineer talks (YouTube) | After each conference | Quarterly catch-up |
| One local meetup | Monthly | Live demos and people to ask |

Named sources change over time; the categories and the reasons each one works are the durable part. When a source declines in quality, replace it with another from the same category.
