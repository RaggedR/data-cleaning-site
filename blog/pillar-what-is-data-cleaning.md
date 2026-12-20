# What Data Cleaning Actually Is (and When You Need It)

Most people meet data cleaning the same way: a file that was supposed to take
five minutes has eaten the afternoon, the mail-merge went out broken, or a
migration stalled because the "simple" customer list turned out to be anything
but. "It's just a bit messy" is how it starts. It's rarely how it ends.

This page is the short version of what data cleaning is, where it bites, and
what *good* cleaning actually looks like — with links to go deeper on whatever
matches the file currently ruining your week.

## What it is

Data cleaning is turning messy, real-world data into data you can actually
*use* — deduplicated, consistent, correctly formatted, correctly categorised,
and trustworthy enough to make decisions on. The mechanical part (fixing
spacing, standardising capitalisation) is easy. The part that matters is the
**judgment**: deciding that "Bob Smith" and "Robert Smith" are one person but
*these* two "John Smith"s are not; that "AMZN MKTP US*2H4KD9" is Amazon; that
"too expensive," "the cost," and "price" are all the same survey theme. That is
where messy data stops being a formatting problem and starts being a *reasoning*
problem — and it's the part scripts and spreadsheets can't do.

## What it costs you to ignore

Dirty data doesn't announce itself. It leaks out as bounced emails and a
scorched sender reputation, as a sales rep emailing the same prospect twice, as
a revenue report that splits one customer across five spellings and under-counts
them all, as a month-end close that takes three days instead of one, as a
migration that fails on the one record nobody checked. The cost is almost never
the cleaning. It's the decisions made on data you *thought* was clean.

## The kinds of mess

The problems fall into recognisable families — encoding gremlins, invisible
characters, dates that could mean two things, numbers wearing costumes, the
duplicates that only *look* like duplicates. We catalogue the full bestiary in
**[The 13 Horrors of Dirty Data](13-horrors-of-dirty-data.md)** if you want to
know exactly what you're up against.

## Where it bites — the six usual suspects

Most of the data that needs cleaning lives in one of six places. Each links to
what cleaning it actually looks like:

- **[CRM & contact lists](customer/01-crm.md)** — duplicates, dead emails, the
  same company spelled five ways.
- **[Product catalogs](customer/02-product-catalog.md)** — clashing supplier
  feeds, specs buried in titles, units all over the place.
- **[Scraped lead lists](customer/03-lead-list.md)** — junk rows, fake
  addresses, the same person scraped three times.
- **[Bank & card transactions](customer/04-transactions.md)** — cryptic
  descriptors turned into clean merchant names and categories.
- **[Survey & free-text responses](customer/05-survey.md)** — hundreds of
  open-ended answers sorted into themes, with any personal info redacted.
- **[Résumés & applicant data](customer/06-resume.md)** — messy CVs turned into
  structured, searchable candidate records.

## What *good* cleaning looks like

Three things separate a clean job from a dangerous one:

1. **Judgment, applied — and flagged, not buried.** The hard calls (merge or
   don't? which record wins?) get made with care, and the ones we're unsure
   about come back *flagged for your review*, not silently decided.
2. **Honesty about the limits.** We'll tell you what we couldn't resolve,
   because the only thing worse than dirty data is clean-*looking* data you've
   been told to trust.
3. **Your data handled safely.** Clear handling, deletion after delivery, and a
   straight answer about exactly what happens to your file.

## How working with us goes

Send us a sample → we clean it and show you the before/after → you approve the
scope and price → we do the rest. You can start by sending your worst 100 rows
and watching what comes back, free.

**[Send us a sample →]**
