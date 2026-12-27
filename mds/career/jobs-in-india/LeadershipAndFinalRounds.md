---
icon: users
---

# Tech Lead and Final Rounds

After the technical rounds come conversations about how you work: a detailed discussion of a past project, a behavioural or leadership round, the hiring manager round and the HR round. Developers often prepare least for these. For a tech lead they matter most, because they determine the level at which you are hired.

## What Is Being Decided

The technical rounds establish that you can do the work. These rounds ask three further questions:

- **At what level?** An interviewer infers your level from the size of the problems you describe. A story about your own ticket is evidence of a developer, however well you tell it.
- **Is the behaviour repeatable?** Past actions are used to forecast future ones, so interviewers want specific actions and not principles you agree with.
- **Can we work with this person?** They listen to how you describe disagreements and mistakes, particularly other people's.

The type of role changes the emphasis. Ask the recruiter whether the lead position includes formal people management, delivery responsibility, or technical leadership only, since "tech lead" covers all three in India.

| Role as described | Expect questions about |
|---|---|
| Hands-on technical lead | Architecture decisions, code quality, mentoring, influencing other teams |
| Lead with direct reports | Appraisals, underperformance, hiring, attrition, one-to-one meetings |
| Delivery lead (services companies) | Estimation, client communication, escalations, scope changes, team allocation |

## Project Deep Dive

You choose a project, and the interviewer questions it for 45 to 60 minutes. Because anyone can memorise a summary, they keep going deeper until they reach the limit of your knowledge. The aim is to find out which decisions were really yours.

### Choosing the project

The best project involves **several people or teams, a real technical decision, some uncertainty, and a result you can measure**. Prefer one from the last two or three years. A smaller project that you led is better than a large one in which you had a small part.

### Preparing it

Be ready to answer all of these:

1. What problem was it solving, and what would have happened if nobody had solved it?
2. What did the architecture look like before and after? Practise drawing it in two minutes.
3. Which alternatives did you consider, and why did you reject them?
4. What was your part, and what did others do?
5. What went wrong, and how did you find out?
6. How did you roll it out and limit the risk?
7. What were the results, and how were they measured?
8. What would you do differently now?

The third and eighth questions separate candidates most clearly, because they can't be answered from a project summary.

<callout type="warning" title="Confidential information">
Describe architecture and results in general terms. Don't share an employer's or a client's name if it is confidential, internal figures, code or documents. Interviewers notice when a candidate reveals such things, and conclude that they would do the same to them.
</callout>

## Behavioural and Leadership Questions

These begin "Tell me about a time when…". The common subjects are conflict, failure, a missed deadline, an underperforming team member, disagreement with a manager, an unclear requirement, a decision made with incomplete information, and influencing people who don't report to you.

### Structuring an answer

The usual advice is STAR: situation, task, action, result. Austen McDonald, a former hiring committee chair at Meta, recommends **CARL**, which merges the first two and adds a reflection:

| Part | What it contains |
|---|---|
| **Context** | What was happening and why it mattered to the business. Two or three sentences |
| **Actions** | The specific steps you took, in order, and your reason for each. This is the longest part |
| **Results** | What changed, with a number where possible |
| **Learnings** | What you would repeat or do differently |

Say "I" for what you did and "we" for what the team did. Many engineers say "we" throughout from modesty, and the interviewer is then unable to credit them with anything.

### Example

*Question: Tell me about a disagreement with another team.*

> **Context:** Our checkout service depended on an inventory service owned by another team. Its outages caused about a third of our failed orders before the festival sale. I asked them to add a fallback, and they declined because they were already late on their own roadmap.
>
> **Actions:** I first asked their lead what was on that roadmap, and learned that they were measured on delivery dates and never saw our failures. So I collected two months of incidents and worked out the orders lost. Then I proposed that my team would write the fallback in their codebase, that they would only review it, and that we would share the on-call work during the sale. I took this to both managers together, so that the trade-off was visible to them.
>
> **Results:** We shipped it in three weeks. Failed orders from inventory outages fell by about 80% during the sale.
>
> **Learnings:** I had begun by asking for a favour. I should have started with the data and with their constraints, and I now do that whenever I need something from another team.

The answer doesn't depend on the other team being unreasonable. It shows the candidate finding out why a sensible person disagreed, which is the skill being tested.

### Choosing stories

At senior levels the choice of story matters more than its structure. Ask what your story shows that an ordinary good engineer wouldn't have done. "I helped a junior developer fix bugs" is expected of everyone. "I coached a senior developer to lead their first project, and they now run that team" isn't.

Prepare **six to ten stories**, each usable for several questions, and check that together they cover:

- [ ] Technical direction: a decision with lasting consequences
- [ ] People: mentoring, difficult feedback or an underperformer
- [ ] Process: something you changed in how the team works
- [ ] Business: a decision driven by cost, customers or revenue
- [ ] Conflict with a peer or another team
- [ ] A disagreement with your manager
- [ ] A failure that was your fault
- [ ] Work with unclear requirements

Keep notes as bullet points and don't memorise a script. Interviewers interrupt, and a memorised answer falls apart when they do.

### Frequent mistakes

- **Choosing a failure that is really a success,** such as "I care too much about quality". It suggests that you can't assess yourself. Use a real mistake, its cost and what you changed.
- **Blaming someone.** Describe the other person's position in terms they would accept.
- **Leaving out the reasoning.** "I decided to split the service" gives little information. Say what you were weighing.
- **Talking too long.** Stop after two or three minutes and let the interviewer choose what to explore.

Amazon and some other companies publish the principles they assess. If the company does, prepare one or two stories for each. Amazon also uses a *bar raiser*, an interviewer from outside the hiring team who judges whether you are better than half the people already at that level.

## Hiring Manager Round

In Indian companies this is often called the *managerial* or *techno-managerial* round. The interviewer is usually your future manager, so it combines assessment with persuasion in both directions. It covers your experience, reasons for moving, how you work and sometimes a design discussion.

**What the manager wants to know:** whether you solve a problem they currently have. Find out what it is, by asking the recruiter beforehand or the manager at the start: "What would you want this person to have done after six months?" You can then select experience that answers it.

**Questions to ask the manager:**

- What is the team's biggest problem at present?
- Which decisions would I make alone, and which need approval? For a GCC: which are made here and which overseas?
- How is a lead's performance measured?
- Why is the position open? If it is a replacement, why did the last person leave?
- How often is the team on call, and what do the hours look like?
- How long have people stayed in this team?

Vague or uncomfortable answers to the last three are information too.

## HR Round

The HR round usually comes after the hiring decision has been made in principle. It confirms pay, joining date, location, shifts and reasons for leaving, and explains benefits. Rejection here is less common than earlier, but it does happen. The causes are inconsistent answers, a pay gap that can't be closed, or doubt about whether you will join.

- **Repeat the same facts** that you gave the recruiter on pay, notice period and reasons for leaving. Check your notes beforehand.
- **Don't accept a figure during the call.** "Thank you. Please send me the full breakdown, and I'll reply by Thursday" is a normal answer.
- **Ask about terms that don't appear in a headline CTC:** variable pay and how much was actually paid last year, health insurance for parents, the notice period in the new contract, working days in the office, and any service agreement.

Passing all rounds is not an offer. Positions are sometimes frozen or an extra round is added at this point. Continue your other interviews until you have a written offer.

## After a Rejection

Ask for feedback in one polite sentence. Many companies won't give it, but some recruiters will. Record what you think went wrong while it is fresh, and ask when you may apply again. Interviewers often disagree with each other, so one rejection is weak evidence about your ability. The same round failing three times is strong evidence about your preparation.

## Sources

- CARL, choosing stories and level: Austen McDonald in [Engineering Leadership](https://newsletter.eng-leadership.com/p/how-to-nail-big-tech-behavioral-interviews) and the [Tech Interview Handbook](https://www.techinterviewhandbook.org/behavioral-interview-senior-candidates/).
- Story selection and the number of stories: [interviewing.io](https://interviewing.io/blog/stop-memorizing-star-for-behavioral-interviews-start-selecting-better-stories).
- Bar raisers: [Amazon](https://aboutamazon.com/news/workplace/amazon-job-interview-questions-tips-bar-raisers).
- Project deep dives for senior and staff roles: [Design Gurus](https://www.designgurus.io/blog/staff-engineer-interview).
- Most of this guidance comes from American product companies. The parts about delivery leads and Indian HR rounds rest on candidate reports and general practice, for which I found no systematic evidence.
- The example answer is invented.
