# Volume 1: System Overview

## 1. What is this module?
Imagine you are walking into a library that doesn't just hold books, but actually understands the secrets written inside them. Apothecary Core is like a master librarian who has memorized every medicine, every poison, and every herb ever discovered. It helps people understand how these things talk to each other inside the human body.

## 2. How does it work?
Think of the human body as a busy city. When you take a medicine, it's like a messenger traveling through the city. Sometimes, if you send two messengers at the same time, they might get in each other's way or cause a traffic jam. Our system maps out these paths to make sure the city stays safe.

## 3. Internal Logic
The system works in three big steps:
1. **Listening**: It takes the names of the medicines you're curious about.
2. **Thinking**: It looks into its "Great Ledger" (the database) and simulates the biological city.
3. **Explaining**: It tells you if there's a risk and why, using simple stories or deep science.

## 4. Why was this approach chosen?
We wanted to bridge the gap between old-world wisdom and new-world math. By using a "Dark Academic" style, we make the science feel like an adventure in a historical archive.

## 5. Alternatives considered
We could have made a boring spreadsheet app, but no one learns from spreadsheets. We chose an interactive, explainable graph system instead.

## 6. Code Walkthrough
The main "Brain" lives in `app/services/`.
- `InteractionService`: The one who checks for traffic jams.
- `SimulationService`: The one who predicts how long a messenger stays in the city.

## 7. Real-world example
If a researcher is looking at a new compound, they can "What-If" it into a patient's existing routine to see if the liver gets overwhelmed.

## 8. Edge cases
If a medicine is brand new and not in the books, the librarian uses "Probabilistic Thinking"—guessing based on which part of the body the medicine likes to visit.

## 9. Performance considerations
Since thinking is hard work, we use "Caching"—the librarian keeps a small notebook of recent answers so they don't have to look them up again.

## 10. Summary
Apothecary Core is an intelligent storyteller that explains the secret life of medicines inside our bodies.
