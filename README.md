# 🔼 Higher–Lower Instagram Game (Python)

A fun terminal-based Python game where you compare Instagram accounts and guess who has more followers. Each correct answer increases your score and continues the challenge!

---

## 🎯 Game Concept

Two Instagram accounts are displayed.  
👉 Guess which one has **more followers**  
👉 Type the name **exactly as shown**  
👉 Correct answers increase your score  
👉 One account stays, a new one appears  

---

## 🧠 Python Concepts Used

✅ Functions  
✅ Loops (while)  
✅ Lists & Dictionaries  
✅ Random module  
✅ Modular programming  
✅ User input & conditionals  

---

## ⚙️ Game Logic Explained (Step-by-Step)
## 🔹 Step 1: Imports
random → choose random accounts
game_data → load Instagram data
art → display ASCII art
clear() → clear console output

## 🔹 Step 2: Functions
assign()
Randomly selects an Instagram account.
compare(p1, p2, user_input)
Compares follower counts
Returns True if user guessed correctly
play_higher_lower()
Controls the full gameplay
Tracks score
Repeats game until the user quits

## 🔹 Step 3: Gameplay Loop
✔ Displays two accounts.
✔ Takes user input.
✔ Checks correctness.
✔ Updates score.
✔ Continues or ends game.

---

## 🖼️ Screenshot
![Application Screenshot](Higher-Lower-Game/screenshot.png)

---

## 🚀 Future Improvements
👉 Add more Instagram accounts
👉 Add difficulty levels
👉 Track high scores
👉 Convert to GUI using Tkinter
