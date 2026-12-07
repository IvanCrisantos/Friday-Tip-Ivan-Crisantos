# Week 3: Technical Ownership: How It Works

*Follow One Action*

**Friday 1/15 · 60 minutes** · Slides: [Week03_Follow_One_Action.pdf](Week03_Follow_One_Action.pdf)

## Why this goal

Every project deep dive, in a Yoodli or a partner interview, asks some version of "Walk me through what happens when…". Technical Ownership counted for 40% of your Mod 2 Yoodli. Today you practice explaining how your own code works, step by step, and saying "I" for what you wrote.

## What Yoodli scores

**Technical Ownership** has four sub-goals. Today we practice the two highlighted ones.

| Sub-goal | What a 5 sounds like |
|---|---|
| **How It Works (today)** | **Walks through what happens, step by step, when a user acts** |
| **Personal Contribution (today)** | **Says "I" for the specific pieces they wrote** |
| Technical Decisions | Names a choice, the alternative and why (Week 4) |
| Technical Challenge | Symptom, cause, fix and how they confirmed it (Week 5) |

**Today's focus: How It Works**

| Score | What Yoodli hears |
|---|---|
| 1 | Lists features only ("users can log in") |
| 3 | Describes the main flow with gaps or hand-waving |
| 5 | Walks through what happens step by step when a user acts, in their own words |

## The framework: Follow One Action

Pick one thing a user does and follow it through your code. These five steps happen in this order when the code runs:

| Step | What you say |
|---|---|
| 1. **Trigger** | "When the user ___" |
| 2. **Object** | "The ___ object handles it, because it owns ___" |
| 3. **Method** | "It calls ___()" |
| 4. **Check** | "It checks ___ first. If that fails, ___" |
| 5. **State change** | "So now ___ is different" |

It builds on PEDAC's "Hold on" (tip-1-9): what goes in (the trigger) and what comes out (the state change), for one action.

**Say "I"** at each step you wrote: "I put `adopt` on `Shelter` because the shelter owns the pets." Day 1 came with starter code, so say "I wrote ___" for your part and "the starter code gave ___" for the rest.

**Follow-ups point to a step.** "Which class handles that?" means you skipped Object. "What if the input is wrong?" means you skipped Check. Answer that step, then keep walking. State change is the step people skip most.

## Today

1. **Diagnose together:** [exhibits/class_diagnosis_shelter.py](exhibits/class_diagnosis_shelter.py)
2. **Whole class practice:** two Fellows follow one action in their own Day 1 project (screen share); two Fellows give a glow and a grow; everyone else types the five steps in the chat.
3. **Breakout 1: Game tape review** (pairs, about 12 minutes). Athletes watch game tape; hearing your exact words beats remembering them.
   1. **Find it:** open your Mod 2 Day 2 Yoodli at [app.yoodli.ai](https://app.yoodli.ai) and find a Part B answer about how your project works.
   2. **Replay:** read your answer out loud, word for word.
   3. **Score:** your partner scores it 1, 3 or 5 and names the missing step.
   4. **Redo:** answer again with Follow One Action, then one glow, one grow. Switch.
4. **Breakout 2: Map it back** (trios, about 4 minutes each), using [feedback-checklist.md](feedback-checklist.md).
   1. **Pick:** the candidate picks one action in their Day 1 project.
   2. **Walk:** the candidate follows it, screen shared.
   3. **Map:** the mapper types the five steps as they hear them, leaving a blank for any step they didn't hear.
   4. **Read back:** the mapper reads it back: "Here's what I heard…"
   5. **Fill gaps:** the interviewer asks about each blank. Switch.
5. **Share out** back in the main room.
6. **Reflect:** fill in [reflection.md](reflection.md).
7. **Playbook:** in [../my-interview-playbook.md](../my-interview-playbook.md), add Follow One Action in your own words, two phrases that worked, and one thing that helps when you're stuck.
8. **Push**, submit your repo link in the LMS, and take the 1-minute feedback survey.

**No Day 1 project or Yoodli recording?** Use [exhibits/fallback_gym_checkin.py](exhibits/fallback_gym_checkin.py) for both breakouts.

Missed today, or didn't get a partner? See [Missed a session or didn't get a partner?](../grading-rubric.md#missed-a-session-or-didnt-get-a-partner). Grading is on completion: see [grading-rubric.md](../grading-rubric.md).
