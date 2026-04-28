# Volume 11: Security & Authentication

## 1. What is this module?
This is the "Guard at the Gate". Its job is to make sure only registered researchers can enter the restricted parts of the library, like the Clinical Room or the Simulation Engine. It protects your research from intruders.

## 2. How does it work?
When you log in, you show the guard your "ID" (Username) and "Secret Key" (Password). If they match his list, he gives you a "Badge" (Session Cookie) that you wear while you're in the library so you don't have to prove who you are at every door.

## 3. Internal Logic
We use high-tech security:
1. **Hashing**: We never save your real password. We turn it into a scrambled "Code" that is impossible to reverse. Even if someone stole the notebook, they wouldn't know your password!
2. **RBAC**: Different badges have different powers. A "Guest" can look but not touch. a "Student" can use the simulator. A "Professional" can use the Diagnostic Detective.

## 4. Why was this approach chosen?
Medical and pharmacological data is sensitive. We must ensure that the tools are used by people who understand the responsibility that comes with them.

## 5. Alternatives considered
We could have left it open, but that's like leaving the doors to a real laboratory unlocked. Not safe!

## 6. Code Walkthrough
- `app/routes/auth.py`: Handles the login and registration logic.
- `app/utils/auth_utils.py`: Contains the `role_required` spells that protect restricted doors.

## 7. Real-world example
A user tries to open the "Clinical Mode" without logging in. The Guard (Security Layer) sees they don't have a badge and sends them back to the Login Gate.

## 8. Edge cases
If you forget your password, the system is designed to be very strict. "No key, no entry"—safety first!

## 9. Performance considerations
Checking the badge is very fast and happens "in the background" every time you move.

## 10. Summary
Security & Authentication is the invisible shield that keeps your pharmacological research safe and organized.
