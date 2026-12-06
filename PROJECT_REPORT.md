# 911: Every Second Matters

## Project Report

**Course:** Introduction to Computer Science  
**Project Type:** Interactive Emergency Dispatch Simulator  
**Team Members:** Alvard Grigoryan, Anahit Torosyan, Elen Vardanyan  
**Programming Language:** Python

## 1. Introduction

When someone dials 911, the person who picks up is often the first help they reach. That dispatcher has to stay calm, work out what is happening from a frightened caller, ask the right questions, and make decisions in seconds. A small misunderstanding at that moment can change the outcome for everyone involved.

That idea inspired our project, "911: Every Second Matters." It is a console-based simulator written in Python that puts the user in the dispatcher's chair. Instead of giving players questions with obvious answers, we wanted them to slow down, read carefully, and notice the details that could change everything. Some callers are unclear, and some leave out important information. Others reveal something new halfway through the call.

## 2. Project Objectives

Our main goal was to build something interactive that shows why critical thinking, good decisions, and time management matter in an emergency. More specifically, we wanted to:

- Simulate realistic emergency calls
- Encourage users to analyze information before they act
- Show how different choices lead to different outcomes
- Raise awareness of what emergency dispatchers actually deal with
- Let users learn from consequences instead of memorizing facts

We also wanted to use what we learned in Introduction to Computer Science in a real project, not just in small exercises.

## 3. Project Description and Main Features

In the program, the user plays a 911 operator and receives a series of emergency calls. Each call comes with information from the caller, and the user has to choose a response from several options. The right choice is not always the first one that looks correct, and that is the point of the project.

**Interactive scenarios.** The simulator includes several prewritten emergencies inspired by real-life situations. Each one presents a different challenge and depends on the information the user has at that moment.

**Decision-based outcomes.** Every choice affects how a situation unfolds. Users see how their actions change the result, for better or worse.

**Multiple endings.** The final ending depends on the decisions made across all the scenarios, so the experience changes depending on how the user plays.

**Scoring system.** Users earn points based on their decisions. The score gives feedback on how well they handled the calls and gives them a reason to try again.

**Unexpected situations.** Some details seem minor at first but turn out to matter. We built the scenarios this way so users have to stay alert and not rely on assumptions.

## 4. Programming Concepts and Implementation

We built the whole project in Python using only built-in features, with no external libraries. Along the way, we used several of the core concepts from our course:

- **Loops:** They keep the program running so users can move through the simulation until they choose to exit.
- **Conditional statements:** They check the user's choices and decide which path each scenario takes.
- **Functions:** Each function handles one specific task. This keeps the code readable, easier to maintain, and free of repeated code.
- **File input and output:** The program reads information from files and saves relevant data, so not everything has to live inside the main code.
- **Error handling:** We used try-except statements to catch invalid input. Users will sometimes type something unexpected, and the program should not crash when they do.
- **Modular programming:** We split the program into smaller parts instead of one long block of code. That made debugging and making changes much easier.

## 5. Challenges and Problem-Solving

The hardest part was writing good scenarios. We wanted them to feel realistic but not so easy that the answer was obvious. Finding that balance took a lot of discussion and rewriting. Each scenario had to make players examine the details and think about what could happen next.

Organizing the decision logic was another challenge. With so many possible choices and outcomes, we had to structure our conditional statements carefully so every path led where we intended. Small mistakes in the logic could send a scenario in the wrong direction.

We also spent time thinking about unexpected input. A program should not stop working just because someone types an invalid option, so error handling became an important part of making the simulator reliable.

Overall, building this project showed us how separate concepts like functions, conditionals, and file handling fit together to make a complete application.

## 6. Conclusion

"911: Every Second Matters" is more than a question-and-answer game. It is a simulation about making thoughtful decisions when time and information are limited. Through it, we applied core Python concepts to build a program with interactive scenarios, decision-based outcomes, a scoring system, and multiple endings. We also learned a lot about organizing code, handling user input, working with files, and solving problems as a team.

The biggest lesson from the project is that the first answer that seems right is not always the right one. Sometimes the most important thing is to stop, look closely at the details, and understand the situation before acting. That is the message behind our project: Every second matters. Every decision has consequences.
