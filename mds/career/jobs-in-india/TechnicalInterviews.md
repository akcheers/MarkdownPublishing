---
icon: code
---

# Technical Interview Rounds

This note covers the rounds that test engineering ability: the online assessment, data structures and algorithms, machine coding, low-level design, system design, and the technology-specific interview common at services companies. For each one it explains what is being measured, how the round runs and how to prepare. The leadership, managerial and HR rounds are covered in [Tech Lead and Final Rounds](LeadershipAndFinalRounds.md).

## Which Rounds to Expect

| Employer | Usual technical rounds |
|---|---|
| **IT services** | One or two interviews on your stack (for example Java, Spring Boot, SQL, microservices) and your current project. Sometimes a client interview |
| **GCC** | One or two coding rounds, then system design, with questions about your stack mixed in |
| **Product company** | Online assessment or machine coding, one or two DSA rounds, low-level design, system design |
| **Startup** | A practical exercise or take-home, then a discussion of it, then system design |

Experience shifts the balance. For a senior developer, coding and design carry similar weight. For a tech lead, design and leadership usually decide the outcome, but a coding round is still likely and failing it still ends the process.

Published accounts of interview rounds come mostly from candidates and from sites that sell preparation, and companies rarely confirm them. **Ask the recruiter for the exact rounds, their length and the tools allowed.** That answer outranks anything written here.

## Online Assessment

An automated test on a platform such as HackerRank, HackerEarth or CodeSignal, typically with two or three coding problems in 60 to 90 minutes. Employers use it to reduce a large number of applicants cheaply. Referred and senior candidates sometimes skip it.

- **Scoring is by test cases.** Hidden tests check correctness and speed, and most platforms award partial credit. Submit a working brute-force solution first, then optimise it.
- **You are monitored.** Platforms record tab switches and pasted text, and may use the webcam. Close other applications and don't switch windows.
- **Practise on the platform once,** because reading input and running tests differ from LeetCode.

## Data Structures and Algorithms

A 45 to 60 minute live interview with one or two problems, usually of LeetCode medium difficulty. It measures whether you can turn an unclear problem into correct code while explaining your thinking.

<steps>
<step title="Clarify">
Restate the problem. Ask about input size, duplicates, empty input and sorted order. The input size often reveals the intended complexity.
</step>
<step title="Propose">
Describe a brute-force solution and its complexity, then a better one. Wait for the interviewer's agreement before writing code.
</step>
<step title="Code">
Write clean code with meaningful names and say what each part does. Silence prevents the interviewer from helping you.
</step>
<step title="Test">
Trace a small example and then an edge case by hand. Finding your own bug counts in your favour.
</step>
</steps>

**What to study:** arrays and strings, hash maps, two pointers and sliding windows, binary search, stacks, linked lists, trees, graphs (BFS, DFS, topological sort), heaps, and basic dynamic programming. The aim is to recognise which pattern a new problem fits. Repeating 80 to 150 problems until you can explain each approach is more useful than seeing 500 once.

## Machine Coding

Machine coding is common at Indian product companies such as Flipkart, Swiggy and Razorpay, and less so elsewhere. You receive a loosely specified problem and about 90 minutes to build a small working program, usually in your own IDE, with in-memory data and no database or user interface. A review follows, in which the interviewer runs the program, questions the design and may ask you to add a feature.

Typical problems are a parking lot, an expense splitter such as Splitwise, snakes and ladders, a rate limiter, an in-memory key-value store and a ride or meeting-room booking system.

It measures whether you can write code that a colleague could extend. Two opposite failures are common:

- **Code that works but has no design.** Everything is in one class with long conditional chains, so the follow-up feature requires a rewrite.
- **Design that doesn't work.** There is an elegant hierarchy of interfaces and nothing that runs at 90 minutes. This is the worse failure, because there is nothing to demonstrate.

### A plan for 90 minutes

| Time | Activity | Reason |
|---|---|---|
| 0–10 | Read, list the must-have features, ask questions | The gaps in the problem are deliberate |
| 10–25 | Sketch the entities, their relationships and the main service methods | Changing a sketch is cheap, changing code is not |
| 25–60 | Build the core flow end to end | You always have something that runs |
| 60–70 | Write a driver that demonstrates each feature | The reviewer sees this first |
| 70–85 | Handle invalid input, unknown IDs and duplicates | Reviewers test these |
| 85–90 | Tidy names and remove dead code | Readability is assessed |

### What reviewers look for

- Classes named after things in the problem, each with one responsibility.
- An interface wherever behaviour is likely to vary, such as pricing or matching rules, and nowhere else.
- Custom exceptions with clear messages.
- Thread safety, if you are interviewing at a senior level. Know where two requests could conflict and how you would lock.

Prepare by building five or six of the typical problems under a timer. Then return to each one and add a feature you hadn't planned for, which is what the review will do.

## Low-Level Design

Low-level design (LLD, also called object-oriented design) covers the same skills as machine coding, but as a 45 to 60 minute conversation. You produce classes, relationships and key methods in pseudocode, not a running program.

A workable order is requirements, entities and relationships, the state and methods of each class, the logic of one or two important methods, and then a trace of one scenario to verify the design. At a senior level, expect several "what if we also needed…" questions.

Know the common design patterns (Strategy, Factory, Observer, State, Decorator) and the SOLID principles, but introduce a pattern only when you can name the problem it solves. Forcing patterns in is a more frequent mistake than leaving them out.

## System Design

System design (also called high-level design, HLD) asks you to design something large, such as a payment system, a food delivery platform or a notification service, in 45 to 60 minutes. It has no single correct answer. It tests whether you can find the important requirements, choose components for reasons, and recognise what will fail.

| Stage | Time | What to produce |
|---|---|---|
| Requirements | 5 min | Three or four main functions, then the qualities that matter: scale, latency, consistency, availability |
| Core entities | 2 min | The main data objects |
| API | 5 min | The main endpoints |
| High-level design | 10–15 min | Components and data flow that satisfy each function |
| Deep dives | 10+ min | Two or three hard parts: a bottleneck, a failure, a consistency problem |

Calculate capacity only when the result will change a decision. Working out storage to two decimal places and then ignoring it wastes time.

### How the expectation rises with level

| Level | What a good answer shows |
|---|---|
| **Mid-level** | A complete design that works. The interviewer points out weak spots and you improve them |
| **Senior** | You find the weak spots yourself and compare alternatives with their costs |
| **Lead or staff** | You also question the problem statement, say what you would leave out, and cover migration from the existing system, running cost, monitoring, team ownership and risks |

A candidate who does very well at a senior standard may be offered a senior position and not a lead one. If you are aiming for a lead role, raise the lead-level topics yourself, because the interviewer may not ask.

**What to study:** caching, database indexing, replication and sharding, SQL versus NoSQL trade-offs, message queues, idempotency, consistency models, rate limiting, load balancing, and how to detect and recover from failures. Idempotency and payment flows come up often in India because so many employers handle payments. Reading about systems is not sufficient. Practise by explaining a design aloud for 45 minutes.

## Technology and Project Interviews

Services companies and many GCCs ask direct questions about the technologies on your resume. For a Java developer these include collections internals, streams, concurrency, the JVM, Spring Boot, transactions, SQL joins and indexing, and microservice communication. They also ask you to explain your current project.

- **Be ready to explain why,** not only what. "How does a HashMap handle collisions?" is often followed by "What changes if the keys are mutable?"
- **Prepare a five-minute explanation of your main project:** its purpose, architecture, your part in it, the hardest problem, and what you would change.
- **Refresh the fundamentals.** Experienced engineers fail these rounds on basic questions they haven't thought about for years.

If the role is on a client project, the client may interview you separately. Ask what the client needs, since your offer may depend on that round.

## AI Tools in Interviews

Policies are changing quickly and differ between companies, and even between rounds at one company. **Assume that AI assistance is not allowed unless you are told otherwise in writing.** Using it secretly is treated as cheating.

Some companies now run rounds in which AI is expected. Meta began piloting an AI-enabled coding round in October 2025, Canva and Shopify have said that candidates may use such tools, and Google is reported to be testing a similar round in the United States. I found no reliable evidence on how common this is in India.

These rounds assess your judgement and not the amount of code produced. You are expected to frame the problem before prompting, check the output, test it, and explain every line you keep.

Cheating has also changed the format. Several employers have added at least one **in-person round**, usually the last, to counter proxy candidates and hidden AI prompts. If you are interviewing in another city, ask early whether you will need to travel and who pays.

## Preparing Efficiently

This eight-week plan assumes a full-time job and about ten hours a week. Shorten it if your fundamentals are fresh.

<timeline>
<event date="Weeks 1–3" title="DSA patterns" icon="binary">
Four or five problems per pattern. Revise your main language in parallel.
</event>
<event date="Weeks 4–5" title="Low-level design and machine coding" icon="boxes">
Build four or five problems under a timer, then extend each one.
</event>
<event date="Weeks 5–7" title="System design" icon="network">
Two designs a week, explained aloud. Begin applying to practice companies.
</event>
<event date="Week 8 onward" title="Mock interviews and applications" icon="messages-square">
Two or three mock interviews with someone who will be critical, then apply to preferred companies. Keep solving a few problems each week.
</event>
</timeline>

- **Prepare for the employers you chose.** Machine coding practice is of little use for a services company, and an advanced graph problem is unlikely at a startup.
- **Write notes after every interview** on the same day: the questions, where you hesitated, and what you would now say. Questions repeat, within a company and across the market.
- **Interview when you are alert.** Ask for another slot if the only one offered follows a long workday. Rescheduling once, with notice, is normal.

## Sources

- Machine coding: [LLD Mastery](https://www.lowleveldesignmastery.com/blog/machine-coding-round/), [Calibrd](https://www.calibrd.com/interview-prep/flipkart-interview) and [Thita](https://thita.ai/blog/interview/flipkart-interview-questions-and-process), based on candidate reports. All three sell preparation. The 90-minute plan here combines their advice.
- System design and low-level design structure: Hello Interview, [system design](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery) and [low-level design](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/delivery).
- Senior compared with staff: [Design Gurus](https://www.designgurus.io/blog/staff-engineer-interview). Applying its staff description to tech leads is my inference.
- AI policies: [Interview Cake](https://www.interviewcake.com/ai-assisted-coding-interview), updated December 2026. In-person rounds: [The420](https://the420.in/india-tech-hiring-ai-assisted-interview-fraud/).
- Services company interviews: individual reports on Glassdoor for [Infosys](https://www.glassdoor.co.in/Interview/Infosys-Interview-E7927-RVW42110625.htm) and an [Accenture account on Medium](https://medium.com/devindepth/my-accenture-interview-experience-35-java-spring-boot-questions-you-must-know-with-answers-72d3bb2635af). This is limited evidence.
- The study plan and the number of practice problems are my recommendations and are not taken from a study.
