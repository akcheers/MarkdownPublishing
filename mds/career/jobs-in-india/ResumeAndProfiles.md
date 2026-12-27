---
icon: file-user
---

# Resume and Job Profiles

A developer looking for work in India maintains three documents: a resume, a Naukri profile and a LinkedIn profile. They do different jobs. The resume is read after you apply or are referred. The two profiles are searched by recruiters who have never heard of you, so they work as entries in a database and have to match the queries recruiters type.

## How a Resume Is Read

A resume has one purpose, which is to get you a recruiter call. Once the call is booked it matters much less, although interviewers will use it to choose questions.

The best available evidence on screening is a study by interviewing.io, in which 76 technical recruiters judged over 1,000 engineers' resumes and their judgements were compared with how those engineers performed in mock interviews.

<stats>
<stat value="31 sec" label="Median time per resume" icon="timer" />
<stat value="55%" label="Interview decisions that were correct" icon="target" />
<stat value="64%" label="Agreement between two recruiters on one resume" icon="users" />
</stats>

The study was American and its publisher sells interview practice, but three practical conclusions follow from it:

- **The top half of page one decides the outcome.** Half a minute is enough to see titles, companies, years and technologies, and not enough to read every bullet.
- **A missing skill is the most common reason recruiters give for rejection.** If you have a skill the job asks for, it must be visible without searching.
- **A rejection carries little information.** Two recruiters looking at the same resume disagree about a third of the time. One silence is no reason to rewrite your resume. Twenty silences for well-matched roles are.

### Does software reject resumes automatically?

An <tooltip tip="Applicant tracking system: the database in which an employer stores and moves applications">ATS</tooltip> stores applications and lets recruiters search and filter them. Gergely Orosz, a former engineering manager at Uber who interviewed recruiters for a book on the subject, reports that none had seen one reject a resume for its keywords or layout. Sites that say otherwise usually sell resume scoring.

Two real effects are often mistaken for automatic rejection:

- **Screening questions.** An application form that asks for years of experience, notice period or expected pay can filter you out on your answer.
- **Search and ranking.** With hundreds of applicants, a recruiter may search for "Kafka" and open only the matches. A resume that doesn't contain the word is never opened.

The remedy for both is a plain, single-column document with selectable text, which uses the job description's own words for skills you have.

## Writing the Resume

### Structure

For someone with several years of experience, this order puts the deciding facts first:

1. **Name and contact details:** phone, email, city, LinkedIn, and GitHub if there is something worth seeing there.
2. **Summary,** two or three lines: years of experience, type of systems, current role, and what you are looking for.
3. **Skills,** grouped (languages, frameworks, data stores, cloud and infrastructure). List only what you can discuss in depth, because interviewers pick from this list.
4. **Work experience,** most recent first. Give the latest role the most space.
5. **Education,** one line. Include certifications only if the job asks for them.

Two pages are acceptable for an experienced engineer, provided the first page can stand alone. Leave out a photo, date of birth, marital status, full postal address and school marks. They don't help the decision, and some of them invite bias.

### Bullet points

A useful bullet states what changed, by how much, and what you did to cause it. The number lets a reader who doesn't know your company judge the size of the work.

| Weak | Stronger | Why |
|---|---|---|
| Responsible for payment APIs | Rebuilt the refund API around idempotent requests, cutting duplicate refunds from 40 a week to none | "Responsible for" describes a duty. The second version shows a result and the technical idea behind it |
| Worked on performance improvements | Reduced p95 checkout latency from 900 ms to 320 ms by removing N+1 queries and caching price lookups | It names the metric, the change and the method, all of which an interviewer can ask about |
| Used Kafka, Redis, Spring Boot | Moved order events to Kafka so that five services could consume them independently | Technology appears with a reason for using it |

If you have no exact figure, use scale instead: requests per day, number of services, team size, number of customers. Don't invent numbers, since a good interviewer will ask how you measured them.

### What changes for a tech lead

A developer's resume shows that you can build things. A tech lead's has to show that a group of people built better things because of you, and it must still show that you are technical. Include evidence of:

- **Scope:** team size, the systems you own, and which other teams depend on them.
- **Decisions:** an architectural choice you made or led, the alternative you rejected, and the result.
- **Delivery:** a project you planned and shipped across several people or teams.
- **Raising the level of others:** mentoring that led to a promotion, review or testing standards the team adopted, or interviews you conducted.
- **Current hands-on work:** at least one or two recent bullets about code or design you did yourself. A common concern about lead candidates is that they have stopped building.

<callout type="warning" title="Titles mean different things">
At a services company "tech lead" may mean coordinating delivery for a client. At a product company it usually means owning a technical area while still writing code. Describe the work, so that a reader from the other world doesn't have to guess, and keep the official title accurate, because a background check will compare it with your employer's records.
</callout>

### Tailoring

Keep one full master version. For each type of role (for example backend developer, full-stack developer, tech lead) make a variant that moves matching skills and projects to the top and cuts what doesn't support the story. Rewriting for every single application gives little further benefit, except at the few employers you want most.

## Naukri

Naukri.com is India's largest job site. Recruiters pay for **Resdex**, its searchable database of candidates, so the site brings in calls even if you never apply. A typical search combines keywords with experience, location, salary and notice period.

- **Use the words recruiters type.** Resdex keywords can be set as *any*, *all* or *exclude*. In an *all* search one missing term removes you, so list the standard name of each skill: "Spring Boot", "React.js", "System Design", "Microservices".
- **Write the headline as a search result.** "Tech Lead, 8 years, Java, Spring Boot, AWS, Kafka" is more useful than "Passionate engineer seeking opportunities".
- **Fill in every filter field:** current and expected CTC, notice period, current and preferred locations. A blank field can drop you from a filtered search.
- **State the notice period accurately.** Recruiters can filter by it and can look for people already serving notice. If you have resigned, enter your last working day, because it makes you more attractive immediately.
- **Refresh the profile regularly.** Guides consistently say that recruiters favour recently active profiles. Naukri doesn't publish how it ranks candidates, so treat exact claims about daily updates as guesses. A small real edit once a week during a search costs little.
- **Expect noise.** Many calls will be from agencies with poorly matched roles. A separate email address and phone number for the search keep this manageable.

## LinkedIn

LinkedIn matters most for product companies, GCCs and startups, whose in-house recruiters search there.

- **Headline:** role plus main technologies. The default "Software Engineer at X" wastes the most visible line.
- **Skills section:** add the standard names of the skills you want to be found for.
- **Experience:** two to four of the best bullets for each role, consistent with your resume. Recruiters compare dates and titles across the two.
- **Open to Work:** you choose the job titles, locations and start date, and LinkedIn uses them to show your profile in recruiter searches. The *Recruiters only* setting avoids the public green frame.
- **Two fields that exist only in India:** notice period and expected annual salary. LinkedIn shows them to recruiters only, whatever your Open to Work setting.

## Keeping the Search Private

| Where | What to do | What it doesn't cover |
|---|---|---|
| **Naukri** | Settings, then *Block companies*, then select your employer and any sister companies | Agencies working for your employer |
| **LinkedIn** | Set Open to Work to *Recruiters only*, and make sure your current job is marked as current, since LinkedIn uses that to hide you from your employer's recruiters | LinkedIn says it can't guarantee complete privacy. Outside agencies can still see you |
| **Resume** | Use a personal email address and phone number | Anyone it is forwarded to |

## Accuracy

Job dates, titles, pay and education are checked after the offer, and Indian employers have an unusually strong source for employment dates: your provident fund record. An overlap, a hidden short job or an inflated title may pass the interviews and then cost you the offer after you have resigned. Explain a gap or a short stint in one honest line.

## Checklist

- [ ] Page one shows role, years, main skills and strongest results without scrolling
- [ ] Every listed skill is one you can discuss for ten minutes
- [ ] Most bullets contain a result or a measure of scale
- [ ] Dates and titles match on the resume, Naukri and LinkedIn
- [ ] Text can be selected and copied from the PDF in the right order
- [ ] The file name contains your name and role
- [ ] Your current employer is blocked on Naukri
- [ ] Notice period and expected pay are filled in on both sites

## Sources

- Resume screening study: [interviewing.io, "Are recruiters better than a coin flip at judging resumes?"](https://interviewing.io/blog/are-recruiters-better-than-a-coin-flip-at-judging-resumes)
- Resume structure, bullets and ATS: Gergely Orosz at [freeCodeCamp](https://www.freecodecamp.org/news/how-to-write-a-developer-resume-recruiters-will-read/) and [Stack Overflow](https://stackoverflow.blog/2020/11/25/how-to-write-an-effective-developer-resume-advice-from-a-hiring-manager/). This is experienced opinion, not measured data.
- Open to Work, and the India-only fields: [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a507508/let-recruiters-know-you-re-open-to-work?lang=en)
- Naukri search and filters: [Resdex guide for recruiters](https://www.naukri.com/recruit/learning-center/guides/resdex) and [Resdex FAQ](https://www.naukri.com/faq/recruiter-resdex). Blocking an employer: [Naukri](https://www.naukri.com/blog/how-to-keep-job-search-confidential-on-naukri). These pages were read as search extracts, because the site blocks automated access.
- The example bullets are invented for illustration.
