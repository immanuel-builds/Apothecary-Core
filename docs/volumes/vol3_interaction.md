# Volume 3: Interaction Engine

## 1. What is this module?
The Interaction Engine is the "Referee". When two different medicines enter the body at the same time, the Referee watches closely to see if they start a fight. It makes sure we know if they are going to work together or cause trouble.

## 2. How does it work?
Imagine two children trying to play with the same toy. If they both want it, they might start pulling on it. The Interaction Engine knows which drugs want the same "toys" (enzymes or receptors) in the body and warns us before they start pulling.

## 3. Internal Logic
The Referee uses two methods:
1. **The Rulebook**: It looks in its memory to see if someone already wrote down that these two drugs fight.
2. **Pathways**: It looks at the "Maps" of the body. If both drugs are headed to the Liver to be processed, it predicts a traffic jam even if it hasn't seen this specific pair before.

## 4. Why was this approach chosen?
We combined "Deterministic Rules" (known facts) with "Probabilistic Thinking" (smart guesses). This way, the Referee is never truly stumped.

## 5. Alternatives considered
We could have just used a simple list, but a list is static. Our engine is dynamic—it "thinks" about the biology.

## 6. Code Walkthrough
Located in `app/services/interaction_service.py`.
- `analyze_multi_drug()`: The main meeting where all drugs are checked against each other.
- It returns a "Risk Score" from 0% (Friends) to 100% (Enemies).

## 7. Real-world example
If you enter "Aspirin" and "Warfarin", the engine sees they both affect blood clotting and raises a red flag for "High Risk".

## 8. Edge cases
If only one drug is entered, the engine says "One person can't have an argument!" and waits for more input.

## 9. Performance considerations
It checks every possible pair. For 3 drugs, that's 3 checks. For 10 drugs, it becomes many more! We keep it fast by using smart math.

## 10. Summary
The Interaction Engine is the smart referee that keeps medicines from fighting inside you.
