# Volume 8: API Layer (Flask)

## 1. What is this module?
The API Layer is the "Post Office". It's the way the front of the app (what you see) talks to the back of the app (the brain). It handles sending requests and receiving answers.

## 2. How does it work?
Imagine you want a pizza. You don't go into the kitchen and cook it; you talk to the waiter. The API is the waiter. You tell it "I want the drug list," and it goes to the kitchen (The Services), gets the list, and brings it back to your table.

## 3. Internal Logic
It follows "Routes":
- `/substances`: "Get me the drug list."
- `/analyze`: "Check these drugs for a fight."
- `/simulate`: "Show me the time-travel math."

## 4. Why was this approach chosen?
Flask is a "Micro-Framework". It's like a small, efficient post office that doesn't get distracted by unnecessary paperwork. It's perfect for building clean, fast connections.

## 5. Alternatives considered
We could have used "Django", but that's like building a giant skyscraper just to house a small post office. Too much!

## 6. Code Walkthrough
Lives in `app/routes/`.
- `api.py`: All the technical data endpoints.
- `auth.py`: The security desk where people log in.
- `main.py`: The routes that show you the different rooms of the app.

## 7. Real-world example
When you type a drug name, the browser sends a quick letter to `/substances`. The API replies with a list of names that match.

## 8. Edge cases
If you ask for a drug that doesn't exist, the API sends back a "404" note—which is post-office code for "Address Not Found".

## 9. Performance considerations
The post office is very busy, so we use "Rate Limiting" to make sure one person doesn't send too many letters at once and slow down everyone else.

## 10. Summary
The API Layer is the communication hub that connects your screen to the system's intelligence.
