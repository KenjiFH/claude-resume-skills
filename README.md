## Install

### Option 1: From a chat (quickest)

In a chat on claude.ai, say:

> Install the skills from https://github.com/KenjiFH/claude-resume-skills

Then select **Save** on each card Claude shows. The PDF builder script downloads itself the first time it's needed.

### Option 2: Upload the zip files

1. Download `resume-impact-writer.zip` and `company-research-brief.zip` from the [latest release](https://github.com/KenjiFH/claude-resume-skills/releases/latest). Don't unzip them.
2. Go to [claude.ai/plugins](https://claude.ai/plugins).
3. Select **Add**, then **Upload plugin**.
4. Choose `resume-impact-writer.zip`, then repeat steps 3–4 for `company-research-brief.zip`.
5. Check that both skills are turned on under **Your plugins**.

> **Requirements:** On individual plans, turn on **Settings › Capabilities › Code execution and file creation**. On Team and Enterprise plans, your organization must allow members to upload plugins. If the upload option is missing, ask an owner.

Only install skills from sources you trust. Claude shows each skill's instructions on the card before you save it.You can ask claude to audit this skill, it includes one python script which only creates a new pdf.

## How to use

### 1. Start a chat

Attach your resume (PDF, Word, or pasted text) and say what it's for. Some example prompts:

> Use resume-impact-writer on my resume.

> Use resume-impact-writer on my resume for this job posting: *(paste the posting)*

> Tailor my resume for a software engineering internship at Amazon.

Adding a job posting is optional. With one, Claude researches the named company and tailors the order, emphasis and wording to it. Without one, it improves the resume in general and asks what role you're aiming for.

### 2. Read the summary

Claude reads every bullet and shows a short summary: what's already working, and what would make the rest stronger (add results, show the scale of the work, make something specific, confirm what a number means).

### 3. Answer the questions

Up to 8 quick questions appear as tap-to-answer cards (or as lettered options in plain text). Pick an option, or type your own answer in **Other**.

- **Give real figures only.** Rough estimates are fine ("about 15 a week", "under 20 min").
- **No number? Pick "No number, keep it qualitative".** The bullet is rewritten without one.
- **Skip anything you don't know.** Claude will either leave a `[#]` placeholder for you to fill in or write the bullet without a number. Nothing gets made up.

### 4. Review the changes

Claude shows each changed bullet with the old wording crossed out, the new wording, and where each new fact came from. Then choose:

| Option | What happens |
|---|---|
| **Yes, make changes** | You get a new one-page, ATS-friendly PDF. Your original file is never changed. |
| **No, keep the same** | Nothing is changed. |
| **I'll edit myself** | You get the updated text to copy and edit yourself. |

To approve only some changes or change the wording, type it in **Other**, for example *"Yes, but skip the code reviews bullet"* or *"Make the dashboard bullet shorter"*.

### Tips

- **Want only company research?** Say *"Use company-research-brief on this job posting"* to get a sourced brief on the company: what it does, its industry, its stated values and its current priorities.
- **Applying to several jobs?** Start a new chat for each posting, so the tailoring for one company doesn't carry over to the next.
- **Try it first** with the made-up test resume in `examples/test-resume-jordan-reyes.md`. It has deliberate gaps for the skill to find.
