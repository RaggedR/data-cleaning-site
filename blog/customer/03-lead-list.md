# Your scraped lead list is lying to you about how big it is

You bought a list of 5,000 "leads," or your team scraped them off LinkedIn and a conference attendee page. You're about to load them into your outreach tool and start sending. Here's the problem: a chunk of that list was never a real person. Another chunk is the same person twice, captured by two different scrapes a month apart. And a chunk of the "real" rows are `sales@` and `info@` inboxes that will never read a cold email from a stranger — let alone reply to one. Send to all of it anyway, and you're not just wasting outreach hours. You're training Gmail and Outlook to flag your sending domain as spam, for every message after this one too.

**Here's what that actually looks like, before and after:**

*Before — three rows straight off the scrape:*
```
Mickey Mouse, Disney, test@test.com, (555) 555-5555
jsmith@gmial.com, Acme Corp
sales@acme-example.com, Acme Corp
```

*After — sorted into what they actually are:*
```
Row 1 → removed. junk_flag = true
  reason: "placeholder name + test-domain email + fake phone pattern"

Row 2 → email_valid_syntax = false, email_deliverability = undeliverable
  reason: "gmial.com is a typo of gmail.com"

Row 3 → email_type = role, routed to do-not-cold-email
  (a human didn't write this address, and won't read it either)
```

Nothing vanishes silently — every removal or flag comes with a reason, so you can see the call we made instead of just trusting a smaller file.

**What we tidy up, in plain terms:**
- Spot and drop the fake rows — "Mickey Mouse," `test@test.com`, `(555) 555-5555`, and the other honeypot and placeholder rows that scrapers pick up from test pages
- Check emails for the typos and dead patterns that bounce — `jsmith@gmial.com`, `jane@acme` with no `.com` on the end
- Tell "a real person" apart from "a shared inbox" — `jane.doe@acme.com` gets a message, `sales@acme.com` doesn't
- Split one scraped blob like `"Jane Smith Senior Product Manager at Acme Corp Greater Boston Area"` into clean name, title, company, and city columns
- Catch the same person showing up twice from two scrapes, weeks apart, with a slightly different job title each time — and merge them into one lead instead of two outreach touches

**Why it's worth paying for:** every email that bounces or lands in a spam trap counts against your *whole sending domain*, not just that one message — enough bad addresses and your next campaign starts in everyone's spam folder before it's even sent. Every row an SDR calls or emails twice is a wasted touch in a sequence that's supposed to feel personal, not sloppy. And every hour your team spends manually weeding out "Mickey Mouse" is an hour not spent talking to someone who might actually buy.

**What we won't promise:** that every email we clear is guaranteed to land in an inbox — we check syntax, patterns, and known-bad domains, not a live test against someone's actual mail server, so "deliverable" means "worth sending to," not "certified." And a few genuine duplicates or edge-case rows will need your eyes, not ours — two different people can share a name and a company, and we'd rather flag that for a human than guess and merge the wrong two leads into one.

Send us your next scraped list before you load it into your outreach tool, and we'll clean a sample for free — so you see exactly what we caught, and what it would have cost you to send to it as-is.
