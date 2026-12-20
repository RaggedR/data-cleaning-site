# Your bank export isn't data. It's a code you have to crack by hand.

Open last month's card statement and you'll see it: `AMZN MKTP US*2H4KD9`. `SQ *BLUE BOTTLE 0421 SF CA`. `TST* JOES DINER #0042 AUSTIN TX`. Every one of those is a real transaction, and every one of them means nothing to QuickBooks, nothing to Xero, and nothing to the client who's going to ask "what is this?" when they see your categorisation. So you do what every bookkeeper does: you open a new browser tab, you Google the cryptic bit, and you hand-code the line. Then you do it again for the next 200 rows. Every month. Forever.

**Here's the transformation that ends that:**

*Before — straight off the bank export:*
```
AMZN MKTP US*2H4KD9                    -47.82
SQ *BLUE BOTTLE 0421 SF CA             -6.25
WALMART ST#4923 ID:88293 POS:001       -112.40
ADOBE *CREATIVE CLD                    -54.99
TST* JOES DINER #0042 AUSTIN TX        -31.70
```

*After — coded and ready for the ledger:*
```
Amazon · Office Supplies               -47.82
Blue Bottle Coffee · Meals & Entertainment   -6.25
Walmart · Groceries & Supplies         -112.40
Adobe Creative Cloud · Software Subscriptions  -54.99
Joe's Diner · Meals & Entertainment    -31.70
```

That's five minutes of detective work per client, gone, per transaction, every month, for as long as the account is open.

**What we tidy up, in plain terms:**
- Turning the cryptic processor string into the real merchant name — and the right one, even when the same merchant shows up ten different ways (`AMZN MKTP US*`, `AMAZON.COM`, `AMZN DIGITAL*`) across ten different transactions
- Assigning a spend category that matches your chart of accounts, not just a guess at the brand
- Catching duplicate rows where the same purchase shows up once as "pending" and once as "posted" — so you're not double-counting a coffee as two coffees
- Netting refunds against the original purchase, even when the refund's descriptor doesn't match the purchase's
- Standardising every date and amount — `3/4/25`, `04-MAR-2025`, and a stray Excel serial number like `45719` all become one format, and `(1,250.00)`, `-1250.00`, and `1250.00 DR` all become the same signed number
- Pulling apart foreign-currency transactions into the original amount, the converted amount, and the conversion fee, so the three numbers actually reconcile instead of living in three different places

**Why it's worth paying for:** reconciliation is the part of month-end close nobody bills enough time for, because nobody can predict how many rows will need Googling until they're already deep in the file. Clean, pre-categorised, deduplicated transactions turn that into a review pass — read the line, confirm it, move on — instead of a data-entry job. For a bookkeeper running a dozen clients, that's hours back every single month, and it's hours you can bill for the judgment calls instead of the typing.

**What we won't promise:** that we'll guess your books for you. Some descriptors are genuinely ambiguous — a `SP ` prefix with no other context, a one-off merchant we've never seen — and when we're not confident, we flag it for your review rather than silently assigning a category and hoping. You'll always have the raw descriptor sitting right next to our read of it, so nothing is a black box and nothing gets lost.

Send us a month of transactions from any account — the messiest one you've got — and we'll clean it for free so you can see exactly what comes back. No commitment, just the before and after, side by side.
