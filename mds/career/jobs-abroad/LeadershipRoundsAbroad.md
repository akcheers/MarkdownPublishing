---
icon: users
---

# Tech Lead and Final Rounds Abroad

After the coding rounds, overseas employers decide three things: at which level to hire you, whether you would work well in their culture, and whether bringing you from India is worth the effort. This note covers the project discussion, behavioural interviews, the hiring manager and values rounds, and reference checks.

## Why These Rounds Matter More Abroad

- **They set your level.** Interviewers compare your answers with written level criteria, and a committee or manager decides from those notes. The level then sets the pay band, and in some countries whether the salary meets the visa minimum.
- **They count equally with coding.** At many US and European companies a weak behavioural round rejects a strong engineer. In India the equivalent is often a short conversation at the end.
- **The interviewers have less context.** They don't know your company, so its name tells them nothing about the difficulty of your work. Your account is the only evidence.

## Level and Down-Levelling

*Down-levelling* means receiving an offer one level below the one you applied for. It is reported often on engineering forums, though I found no reliable figure for how common it is. The usual cause given is **scope**: the answers were correct but described work of a smaller size than the level requires.

| Level | The scope your examples should show |
|---|---|
| **Senior engineer** | You took an unclear problem, defined it, and delivered it with little supervision. Others in the team relied on your judgement |
| **Tech lead, staff engineer** | You set direction for a team or several teams, influenced people who didn't report to you, and your decisions lasted for a year or more |
| **Engineering manager** | You hired, developed and dismissed people, and the team performed better because of how you ran it |

A tech lead from an Indian services company with twelve people may be assessed as a senior engineer, because the team was large but the technical decisions were made by the client. If you made those decisions, say so directly and give the example.

**If you are offered a lower level,** ask what evidence was missing, and what the usual time to promotion is. Consider accepting if the pay meets your needs and the visa threshold, because entry to the country and company has value of its own, and an internal promotion is easier than a second move. Decline if it would mean repeating work that you finished years ago.

### Which role are they hiring for?

"Tech lead" is not a standard term. Ask the recruiter which of these the role is, because the rounds differ:

| Role | Judged on | Rounds |
|---|---|---|
| **Hands-on tech lead** | Whether technical decisions held, and whether they let the team move | Full coding and system design, plus rounds on influence, disagreement and delivery risk |
| **Engineering manager** | Whether people grew and the team delivers without you | Architecture discussion, sometimes light coding, and rounds on hiring, performance and team health |
| **Tech lead manager** | Both, with a small team | A mixture |

In much of Europe and the US a tech lead has no direct reports. If your examples are all about appraisals and leave approval, you will seem to be a manager applying for the wrong job. If they are all about code, you will seem to be a senior engineer.

## The Project Discussion

You describe a system that you led, and the interviewer asks questions for 45 to 60 minutes.

**Choose a project** that is recent, that you know to the bottom, in which you made decisions, and that had a problem along the way.

<steps>
<step title="Context for an outsider (1 minute)">
What the company does, who used the system, and how large it was. "We process payments for 20,000 online shops, about 3 million a day." Avoid internal names.
</step>
<step title="The problem (1 minute)">
What was wrong and what it cost. Say who asked for the change, or that you proposed it.
</step>
<step title="Options and decision (3 minutes)">
Two or three alternatives, what you chose and what you gave up. Say who had the authority to decide.
</step>
<step title="Execution (2 minutes)">
How the work was divided, the largest risk, and what went wrong.
</step>
<step title="Result and reflection (1 minute)">
Numbers, and what you would do differently now.
</step>
</steps>

**Questions to prepare for**
- Why not a simpler solution?
- Who disagreed with you, and what happened?
- What did you personally build?
- What broke in production?
- How would it change with ten times the traffic, or half the team?

Don't share confidential details, such as a client's name or security design. Say "a large European retailer" and explain that you can't name it. Interviewers respect this.

## Behavioural Interviews

These questions begin "Tell me about a time when…". The interviewer scores the answer against listed criteria, so a specific example with a clear structure scores better than general opinion.

### What the research says

Two findings help to set aside common assumptions.

- **Nationality is a poor guide to how people present themselves.** A 2024 study of 582 people in ten countries, including India and Germany, used simulated video interviews in English. Differences between countries were relatively small, cultural measures explained only 1% to 7% of the variation, and people within each country varied considerably. General advice such as "Indians are too modest" is therefore unreliable. Listen to a recording of yourself instead.
- **Automated scoring may be biased.** In a 2025 study, two AI models scored anonymous transcripts from about 100 Indian students and 95 people from the UK and Ireland. The Indian transcripts scored lower on hireability, and vocabulary and sentence length didn't fully explain the gap. No human scores were available for comparison, and the Indian group was younger, so the cause isn't settled. Longer sentences were associated with lower scores.

If a company uses recorded video interviews scored by software, use short sentences and a clear structure. You may ask whether a person will also review it.

### Structure

**Situation, task, action, result, reflection.** Spend about 20% on the first two, 60% on what you did, and 20% on the result and what you learned. Aim for two to three minutes, then stop and let them ask.

### Four habits to check in your own recording

| Habit | Why it costs points | Correction |
|---|---|---|
| **"We" throughout** | The interviewer can't score a team | "The team rebuilt the service. I designed the migration and wrote the reconciliation job" |
| **Long background** | Time runs out before the action | Limit the context to three sentences |
| **No disagreement** | Suggests that you follow instructions | Include a time when you opposed a decision, with your reason and the outcome |
| **A failure that isn't one** | "I work too hard" reads as avoidance | Choose a real mistake with a real cost, and what you changed |

### An example

*"Tell me about a time you disagreed with your manager."*

> "Last year my manager wanted to move our order system to microservices before the holiday season, because the head office had set that direction. I thought that the risk was too high with four months left. I listed the eleven parts that shared database tables, and estimated that we'd be halfway through the change at peak traffic.
>
> I showed it to him privately, with an alternative: separate only the payment part, which caused most of our incidents, and postpone the rest. He was not convinced at first, so I offered to test the plan for two weeks.
>
> We separated payments by October. Incidents at peak fell from nine to two compared with the year before. We moved the rest in the spring. In hindsight I should have raised it when the direction was announced, and not a month later."

It names a real conflict, shows evidence and respect, gives a measured result, and admits a fault. The example is invented.

### Stories to prepare

Eight stories, adapted to the question, cover most interviews:

- [ ] A technical decision with serious trade-offs
- [ ] A disagreement with a manager, architect or client
- [ ] A project that failed or was late
- [ ] An incident in production that you led
- [ ] Influencing a team that didn't report to you
- [ ] Helping someone improve, or dealing with poor performance
- [ ] Working with people in another country or time zone
- [ ] Unclear requirements that you turned into a plan

The seventh is worth special care. It answers the question of whether you can work with this team, and most candidates from India have a good example that they never mention.

## Differences in Emphasis

These describe companies' interview habits and not the character of a nation. Any particular interviewer may differ.

| Setting | What tends to be tested | Preparation |
|---|---|---|
| **US technology companies** | Published principles, scale of impact, ownership | Read the principles, and match a story to each |
| **UK and Ireland** | Structured behavioural questions, teamwork, motivation for the company | Have a specific answer to "Why us?" |
| **Germany** | Depth, accuracy, realistic planning, how long you will stay | Don't overstate. Expect to be asked about each job change |
| **Netherlands and Nordic countries** | Direct discussion, equality, consensus | Show how you decided *with* a team. A lead who only gives orders is a concern |
| **Singapore** | Results, pace, working with regional teams | Mention regional experience |
| **UAE** | Practical delivery, experience in the industry, availability | Emphasise finished projects |
| **Japan** | Motivation, long-term intention, cooperation | Prepare why this company and why Japan. Several interviewers may ask the same question |

## Hiring Manager and Values Rounds

### The hiring manager

The manager decides whether you solve a problem that they have now. Ask early: "What would you want this person to have done after six months?" Then connect your examples to the answer.

For a candidate abroad, three concerns are usually present even when they aren't spoken:

1. **Will this person really come?** Explain what you have already done: eligibility checked, family agreed, notice period known.
2. **Will they manage the change?** Give evidence of adapting: a new city, a new domain, work with foreign teams.
3. **Is it worth waiting four months?** Show what you would contribute that a local candidate wouldn't.

**Questions that a senior candidate asks**
- Who decides the architecture: the lead, the team, or someone outside it?
- What is the hardest disagreement in the team at present?
- How are people who joined from other countries doing now?
- What happened to the last person in this position?
- How is performance reviewed, and by whom?

### The values or "bar raiser" round

A person from outside the team checks your answers against the company's principles and has a strong say in the decision. A *bar raiser*, Amazon's term, asks whether you are better than half of the people already at that level. Prepare as for the behavioural round, and expect three or four further questions on each story: how many, how do you know, what did your manager say. Invented stories fail at this point.

## Questions about Private Life

Employers in many countries avoid questions about marriage, children, pregnancy, religion and age. The rules differ:

- **US:** such questions aren't always illegal in themselves, but can be used as evidence of discrimination, so trained interviewers avoid them.
- **Germany:** questions about pregnancy and family planning aren't permitted. German law accepts that an applicant may even answer an impermissible question untruthfully, without later consequences.
- **India, the UAE and Japan:** personal questions are more common in practice.

A neutral reply works anywhere: "I'm happy to discuss anything that affects the job. I can relocate by June." Questions about your **right to work** and **visa** are legitimate, and must be answered truthfully.

## References

Overseas employers use references more often than Indian ones, usually after the final round or as a condition of the offer.

| Country | Usual practice |
|---|---|
| **US** | Two or three calls with former managers or colleagues. Often a separate background check |
| **UK** | Written references after the offer, frequently limited to dates and title |
| **Germany** | Written reference letters. Telephone calls only with your consent |
| **Australia, New Zealand** | Two calls with recent managers, treated seriously |
| **Singapore, UAE** | Varies. Companies with many foreign staff often check through an agency |

**Prepare them**
1. Choose people who saw your work closely, including one manager and if possible one person outside India.
2. Ask permission, and send them the vacancy and two projects they might mention.
3. Tell them that a call may come at an unusual hour, from an unknown foreign number.
4. **Don't let anyone contact your current employer** before you have a signed offer. State this in writing: "Please contact my present employer only after I have resigned."

Many Indian HR departments confirm only dates and title, and some don't answer foreign agencies at all. Offer a former manager's contact and your experience letters, so that the check doesn't stall.

## After the Interview

- **Send a short thank-you message** the same day in the US. Elsewhere it is optional.
- **Expect a slower decision.** Two weeks is normal in Germany, and August and late December add more. Ask for a date and follow up once after it.
- **If you hold another offer,** tell the recruiter the deadline. It is a legitimate reason for them to hurry.
- **If you are rejected,** ask for one point to improve. Some companies refuse for legal reasons. Ask when you may apply again, and whether other offices share the restriction. At large companies the waiting period usually applies worldwide.
- **"Rejected because of the visa"** is information about the company and not about you. Ask whether an office in another country could hire you.

## Sources

- Self-presentation in ten countries: Arseneault and Roulin (2024), [*International Journal of Selection and Assessment*](https://onlinelibrary.wiley.com/doi/10.1111/ijsa.12476). I read the abstract and a [summary by ITB](https://itb-academic-tests.org/en/2026/09/16/admissions-interviews-best-candidates/), not the full paper.
- AI scoring of transcripts: Rao and others, ["Invisible Filters"](https://arxiv.org/html/2508.16673v1), 2025, a preprint read in part.
- Role definitions and what is judged: [Salari](https://salari.dev/writing/engineering-manager-vs-tech-lead/), based on one author's experience of about 500 interviews.
- Levels and scope: [Design Gurus](https://www.designgurus.io/blog/staff-engineer-interview) and similar preparation sites, with forum posts. No measured data.
- German interview questions: [CMS](https://cms.law/en/deu/legal-updates/five-myths-about-anti-discrimination-law-in-germany) and [Interviewer Signal](https://interviewersignal.com/blog/illegal-interview-questions-germany). US: [Legal Workplace](https://www.legalworkplace.com/guides/interview-questions-you-legally-cant-ask).
- References: [Boundless](https://boundlesshq.com/blog/background-checks-international-hiring/) and [GCheck](https://gcheck.com/blog/how-to-check-work-history-internationally/), which sell related services. The table of practice combines them with general knowledge.
- The table of emphasis by setting, the story list and the advice on down-levelling are my own judgement.
