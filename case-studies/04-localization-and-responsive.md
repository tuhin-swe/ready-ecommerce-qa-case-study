# Case study 4: Second-language and phone-width testing

*Bilingual product (English + Bangla), web and mobile · details anonymized*

## Why this matters
Most users of the product use a phone and read Bangla. English on a desktop
is the developers' view, not the users'. Bugs here do not crash anything;
they just make the product look unfinished.

## Bugs this approach found
| Finding | Root cause | Fix |
|---|---|---|
| 40 texts stayed English in Bangla, all containing an apostrophe ("the seller's balance") | When the strings were collected for translation, the ones with an apostrophe were missed, so the translation file had no entry for them | Added the 40 translations; searching for untranslated strings with an apostrophe is now a fixed step of my language pass |
| Long Bangla labels cut off on a slide-to-confirm button in the rider app | Fixed font size; Bangla words are longer | Text scales down to fit; checked on the emulator |
| The apps were set to Bangla but the API still answered in English | The apps sent the standard language code (`bn`); the server stored Bangla under a different name and did not match it | The server maps standard codes to its own names and tells the apps each language's code; an API test covers it |

## My routine for every changed screen
1. Open it at **390 px** (phone), 768 px (tablet), 1440 px (desktop), and take a screenshot of each.
2. Switch language and repeat: watch for cut text, overlapping buttons, wrong number or date formats.
3. Automate the cheap check: **nothing may be wider than the viewport** (see
   [test_responsive.py](../access-control-lab/tests/e2e/test_responsive.py)), with screenshots saved as CI artifacts for a human to glance at.

## Takeaway
A layout check across three widths takes seconds in CI and catches most
"looks broken on my phone" reports before the client sees them.
