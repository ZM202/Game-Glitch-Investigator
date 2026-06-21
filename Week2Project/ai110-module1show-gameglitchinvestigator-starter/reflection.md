# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- What did the game look like the first time you ran it?
- List at least two concrete bugs you noticed at the start  
  (for example: "the hints were backwards").

**Bug Reproduction Log**

Document at least 3 bugs you found. Add rows as needed.

| Input | Expected Behavior | Actual Behavior | Console Output / Error |
|-------|-------------------|-----------------|------------------------|
It seems to be working fine the first time when I run it. I guess it was 45, the hint was saying go higher. I looked at developer debugger info and saw the answer as 100, then entered as 100, it’s showing as correct.

The second time, I chose “hard” instead of “normal” for the game and it appears the hint was stating incorrectly. I guessed 31 and showed it as “go lower” for hints. I guessed 20, still telling me “go lower” and I couldn’t tell if the prompt was even changing. I clicked too many times and the game was over. The actual answer is 73. 

Bug #1: The hint was incorrect. Giving backward information.

Bug #2: The button “New Game” didn’t appear to be working. After I finished winning the game, I clicked on a new game, it kept giving me the message “You already won. Start a new game to play again.” Even though I already clicked several times, it doesn’t seem to be working. 

Bug #3: The answer was given developer debug info but if I input the wrong number on purpose and tried to change the difficulty of the level, the answer remains the same. The answer should have been changed if the user tried to change the difficulty of the level.

Input
Expected Behavior
Actual Behavior
Console Output/Error


31
Provide the correct hint about whether the guess should be higher or lower.
Hint provided incorrect information. It stated to go lower, even though the correct answer was 73. 
“Go Lower”

Pressing “New Game” Button
The new game will start
The new game never started. The message kept displaying as “ “You already won. Start a new game to play again.” but never show a new game. 
 “You already won. Start a new game to play again.”

Changing game difficulty level
The correct answer will change since the difficulty level was changed.
The answer is still the same, if you answer incorrectly and try to change the difficulty level during the game. 

Providing incorrect hints. 






---

## 2. How did you use AI as a teammate?

I mainly used ChatGPT for AI previously. But for this class, I used Claude for the assignment. I haven’t used Claude before coding. It’s interesting to see AI can read through files and be able to spot the bugs. I was surprised to see AI was able to spot more bugs.

When I asked the AI whether any bugs that AI found weren't actual bugs. AI seems to be doubling on one of the actual bugs related to changing game difficulty level doesn’t reset the actual correct number. 

---

## 3. Debugging and testing your fixes

I noticed that the main issues of the app needed to be fixed. For example I even went back and had to communicate with Claude after running the game realizing that starting new game doesn't erase previous input. In order to get the fresh start, having no number when starting new game was important without confusing the players.


---

## 4. What did you learn about Streamlit and state?


I never heard of streamlit and having to experience running when working on this project was a great learning experience. 

---

## 5. Looking ahead: your developer habits

I do want to revisit this project again at the end of the course to see what else am I missing or could have done better. I think it will be helpful for me. At this moment, I might not even seeing it everything and when at the end of the course will be able to understand better. 
