---
title: "Does AI make students worse, or does skipping homework?"
description: "A study of 26,811 Chinese students is being shared as proof that AI cuts exam scores by a fifth. My reading: the effect is real but smaller than 20%, and it comes from skipping homework rather than from AI itself."
pubDate: 2026-12-20
categories: ["Data Analytics","Education"]
graph:
  path: ["AI use", "Exam score"]
  edges: [["Switching off", "AI use"], ["Switching off", "Exam score"]]
---

A number is doing the rounds on LinkedIn: students who use AI score 20% lower in their exams. It comes from a working paper by David Strömberg, Victor Lei and Yanhui Wu, [*The Generative AI Learning Penalty*](https://conference.nber.org/conf_papers/f240545.pdf), published in June 2026. The message people take from it: use AI and become dumber.

I work with schools and universities on how they use AI, so I expect to hear this in meetings. Before I repeat it, I want to know what it really shows. My reading is that the effect is real but smaller than 20%, and that it comes from skipping homework rather than from AI itself.

## What the study found

One county in central China shared 30 months of records for 26,811 secondary students: monthly closed-book exams, weekly homework scores, and how long each homework took on the school's online platform. In June 2025, a survey asked every student which month they first used AI.

This is the paper's main chart, redrawn:

![Line chart of monthly exam scores, where 100 is each group's score before AI, by months since the student says they started using AI, from 10 months before to 10 after. Students who never used AI stay flat at about 100 to 101 throughout. Students who started AI track them closely until the reported start month, then fall steeply over five months to about 81, a gap of about 20%, and stay there.](../../assets/uploads/2026/12/ai-penalty-exam-scores.png)

The two groups move together until the month students say they started. Then the AI students fall for five months and level off about 20% lower. Their homework went the other way: scores up 18%, in a third less time.

## Too big a fall for so small a cause

A 20% drop is huge. A student starting in the middle of their year group would end up near the bottom tenth.

Yet these students didn't stop doing homework. They cut it by 2 to 3 hours a week, which the authors put at "a 5–6 percent reduction in total weekly study time". Even losing all of homework's benefit would, on John Hattie's [*Visible Learning*](https://corwinvisiblelearningsolutions.sagepub.com/support/solutions/articles/7000090392-how-important-is-homework-in-the-visible-learning-research-and-is-there-a-difference-between-primary-) figures, cost less than half a drop of that size.

So something else is probably inflating the number. There are two candidates.

## Problem 1: students chose when to start

If a coin had decided which students used AI, any gap between the groups would be AI's doing. Here, students chose for themselves, and chose when.

The authors' method, [difference-in-differences](https://causalblocks.com/learn/difference-in-differences/), handles part of this. It compares each AI student's change in scores with the change for non-users over the same months, so anything fixed about a student, like how disciplined they are, cancels out.

What it can't cancel is something that changed in the same month. And the likely reasons a student starts using AI in a particular month would lower their scores anyway:

-   **They switched off.** They fell behind or stopped trying, and reached for AI to get the homework done.
-   **Something happened at home.** Less time and energy for school.
-   **The work got harder.** A new topic they struggled with sent them to AI for help.

![Causal map: "Switching off", not measured, points to both "Starts AI this month" and "Exam score falls". The arrow from starting AI to the fall is dashed: it's the claim in question.](../../assets/uploads/2026/12/ai-penalty-2-same-month.png)

Each is a [confounder](https://causalblocks.com/learn/confounding/): a third thing that causes both AI use and falling scores. None is in the data.

## Problem 2: the start month was remembered afterwards

The chart is lined up on the month each student says they started. That comes from one survey, taken long after the fact and after their grades were known. Teachers asked students to check their AI app's registration date, but the authors can't see whether anyone did.

![Causal map: Real AI use, not measured, points to Reported start month. Falling grades also point to Reported start month, labelled "anchors the memory". The arrow from real AI use to falling grades is dashed.](../../assets/uploads/2026/12/ai-penalty-3-recalled-date.png)

If students whose marks slipped remember that time as when they started AI, the chart would show exactly this pattern: flat until the reported month, then a drop.

## A better claim

So "use AI and become dumber" goes further than the study can. But the data supports a simpler claim.

According to the authors, students who started AI and kept spending normal time on homework scored about the same as non-users. The losses come mostly from students who finished homework faster than any non-user could. For them, AI was doing the work. The hours lost were few, but the thinking lost was much greater: homework is practice, and practice someone else does for you teaches you nothing.

Two other results point the same way. Entrance exams marked outside the school show a smaller fall of 5 to 7%, a size that lost homework could plausibly explain. And a [randomised study (Bastani et al., 2025)](https://www.pnas.org/doi/10.1073/pnas.2422633122) gave students an answer-giving AI tool by lottery, with no choice involved, and found lower maths scores.

So the better claim is: **using AI to skip homework makes students do worse, because skipping homework makes students do worse.**

## What schools should take from it

Banning AI misses the point. Two things would help more:

-   **Better AI use.** Tools that give hints and ask questions rather than handing over answers.
-   **Teachers checking how students use AI.** Homework finished suspiciously fast with suspiciously high marks is a signal any homework platform can flag.

Use AI to skip the practice, and you miss what the practice was for.

* * *

*Try the ideas yourself on Causal Blocks: [difference-in-differences](https://causalblocks.com/learn/difference-in-differences/), [confounding](https://causalblocks.com/learn/confounding/) and [randomised trials](https://causalblocks.com/learn/randomised-trials/), and the level [AI and exam results](https://causalblocks.com/level/ai-exams/?open=E6). The paper is Strömberg, D., Lei, V. and Wu, Y. (2026), [The Generative AI Learning Penalty: Evidence from Chinese Secondary Education](https://conference.nber.org/conf_papers/f240545.pdf), CEPR Discussion Paper 21577, a working paper not yet peer-reviewed; the authors' summary is on [VoxEU](https://cepr.org/voxeu/columns/generative-ai-learning-penalty-secondary-school). The chart is redrawn from the paper's Figure 2. Homework effect sizes are from John Hattie, Visible Learning (2009).*
