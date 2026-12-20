---
title: "Does AI make students worse, or does skipping homework?"
description: "A study of 26,811 Chinese students is being shared as proof that AI cuts exam scores by a fifth. The effect is bigger than anything homework itself is known to do, the students chose AI themselves, and the better claim is a simpler one: doing less homework costs you."
pubDate: 2026-12-20
categories: ["Data Analytics","Education"]
graph:
  path: ["AI use", "Exam score"]
  edges: [["Switching off", "AI use"], ["Switching off", "Exam score"]]
---

A number is doing the rounds on LinkedIn: students who use AI score 20% lower in their exams. It comes from a working paper by David Strömberg, Victor Lei and Yanhui Wu, [*The Generative AI Learning Penalty*](https://conference.nber.org/conf_papers/f240545.pdf), published in June 2026 and [widely reported](https://www.aljazeera.com/economy/2026/9/2/faster-homework-poor-exam-results-what-ai-is-doing-to-students-learning) since. The message people take from it is simple: use AI and become dumber.

I work with schools and universities on how they use AI, so it's a claim I expect to hear in meetings. Before I repeat it, I want to know how big it is, what caused it, and what it actually says.

## 20% is massive

Education researchers measure effects in **effect sizes**: the difference between two groups' average scores, divided by how spread out the scores are (the standard deviation). An effect size of 1 means the average student in one group scores one standard deviation higher than the average student in the other. Because it's in units of spread, not marks, you can compare effects across different tests.

John Hattie's *Visible Learning* pulled together 161 studies of homework. For secondary students, the age of the students in this study, doing homework has an [effect size of 0.64](https://corwinvisiblelearningsolutions.sagepub.com/support/solutions/articles/7000090392-how-important-is-homework-in-the-visible-learning-research-and-is-there-a-difference-between-primary-). In plain terms, the average student who does homework scores higher than about three quarters of students who don't. That's well above Hattie's "hinge point" of 0.40, the average effect of everything he measured. Homework matters at this age.

The paper reports its 20% in the same units: 1.4 standard deviations. A student starting in the middle of their year group would end up around the bottom tenth.

So the two numbers can be compared, roughly. Effect sizes from different studies never line up perfectly: Hattie's come from many tests in many countries, this one from one county's exams. But the comparison is striking. If homework as a whole is worth 0.64, then even a student who got no benefit from homework at all would, on Hattie's numbers, lose about 0.64. In this paper's units that's about a 9% fall, not 20%.

And these students didn't stop doing homework. They spent about a third less time on it: around 20 minutes less per assignment, or 2.2 to 2.8 hours a week. But they study 42 to 44 hours a week in all, 35 of them in class. So, by the authors' own sum, the cut is "a 5–6 percent reduction in total weekly study time. This is small compared to the 20 percent reduction in exam scores."

A fall more than twice the size of homework's whole effect, from a small cut in study time, warrants a closer look.

## What the study found

The data is unusually good. The education bureau of one county in central China shared 30 months of records for 26,811 secondary students, nine in ten of the county's total: monthly closed-book exams, weekly homework scores, and how long each homework took on the school's online platform. In June 2025, a survey asked every student which month they first used generative AI. One in five never had.

This is the paper's main chart, redrawn:

![Line chart of monthly exam scores, where 100 is each group's score before AI, by months since the student says they started using AI, from 10 months before to 10 after. Students who never used AI stay flat at about 100 to 101 throughout. Students who started AI track them closely until the reported start month, then fall steeply over five months to about 81, a gap of about 20%, and stay there.](../../assets/uploads/2026/12/ai-penalty-exam-scores.png)

Before the month they say they started, the students who went on to use AI and the students who never did move together. Afterwards, the AI students fall for five months, then level off about 20% lower.

## Who chose to use AI?

The first question I ask of any causal claim is: who decided who got the treatment? If a coin had decided which students used AI, the two groups would be alike in everything except AI, and any gap would be AI's doing. That's a randomised trial.

Here, nobody tossed a coin. The students chose for themselves, both whether to use AI and when to start. So the real question is: what made a student start?

## Difference-in-differences, and the assumption it rests on

The authors know the students chose, and they use a method built for exactly this: [**difference-in-differences**](https://causalblocks.com/learn/difference-in-differences/). It's a before-and-after with a comparison group:

1. Take each AI student's change in exam scores, from before they started to after.
2. Take the change for students who never used AI, over the same months. Scores drift for everyone: harder topics, exam season.
3. Subtract the second change from the first. What's left is the change that comes with starting AI.

Its strength is that anything about a student that stays the same cancels out, because it's there before and after. A naturally disciplined student is disciplined in both periods; a student from a well-off home is from a well-off home in both. Most of the obvious answers to "who chose?" are fixed traits like these, and the method removes them.

It rests on one assumption, called **parallel trends**: without AI, the AI students' scores would have carried on moving in step with the non-users'. The never-users' line stands in for what would have happened anyway. You can never see that directly, because the AI students did start. What you can check is whether the two groups moved in step *before*, and the left half of the chart shows they did. The authors add more checks: the groups look alike on gender, family income, parents' jobs and earlier scores; comparing with students who hadn't started *yet* gives the same answer; and a 20% fall in six months happened to only five students who never used AI.

But parallel trends before the start doesn't prove parallel trends after. The assumption breaks if something else changed for the AI students at the moment they started. And that is where the trouble is.

## The problems difference-in-differences can't reach

### 1. Something changed in the same month

Think about what makes a student start using AI in a particular month. Some of the likely reasons would also lower their exam scores, whatever AI did:

-   **They switched off.** Lost interest, fell behind, stopped trying, and reached for AI to get the homework done.
-   **Something happened at home.** A family problem, a move, an illness: less time and less energy for school.
-   **Work got harder.** A new topic they found hard, or a step up in difficulty, sending them to AI for help.
-   **They got a phone of their own.** More access to AI, and more distraction.
-   **They changed class or teacher.** A different teacher, a different standard of marking.

![Causal map: "Switching off", not measured, points to both "Starts AI this month" and "Exam score falls". The arrow from starting AI to the fall is dashed: it's the claim in question.](../../assets/uploads/2026/12/ai-penalty-2-same-month.png)

Each of these is a **confounder**: a third thing that pushes on both the cause and the effect, so the two move together even if one doesn't touch the other. None of them is in the data. And because each one changes at the same moment as the choice, difference-in-differences doesn't cancel it: it's not there before, and it is there after.

The authors' answer is that falls this large are almost never seen among students who never used AI. But those students are, by definition, the ones who didn't make that choice. If switching off and starting AI tend to go together, the students it happened to are in the AI group.

### 2. The start month was remembered afterwards

The whole chart is lined up on one date: the month each student says they started. That month came from a single survey in June 2025, looking back as far as October 2022, nearly three years, after the grades were known. Teachers asked students to check the registration date in their AI app, but, as the authors write, "we cannot observe whether they actually did so".

![Causal map: Real AI use, not measured, points to Reported start month. Falling grades also point to Reported start month, labelled "anchors the memory". The arrow from real AI use to falling grades is dashed.](../../assets/uploads/2026/12/ai-penalty-3-recalled-date.png)

If a student whose marks slipped in the spring remembers that as when they started using AI, the reported month is anchored on the fall. Line up enough students that way and you get exactly the chart above: flat until the reported month, then a drop. The authors consider dates remembered too late or too early, but not dates pinned to the fall itself.

## A better claim

So "use AI and become dumber" goes further than the study can. But there is a claim in here that the evidence does support, and it's a simpler one.

What changed when these students started AI is that they did less of their homework themselves: the time they spent on it fell by a third, while their homework scores went *up* 18%. AI was doing the work. The authors' own conclusion points the same way: the losses are "mostly driven by" the students who finish homework faster than any non-user could, and AI users who keep spending normal time on homework "achieve similar exam scores". (That split isn't a clean causal comparison either, as the authors say, but it fits.)

So how can a few hours a week cost so much? The likely answer is that the minutes understate what was lost. The survey never asked students what they used AI *for*: copying answers, getting explanations or checking their work. It asked only when they started, which tools, which subjects and how many hours a week. But the homework data gives a strong hint. Students who finished in 20 to 50 minutes got very high homework marks and very low exam marks, a pattern the authors call "entirely consistent with homework outsourcing". The time that was left was probably spent copying, not thinking. And homework is unusually valuable time: practice, where you retrieve and apply an idea yourself, teaches more than the same time spent re-reading. Students who outsource their weekend homework probably outsource smaller tasks and classwork too. The thinking fell by far more than the time did.

Put that together with Hattie, and the better claim is this: **using AI to do less homework makes students do worse, because doing less homework makes students do worse.** That's not new. Homework works because it's practice, and practice someone else does for you doesn't teach you anything.

Two other results fit this reading. The entrance exams for high school and university, set and marked outside the school, anonymously and twice over, show a fall of 5 to 7%: in the range Hattie's numbers would predict for losing homework's benefit, and far from 20%. And a [randomised study by Bastani and colleagues (2025)](https://www.pnas.org/doi/10.1073/pnas.2422633122), which gave Turkish students an AI tool that hands out answers, by lottery, found lower scores on a maths exam taken without it: the same story, with no choice involved.

## What schools should take from it

If the problem is AI replacing the work, the answer isn't banning AI. It's:

-   **Better AI use.** Tools and habits that keep students doing the thinking: AI that asks questions, gives hints and checks work, rather than handing over answers.
-   **Teachers checking how students use AI.** This study's own data shows how: students outsourcing their homework finished it faster than any student who never used AI, with suspiciously high marks. A school platform that records homework time can flag that.
-   **Exams that still need the practice.** Closed-book tests show what a student can do without the tool, which is what homework is meant to build.

Not "use AI and become dumber". Use AI to skip the practice, and you miss what the practice was for.

## What would settle it

-   **A lottery.** Randomise who gets AI, or who is encouraged to use it, as Bastani's team did.
-   **Real start dates.** App registration dates from the platforms, in place of what students remember.
-   **Outside marking.** The same before-and-after comparison on exams set and marked outside the school.
-   **Ask how, not just whether.** Ask students what they actually use AI for, or look at what they type into it, so copying can be told apart from asking for an explanation.

* * *

*Try the ideas yourself on Causal Blocks: [difference-in-differences](https://causalblocks.com/learn/difference-in-differences/), [confounding](https://causalblocks.com/learn/confounding/) and [randomised trials](https://causalblocks.com/learn/randomised-trials/), and the level [AI and exam results](https://causalblocks.com/level/ai-exams/?open=E6). The paper is Strömberg, D., Lei, V. and Wu, Y. (2026), [The Generative AI Learning Penalty: Evidence from Chinese Secondary Education](https://conference.nber.org/conf_papers/f240545.pdf), CEPR Discussion Paper 21577, a working paper not yet peer-reviewed; the authors' summary is on [VoxEU](https://cepr.org/voxeu/columns/generative-ai-learning-penalty-secondary-school). The chart is redrawn from the paper's Figure 2; the causal maps are drawn in the style of [Causal Blocks](https://causalblocks.com). Homework effect sizes are from John Hattie, Visible Learning (2009).*
