# Three suppliers, three spreadsheets, one product nobody can find

You know the drill. Supplier A sends you a spreadsheet with `product_name`, `vendor`, `cat`, `price_usd`. Supplier B sends `Title`, `Manufacturer`, `Dept/SubDept`, `Cost (AUD)`. Supplier C just dumps everything into one `description` field and walks away.

Somewhere in there is the same water bottle, listed three times under three different SKUs, in two different currencies, with its colour and capacity buried inside a title instead of sitting in a column where your website can actually use it. Multiply that by a few hundred products and you've got a catalog that looks full but isn't really usable — duplicate listings splitting your reviews and stock counts, "categories" that are just the word "Misc," and sizes written four different ways in the same column.

**Here's what that looks like before and after.**

Before, from two different supplier feeds:

- Supplier A: `product_name: "HydroFlo SS Bottle 500ml Red"`, `vendor: "HydroFlo"`, `cat: "Bottles"`, `price_usd: 14.99`
- Supplier B: `Title: "Hydro-Flo Stainless Steel Water Bottle - Red (500 mL)"`, `Manufacturer: "HYDROFLO INC."`, `Dept: "Kitchen/Drinkware"`, `Cost: "AUD 22.50"`

Two rows, two schemas, no shared ID. A spreadsheet merge would miss this entirely — the brand name is spelled three different ways and neither feed has a column that lines up with the other.

After:

- **Brand:** HydroFlo
- **Category:** Kitchen & Dining > Drinkware > Water Bottles
- **Title:** Stainless Steel Water Bottle
- **Attributes:** colour: Red · material: Stainless Steel · capacity: 500 ml
- **One product, two supplier quotes:** $14.99 USD from Supplier A, $22.50 AUD (≈$14.60 USD) from Supplier B

One listing. Both prices attached to it, so you can actually compare them.

## What we tidy up

- Pull the size, colour, and material out of a messy title into their own fields
- Match the same brand across five different spellings (`Hydro-Flo`, `HYDROFLO`, `hydroflo®`…) to one
- Turn `12 in`, `30.5cm`, and `12"` into the same number, so your sizes actually line up
- Spot the same product listed twice under two different SKUs from two different suppliers, and merge them
- Give every product a real category instead of a blank field or "Misc"
- Strip the stray HTML tags out of descriptions pasted in from a supplier's website

## Why it matters

A catalog like this sells more because customers can actually filter it — by size, by material, by colour — instead of hitting a wall of "Misc." You stop paying for the same product's reviews and stock to live in two disconnected listings. And your team stops manually retyping the same ten fields every time a new supplier feed lands in your inbox.

## What we won't promise

We won't tell you every row comes back perfect. Catalog data is judgment-heavy — some titles are ambiguous, some suppliers genuinely don't say what colour a product is. What we will do is fix the vast majority automatically, flag the genuinely unclear cases instead of guessing silently, and show you exactly what changed so nothing gets touched behind your back.

## See it on your own catalog

Send us a sample of one supplier feed — even a messy one — and we'll clean it and send it back, free, no commitment. Or grab 15 minutes with us and we'll walk through what your catalog would look like tidied up.
