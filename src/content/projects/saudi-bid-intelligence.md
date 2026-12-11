---
title: "Business Intelligence from Public Tenders: What Five Years of Awards Can Tell a Supplier"
description: "What public award data can and can't tell a supplier before it bids, tested on 63,000 Saudi government tenders from 2021–2025: a useful check on price and competition, not a price to bid."
pubDate: 2026-12-11
categories: ["Business Analytics","Research"]
graph:
  path: ["Award data", "Price to beat", "Win chance"]
  edges: [["Award data", "Rivals"], ["Award data", "Rejection risk"], ["Rivals", "Win chance"], ["Rejection risk", "Win chance"]]
card:
  role: "Business analytics · descriptive and predictive, gradient boosting"
  problem: "One bid in three on Saudi government tenders is now rejected before its price is even read, and winners typically leave 15% on the table."
  action: "From five years of public awards (63,000 tenders, 412,000 bids) I tested what a supplier can know about its rivals and the price to beat before it bids."
  outcome: "Competition and a tender's scale can be predicted; the price to bid can't. Knowing where that line sits is what makes the rest worth trusting."
---

## The Problem

Every Saudi government tender runs through Etimad, the national procurement portal, and once it is awarded the portal publishes every bid: who bid, at what price, and whether they were technically compliant. Few suppliers make use of it, and the market shows the cost:

-   **Prices are scattered.** On the same tender, the highest compliant bid was at least double the lowest in 40% of cases.
-   **Winners leave money on the table.** The median gap between the two lowest compliant bids was 15%. Where the lowest bid won, those gaps add up to SAR 36 billion over five years, 17% of the value of those contracts.
-   **Rejection is common and getting worse.** 30% of bids were rejected on technical grounds, rising to 34% in 2025. In 2025 only half of the cheapest bids won, because 35% of them were not compliant. Suppliers spent an estimated SAR 93 million buying the documents for bids that were then rejected.
-   **Competition is rising.** Bids per tender rose from 5.3 to 8.5 between 2021 and 2025, while the number of suppliers who won anything barely moved.

So the question I asked, for my MSc in Business Analytics at Aston University, was: **to what extent can public award data support reliable bid decisions for suppliers in the Saudi market?**

## A Framework for the Bid Decision

A supplier deciding whether to bid needs to know two things: what it would make if it won, and how likely it is to win. In the 1950s Lawrence Friedman wrote that down as an equation for procurement auctions, where the lowest bid wins. Adapted for Saudi tenders, where a bid must first pass a technical check, it becomes:

```
Expected profit = (Bid − Cost) × (1 − F(Bid))ⁿ × P(compliant) × P(awarded | lowest compliant)
```

-   **Bid − Cost** is the margin. Only the supplier knows its costs.
-   **(1 − F(Bid))ⁿ** is the chance of beating every rival: *n* is how many compliant rivals there will be, and *F* is how their prices are spread.
-   **P(compliant)** is the chance the bid survives the technical check.
-   **P(awarded | lowest compliant)** is the chance that the lowest compliant bid actually wins. In the data it did 80% of the time, steadily across all five years.

The equation is used as a map, not a calculator. Each term is a question a supplier has to answer, and the rival terms are the ones it can't answer from its own records. They became three predictions to test:

1.  **How many compliant rivals** will there be?
2.  **What will the lowest compliant bid** be, the price to beat?
3.  **How close will the runner-up be**, the margin between winning and losing?

## How It Was Tested

The dataset is every public competition on Etimad from 2021 to 2025: 62,979 tenders from 624 government agencies, with 411,815 bids from 28,362 suppliers. Collecting it was the first half of the work. It was frozen before analysis and kept read-only.

The test copies a supplier's real position. Models were trained on 2021–2024 and scored once on 2025, using only what is known when a tender is published: twelve details from the notice, such as its category, agency, contract duration, local-content rules and whether technical and financial offers are submitted together. Each prediction had a pass mark, fixed before 2025 was opened: it had to cut the error of a simple baseline, the typical value across all tenders, by at least 10%. Fixing the test in advance stops the analysis from drifting towards whatever looks good afterwards.

## What It Found

| Question | Error cut vs. baseline | Verdict |
|---|---|---|
| How many compliant rivals? | 12.8% | Useful signal |
| What is the price to beat? | 40.1% | Strong signal, but not precise enough to price a bid |
| How close is the runner-up? | 2.0% | No signal |

**Competition can be predicted, roughly.** Sorting 2025 tenders by predicted competition, the actual median rose from 2 compliant rivals in the lowest fifth to 7 in the highest. The category and the buying agency mattered most. The model missed the long tail of very crowded tenders, partly because competition rose sharply in 2025.

**Price separates small tenders from large ones, but no more.** The model sorted tenders by scale well: from a median price to beat of SAR 260,000 in the lowest fifth to SAR 12 million in the highest. But its typical error was 52%, against a 15% margin between first and second place. A price estimate needs to land inside that margin to help set a bid, and only 14% did.

**The margin to the runner-up can't be predicted** from what is published before bidding. The typical 15% is as good a guess as any model managed.

## What This Means for a Supplier

-   **Use the price estimate as a sense check on scale**, before paying for tender documents: is this a SAR 300,000 job or a SAR 10 million one? Don't use it to set the bid.
-   **Check rejection rates on similar tenders before buying documents.** With a third of bids now rejected, compliance is often a bigger risk than price.
-   **Expect more competition than last year.** Plan on a field of 4 or more compliant bidders in a typical tender, and more in crowded categories.

These are the checks I now run when reading KSA education tenders in my work at Pearson, and they shape the market picture I brief on. The ranking of which tenders to look at in the first place is a separate project: [A Neural Network for Finding Tenders](/project/saudi-tender-intelligence/).

## What It Can't Tell You

The data is about the market, not the supplier. What would make predictions sharp enough to price a bid is the supplier's own data: its costs, its compliance record, how often it wins when it is cheapest. A supplier's own estimate, combined with the market estimate, might be.

The archive also only shows tenders that ended in an award. Cancelled tenders don't appear, and comparing with live collection over 2025 suggests a real award rate nearer 65% than the 87% in the archive. The findings apply to tenders that go to award.

**Stack:** Python, web scraping, PostgreSQL, gradient boosting and ridge regression, out-of-time validation.
