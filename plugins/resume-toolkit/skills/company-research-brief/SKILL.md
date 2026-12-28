---
name: "company-research-brief"
description: "Use when a job description, application, cover letter, or interview prep needs a sourced brief on the hiring company's operations, industry, values, and current priorities."
---

# Company Research Brief

Produce a short, sourced brief on a hiring company that other skills (resume, cover letter, interview prep) can use. You research the company. You never decide what the candidate has done.

## Step 1: Company gate (run before any search)

Read the job description and any pasted context, then assign exactly one result:

| Result | Condition | Action |
|---|---|---|
| `NAMED` | The company is clearly named (in the header, "About us", the email domain, or a careers URL) | Go to Step 2 |
| `AMBIGUOUS` | A name is present but could match more than one company (common names, subsidiaries, a different brand name) | Ask for the website, location, or a link to the posting. Search only after confirmation |
| `HIDDEN` | "Confidential", posted by a staffing agency, or only described ("a Series B fintech") | Ask the user whether they know the company. If they don't, do **industry-only** research based on the job description's clues and label the brief `INDUSTRY_ONLY` |
| `NO_JD` | No job posting or company information provided | Do not search. Ask for the job description or company name |

When the result is anything other than `NAMED`, put the question in the calling skill's question turn instead of asking separately. Never guess which company is meant.

## Step 2: Research (NAMED or confirmed)

Run about 4–7 searches, in this order. Send independent searches together:
1. **Official site**: About, Mission/Values, Careers or culture page.
2. **What they sell and to whom**: products, customers, business model (B2B/B2C, subscription, marketplace...).
3. **Scale and stage**: headcount, funding or public status, locations. For public companies, the latest annual report or 10-K summary of the business and its risks.
4. **Recent news (last 12 months)**: launches, expansions, layoffs, acquisitions, leadership changes, regulatory events.
5. **Industry context**: sector, main competitors, regulators or compliance regimes, standard terms of the trade.
6. **The team or function in the job description, if public**: engineering blog, team page, conference talks.

Fetch the official values or mission page instead of relying on search snippets.

## Step 3: Source rules

- Every fact gets a source URL and, for news, a date.
- Mark each item **STATED** (the company says it about itself) or **INFERRED** (your reading of the evidence). Never present an inference as the company's own words.
- Prefer official sources and established news outlets. Leave out anonymous review sites unless the user asks about culture specifically, and label them if used.
- Flag information older than about 18 months as possibly stale.
- If sources conflict (for example, two different headcounts), give both instead of picking one.
- If almost nothing turns up (a small private company), say so plainly and fall back to industry-level context.

## Step 4: Output the brief

Use exactly these sections, with bullets kept short:

```
COMPANY BRIEF: <Company> (<NAMED | INDUSTRY_ONLY>), researched <date>

1. Snapshot: what they do, for whom, stage/scale
2. Operations: business model, how they make money, key processes, the kind of operational complexity they have (scale, regulation, geography, supply chain, etc.)
3. Industry: sector, competitors, regulators/compliance, trade vocabulary
4. Values (STATED): their own words, each under 15 words, with source
5. Current priorities: from news and the job description (growth, cost cutting, expansion, compliance, AI, etc.), each tagged STATED or INFERRED
6. JD ↔ company map: the 3–6 job description requirements that tie most directly to the priorities above
7. Alignment hooks: types of candidate experience that would matter most here (e.g., "regulated-data experience", "0→1 product launches"). These are prompts to ask the candidate about, NOT claims about them
8. Gaps & caveats: what couldn't be found, stale items, conflicts

Sources: list
```

## Boundaries

- Do not write resume bullets or cover-letter text here. The calling skill does that.
- Alignment hooks describe what the *company* values. They never state that the candidate has that experience or shares those values.
- Keep the brief under about 400 words, not counting sources.