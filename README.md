# FA26 SWE Friday TIP: Interview Prep

Every Friday we take **one goal that Yoodli scores on your SWE assessments**, break it into its pieces, and practice it out loud together. You'll diagnose a weak answer as a class, watch a classmate answer live in the hot seat, and practice in trios with a feedback checklist. Then you write a short reflection in this repo and push it for feedback.

## Sessions

| Week | Date | Goal we practice | Folder |
|---|---|---|---|
| 1 | Fri 12/4 | Predict Before You Explain (finding bugs, predicting and testing code you haven't seen) | [week-01-predict-first](week-01-predict-first/) |

New weeks are added here each Friday. See "Every Friday" below to pull them into your copy.

## Set up your copy (once)

1. Click **Use this template** → **Create a new repository**. Name it `friday-tip-<your-first-name>` and make it **Public** so instructors can read it.
2. Clone **your** new repository and open it:
   ```bash
   git clone https://github.com/<your-username>/friday-tip-<your-first-name>.git
   cd friday-tip-<your-first-name>
   ```
3. Connect it to this template so you can pull new weeks. Run both lines right away, before you change anything:
   ```bash
   git remote add upstream https://github.com/The-Marcy-Lab-School/FA26_SWE_Friday_TIP.git
   git pull upstream main --no-rebase --allow-unrelated-histories --no-edit
   ```
   This links your copy to the template's history. If it says "Already up to date" or makes a merge commit, you're set. Push it: `git push`.

## Every Friday

1. Pull the new week:
   ```bash
   git pull upstream main --no-rebase --no-edit
   ```
2. Open the new week's folder and follow its README.
3. Fill in that week's `reflection.md` (most of it in class) and add to [my-interview-playbook.md](my-interview-playbook.md).
4. Commit and push:
   ```bash
   git add .
   git commit -m "Week 1 reflection"
   git push
   ```
5. Submit your repo link where your instructor tells you.

**Only edit your `reflection.md` files and `my-interview-playbook.md`.** The template never changes those after a week is released, so pulling new weeks won't cause merge conflicts.

## How we practice

- **A wrong prediction is data, not failure.** Say it out loud anyway.
- **Feedback names the behavior, not the person.** "You said 'I expect 2' before explaining, and it was easy to follow" helps. "That was confusing" doesn't.
- **One glow, one grow.** "You were strongest when you ___." / "Next time, try ___."
- **Everyone takes a turn as the candidate.**
- **What's said in practice stays in practice.**

## How Friday TIP connects to your TIP sessions

Your TIP sessions (tip-1-1 to tip-1-9) build the habits: predicting before you run, tracing, testing the edges, planning what goes in and what comes out. Friday TIP practices saying those habits **out loud, to an interviewer**, the way Yoodli scores them on your assessments.
