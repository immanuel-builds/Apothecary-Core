# Volume 7: Caching & Performance

## 1. What is this module?
This is the "Librarian's Notebook". Instead of walking all the way to the back of the library every time you ask a question, the librarian writes the answer down in a small notebook they keep in their pocket.

## 2. How does it work?
If you ask "Does A fight with B?", the librarian does the hard work once. Then, they save the answer. If you ask again one minute later, they just glance at their notebook and give you the answer instantly.

## 3. Internal Logic
We use two types of notebooks:
1. **Server Cache**: Stores complex math and database lookups on the computer.
2. **Browser Cache**: Stores your recent results right in your web browser (LocalStorage).

## 4. Why was this approach chosen?
Pharmacology involves a lot of data and math. Without a notebook, the app would feel slow and "laggy". Caching makes it feel "Intelligent" and "Instant".

## 5. Alternatives considered
We could have just hoped the computer was fast enough, but even fast computers get tired if they have to do the same work over and over.

## 6. Code Walkthrough
- **Backend**: Uses `flask-caching`. Methods are marked with `@cache.memoize`.
- **Frontend**: Uses `CacheManager` in `main.js` to save data in the browser.

## 7. Real-world example
You analyze a complex mix of 5 drugs. It takes 0.5 seconds the first time. The second time you click "Analyze", it takes 0.001 seconds!

## 8. Edge cases
If the data in the library changes, the librarian "throws away" the old notebook (Cache Invalidation) and starts a new one so they don't give you old, wrong answers.

## 9. Performance considerations
Memory is limited, so we only keep the 50 most recent answers in the notebook.

## 10. Summary
Caching is the "Short-Term Memory" that makes our system fast and responsive.
