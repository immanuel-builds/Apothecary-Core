# Volume 2: Database & Data Modeling

## 1. What is this module?
Think of this as the "Brain's Memory". It's a giant, organized notebook where we store everything we know about drugs, symptoms, and the great doctors of the past. Without this memory, our librarian (the app) wouldn't know a life-saving herb from a dangerous poison.

## 2. How does it work?
We use a "Relational Database". Imagine a set of Lego sets. Each set (Table) has its own pieces (Data), but they all have little bumps and holes that let them click together. For example, a "Drug" piece can click into an "Interaction" piece to show how it behaves with others.

## 3. Internal Logic
We have several specialized notebooks (Tables):
- **Substances**: Names and properties of every compound.
- **Interactions**: Rules about which compounds shouldn't play together.
- **Symptoms**: Signs that someone might be feeling unwell.
- **Scholars**: The stories of the people who discovered these secrets.

## 4. Why was this approach chosen?
We used SQLite because it's like a pocket notebook—light, fast, and easy to carry around. It doesn't need a giant server to work, which makes it perfect for our intelligence assistant.

## 5. Alternatives considered
We looked at giant industrial databases (PostgreSQL), but that's like using a semi-truck to carry a single book. Too heavy for what we need right now.

## 6. Code Walkthrough
The logic lives in `app/models/models.py`.
- `Substance` class: Defines what a drug is (name, category, etc.).
- `Interaction` class: Connects two drugs and explains their "argument".

## 7. Real-world example
When you search for "Warfarin", the app looks in the "Substances" notebook, finds its ID, and then checks the "Interactions" notebook to see who it has a "grudge" against.

## 8. Edge cases
If we find a duplicate name, the database is trained to say "Wait, I already know this person!" to prevent confusion.

## 9. Performance considerations
We use "Indexes"—like the index at the back of a book—so the librarian doesn't have to read every page to find one name.

## 10. Summary
The database is the organized memory that powers every thought our system has.
