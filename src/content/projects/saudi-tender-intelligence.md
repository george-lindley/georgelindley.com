---
title: "A Neural Network That Finds the Tenders Worth Bidding For"
description: "An AI project: a neural network recommender that ranks new Saudi government tenders for each supplier, built up experiment by experiment from simple baselines to a two-tower neural network, and scored against the tenders suppliers really bid on."
pubDate: 2026-12-11
categories: ["Data Analytics","Machine Learning","Neural Networks"]
cover: "../../assets/uploads/2026/12/two-tower-cover.jpg"
banner: "../../assets/uploads/2026/12/two-tower-banner.jpg"
card:
  role: "Data analytics · two-tower neural network, embeddings, LLM"
  problem: "A hundred new tenders a day, almost all in Arabic: for any one supplier, the few worth its time are needles in a haystack."
  action: "I trained a two-tower neural network, the architecture behind YouTube's recommendations, on who bid on what, and made it beat a hand-built ranking step by step."
  outcome: "Nearly 6 in 10 of a supplier's real bids now land in its top 100 of 13,500 open tenders, and its shortlists inform our work at Pearson."
---

## The Problem

Saudi government procurement runs through Etimad, the national tendering platform. It publishes about 100 new tenders a day, roughly 50,000 a year, almost all of them in Arabic. For a supplier, the right tenders are scattered across ministries, universities and regional directorates, and reading them all isn't realistic. Good opportunities go unseen.

The question is a recommendation problem: **for each supplier, rank the open tenders so the ones it would really bid on come first.** It is the same shape of problem as recommending videos or products, with tenders as the items and suppliers as the users.

This sits alongside a separate piece of research, [Business Intelligence from Public Tenders](/project/saudi-bid-intelligence/), which asks what a supplier can learn about a tender once it has found it.

## Version 1: Semantic Matching

The first tool, built in 2025, collects new tenders from Etimad five times a day and compares each one with an English description of what a supplier offers. Both are turned into embeddings, vectors that place texts with similar meaning close together, and searched in a vector database (Qdrant). Because the embedding model is multilingual, Arabic tenders match English descriptions without translating everything first. An LLM then writes a one-line reason for each match.

![Illustrative example with sample data: three new tenders ranked against an education product profile, each with a fit score and a one-line reason.](../../assets/uploads/2026/10/tender-matches.jpg)

It worked well enough to use. Of about 2,000 new tenders a month, it surfaced the 2–3 worth acting on, and I send the links to colleagues in my work at Pearson.

**The problem: no ground truth.** A supplier's profile came from a form, in effect *tell me what you do*. The thousands of suppliers in Etimad's bid records never filled in that form, so there was no way to rank a past year's tenders for them and check the ranking against what they really bid on. A similarity score says how alike two texts are, not whether a supplier would bid, and with nothing to test it against, nobody could say how precise it was.

## Version 2: A Neural Network That Learns from What Suppliers Bid On

Etimad also publishes who bid on what, and that history fills in the form for every supplier in it. Version 2 replaces *tell me what you do* with what each supplier has done: its profile is read from the tenders it bid on before. Because profiles and outcomes now come from the same records, the model can be trained on one period and scored on the next year against what really happened. The second version is being built as a series of lab experiments, each written up before the next one starts.

**The test.** History up to 2023 is used to rank the 13,511 open tenders of 2024 for each of 7,452 active suppliers. The truth is the tenders each supplier really bid on in 2024. Settings are chosen on 2023 and 2024 is scored once, so the result isn't tuned to the test.

**The measures.** Recall@100 is the share of a supplier's real bids found in its top 100. A second measure came from thinking about the user rather than the model: how long does the list have to be to contain 90% of a supplier's real bids? A supplier won't trust a service that misses a third of its opportunities, however good the top of the list looks.

**The steps.** Start simple, so every gain from a more complex model can be measured against something:

| Method | Recall@100 | List length for 90% |
|---|---|---|
| Random | 0.008 | 12,160 |
| The supplier's own past categories and agencies | 0.290 | 5,135 |
| + similarity to the titles it bid on before | 0.418 | 3,103 |
| + related categories and similar suppliers' bids | 0.429 | 2,770 |
| Two-tower neural network, alone | 0.468 | 1,848 |
| Two-tower, blended with the hand-built ranking | 0.514 | 1,569 |
| Two-tower with the text encoder fine-tuned, alone | 0.565 | 1,289 |
| **Fine-tuned two-tower, blended with the hand-built ranking** | **0.582** | **1,166** |

**The neural network.** The two-tower model is the architecture behind large recommender systems such as YouTube's. One tower turns each tender into a vector, from its text, agency, category, region, duration and other details. The other turns each supplier into a vector, from what it has bid on before. Training pulls each supplier towards the tenders it really bid on and away from ones it didn't, so closeness now means likely interest rather than similar wording. In a sense, version 1 was already a two-tower model, just an untrained one: both sides went through the same off-the-shelf encoder.

**What it showed.** The two-tower model and the hand-built ranking were good at different things. The hand-built ranking was better at the very top, where repeat tenders are easy to spot; the neural network was better further down, where the less obvious opportunities sit. Blended, they beat both at every list length.

**Fine-tuning the encoder.** In those runs the text encoder was frozen: the towers could re-weight its vectors but not change how it reads a tender. The next experiment let it learn from who bid on what. Against an identical model with the encoder frozen, the list needed for 90% of bids fell by a third, from 1,928 to 1,289. A tender title that means "this is for us" to someone in the trade often looks like many others to an off-the-shelf model, and training is how it learns the difference. Blended with the hand-built ranking, the best version now finds nearly 6 in 10 of a supplier's real bids in its top 100, and fits 90% of them into a list of about 22 tenders a week, down from about 53 for the best hand-built ranking.

## What It Means for a Supplier

-   **A short weekly list instead of 100 tenders a day.** About 22 tenders a week to review, with 90% of the ones you would have bid on among them.
-   **Scores you can check.** Every ranking is tested against what really happened, so a change to the model either improves the numbers or doesn't ship.

In my own work, the shortlists help me understand the KSA education market and find Arabic-language opportunities, and a year of them became a series of briefings to the Head of English Language Learning on the opportunities in KSA.

## Next Steps

-   Rerun the fine-tuned model with more seeds: the result rests on one training run.
-   Score 2025, which no experiment has seen yet.
-   Run the blended model in the live five-times-a-day collection, so the shortlist rests on the measured version.

**Stack:** Python, web scraping, multilingual embeddings (multilingual-e5, OpenAI), Qdrant, two-tower neural recommender, encoder fine-tuning (PyTorch, cloud GPU), LLM explanations, scheduled jobs.
