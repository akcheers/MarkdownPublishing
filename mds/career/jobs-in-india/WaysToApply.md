---
icon: send
---

# Ways to Apply for a Job

There are six practical ways into an Indian tech company's hiring pipeline. They lead to the same interviews, but the chance of getting that interview differs by a factor of ten or more between them. This note compares the channels, explains how to use each one, and ends with a weekly plan and the signs of a fraudulent offer.

## Why the Channel Matters

Ashby, a recruiting software company, analysed 38 million applications made between 2021 and 2024. This chart shows how many candidates from each source were interviewed.

<chart type="hbar" title="Candidates who reached an interview, by source" suffix="%" caption="Ashby, 38 million applications, 2021 to 2024. All job types, not specific to India.">
Agency: 42
Referral: 40
Sourced by recruiter: 25
Direct application: 3
</chart>

The gap doesn't mean that a referral makes someone thirteen times better. Two things are mixed together. Referred and sourced candidates were chosen by someone who already thought they fitted, whereas anyone can send a direct application. The other part is attention: a referral is usually read, and one application among hundreds may never be opened.

Direct applications still matter. They made up 94% of all applications in the same data, and a separate Ashby report found that about half of all hires came from them. The low rate is offset by the fact that you can send as many as you like, whenever you like.

A survey of about 500 mostly experienced engineers by interviewing.io ranked the channels from the candidate's side:

| Rating | Channels, in order |
|---|---|
| **Worked well** | Referral from someone who knows you, then contact from an in-house recruiter, then applying online, then writing to a hiring manager |
| **Worked badly** | Writing to recruiters, then referral from a stranger, and worst of all contact from an agency |

The two sources seem to disagree about agencies. They measure different things. Ashby counts the candidates an agency has already chosen to submit, while engineers are rating all the agency calls that led nowhere.

## The Channels

### Referral

An employee submits your resume through an internal system. Many Indian employers pay a bonus if the person they refer is hired, so asking is a normal request and not an imposition.

**A referral from someone who has worked with you is much stronger than one from a stranger.** Referral forms often ask how you know the candidate. "I worked with them for two years and they led our payments migration" is evidence. "They messaged me on LinkedIn" is close to a direct application.

Look for people in this order:

1. Former colleagues and managers. List everyone you have worked with who has since moved, since each is a contact at another employer.
2. College batchmates and seniors.
3. People you know through open source, meetups or online communities.
4. Strangers on the team you want to join, as a last resort.

Ask **before** applying directly. In many systems a candidate who is already in the database can't be referred, or the referrer gets no credit.

Make the request easy to act on by including everything the form needs:

```text
Hi Priya, I hope the move to Razorpay went well.

I'm applying for the Senior Backend Engineer role there (job ID 48213, link
below). It's a good match: I've spent three years on payment reconciliation
at Acme and led the move to event-driven settlement.

Would you be comfortable referring me? My resume is attached, and here is a
two-line summary you can paste into the form. If you'd rather not, that's
completely fine.
```

The last sentence matters. It lets a person who isn't confident in recommending you decline, which is better for you than a lukewarm referral.

### Being found by a recruiter

In-house recruiters search LinkedIn, Naukri and the matching platforms. You can't control when they contact you, but you control whether you match. See [Resume and Job Profiles](ResumeAndProfiles.md).

Reply to relevant messages within a day, since a recruiter filling a role contacts many people at once. If the timing is wrong, say when it will be right. Recruiters keep lists.

### Applying directly

Prefer the **company's own careers page** to a job board's quick-apply button. The careers page is the authoritative list of open roles, and your application goes straight into the employer's system. Quick-apply costs the applicant nothing, so those listings attract the most competition.

- **Apply early.** Recruiters often begin reviewing within days and stop once they have enough candidates. Set alerts on the careers pages of your 20 or 30 preferred employers.
- **Apply where you meet most of the requirements.** A job description is a wish list, but the skills in the title and the first few lines are usually fixed.
- **Answer the screening questions with care.** Notice period, expected pay and years of experience in a named skill are the usual filters.
- **Limit applications within one company.** Two or three closely related roles look focused. Ten look indiscriminate, and a recruiter can see all of them.

### Writing to a hiring manager

A hiring manager has a problem that you may solve, whereas a recruiter handles many roles and is flooded with messages. This is why engineers rated writing to managers as useful and writing to recruiters as not.

It works best when you can say something specific. Keep it to about 100 words:

1. **Why this person:** a talk, an article or a product their team built.
2. **Evidence about you:** one result relevant to their work.
3. **A small request:** a short conversation in the next week or two.

```text
Hi Arjun, your post on splitting the order service was useful. We hit the same
dual-write problem at Acme.

I lead a team of five there. We moved 12 million orders a day to an outbox
pattern without downtime, and I'd be glad to compare notes on what broke.

Would you have 20 minutes in the next two weeks?

LinkedIn: linkedin.com/in/...
```

If the team has an open role that fits, mention it and its job ID. Send one follow-up after about a week and then stop.

### Recruitment agencies

Consultancies find candidates for a client and are paid by the client when someone joins. They are common in India, especially for services companies, GCCs and contract roles, and their quality varies widely.

- **Ask for the client's name and the job description** before sending a resume. An agency that won't name the client may only be collecting profiles.
- **Ask whether the role is on the client's payroll or a third party's.** Contract-to-hire means that the agency or a vendor employs you, with different benefits and security.
- **Agree in writing to each submission.** Systems generally credit the first agency to submit you. If two submit you for the same job, the client may drop you to avoid a fee dispute.
- **Never pay.** The client pays the fee.

### Hiring drives

Larger employers, particularly IT services companies, run weekend drives in which several rounds happen in one day. Some are open walk-ins, and others invite only shortlisted candidates. They suit someone who wants a fast decision, because the usual weeks of scheduling collapse into a day. The disadvantage is that you may be hired into a general pool and learn your project later, so ask what the role is before accepting.

## Job Platforms

Two or three platforms are enough. More than that mostly produces the same listings and more calls.

| Platform | How it works | Best for |
|---|---|---|
| **Naukri** | You apply, and recruiters search your profile | Widest coverage: services companies, GCCs, large employers |
| **LinkedIn** | You apply, and recruiters message you. Also the best tool for finding referrers and managers | Product companies, GCCs, senior roles |
| **Instahyre** | Matches you to roles. After you express interest, the recruiter makes contact | Product companies, for engineers with a few years' experience |
| **Hirist** | A technology-only job board linked to Naukri | Experienced developers and engineering leads |
| **Cutshort** | Skill matching, then direct messages with the employer | Startups and smaller product companies |
| **Wellfound** (formerly AngelList Talent) | You apply, or founders contact you. Listings often show salary and equity | Early-stage startups, some remote roles |

All of them are free for candidates, although some sell optional boosts. There is little independent evidence that paid boosts work. Most published comparisons are written by platforms that rank themselves first, so the "best for" column reflects where they agree with each other.

**Recommended starting set for a developer or tech lead:** Naukri and LinkedIn for coverage, plus Instahyre for product companies. Add Wellfound or Cutshort if you want a startup.

## Reapplying After a Rejection

Many companies apply a cooling-off period, during which a rejected candidate can't be considered again. Six to twelve months is commonly reported for large product companies. Published policies are rare, and employees' accounts contradict each other, even about the same company. The period can also depend on how far you got: a rejection after a phone screen is often shorter than one after final interviews.

Ask the recruiter directly when you are rejected: "When would I be eligible to apply again, and does that cover all teams?"

## A Weekly Plan

This is a reasonable allocation of about eight hours a week, based on the rates above. It is a starting point to adjust and not a measured optimum.

| Activity | Share of time | Target |
|---|---|---|
| Referral requests to people you know | 40% | 3 to 5 a week |
| Direct applications on careers pages | 30% | 5 to 10 well-matched roles |
| Messages to hiring managers | 20% | 2 to 3, each researched |
| Profile upkeep and replies to recruiters | 10% | Reply within a day |

Record every application in a spreadsheet with company, role, job ID, channel, date, contact, stage, the pay figure you quoted, and next action. The pay figure matters because you must not quote a different one later.

### Reading your results

The stage at which you are rejected shows what to fix.

| What you see | Likely cause | What to change |
|---|---|---|
| No replies after 30 or more well-matched applications | Resume, targeting or notice period | Move matching skills higher, and use referrals more |
| Recruiter calls that don't progress | Expected pay, notice period or how you describe your role | Your answers on the first call |
| Rejection after technical rounds | Preparation | The specific round that failed |
| Rejection after the final round | Level, team fit or competition | Stories about leadership and impact |

## Recognising Job Fraud

Fraudsters impersonate well-known employers and send convincing offer letters. A few rules catch nearly all of them:

- **An employer never charges you.** Registration fees, security deposits, laptop charges and paid training before joining are all signs of fraud.
- **There is no offer without real interviews.** A text-only interview on WhatsApp or Telegram is not one.
- **Check the sender's full domain.** Recruiters at large companies don't write from Gmail, and `infosys-careers.co` is not `infosys.com`.
- **Verify through a separate route.** Find the job on the official careers page, or call a number listed on the company's own website and not the one in the letter.
- **Hold back sensitive documents.** Aadhaar, PAN and bank details are needed after an offer, not at the application stage.

<callout type="danger" title="If you have paid or shared bank details">
Call the national cybercrime helpline, **1930**, and file a report at cybercrime.gov.in at once. Quick reporting gives the bank a chance to freeze the money before it is moved on. Contact your bank as well.
</callout>

## Sources

- Interview rates by source: [Ashby referrals report](https://www.ashbyhq.com/talent-trends-report/reports/referrals?read=full). Share of hires from direct applications: [Ashby inbound report](https://www.ashbyhq.com/talent-trends-report/reports/inbound).
- Engineer survey and outreach method: interviewing.io, [part 1](https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-part-1) and [part 2](https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-cold-out-reach-to-hiring-managers-part-2). Respondents were its own users.
- Platforms: comparisons by [Weekday](https://www.weekday.works/post/best-job-portals-india-tech-professionals-engineers), [HirePal](https://hirepal.ai/blog/best-job-sites-in-india/) and [FetchJobs](https://fetchjobs.in/guides/best-job-portals-for-software-engineers-india). Each publisher runs a competing service.
- Agency submissions: [Recruiterflow on candidate ownership](https://recruiterflow.com/glossary/candidate-ownership/). This describes general industry practice and not an Indian rule.
- Cooling-off periods: employee posts on [LeetCode](https://leetcode.com/discuss/career/771157/cool-down-period-for-all-faangs-number-of-tries-and-different-job-posts) and [Blind](https://www.teamblind.com/post/cooling-periods-vvjzzgta). These are anecdotal.
- The names, companies and figures in the sample messages are invented.
