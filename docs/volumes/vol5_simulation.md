# Volume 5: Simulation Engine (PK/PD)

## 1. What is this module?
The Simulation Engine is the "Time Machine". It doesn't just tell you what is happening *now*; it predicts what will happen in one hour, five hours, or two days. It tracks how a medicine slowly leaves the body.

## 2. How does it work?
Think of a leaking bucket. You pour water in (The Dose), and it slowly drips out through a hole in the bottom (Metabolism). Some buckets have big holes (Short Half-Life), and some have tiny holes (Long Half-Life). We calculate exactly how much "water" is left at any time.

## 3. Internal Logic
We use a "1-Compartment Model":
- **Efficiency**: Old or expired drugs are like "tired" water—they don't work as well.
- **Decay**: Concentration drops following a mathematical curve (Exponential Decay).
- **Toxicity**: As time passes, some drugs can turn into "grumpy" versions of themselves (Metabolites) that cause stress.

## 4. Why was this approach chosen?
We used math (Numpy/Scipy) because human biology follows very predictable patterns of decay. It makes our predictions "Scientific" instead of just guesses.

## 5. Alternatives considered
We could have used "Linear Decay" (dropping by the same amount every hour), but that's not how bodies work. Nature likes curves!

## 6. Code Walkthrough
Lives in `app/services/simulation_service.py`.
- `simulate_pharmacokinetics()`: The core math function.
- It takes `half_life` and `initial_dose` to build a 48-hour timeline.

## 7. Real-world example
If you take a pill at noon, the simulation shows that by 6 PM, half of it is gone, and the stress on your liver is decreasing.

## 8. Edge cases
If a drug has a half-life of 0 (impossible!), the system sets a safe default so the math doesn't break.

## 9. Performance considerations
Calculating 48 points for multiple drugs is fast, but we "Cache" the results so if you change the time slider, it feels instant.

## 10. Summary
The Simulation Engine is a time-traveling calculator that shows how medicines fade away inside you.
