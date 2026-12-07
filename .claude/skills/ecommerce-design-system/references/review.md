# Review: the critique step

Run this after `verify.py` reports 0 failed. The scripts check what can be measured; this step checks what has to be looked at. If you can spawn a separate reviewer that has not seen the build, use one and give it only the screenshots, `brief.md` and this file.

Look at every screenshot in `out/screenshots/` (desktop and mobile, light and dark). For each page, answer:

1. **Brand fit.** Would someone who knows the brand recognise it with the logo covered? Colour, type, corners and header should match the guidelines or the reference site, not just be "a themed template".
2. **Hierarchy.** Is there exactly one primary action in view? Is the price the most prominent number on product and cart pages?
3. **Type.** Do headings wrap well? Any orphaned words, clipped labels, or text below 14px that a customer has to read?
4. **Colour in use.** Does the primary colour work as a large fill (hero button, selected states) and in dark mode? Do tints fight with the brand colour?
5. **Content.** Any template wording that does not suit the brand or vertical ("Best Selling Products" for a store with 15 items is fine; a home-office prompt in an outdoor store is not)? Any sample data not marked as sample?
6. **Platform.** Does anything on the checkout or product page ignore a constraint in `technology.constraints`?
7. **Mobile.** Header, filters, gallery and the sticky add-to-cart bar: nothing overlapping, nothing cut off.

Write the findings to `out/review.md` as a table: page, finding, severity (critical / high / medium / low), fix, and whether the fix is a change to `brand.json` (do it and rebuild) or a change to the template or kit (list it for the user). Fix what `brand.json` can fix and rebuild, at most three rounds. Report what is left.
