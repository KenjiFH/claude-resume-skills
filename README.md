# Resume Toolkit for Claude

Claude skills that strengthen your resume **without inventing anything**.

- **resume-impact-writer** finds bullets that lack results, scale or specifics, asks quick multiple-choice questions to fill the gaps, shows every change with its source, and builds an ATS-friendly PDF only after you approve.
- **company-research-brief** researches the company named in a job posting so the resume can be tailored to it, using sourced facts only.

## Install

**Claude Code**
```bash
claude plugin marketplace add <your-github-user>/resume-skills
claude plugin install resume-toolkit@your-name-resume-skills
```

**claude.ai, from chat (quickest)**: in a chat, say *"Install the skills from https://github.com/<your-github-user>/resume-skills"*, then save the cards Claude shows. The PDF builder script downloads itself the first time it's needed.

**claude.ai, by upload**: upload each zip from the latest release at claude.ai/plugins, then **Add**, then **Upload plugin**.

Only install skills from sources you trust. Claude shows each skill's instructions on the card before you save it.

## Use

> Use resume-impact-writer on my_resume.pdf for this job posting: …

To try it, use the made-up test resume in `examples/`.

## License

MIT
