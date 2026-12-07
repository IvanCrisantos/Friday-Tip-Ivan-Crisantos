# Week 2: OOP & System Design Reasoning: Explain Concepts and Code

*Explain OOP Out Loud*

**Friday 12/11 · 60 minutes** · Slides: [Week02_Explain_OOP_Out_Loud.pdf](Week02_Explain_OOP_Out_Loud.pdf)

## Why this goal

Tuesday 12/15 is the Day 2 Yoodli of the Mod 2 assessment: **Part A (new)** asks you to explain fundamental concepts, **Part B** asks about your Day 1 project and **Part C** gives you code you haven't seen. Today is a dress rehearsal for all three, with the most time on Part A.

## What Yoodli scores

**OOP & System Design Reasoning** has six sub-goals. Today we practice the three highlighted ones.

| Sub-goal | What a 5 sounds like |
|---|---|
| **Classes & Objects (today)** | **`self` is the object the method was called on** |
| **Encapsulation (today)** | **Protects only what breaks with a wrong value** |
| **Inheritance & Polymorphism (today)** | **Each subclass overrides; the loop needs no type checks** |
| System Design | Names who owns and who creates each object |
| Higher-Order Functions & Decorators | A wrapper must return the method's result |
| Finds Bugs, Predicts & Tests | Finds the bug without a hint, then tests the fix |

**Today's focus: explaining a concept**

| Score | What it sounds like |
|---|---|
| 1 | Recites a memorized phrase ("a class is a blueprint") or can't say it |
| 3 | Gives a correct definition, but no example from code and no reason it matters |
| 5 | Says it in their own words, shows it in code they wrote, and says what breaks without it |

## The framework: Say it, Show it, Why it

For a concept question ("What is ___?", "What's the difference between ___ and ___?"), these three steps happen in this order:

1. **Say it:** in your own words. "A method is a function that belongs to a class and works on one object's data."
2. **Show it:** point to code you wrote. "My `Station` class has a `dock(bike)` method that adds a bike to that station."
3. **Why it:** what it does for you, or what breaks without it. "Without it, any code could change the list, and nothing would check that the station is full."

**Show it** is the bridge to Part B: the more your examples come from your own code, the easier Part B gets.

## Match your first move to the Part

| Part | If they ask… | Lead with |
|---|---|---|
| A | "What is ___?" | **Say it, Show it, Why it** |
| B | "Walk me through what happens when…" | **Follow one action:** "When ___ calls ___, it checks ___, then ___" (more in Week 3) |
| C | "What does this code do?" | **Read:** what it's for, in one sentence |
| C | "What does it print?" | **Predict:** "I expect ___, because ___" (Week 1) |
| C | "Is there a bug?" | **Find & fix:** "Line ___ causes it. I'd change ___" |

Part C often opens with two asks at once: "Tell me what this code does, and whether you see any bugs." Answer both.

## Today

All the code is in [exhibits/](exhibits/). Its README lists the files in the order we use them.

1. **Diagnose together:** [exhibits/class_diagnosis_books.py](exhibits/class_diagnosis_books.py)
2. **Whole class practice, one panel round:** [exhibits/class_practice_bank_account.py](exhibits/class_practice_bank_account.py). Two Fellows answer (one concept, one code), two Fellows give a glow and a grow.
3. **Breakouts: panel interview**, in trios, using [feedback-checklist.md](feedback-checklist.md). Real interviews often have two interviewers who take turns; today you practice switching topics without losing your place.

   | Role | Your job |
   |---|---|
   | Candidate | Answer each question, starting with the move it asks for |
   | Panelist 1: Concepts | Ask that round's two concept cards, one at a time |
   | Panelist 2: Code | Use the [interviewer card](interviewer-cards/) for that round's exhibit and ask the code follow-ups |

   One round = concepts, silent read, code, feedback, switch (about 7 minutes). Everyone is the candidate once:

   | Round | Concept cards | Exhibit |
   |---|---|---|
   | 1 | `__init__`; class vs. instance attribute | [exhibits/exhibit_a_playlist.py](exhibits/exhibit_a_playlist.py) |
   | 2 | The underscore; `@property` | [exhibits/exhibit_b_thermostat.py](exhibits/exhibit_b_thermostat.py) |
   | 3 | `super().__init__()`; polymorphism | [exhibits/exhibit_c_tickets.py](exhibits/exhibit_c_tickets.py) |

   In a pair, one interviewer plays both panelists. The candidate doesn't run the code until the round is over.
4. **Share out** back in the main room.
5. **Reflect:** fill in [reflection.md](reflection.md) before Monday 12/14.
6. **Playbook:** in [../my-interview-playbook.md](../my-interview-playbook.md), add Say it, Show it, Why it in your own words, two phrases that worked, and one thing that helps when you're stuck.
7. **Push**, submit your repo link in the LMS, and take the 1-minute feedback survey.

Missed today, or didn't get a partner? See [Missed a session or didn't get a partner?](../grading-rubric.md#missed-a-session-or-didnt-get-a-partner). Grading is on completion: see [grading-rubric.md](../grading-rubric.md).

## Before Monday 12/14 and Tuesday 12/15

- Explain two of your Mod 2 assignments out loud: what each class owns, and one action from start to finish.
- Review your Mod 1 Yoodli feedback and redo your lowest-scoring answer.
- Reread your playbook.
