---
title: "Causal Blocks: A Causal Inference Syllabus and Game, Built with AI"
description: "Causality for Non-Statisticians: a free syllabus and game that teach causal inference to people who make decisions from data but never studied statistics. Built with a coding agent, designed through playtesting, with 49 published learning objectives."
pubDate: 2026-09-29
updated: 2026-12-16
categories: ["AI","Analytics","Education"]
link: "https://causalblocks.com/play/"
cover: "../../assets/uploads/2026/12/causal-blocks-card.jpg"
banner: "../../assets/uploads/2026/12/causal-blocks-hero.jpg"
card:
  role: "Claude Code, DoWhy, JavaScript"
  problem: "Most people who make decisions from data never studied statistics, and as AI writes more of the answers, telling cause from coincidence matters more. Almost nobody is taught it."
  action: "So I built Causality for Non-Statisticians: a syllabus of 49 published learning objectives and a game of 32 levels. A coding agent writes the code; I design the learning by playtesting."
  outcome: "All 32 levels are playable, with a kids' track alongside, and a new level takes minutes to generate, so the real work is playtesting."
---

## Solution Overview

"Correlation is not causation" is one of the first things anyone learns about data. What to do instead usually isn't taught at all. Most analytics courses teach estimation in depth, then leave students with a rule of thumb: when in doubt, control for more variables. That rule can quietly change the question being answered, or create bias that wasn't there.

Causal Blocks teaches the alternative, causal inference, to people who never studied statistics. The learner I picture is an adult who makes decisions from data at work: a manager reading a dashboard, a teacher reading research, anyone weighing a headline or a colleague's "this caused that". It now has a free syllabus, **Causality for Non-Statisticians**, with the game as the way to learn it.

Every level starts with a claim that one thing causes another, and the player works out whether it holds up, catching the characters who make fake links. Those characters are the causal roles, given personalities. The Suspect is always pushing, and the Effect is the one everybody is trying to move. Around them: Mr Confounder, a puppet master who pulls two strings at once; Messenger Boy, who carries the Suspect's message to the Effect; The Doorman, who guards the door to the data; Miss Nudge, who eggs the Suspect on; and Baby Wobble, who jiggles the Effect so it's hard to read. Anyone with no part in the story is Nobody Special. A second cast stands for the ways people get fooled: Corey Lashun, the reporter who prints a correlation as a cause; Noah Lott, the expert you're meant to believe because he's an expert; Otto Complete, a robot that never says "I don't know"; and The Crowd, who all believe it because everyone else does. Players collect them all and start spotting them in their own lives.

Why causality? A belief that runs through my career in education is that people need preparing for an increasingly uncertain future, with human skills that keep their value whatever changes. As AI writes more of the answers we read, one of those skills is judging them: is this link real, or a coincidence with a hidden cause? It started with children: I think causal reasoning deserves teaching far earlier than university, and the game has a kids' track of eight levels for playing together. Human skills are also the focus of my work in English language education at Pearson.

[![The Causal Blocks learning journey: four tracks from Easy to Expert, each ending in a rank from Data Literate to Data Scientist, with the first levels of the Easy track and two practice mini games beside each level.](../../assets/uploads/2026/12/causal-blocks-play.jpg)](https://causalblocks.com/play/)

## The Game

The game runs to 32 levels in four tracks of eight, and all of them are playable. Each track adds one thing the player does:

1. **Easy: choose the test.** Made-up puzzle worlds where the right answer is known. The player picks the fair test: run it again, flip a coin to make the groups fair, or compare like with like.
2. **Medium: explore the data.** Real data from here on. The player opens the data packet, sorts every column and finds the number before testing anything.
3. **Hard: write it down.** Messier real data, and one piece of notation per level, written down as the player goes.
4. **Expert: prove it.** Famous cases, and the full formulas behind the answer.

Each level has two short mini games beside it, to practise the idea it has just introduced on made-up examples.

## The Syllabus

A game alone has no syllabus. So I wrote one: **Causality for Non-Statisticians**, in two parts, with 49 published learning objectives.

-   **Part 1: Judging causal claims** (21 objectives, levels 1 to 16: the Easy and Medium tracks). Judging an everyday causal claim: what else could explain a link, how to test it fairly, and what a result does and doesn't show about a group and about one person. No formulas.
-   **Part 2: Reading causal arguments** (28 objectives, levels 17 to 32: the Hard and Expert tracks). Following a causal argument written in notation: reading the formulas an analyst writes, saying which question each one answers, and recognising the designs and traps behind well-known studies. No algebra: every formula is read, never derived.

Each objective uses the standard term, followed by the game's plain name for it, and links to the idea pages that explain it. Playing all 32 levels covers every objective and earns a certificate of completion. The syllabus can be downloaded as a PDF.

[![The Causality for Non-Statisticians syllabus page: Part 1, Judging causal claims, with its numbered objectives, each linked to the idea pages that explain it, and a button to start the part.](../../assets/uploads/2026/12/causal-blocks-syllabus.jpg)](https://causalblocks.com/syllabus/)

Behind the objectives are around 40 idea pages, one for each idea the syllabus covers, from confounding and reverse causation to Simpson's paradox and regression discontinuity. Each page explains the idea in plain words, shows the maths, and has its own mini game that plays right there on the page, then leads on to the level it belongs to.

[![The Confounding idea page: a plain explanation, Mr Confounder's card, a mini game that plays on the page, and more practice below.](../../assets/uploads/2026/12/causal-blocks-idea.jpg)](https://causalblocks.com/learn/confounding/)

## How It Was Built

The whole game is written by a coding agent (Claude Code, running Opus 5.5). I don't write the code. I decide what gets built and in what order, and I play every version. The order was deliberate: settle what is expensive to change first, then automate what is cheap to repeat.

1. **The interaction.** First, drawing a causal map had to feel good: dragging blocks, drawing arrows, seeing the estimate respond. Nothing else matters if that isn't fun.
2. **The steps of a level.** With drawing working, each idea got its own screen: naming the role each block plays, then a separate screen for freezing (holding a variable fixed so you compare like with like). Before any of that, an introduction and a short animation turn the dataset into a real place in the player's mind. Each level ends with a concept-checking question: a short question that shows whether the idea landed, not just whether the answer was right.
3. **Mini games.** Short games practise the main moves on made-up examples and keep the game from feeling samey.
4. **Two reference levels.** I finished two levels in full first: Heavy Pokémon (now a Hard level) and the small towns (Expert). The towns level settled the console: the data packet, the collection and the controls every level shares.
5. **The curriculum.** Then I mapped the whole game, idea by idea, to make sure everything I wanted to teach could be taught, in order, one new idea per level. That map became the syllabus's objectives.

In parallel, I had already reviewed 15 to 20 public datasets as Jupyter notebooks, each with candidate causal diagrams and DoWhy estimates, then matched them to the curriculum. Some are simplified to fewer variables so they stay playable.

Both of those workflows are now Claude Code skills: one turns a new dataset into a reviewed notebook, the other turns a notebook and a curriculum slot into a level. Generating a level takes three or four minutes. More levels is a playtesting question, not a building one.

## Where AI Helps, and Where It Doesn't

The agent is very good at building. It can try an idea in minutes, and rebuild a screen as many times as it takes. A second model (Fable) reviews the curriculum. The maths once had a track of its own; on 1 November it was folded into the Hard and Expert tracks, so every player meets the same cases and the maths arrives as notation on top of them.

What AI can't yet do well is pedagogy. It doesn't know what a beginner doesn't know, so it skips steps, uses a word before it has been taught, and puts two new ideas on one screen. Early on, one level asked players to "freeze" a variable before the game had shown them what a fair comparison looks like, and a first-time player had no idea what to do. The fix wasn't code. It was a curriculum rule, "scaffold before jargon": players now compare look-alike twins before they ever hear the word "freeze". Rules like that are written into the curriculum the agent works from, so each lesson learned in play changes every level built afterwards.

## The Playtesting Cycle

Every level goes through the same cycle before it ships:

1. **Generate.** The agent builds the level from its notebook and its slot in the curriculum.
2. **Expert play-through.** I play it as the learning designer, bringing ten years of curriculum and course design. I look for jumps in difficulty, ambiguous wording, and places where the scaffolding runs out. The Expert levels, like the ONS towns data, meant exploring the dataset with the agent: freezing different variables, watching the estimates move, and working out exactly what each character in the map was doing. I learned a great deal of causal inference this way.
3. **Cold play-through.** Someone who has never met causal inference plays it without help. Wherever they get stuck is a gap in the design, not in the player.
4. **Fold it back.** Fixes go into the level, and anything general goes into the curriculum and the skills, so the next level starts better.

The cycle is getting faster. With the two reference levels as models, new levels arrive with far less to fix.

## The Analytics Underneath

The game looks playful, but the numbers are real:

-   **DoWhy in the browser.** DoWhy, the open-source causal inference library started at Microsoft, decides what a causal map says you must control for. Its rules were ported to JavaScript, and automated tests check the port against DoWhy itself on 600 randomly generated graphs.
-   **Every answer worked out in advance.** Each level's estimates are computed ahead of time, so the game answers instantly and needs no server to do statistics.
-   **Tests that check the teaching.** Every level is tested for fairness: the right map always wins comfortably, and every trap the level sets clearly loses, so random noise can never decide a level.
-   **Built to scale.** Each level's content is served separately from the game code, so levels can later be put behind a login without touching the game.

[![The Expert level on real ONS data, Better education in small towns?: an illustrated town, the step-by-step progress bar with three solutions, and the data packet listing 1,082 towns and five variables.](../../assets/uploads/2026/12/causal-blocks-towns.jpg)](https://causalblocks.com/play/)

## Inspiration

The project started with a dataset. In July 2023 the ONS published [*Why do children and young people in smaller towns do better academically than those in larger towns?*](https://www.ons.gov.uk/peoplepopulationandcommunity/educationandchildcare/articles/whydochildrenandyoungpeopleinsmallertownsdobetteracademicallythanthoseinlargertowns/2023-07-25) The title asks a causal question; the article answers it with correlations. Drawing the causal map shows something else: the small-town advantage runs almost entirely through deprivation, and among equally deprived towns, larger ones come out ahead. That gap, between the question people want answered and the methods they are taught, is why I built Causal Blocks. The towns are now an Expert level in the game.

## What's Next

-   **Real playtest timings.** Timing beginners through each level, so the syllabus can say honestly how long each level takes.
-   **An assessment.** For each part of the syllabus, unseen scenarios with no hints and no running score, to check the objectives have been learned and not just played through.
-   **A playtesting team** across ages and backgrounds, so each level is tested by more than one beginner before it ships.
-   **The same characters, other subjects.** The cast is a way of teaching reasoning, not just statistics. The same approach could teach logical fallacies, chance and probability, or how to think about investing.

## Links

-   The syllabus: [causalblocks.com/syllabus](https://causalblocks.com/syllabus/)
-   Play the game: [causalblocks.com/play](https://causalblocks.com/play/)
-   Project site: [causalblocks.com](https://causalblocks.com)
-   Essay: [Do small towns really educate children better?](/do-small-towns-really-provide-better-education-a-uk-detective-story/)
-   Analysis and Python library: [github.com/george-lindley/causal-blocks](https://github.com/george-lindley/causal-blocks) (open source, MIT)
