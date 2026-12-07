# Week 3: Technical Ownership: How It Works

*Follow One Action*

**Friday 12/18 · 60 minutes** · Slides: [Week03_Follow_One_Action.pdf](Week03_Follow_One_Action.pdf)

## What you fill in

| File | What to do | When |
|---|---|---|
| [reflection.md](reflection.md) | Your replay and redo (before and after), your map from Map it back, the feedback you got and gave, and your 1/3/5 for How It Works and Personal Contribution at the start and end | Before you leave for break |
| [../my-interview-playbook.md](../my-interview-playbook.md) | Add Follow One Action in your own words, two phrases that worked, one thing that helps when you're stuck | Before you leave |
| LMS | Commit, push and submit your repo link | Before you leave for break |
| Feedback survey | The 1-minute survey linked on the last slide | Before you leave |

Keep the [slides PDF](Week03_Follow_One_Action.pdf) open in breakouts: the example action, follow-ups and checklist are in it.

## Why this goal

Every project deep dive, in a Yoodli or a partner interview, asks some version of "Walk me through what happens when…". Technical Ownership counted for 40% of your Mod 2 Assessment Day 2 Yoodli. Today you practice explaining how one action works, step by step, and saying "I" for what you wrote. You don't need your own project: an example action works for every activity.

## What Yoodli scores

**Technical Ownership** has four sub-goals. Today we practice the two highlighted ones.

| Sub-goal | What a 5 sounds like |
|---|---|
| **How It Works (today)** | **Walks through what happens, step by step, when a user acts** |
| **Personal Contribution (today)** | **Says "I" for the specific pieces they wrote** |
| Technical Decisions | Names a choice, the alternative and why (Week 4) |
| Technical Challenge | Symptom, cause, fix and how they confirmed it (Week 5) |

**Today's focus: How It Works.** Rate yourself now (1, 3 or 5) and again at the end of the session.

| Score | What Yoodli hears |
|---|---|
| 1 | Lists features only ("users can log in") |
| 3 | Describes the main flow with gaps or hand-waving |
| 5 | Walks through what happens step by step when a user acts, in their own words |

**Today's focus: Personal Contribution.** Rate yourself on this one too.

| Score | What Yoodli hears |
|---|---|
| 1 | Says "we" throughout, or can't name what they wrote |
| 3 | Names their part in general terms ("I did the backend") without specifics |
| 5 | Uses "I" for specific pieces they wrote, and says what the starter code or teammates did |

## The framework: Follow One Action

Pick one thing a user does and follow it through the program. These five steps happen in this order when the code runs:

| Step | What you say |
|---|---|
| 1. **Trigger** | "When the user ___" |
| 2. **Object** | "The ___ object handles it, because it owns ___" |
| 3. **Method** | "It calls ___()" |
| 4. **Check** | "It checks ___ first. If that fails, ___" |
| 5. **State change** | "So now ___ is different" |

It builds on PEDAC's "Hold on" (tip-1-9): what goes in (the trigger) and what comes out (the state change), for one action.

**Part B: Say "I"** at each step you wrote when it's your own project. The Mod 2 Assessment Day 1 project came with starter code, so say "I wrote ___" for your part and "the starter code gave ___" for the rest.

## Example action: a member checks in at the gym

No code or project needed. This is what Follow One Action sounds like:

1. **Trigger:** A member types their name to check in.
2. **Object:** The `Gym` object handles it, because it owns the members.
3. **Method:** It calls `check_in(name)`.
4. **Check:** Are they a member, with visits left? If not, it refuses and nothing changes.
5. **State change:** So now they have one fewer visit.

**Your turn, pick one:** a rider checks out a bike, a reader borrows a book, a shopper adds an item to a cart, or any action from a project you built. The same gym action in code is in [exhibits/fallback_gym_checkin.py](exhibits/fallback_gym_checkin.py) (optional).

**Follow-ups point to a step.** "Which class handles that?" means you skipped Object. "What if the input is wrong?" means you skipped Check. Answer that step, then keep walking. State change is the step people skip most.

## Today

1. **Diagnose together** on given code (so no "I" here): [exhibits/class_diagnosis_shelter.py](exhibits/class_diagnosis_shelter.py)
2. **Whole class practice, Map it back together** (same steps as Breakout 2): two Fellows follow one action (from a project they built, or from the example list), everyone else types the five steps in the chat, the instructor asks about one blank, and two Fellows give a glow and a grow.
3. **Breakout 1: Replay and redo** (**2 per room**, about 12 minutes). Roles: Candidate and Scorer; A to Z by first name, the Candidate goes first. Hearing your exact words beats remembering them.
   1. **Find it:** open your Mod 2 Assessment Day 2 Yoodli at [app.yoodli.ai](https://app.yoodli.ai) and find a Part B answer. No recording? Answer "Walk me through what happens when…" about an action from the example list, then redo it.
   2. **Replay:** read your answer out loud, word for word.
   3. **Score:** the Scorer scores it 1, 3 or 5 and names the missing step.
   4. **Redo:** answer again with Follow One Action, then one glow, one grow. Switch.
4. **Breakout 2: Map it back** (**new rooms of 3**, about 4 minutes each), using [feedback-checklist.md](feedback-checklist.md). Assign roles A to Z by first name: candidate, interviewer, mapper; rotate each round. Questions and the example action are also in the [deck PDF](Week03_Follow_One_Action.pdf).
   1. **Pick:** the candidate picks an action: from a project they built, or from the example list.
   2. **Walk:** the candidate follows it out loud, step by step.
   3. **Map:** the mapper types the five steps as they hear them, leaving a blank for any step they didn't hear.
   4. **Read back:** the mapper reads it back: "Here's what I heard…"
   5. **Fill gaps:** the interviewer asks about each blank. Switch.
5. **Share out** back in the main room, and rate yourself again on both How It Works and Personal Contribution (1, 3 or 5).
6. **Reflect:** fill in [reflection.md](reflection.md) before you leave for break.
7. **Playbook:** in [../my-interview-playbook.md](../my-interview-playbook.md), add Follow One Action in your own words, two phrases that worked, and one thing that helps when you're stuck.
8. **Push**, submit your repo link in the LMS, and take the 1-minute feedback survey.

Missed today, or didn't get a partner? See [Missed a session or didn't get a partner?](../grading-rubric.md#missed-a-session-or-didnt-get-a-partner). Grading is on completion: see [grading-rubric.md](../grading-rubric.md).
