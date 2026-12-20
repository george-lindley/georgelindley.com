---
title: "Does AI really lower exam scores by 20%?"
description: "A study of 26,811 Chinese students is being shared as proof that AI cuts exam scores by a fifth. The first causal question to ask of it: who decided which students used AI?"
pubDate: 2026-12-20
categories: ["Data Analytics","Education"]
graph:
  path: ["AI use", "Exam score"]
  edges: [["Self-discipline", "AI use"], ["Self-discipline", "Exam score"]]
---

A number is doing the rounds on LinkedIn: students who use AI score 20% lower in their exams. It comes from a working paper by David Strömberg, Victor Lei and Yanhui Wu, [*The Generative AI Learning Penalty*](https://conference.nber.org/conf_papers/f240545.pdf), published in June 2026 and [widely reported](https://www.aljazeera.com/economy/2026/9/2/faster-homework-poor-exam-results-what-ai-is-doing-to-students-learning) since. I work with schools and universities on how they use AI, so it's a number I expect to hear in meetings. Before I repeat it, I want to know what it can carry.

## What the study did

The data is unusually good. The education bureau of one county in central China shared 30 months of records for 26,811 secondary students in grades 7 to 12, nine in ten of the county's secondary students: monthly closed-book exams, weekly homework scores, and how long each homework took on the school's online platform. In June 2025, a survey asked every student which month they first used generative AI.

The authors compared students before and after the month they started, against the one in five who never started. After starting, homework scores went up 18% and time spent on homework fell by 30%. Monthly exam scores fell by 20% within six months.

That's a large, clear pattern. The question is what caused it.

## Who decided who used AI?

The first thing I ask of any causal claim is the question one of the levels in [Causal Blocks](https://causalblocks.com/level/ai-exams/?open=E6), my game about causality, is built around: who decided?

If a coin had decided which students got AI, the two groups would be alike in everything except AI, and any gap in their exams would be AI's doing. That's what a randomised trial does. Here, nobody tossed a coin. The students chose for themselves, both whether to use AI and when to start.

Students who choose AI can differ from students who don't in ways that also shape their marks: self-discipline, what happens at home, how they like to study.

![Causal map: "Self-discipline, home, habits", drawn dashed because nobody measured it, points to both AI use and Exam score. A dashed arrow from AI use to Exam score is the claim in question.](../../assets/uploads/2026/12/ai-penalty-1-who-chose.png)

This is **confounding**: a third thing pushes on both the cause and the effect, so the two move together even if one doesn't touch the other. On the map it's the block at the top, dashed because the data doesn't contain it. If it's there, the 20% is partly about who these students were, not what AI did to them.

## What the authors did about it

The authors know this, and they did a lot about it. Their method is **difference-in-differences**. Rather than compare AI users with non-users at one moment, they compare each student with themselves, before and after starting, and set that change against the change for non-users over the same months. Anything about a student that stays the same, such as how disciplined they are, cancels out, because it's there before and after.

They also show that:

-   before starting, future AI users and never-users had similar exam scores, and moved in parallel. The fall begins after the reported start month;
-   the two groups look alike on gender, family income, parents' jobs and earlier exam scores, with only small differences;
-   comparing AI users with students who hadn't started *yet*, rather than with those who never did, gives similar results;
-   a fall of 20% over six months is almost unknown among students who never used AI. It happened to five of them.

That's a serious answer, and it rules out the simple version of my map. A fixed difference between the students who chose AI and those who didn't can't explain a fall that starts in the month they started.

## What change over time can't rule out

Difference-in-differences protects you against things that stay the same. It can't protect you against something that changes in the same month as the choice.

![Causal map: "Switching off", not measured, points to both "Starts AI this month" and "Exam score falls". The arrow from starting AI to the fall is dashed.](../../assets/uploads/2026/12/ai-penalty-2-same-month.png)

Picture a student who switches off: a hard term, trouble at home, a new phone. That student may start using AI to get the homework done *and* start doing worse in exams, in the same month. AI didn't cause the fall; switching off caused both.

The authors' reply is that drops this large are almost never seen among non-users. But non-users are, by definition, the students who didn't make that choice. If switching off and starting AI tend to go together, the students it happened to are in the AI group, not among the non-users.

## The start month is a choice too

There's a second choice hiding in the data: the start month itself. Students reported it in June 2025, looking back as far as October 2022, nearly three years, after their grades were known. Teachers asked them to check the registration date in their AI app, but, as the authors write, "we cannot observe whether they actually did so".

![Causal map: Real AI use, not measured, points to Reported start month. Falling grades also point to Reported start month, labelled "anchors the memory". The arrow from real AI use to falling grades is dashed.](../../assets/uploads/2026/12/ai-penalty-3-recalled-date.png)

If a student whose marks slipped in the spring remembers that as when they started using AI, the reported date is anchored on the fall. That alone would draw the pattern in the paper: flat, then a drop. The authors consider dates reported too late or too early, but not dates pinned to the fall itself.

## Who sorted the "outsourcers"?

The paper's other much-quoted finding is that the losses are concentrated among the roughly 80% of AI users who outsource their homework, measured as finishing it in under 50 minutes. AI users who spend as long on homework as non-users lose little.

![Causal map: AI use and "Effort, motivation" (not measured) both point into "Labelled 'outsourcer'", drawn as a collider. Effort points to Exam score. The arrow from AI use to Exam score is dashed.](../../assets/uploads/2026/12/ai-penalty-4-outsourcer-split.png)

But how long the homework took is something students did *after* they started AI. So the label sorts students by a result of AI use, and by whatever else drives effort. Comparing exam scores across that line doesn't compare like with like, a trap called **conditioning on a collider**. The authors say so themselves: the relationship "should not be interpreted as causal". It describes who lost most. It doesn't show that AI is harmless if you use it the right way.

## Two numbers that don't quite fit

**The dose.** By the authors' own sum, the time saved on homework is 2.2 to 2.8 hours a week, "a 5–6 percent reduction in total weekly study time. This is small compared to the 20 percent reduction in exam scores." Their explanation is that homework is unusually valuable practice, and that students who outsource it probably outsource other schoolwork too. That's possible. It's also what you would see if something other than AI was changing at the same time.

**The size.** A 20% fall is 1.4 standard deviations, in six months. Education research usually counts a fifth of a standard deviation as a large effect. The randomised study the authors compare themselves with, [Bastani et al. (2025)](https://www.pnas.org/doi/10.1073/pnas.2422633122), gave Turkish students an AI tool that hands out answers, by lottery, and found 17% lower scores on one maths exam. That study answers "who chose?" by design, and it did find a real penalty. So AI hurting learning is plausible. The question is how much of this study's 20% is AI.

## The exams the teachers didn't mark

The monthly exams were set and marked by class teachers, who also saw the homework. The paper also has the entrance exams for high school and university, set and marked outside the school, anonymously and twice over. On those, AI users scored 5 to 7% lower in June 2025: a real fall, but a much smaller one. The 18% and 24% falls in the abstract are for students who had used AI for two years or more, from a method where, in the authors' words, "we cannot show a pre-trend".

## What would settle it

-   **A lottery.** Randomise who gets AI access, or who is encouraged to use it, as Bastani et al. did.
-   **Real start dates.** App registration dates from the platforms, in place of what students remember.
-   **Outside marking only.** The same before-and-after analysis on exams set and marked outside the school.

## My verdict

Something real is probably going on. The data is large, the authors are careful, the fall starts when students say they started, and a randomised study points the same way.

But "AI lowers exam scores by 20%" is not what this study shows. It shows that students who chose AI, dating their start from memory, scored 20% lower six months on in exams set by their own teachers, in one county in China. How much of that is AI, and how much is whatever comes with choosing AI at that moment, the design can't fully separate. On exams marked outside the school, the fall is smaller.

So when this number comes up in a meeting, the question to ask is the first one: who chose?

* * *

*Try the question yourself in the Causal Blocks level [AI and exam results](https://causalblocks.com/level/ai-exams/?open=E6), and see why a coin settles it on the [randomised trials](https://causalblocks.com/learn/randomised-trials/) and [confounding](https://causalblocks.com/learn/confounding/) pages. The paper is Strömberg, D., Lei, V. and Wu, Y. (2026), [The Generative AI Learning Penalty: Evidence from Chinese Secondary Education](https://conference.nber.org/conf_papers/f240545.pdf), CEPR Discussion Paper 21577, a working paper not yet peer-reviewed; the authors' summary is on [VoxEU](https://cepr.org/voxeu/columns/generative-ai-learning-penalty-secondary-school). The causal maps are drawn in the style of [Causal Blocks](https://causalblocks.com).*
