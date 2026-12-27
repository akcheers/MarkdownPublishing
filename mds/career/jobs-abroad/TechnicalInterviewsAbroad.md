---
icon: code
---

# Technical Interviews for Jobs Abroad

Engineers from India usually arrive well prepared for algorithm questions and less prepared for what many overseas companies test instead: building something with an interviewer watching, discussing trade-offs, and explaining a design aloud. This note covers the formats by country and company, how to prepare for each, rules on AI tools, and interviewing across time zones.

## How the Rounds Differ

| | India | US | UK, Ireland | Germany, Netherlands |
|---|---|---|---|---|
| **Usual number of rounds** | 4 to 6 | 5 to 7 at large companies | 4 to 5 | 3 to 5 |
| **Total time** | 2 to 6 weeks | 2 to 4 weeks | 2 to 5 weeks | 3 to 8 weeks |
| **Coding format** | Algorithm problems, machine coding | Algorithm problems | Practical coding, take-home | Pair programming, take-home, online test |
| **Design** | Low-level and high-level rounds | High-level | High-level, weighted more | Often a discussion of an existing system |
| **Behaviour and values** | Often part of the manager round | A separate scored round | A separate round | Team fit, often with future colleagues |

The figures come mainly from one hiring guide by a Berlin manager, who gives no source for them, so treat them as typical and not as rules. **Company origin predicts the format better than country does.** An American company's Dublin or Munich office interviews as it does at home, and a German car manufacturer interviews like neither.

### What candidates report at particular companies

| Company | Reported rounds |
|---|---|
| **Booking.com** (Amsterdam) | Online test of 90 to 150 minutes, coding on practical problems such as availability calendars, system design, behavioural. About 3 to 5 weeks |
| **Adyen** (Amsterdam) | 4 to 8 rounds. Take-home or timed coding, a review of your code, architecture with payment topics, a round on company principles |
| **Zalando** (Berlin) | Published by the company: recruiter call, hiring manager, case study or coding exercise, coding interview, system design, general technical interview. 2 to 3 weeks |
| **Revolut** (UK and Europe) | Live coding in your own editor, from an empty file with tests, then new requirements and questions on concurrency. System design, team fit |
| **Grab** (Singapore) | Sometimes an online test, one or two coding rounds, system design, hiring manager |
| **Careem** (Dubai) | Online test, two coding rounds, system design, hiring manager or *bar raiser* |
| **Atlassian** (Sydney) | Up to three coding rounds, system design, a management round, a values round |
| **Mercari** (Tokyo) | Online test or take-home, technical interviews, behavioural interviews. Reports range from 1 week to 2 months |
| **Google** (all locations) | Since January 2026, candidates report two virtual interviews that decide entry to a two-round final stage. Team matching can add months |

Most of this comes from candidate reports and preparation sites, and it changes often. Ask the recruiter for the current stages, duration, language, tools and AI policy. Most send a preparation guide on request.

## The Formats

### Online assessment

This is the same as in India: one to three timed problems on HackerRank or Codility, sometimes with multiple-choice questions. Large German companies use it widely. Two differences matter. Practice in the exact language offered, because some employers fix it in advance. And write readable code with a few tests, since a person may read it afterwards.

### Algorithm interview

American technology companies use this format worldwide, at the level of medium and some hard LeetCode problems. If you have prepared for product companies in India, the content is familiar. What often separates candidates is communication:

1. Repeat the problem in your own words, and ask about input size and edge cases.
2. Describe a simple solution and its cost before a better one.
3. Agree the approach with the interviewer, then write.
4. Say what you are doing in short sentences. Long silence is scored against you.
5. Test with an example before announcing that you have finished.

Candidates who recognise a problem and write a perfect answer without discussion now raise suspicion of AI assistance. Showing how you got there protects you.

### Practical live coding and pair programming

This is common in Europe, and it is the round that candidates from India most often underestimate. You build a small service or extend existing code for 60 to 90 minutes in your own editor. The interviewer acts as a colleague, and adds requirements when the first version works.

**What is assessed:** whether you start small, name things well, write tests without being asked, respond to suggestions, and keep the code easy to change.

**How to work**
- Prepare an empty project beforehand, with a test framework that runs.
- Begin with the smallest version that works, and one test.
- Treat a hint as a colleague's idea. Discuss it, and disagree if you have a reason.
- Mention what you would do with more time, such as validation, logging and error handling.
- Practise on small services: a rate limiter, a money transfer with two accounts, a parking system, a key-value store with expiry. For financial companies, be ready to explain locks and transactions.

### Take-home task

A task that you complete alone, usually described as 3 to 5 hours. One Berlin author says that real submissions often take 6 to 10. Before you start, ask how long they expect, whether AI tools are allowed, and whether there will be a discussion afterwards.

**Submit something complete and small**
- [ ] It runs with one command, on a clean machine
- [ ] The README explains how to run it, your assumptions, the main decisions, and what you left out
- [ ] Tests cover the important behaviour, not every line
- [ ] The commit history is readable
- [ ] There is no large framework for a small problem
- [ ] AI use is declared if they asked for it

The discussion afterwards carries as much weight as the code. Be able to explain every line and to change it live.

If you have several processes in progress, it is reasonable to decline a task longer than a day, or to offer similar public work. Some companies agree.

### System design

The content is universal: requirements, estimates, interfaces, data model, main components, then depth on one or two parts. What differs is the emphasis.

| Where | Emphasis |
|---|---|
| **US companies** | Large scale: many millions of users, partitioning, availability, estimates |
| **European product companies** | A realistic system of moderate size, cost, simplicity, maintenance. "Would you need Kafka here?" is a genuine question |
| **Financial companies** | Correctness: idempotency, consistency, reconciliation, audit |
| **Germany** | Often a critique of an existing architecture. Data protection under the GDPR is worth mentioning |
| **Travel, delivery, transport** | Location, availability, preventing double booking |

**GDPR** is the European Union's data protection law. For a design that stores personal data, say where the data is kept, how long, and how a user's data would be deleted. Few candidates from outside Europe mention it.

**What is expected at each level**

| Level | You should |
|---|---|
| **Senior engineer** | Lead the discussion, justify each choice, and find the weak points without help |
| **Staff engineer or tech lead** | Do that, and also discuss migration from the present system, how teams would divide the work, cost, and what to build first |

A common mistake is presenting a memorised design. Interviewers respond by changing a requirement. Practise explaining what would make you choose differently.

### Conversation about your technology

German, Dutch and Japanese companies often include a detailed discussion of your main language or framework, or of a past project. Be ready to go several levels down on anything in your resume: how garbage collection affected your service, why that index, what failed in production. Saying "another team handled that" is acceptable. Guessing is not.

### Trial day

Some small German companies invite finalists for a trial day (*Probearbeiten*) with the team. For a candidate in India, it takes place by video or isn't used. A trial that amounts to real unpaid work in another country may break work permit rules, so ask for a video session instead.

## Rules on AI Tools

Policies now differ by company and even by round.

<stats>
<stat value="34%" label="Hiring teams that ban AI in assessments" note="CoderPad survey 2026, over 650 respondents" icon="ban" />
<stat value="46%" label="Allow it with limits" note="Same survey" icon="sliders-horizontal" />
<stat value="62%" label="Engineering leaders who prohibit it in interviews" note="Karat survey 2026, US, India and China" icon="users" />
</stats>

| Position | Examples reported |
|---|---|
| **Prohibited** | Amazon, where the consequence is disqualification. Microsoft unless stated otherwise. Stripe |
| **Part of the interview** | Meta since October 2025, in a round of about 60 minutes beside a traditional one for most levels. Canva since June 2025 |
| **Changing** | Revolut, which candidates say has allowed it in live coding since June 2026. Google, running a pilot on selected US teams |
| **Allowed if declared** | Many take-home tasks in Germany |

**Ask before each round:** "Which tools may I use, including AI and editor completion?" If you hear nothing, assume that it is prohibited, and switch the assistant off visibly.

**Where AI is part of the round,** the assessment moves from writing code to judgement. Explain your plan before asking for code, request small pieces, read the result aloud critically, test it, and correct it. Accepting output that you can't explain is the most frequently reported reason for failure.

**Don't use hidden assistance.** Besides being dishonest, it risks more than one job: you may be excluded by a large employer in every country where it operates.

## Remote and In-Person Rounds

For a candidate in India, most or all rounds take place by video. Several large companies, including Google and Cisco, are reported to have brought back at least one in-person round because of AI cheating and impersonation. I found no figures on how this affects candidates abroad. It can mean:

- **An interview at the company's Indian office.** This is the simplest arrangement, so suggest it if they have one.
- **Travel for the final round.** The company normally pays. You need a business or visitor visa, so ask for an invitation letter and allow several weeks. Attending interviews is generally permitted on such a visa, and working isn't. Check the rule for the country.
- **Stronger identity checks,** such as showing a passport on camera, a second camera, or a repeat of an earlier question. Cooperate, but share passport copies only through the company's official system.

If a visa makes the trip impossible in time, say so early and offer a supervised session at a local office.

## Interviewing Across Time Zones

| Interviewer in | India is ahead by (winter / summer) | Good interview time in India |
|---|---|---|
| **UAE** | 1:30 all year | 11:30 to 18:30 |
| **Germany, Netherlands** | 4:30 / 3:30 | 13:30 to 20:30 |
| **UK, Ireland** | 5:30 / 4:30 | 14:30 to 21:30 |
| **US East, Toronto** | 10:30 / 9:30 | 18:30 to 22:30 |
| **US West, Vancouver** | 13:30 / 12:30 | 21:30 to 23:30, or 06:30 to 07:30 |

| Interviewer in | India is behind by | Good interview time in India |
|---|---|---|
| **Singapore** | 2:30 all year | 06:30 to 14:30 |
| **Japan** | 3:30 all year | 06:30 to 13:30 |
| **Sydney** | 4:30 in June, 5:30 in December | 06:30 to 11:30 |

- Write both time zones in every confirmation. Check the date in March, April, October and November, when clocks change on different days in different countries.
- Refuse 1 a.m. slots. Ask for the interviewer's early morning or late afternoon.
- Ask for a final stage of four or five interviews to be divided over two days. Four hours that begin at 9 p.m. in India end at 1 a.m.
- Rehearse at the same hour of the day as the interview.
- Test the video tool, shared editor and drawing tool on the machine you will use, and not on a work laptop. Keep a phone hotspot and a charged battery ready for a power cut.

## Communication

Technical rounds abroad also assess whether colleagues could work with you remotely and in person.

- **Think aloud in English.** If you normally reason in another language, practise this separately. It is a different skill from speaking.
- **Question unclear requirements.** In many Western companies, starting work without questions is a weakness.
- **Accept direct criticism as normal.** "I don't think that works" from a Dutch or German interviewer is an invitation to discuss. Answer with a reason, or change the design and say why.
- **State what you don't know.** "I haven't used it. From the name I would expect X, and I'd check Y."
- **Ask for repetition** if an accent or connection defeats you.

## An Eight-Week Plan

It assumes 8 to 10 hours a week beside a job, and good current knowledge of your main language.

<steps>
<step title="Weeks 1 to 2: find the gap">
Take one timed algorithm problem, one practical build and one system design, each with someone watching. Spend the remaining weeks on the weakest.
</step>
<step title="Weeks 3 to 4: coding">
For US companies, solve algorithm problems by pattern, about four or five a week, explaining aloud. For Europe, build one small service a week with tests, in 90 minutes.
</step>
<step title="Weeks 5 to 6: design">
Do two designs a week. Record one and listen to it. Prepare one real system of your own in depth, with a diagram you can redraw from memory.
</step>
<step title="Week 7: mock interviews">
Do at least three in English, one with a person outside India if possible, at the hour of the real interviews.
</step>
<step title="Week 8: company preparation">
Read the engineering blog, use the product, and practise the formats named by the recruiter.
</step>
</steps>

If your list contains both US and European companies, prepare practical coding first. It improves algorithm rounds more than the reverse.

## Sources

- Comparison of countries, German stages and take-home times: [iwill.work](https://iwill.work/articles/german-tech-interview-guide-vs-us-uk-india), a job board, updated November 2026. The figures are the author's own, and I read the comparison table through a summary of the page.
- Companies: [Booking.com](https://www.interviewquery.com/guides/bookingcom-software-engineer), [Adyen](https://prachub.com/interview-guide/adyen-software-engineer-interview-questions-guide-2026), [Zalando](https://www.calibrd.com/interview-prep/zalando-interview), [Revolut](https://nyrion.ai/companies/revolut), [Grab](https://www.finalroundai.com/blog/grab-interview-process), [Careem](https://www.calibrd.com/interview-prep/careem-interview), [Atlassian](https://www.glassdoor.com/Interview/Atlassian-Sydney-Interview-Questions-EI_IE115699.0,9_IL.10,16_IM962_IP4.htm), [Mercari](https://www.glassdoor.com/Interview/Mercari-Interview-Questions-E1011401.htm) and [Google](https://trueinterview.io/study/google-software-engineer-interview-process). These are preparation sites and candidate reports, read as search extracts.
- AI policies and the CoderPad and Karat surveys: [Interview Copilot](https://interviewcopilot.co/blog/ai-assisted-coding-interview-senior-engineers-2026), which sells a preparation tool, and [Reintech](https://reintech.io/hiring/ai-in-coding-interviews).
- Return of in-person rounds: [The Interview Guys](https://blog.theinterviewguys.com/in-person-interviews-make-a-comeback/).
- The emphasis by region, level expectations, advice on communication and the study plan are my own judgement.
