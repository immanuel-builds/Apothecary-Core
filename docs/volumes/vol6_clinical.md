# Volume 6: Clinical Reasoning Engine

## 1. What is this module?
This is the "Detective". Instead of starting with a medicine, it starts with a clue (A Symptom). It looks at the clues and tries to figure out which "Culprit" (Drug or Condition) might be causing the trouble.

## 2. How does it work?
Imagine you find a muddy footprint. The Detective looks at all the shoes in the house to see which one matches. If you have "Nausea" and "Dizziness", it looks for medicines that are known to leave those specific "footprints".

## 3. Internal Logic
It uses "Mapping":
1. **Collection**: It gathers all the symptoms you've noticed.
2. **Scoring**: It gives points to drugs that match the symptoms.
3. **Confidence**: It tells you how sure it is (e.g., 90% match).

## 4. Why was this approach chosen?
In the real world, patients often have symptoms first and don't know why. This module makes our system helpful for solving mysteries, not just checking lists.

## 5. Alternatives considered
We could have just shown a giant table of symptoms, but that's overwhelming. A ranked list of "Likely Culprits" is much easier to understand.

## 6. Code Walkthrough
Located in `app/services/clinical_service.py`.
- `suggest_substances()`: Searches for matches in the symptom-to-drug map.
- It returns the top 5 suggestions with "Confidence Scores".

## 7. Real-world example
A patient has "Jaundice". The Detective sees that "Paracetamol" can cause liver stress and points to it as a likely reason for the yellow skin.

## 8. Edge cases
If you enter "Superhuman Strength", the Detective will say "I've never heard of that!" because it's not in our ledger.

## 9. Performance considerations
It has to look through thousands of connections, so we keep the connections organized in a "Relational Map".

## 10. Summary
The Clinical Reasoning Engine is a medical detective that turns symptoms into answers.
