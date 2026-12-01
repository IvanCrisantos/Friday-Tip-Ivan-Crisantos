# FA26 SWE Friday TIP Interview Prep Sessions

Every Friday we take **one goal that Yoodli scores on your SWE assessments** (and a skill you will need for interviews), break it into its pieces, and practice it out loud together. You'll diagnose a weak answer as a class, practice together as a whole class, and then practice in pairs or trios with a feedback checklist.

Each week you'll fill in that week's `reflection.md` in this repo to reflect on your interview skills: how your answers sounded, the feedback you got and gave, how Yoodli would score you, and what you'll practice next. Most of it gets done in class.

## Sessions

| Week | Date | Goal we practice | Folder |
|---|---|---|---|
| 1 | Fri 12/4 | Python Fundamentals Reasoning: Traces & Predicts | [week-01-predict-first](week-01-predict-first/) |

A new week folder is added here each Friday. See [Get the new week](#get-the-new-week-every-friday) to bring it into your copy.

## Make your copy (once)

1. At the top of this page, click **Use this template** → **Create a new repository**.
   - **Owner:** your GitHub account
   - **Repository name:** `friday-tip-<your-first-name>`
   - **Visibility:** **Public**, so instructors can read your reflections
2. Clone **your** new repository (not this template) and open it:
   ```bash
   git clone https://github.com/<your-username>/friday-tip-<your-first-name>.git
   cd friday-tip-<your-first-name>
   ```
3. Connect your copy to this template so you can get new weeks. Run these right away, before you change anything:
   ```bash
   git remote add upstream https://github.com/The-Marcy-Lab-School/FA26_SWE_Friday_TIP.git
   git fetch upstream
   git merge upstream/main --allow-unrelated-histories --no-edit
   git push
   ```
   `--allow-unrelated-histories` is only needed this one time. It links your copy to the template's history.
4. Check it worked: `git remote -v` should list both `origin` (your copy) and `upstream` (this template).
5. Submit your repo link in the LMS.

## Get the new week (every Friday)

1. Fetch the template's changes and merge them into your copy:
   ```bash
   git fetch upstream
   git merge upstream/main --no-edit
   ```
   You'll see a new `week-NN-...` folder.
2. Open the new week's folder and follow its README.

## Each week

1. Fill in that week's `reflection.md`, most of it in class.
2. Add to [my-interview-playbook.md](my-interview-playbook.md): that week's framework, two phrases that worked for you, and one thing that helps when you're stuck.
3. Commit and push:
   ```bash
   git add .
   git commit -m "Week <number> reflection"
   git push
   ```

### Your interview playbook

`my-interview-playbook.md` is your personal cheat sheet. Every week you add the framework, the phrases that worked for you, and what to do when you're stuck. By the end it's one page to read before any Yoodli assessment or real interview. The steps are at the top of the file.

**Only edit your `reflection.md` files and `my-interview-playbook.md`.** The template never changes those after a week is released, so getting new weeks won't cause merge conflicts.

**Stuck on git?** If a merge opens an editor, type `:q` and press Enter. If you see a merge conflict, don't force anything. Ask an instructor and bring the message you see.

## How each week is graded

Friday TIP is graded on **completion**: did you do the reflection and add to your playbook? Your Yoodli score isn't part of it. Each week is out of 8 points, and an instructor gives you one glow and one grow on your reflection before the next session.

| What we check | Complete (2) | Partial (1) | Missing (0) |
|---|---|---|---|
| **Reflection is filled in** | Every section has an answer, including your self-check score and why | One or two sections are blank | Not pushed, or mostly blank |
| **Feedback is written down** | The glow and grow you received, plus one you gave, each naming a behavior ("You said 'I expect 2' first") | Only some of it, or vague ("good job") | No feedback written |
| **Playbook is updated** | This week's framework in your own words, two phrases and one stuck move | Only some of the three | No changes this week |
| **Submitted on time** | Pushed, with your repo link in the LMS, before the next Friday session | Pushed late | Not pushed |

Did a solo round because you were absent? The glow and grow from your own recording count as feedback.

## Missed a session or didn't get a partner?

**In class without a partner** (your partner left or lost connection): say so in the chat. The instructor will move you into another room as a trio.

**Missed the session:** do the week on your own (about 30 minutes) by the same deadline. It's graded the same way.

1. Read the week's README and the slides PDF in its folder.
2. **Find a partner if you can.** Ask another Fellow who missed, or any classmate, for a 15-minute call. Do one round each with that week's `feedback-checklist.md`, then fill in your reflection as usual.
3. **No partner? Do a solo round.**
   - Pick Exhibit A or B. Set a 6-minute timer and record yourself (a voice memo is fine) answering the interviewer's questions from the feedback checklist out loud, one at a time. Lead with the move the question asks for. Don't run the code yet.
   - Stuck twice on a question? Use the next hint from the checklist's hints table and count it.
   - When the timer ends, run the code, then check your answers against that exhibit's interviewer card.
   - Play back your recording and tick the observer checklist. Write the glow and grow you'd give yourself under **Feedback I received** (say they came from your recording). Under **Feedback I gave**, write "Solo round." Under partner(s), write "Solo".
4. Add to your playbook and push, like everyone else.

## How we practice

- **A wrong prediction is data, not failure.** Say it out loud anyway.
- **Feedback names the behavior, not the person.** "You said 'I expect 2' before walking through the lines, and it was easy to follow" helps your peer. "That was confusing" is not actionable feedback your classmate can use.
- **One glow, one grow.** "You were strongest when you ___." / "Next time, try ___."
- **Everyone takes a turn as the candidate.**
- **What's said in practice stays in practice.**

## How Friday TIP connects to your TIP sessions

Your TIP sessions build the habits, like predicting before you run, tracing, testing the edges, and planning what goes in and what comes out. Friday TIP practices saying those habits **out loud, to an interviewer**, the way Yoodli scores them on your assessments. Each week's README names the TIP habits that week builds on.
