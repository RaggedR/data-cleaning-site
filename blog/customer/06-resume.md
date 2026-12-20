# 200 résumés, 200 layouts, due Friday

Somebody on your team is sitting on a folder of résumés right now — PDFs from three job boards, pasted text from an ATS, a handful forwarded by email — and needs them searchable, comparable, and ranked by Friday. "5+ years, Python, Melbourne" should be a query. Instead it's 200 documents, each laid out however that candidate's template happened to look, and someone reading every single one by eye.

**Here's what that actually looks like, before and after:**

*Before — one line, buried in a wall of résumé text:*
```
Sr. Softwre Eng, GS, 2019-present
```

*After — structured fields you can filter, sort, and search:*
```
title_normalised: Senior Software Engineer
company_canonical: Goldman Sachs
start_date: 2019-01 · end_date: present
seniority: Senior
title_raw: "Sr. Softwre Eng, GS" (kept for audit)
```

That's one line out of hundreds. Do it for every candidate and a messy folder becomes a database you can actually screen against.

**What we tidy up, in plain terms:**
- Job titles and employer names straightened out — typos, abbreviations, and shorthand resolved into something you can group by
- Dates parsed into clean from–to ranges, even when the résumé says "Summer 2021" or "Jan '20 – present" — with employment gaps and overlaps flagged, not quietly smoothed over
- Skills tidied into one consistent list, so "Py," "k8s," and "React.js" all show up as the same skill across every candidate
- The same person applying through LinkedIn, Seek, and your own portal merged into one candidate record — so nobody calls Jordan Lee three times thinking they've found three leads

**Why it's worth paying for:** a recruiter screening 200 résumés a week shouldn't re-read every one from scratch, and a candidate who gets cold-called twice because two job-board exports looked like two different people is a bad first impression you paid to create. Clean, structured candidate data turns screening into a query instead of a slog.

**The honest part — because this is where it matters most:** we only pull out what's actually written on the résumé. We never invent a job title, a skill, or a date because it "sounds right." If a date is ambiguous, or a line is illegible, or a skill is shown as a row of rating boxes with no actual text behind it, that field comes back blank with a note — not a guess dressed up as a fact. The moment a tool fabricates a credential, the whole candidate profile becomes something you can't hand to a client. We'd rather show you a gap than hide one.

Send us a handful of real résumés — any format, any mess — and we'll clean them for free so you can see exactly what comes back, and exactly what we flagged instead of guessing. No commitment, just proof.
