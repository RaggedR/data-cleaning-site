# The 13 Horrors of Dirty Data

*A field guide to what you're actually up against — and why "it's just a bit
messy" is the most expensive sentence in business.*

Everyone thinks their spreadsheet is *a little* untidy. A few duplicates, some
blank cells, nothing a rainy afternoon won't fix. Then the rainy afternoon
becomes a week, the week turns up a second file that disagrees with the first,
and somewhere in there an email goes out addressed to "Dear {{FirstName}}."

Dirty data isn't one problem. It's thirteen specific monsters, most of them
invisible until they've already bitten. Here's the bestiary.

### 1. The Mojibake Curse
You open the file and `café` has become `cafÃ©`, `naïve` reads `naïve`, and
every apostrophe is now `â€™`. Nothing is actually corrupted — the bytes are
fine. One program saved the file as UTF-8, another read it as Windows-1252, and
your accents got possessed. It spreads the instant anyone opens the file in the
wrong tool, which is always.

### 2. The Invisible Guests
Two cells both say `Acme Ltd`. They are not equal. One has a trailing space; the
other has a *non-breaking* space impersonating a normal one, plus a zero-width
character you physically cannot see. Your de-duplication finds nothing to merge.
Your join silently drops half the rows. The data looks identical to every human
and unequal to every computer.

### 3. The Doppelgänger
`Аpple` and `Apple`. Identical, surely? The first begins with a Cyrillic *А* —
different character, same picture. Homoglyphs sail straight past any matching
you throw at them, and nobody — not you, not your eyes, not a tidy little
script — can tell them apart by looking.

### 4. Schrödinger's Null
A field is empty. Or it says `NULL`. Or `N/A`, `n/a`, `#N/A`, `-`, `none`,
`TBD`, `unknown`, `?`, `0`, or a date of birth of `1/1/1900`. "Missing" is a
dozen different strings that all mean missing — plus a few that only *look*
missing but are real, and at least one genuine value that looks like missing.
Count them wrong and every number you report is wrong.

### 5. The Date That Refuses to Commit
`03/04/2025`. The 3rd of April, or the 4th of March? You cannot know. And the
column contains both, because one person entering data was in London and one was
in New York. No cleverness recovers the truth from the value alone — only
context can, and context is precisely what a flat file throws away.

### 6. The Number That Lies
`1,000.50` or `1.000,50`? `(1,250.00)` means *minus* 1,250 if you speak
Accounting. Excel has quietly turned your product code `00042` into `42`, your
long reference number into `1.23E+11`, and — a real, industry-wide
catastrophe — the gene *SEPT1* into the date *1-Sep*. Your numbers are wearing
costumes.

### 7. The CSV That Fights Back
A comma inside a quoted field. A quote inside the quote. A line break in the
middle of one record, splitting it across three rows. A European "CSV" delimited
with semicolons. A header row halfway down the file, where someone stapled two
exports together. The file *looks* like a table. It is a trap shaped like a
table.

### 8. The Formula That Attacks
One cell begins with `=`. Open the file in Excel and it doesn't display — it
*runs*. `=cmd|'/c calc'!A1` is a data-cleaning problem that is also a security
incident. A clean pipeline defuses these before they ever reach a spreadsheet. A
careless one hands your finance team a loaded gun.

### 9. The Company With a Thousand Faces
`IBM`. `I.B.M.` `International Business Machines`. `IBM Corp.` `ibm`. Five rows,
one company — and your "revenue by account" report is now confidently,
invisibly wrong, splitting a single relationship into five and under-counting
every one of them.

### 10. Bob, Robert, and Bob Again
`Bob Smith`, `Robert Smith`, and `Bob Smith` again (that third one a genuine
duplicate from a different source). Is `Jon Smith` the same as `Jonathan Smith`?
Sometimes. Is *this* `John Smith` the same as *that* one at the same company?
Sometimes — and sometimes they are two different real people, and merging them
is the mistake. This is the monster that looks easy and isn't. Guess too eagerly
and you delete a real customer.

### 11. The Value in the Wrong Box
The phone number is in the email field. The entire address is crammed into
"Company." One cell reads `John Smith john@x.com 555-1234` and expects you to
sort it out. And scattered all through it: `Mickey Mouse`, `asdf`,
`test@test.com`, `(555) 555-5555`, and a salesperson's note — `DO NOT CALL –
rude` — sitting quietly in the surname column.

### 12. The Name That Broke the Airline
A real person's surname is `Null`, and it crashes software that never expected
it. Another has no house number, because their country doesn't use them. A phone
number is `1-800-FLOWERS` — letters and all. An email address has two `@` signs
and is still perfectly valid. `de la Cruz` is one surname, not three. Every
assumption you hold about names, addresses and phone numbers is false for
someone — and that someone is in your file.

### 13. The One You Haven't Found Yet
This is the real horror. The list isn't thirteen — it's infinite. Every dataset
hides a new monster nobody has catalogued, and you meet it the week after you
swore the data was finally clean. The people who clean data for a living aren't
the ones who've memorised every edge case. They're the ones who stopped
believing there's a last one.

---

## So what do you actually do about it?

Honestly? Much of this you *can* grind through yourself, given enough weekends
and a high tolerance for despair. But some of it — the doppelgängers, the
Bob-versus-Robert judgment calls, the value stuffed in the wrong box — defeats
scripts and spreadsheets outright, because it needs *judgment*, not rules.

That's the part we do. We don't sell you a tool and wish you luck; we hand the
file back clean, with the judgment calls **flagged, not buried**. And we'll tell
you plainly what we *couldn't* resolve — because the only thing worse than dirty
data is clean-*looking* data you've been told to trust.

Want the full field guide as a PDF — or just send us 100 of your worst rows and
watch what comes back?
