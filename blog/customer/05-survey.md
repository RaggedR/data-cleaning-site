# You ran the survey. Now 800 open-ended answers are due Friday.

The closed questions were the easy part — a satisfaction score, an NPS number, a department dropdown. Click a few filters and you have a chart. The open-ended question, the one that asked people *why*, is a different problem entirely: 800 rows of free text, no two phrased the same way, and someone on the leadership team wants "the top themes" by end of week. Reading them one by one isn't a plan. It's a weekend.

**Here's what that actually looks like, before and after:**

*Before — raw answers to "What's the main reason for your score?":*
```
"Honestly the app crashes every time I try to export a report, it's maddening."
"the cost, way too expensive for what you get"
"price is just too high"
"it's the pricing, basically"
```

*After — coded, themed, and tallied:*
```
Row 1 → codes: [bug_crash, feature_export] · themes: [reliability, reporting] · sentiment: negative
Rows 2–4 → all three "Other" answers collapse into the existing Price category
          Before: 3 stray "Other" rows. After: Price count +3, Other count 0.
```

Those three price complaints were typed three different ways. A keyword search would have missed at least one. Folding them into the right bucket — instead of leaving them as orphan "Other" rows that quietly understate how many people are actually complaining about price — is the whole job.

**What we tidy up, in plain terms:**
- Sorting hundreds of open-ended answers into themes, with each answer tagged back to the exact text it came from so you can check our work
- Reconciling "Other, please specify" answers that are really just an existing category restated in the respondent's own words
- Scoring sentiment on every response — positive, neutral, negative — so you get a distribution, not just a word cloud
- Flagging low-effort answers ("n/a", ".", a keyboard mash) as junk so they don't silently water down your real themes
- **Flagging and redacting any personal information respondents accidentally typed into an "anonymous" comment** — a name, an email, a phone number dropped into a box that was never supposed to identify anyone
- Catching contradictions worth a second look, like a 9/10 score paired with an entirely negative comment

**Why it's worth paying for:** a report built on a 10% sample because nobody had time to read the rest isn't a finding, it's a guess with a chart around it. Turning the full set of responses into themes you can defend — in hours, not the two weeks it'd take a panel of humans to code by hand — means the report that goes to leadership reflects what people actually said, not what you had time to skim.

**The honest part:** we flag the genuinely ambiguous answers rather than forcing them into a category to make the numbers tidy. Some responses are vague enough that a confident code would be a guess dressed up as data. You'll see those flagged, not buried.

Send us a batch of your survey responses and we'll clean a sample for free — themes, sentiment, and a PII check, so you can see exactly what comes back before you commit to anything.
