# Science Duel

A two-player science quiz battle for one shared screen. Each player answers their own multiple-choice questions at the same time while their creatures fight in the arena.

**Play:** https://caudroing-png.github.io/science-duel/

## Rules
- Correct answer: +10 points and an attack.
- 5 correct in a row: SUPER COMBO, +30 bonus (again every 5 in a row).
- Wrong answer or time out: the opponent gets +10 and your streak resets.
- Points drain the rival's health. Win by K.O., or by the higher score when the match clock ends.

Players choose units and sections from the junior science textbooks (Units 7–14). Keys: Player 1 `1`–`4`, Player 2 `7`–`0`.

## Editing questions
Questions live in `src/q1.js` … `src/q4.js`, one per line:
`question|correct answer|wrong|wrong|wrong|explanation`

Rebuild `index.html` from the repository root with `python3 src/build.py`.
