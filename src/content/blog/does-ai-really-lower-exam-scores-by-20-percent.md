---
title: "Does AI really lower exam scores by 20%?"
description: "A study of 26,811 Chinese students is being shared as proof that AI cuts exam scores by a fifth. The effect is bigger than anything homework itself is known to do, and two causal problems sit underneath it."
pubDate: 2026-12-20
categories: ["Data Analytics","Education"]
graph:
  path: ["AI use", "Exam score"]
  edges: [["Switching off", "AI use"], ["Switching off", "Exam score"]]
---

A number is doing the rounds on LinkedIn: students who use AI score 20% lower in their exams. It comes from a working paper by David Strömberg, Victor Lei and Yanhui Wu, [*The Generative AI Learning Penalty*](https://conference.nber.org/conf_papers/f240545.pdf), published in June 2026 and [widely reported](https://www.aljazeera.com/economy/2026/9/2/faster-homework-poor-exam-results-what-ai-is-doing-to-students-learning) since. I work with schools and universities on how they use AI, so it's a number I expect to hear in meetings.

## 20% is massive

In the paper's own units, a 20% fall is 1.4 standard deviations: a student starting in the middle of their year group would end up around the bottom tenth. In maths alone it's 0.84.

To see how big that is, compare it with homework itself. John Hattie's *Visible Learning* pulled together 161 studies of homework. For secondary students, doing homework has an [effect of 0.64](https://corwinvisiblelearningsolutions.sagepub.com/support/solutions/articles/7000090392-how-important-is-homework-in-the-visible-learning-research-and-is-there-a-difference-between-primary-): well above his 0.40 "hinge point", the average effect of everything he measured, so homework matters at this age. (For primary pupils it's 0.15, close to nothing.)

These students didn't stop doing homework. They spent about a third less time on it, letting AI do some of the work. By the authors' own sum, that's 2.2 to 2.8 hours a week, "a 5–6 percent reduction in total weekly study time. This is small compared to the 20 percent reduction in exam scores."

So the fall is more than twice the whole effect of doing homework, from a small cut in study time. The comparison is rough, as effect sizes from different studies always are. But a result that large warrants a closer look before it gets repeated.

## What the study found

The data is unusually good. The education bureau of one county in central China shared 30 months of records for 26,811 secondary students, nine in ten of the county's total: monthly closed-book exams, weekly homework scores, and how long each homework took on the school's online platform. In June 2025, a survey asked every student which month they first used generative AI. One in five never had.

This is the paper's main chart, redrawn:

![Line chart of monthly exam scores, where 100 is each group's score before AI, by months since the student says they started using AI, from 10 months before to 10 after. Students who never used AI stay flat at about 100 to 101 throughout. Students who started AI track them closely until the reported start month, then fall steeply over five months to about 81, a gap of about 20%, and stay there.](../../assets/uploads/2026/12/ai-penalty-exam-scores.png)

Before the month they say they started, the students who went on to use AI and the students who never did move together. Afterwards, the AI students fall for five months, then level off about 20% lower.

## Why the method is strong

The study can't compare AI users with non-users directly, because nobody decided who used AI. The students chose for themselves, and students who choose AI may differ from students who don't.

So the authors use a method called **difference-in-differences**. It compares changes rather than groups:

1. Take each AI student's change in exam scores, from before they started to after. That's the first difference.
2. Take the change for students who never used AI, over the same months. Scores drift for everyone: harder topics, exam season. That's the second.
3. Subtract one from the other. What's left is the change that comes with AI.

Anything about a student that stays the same cancels out, because it's there before and after. A naturally disciplined student is disciplined in both periods.

The method rests on one assumption: that without AI, both groups would have carried on moving in parallel. It's called **parallel trends**, and the left half of the chart is the authors' evidence for it. They add more: the two groups look alike on gender, family income, parents' jobs and earlier scores; comparing with students who hadn't started *yet* gives the same answer; and a 20% fall over six months happened to only five students who never used AI.

That deals with most of the obvious objections. What's left are two problems that this method can't reach, and both are about the moment the line breaks.

## Problem 1: something changes in the same month

Difference-in-differences protects you against things that stay the same. It can't protect you against something that changes at the same moment as the choice.

![Causal map: "Switching off", not measured, points to both "Starts AI this month" and "Exam score falls". The arrow from starting AI to the fall is dashed: it's the claim in question.](../../assets/uploads/2026/12/ai-penalty-2-same-month.png)

Picture a student who switches off: a hard term, trouble at home, a new phone. That student may start using AI to get the homework done *and* start doing worse in exams, in the same month. AI didn't cause the fall; switching off caused both. This is **confounding**: a third thing pushing on both the cause and the effect, so the two move together even if one doesn't touch the other.

The authors' answer is that falls this large are almost never seen among students who never used AI. But those students are, by definition, the ones who didn't make that choice. If switching off and starting AI tend to go together, the students it happened to are in the AI group.

## Problem 2: the start month is remembered afterwards

The chart is lined up on one date: the month each student says they started. That month came from a single survey in June 2025, looking back as far as October 2022, nearly three years, after the grades were known. Teachers asked students to check the registration date in their AI app, but, as the authors write, "we cannot observe whether they actually did so".

![Causal map: Real AI use, not measured, points to Reported start month. Falling grades also point to Reported start month, labelled "anchors the memory". The arrow from real AI use to falling grades is dashed.](../../assets/uploads/2026/12/ai-penalty-3-recalled-date.png)

If a student whose marks slipped in the spring remembers that as when they started using AI, the reported month is anchored on the fall. Line up enough students that way and you get exactly the chart above: flat until the reported month, then a drop. The authors consider dates remembered too late or too early, but not dates pinned to the fall itself.

## What points the other way

Two things suggest something real is going on, and they deserve their place here.

The entrance exams for high school and university are set and marked outside the school, anonymously and twice over. On those, AI users scored 5 to 7% lower in June 2025: a real fall, though far smaller than 20%.

And a [randomised study by Bastani and colleagues (2025)](https://www.pnas.org/doi/10.1073/pnas.2422633122) gave Turkish students an AI tool that hands out answers, by lottery, and found 17% lower scores on one maths exam. A lottery answers "who chose?" by design, so that penalty can't be a choice effect.

## What would settle it

-   **A lottery.** Randomise who gets AI, or who is encouraged to use it, as Bastani's team did.
-   **Real start dates.** App registration dates from the platforms, in place of what students remember.
-   **Outside marking.** The same before-and-after comparison on exams set and marked outside the school.

## My verdict

AI that does the homework for you probably does cost some learning. But "AI lowers exam scores by 20%" is not what this study shows. It shows that students who chose AI, dating their start from memory, scored 20% lower six months later in exams set by their own teachers, in one county in China. That's larger than the whole effect homework is known to have. How much of it is AI, and how much is whatever changed in a student's life when they started, the design can't separate.

So when this number comes up in a meeting, ask two questions: who chose, and when did they really start?

* * *

*Try the "who chose?" question yourself in the Causal Blocks level [AI and exam results](https://causalblocks.com/level/ai-exams/?open=E6), and see why a coin settles it on the [randomised trials](https://causalblocks.com/learn/randomised-trials/) and [confounding](https://causalblocks.com/learn/confounding/) pages. The paper is Strömberg, D., Lei, V. and Wu, Y. (2026), [The Generative AI Learning Penalty: Evidence from Chinese Secondary Education](https://conference.nber.org/conf_papers/f240545.pdf), CEPR Discussion Paper 21577, a working paper not yet peer-reviewed; the authors' summary is on [VoxEU](https://cepr.org/voxeu/columns/generative-ai-learning-penalty-secondary-school). The chart is redrawn from the paper's Figure 2; the causal maps are drawn in the style of [Causal Blocks](https://causalblocks.com). Homework effect sizes are from John Hattie, *Visible Learning* (2009).*
