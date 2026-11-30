# Week 1: Predict Before You Explain

**Friday 12/4 · 60 minutes** · Slides: [Week01_Predict_Before_You_Explain.pdf](Week01_Predict_Before_You_Explain.pdf)

## Why this goal

On the Mod 1 assessment, reading code you hadn't seen was where most points slipped, and many of us needed several hints. The **Mod 2 assessment (Friday 12/18)** asks the same thing: read code you haven't seen, find the bug, predict what it does, and say how you'd test the fix.

## What Yoodli scores

| Assessment | Yoodli goal | The piece we practice today |
|---|---|---|
| Mod 1 | Python Fundamentals Reasoning | **Traces & Predicts** |
| Mod 2 | OOP & System Design Reasoning | **Finds Bugs, Predicts & Tests** |

| Score | What Yoodli hears |
|---|---|
| 1 | Explains only after being told the result, or guesses |
| 3 | Predicts the normal path but misses a crash, a `None` or a silent wrong answer, or finds the bug only after a hint |
| 5 | Finds the bug with no hint, predicts the exact output including error types, traces line by line and names a test that proves the fix |

This habit also moves two more goals on your assessment:
- **Answer Key** checks your predictions and fixes against the key.
- **Hints Needed** drops with every hint. Reasoning out loud when you're stuck saves hints.

## The framework: Predict-First Walkthrough

| Step | What you say |
|---|---|
| 1. Read | What the code is for, in one sentence |
| 2. Predict | "I expect ___": the exact output, including any error |
| 3. Trace | Line by line, naming each value as it changes |
| 4. Fix | The line, the cause and one fix |
| 5. Test | "To prove the fix, I'd run ___ and expect ___" |

If your trace shows your prediction was wrong, say so and update it. That's a strong move.

**Stuck?** "Here's what I know… so my best guess is… next I'd check…" Interviewers often let you keep going instead of giving a hint.

## Today

1. **Diagnose together:** [exhibits/class_diagnosis_teams.py](exhibits/class_diagnosis_teams.py)
2. **Hot seat:** [exhibits/hot_seat_checkout.py](exhibits/hot_seat_checkout.py)
3. **Breakout rounds** in trios, using [feedback-checklist.md](feedback-checklist.md):

   | Round | Exhibit |
   |---|---|
   | 1 | [exhibits/exhibit_a_count_passing.py](exhibits/exhibit_a_count_passing.py) |
   | 2 | [exhibits/exhibit_b_tally.py](exhibits/exhibit_b_tally.py) |
   | 3 | [exhibits/exhibit_c_lockers.py](exhibits/exhibit_c_lockers.py) |

   Rotate roles every round: candidate, interviewer, observer. The candidate doesn't run the code until the round is over. Then run it together and fill in the `# Actual:` line.
4. **Reflect:** fill in [reflection.md](reflection.md), then push.

## You've practiced this in TIP

| TIP session | Habit | Step |
|---|---|---|
| tip-1-1, tip-1-5 | `# Prediction / # Actual / # Explanation`; "If I try this, I expect… / That tells me…" | Predict |
| tip-1-5, tip-1-7, tip-1-8 | Trace tables and `# Rule:`; "Where was it last right?" | Trace |
| tip-1-6 string fluency | Reviewing a teammate's buggy helpers | Fix |
| tip-1-4 | Test the edges: one value just inside, one just outside | Test |
| tip-1-9 | "Hold on": what goes in, and what comes out | Read |

## Before Friday 12/18

- Take the **Mod 2 practice Yoodli** (Boro Bikes). It uses the same rules as the graded assessment.
- Add two phrases to [../my-interview-playbook.md](../my-interview-playbook.md).
