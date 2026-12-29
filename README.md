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
