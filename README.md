# CodeAlpha Task 2 — Phishing Awareness Training

**Author:** Arbaz Ahmed Naveed
**Program:** CodeAlpha Cyber Security Virtual Internship (10 Dec 2026 – 10 Jan 2027)

## What this is

A 20-slide training deck (16:9 PDF) that teaches ordinary Pakistani users how to
recognise and avoid phishing, in simple Urdu (Urdu script) mixed with easy English.
It is practical, not academic — no jargon, no fake statistics, no real links and no
real person's data. Every scam message, link and login page in the deck is invented
and clearly labelled **EXAMPLE / مثال**.

## Files

| File | Description |
| --- | --- |
| `Phishing-Awareness-Training-Arbaz-Ahmed-Naveed.pdf` | The finished slide deck (20 slides) |
| `build_deck.py` | The Python script that builds the PDF |
| `README.md` | This file |

## Slide list (20 slides)

| # | Topic |
| --- | --- |
| 1 | Title slide |
| 2 | فشنگ کیا ہے؟ — What is phishing? |
| 3 | پاکستان میں فشنگ کیوں خطرناک ہے؟ — Why it matters in Pakistan |
| 4 | فشنگ کی پہچان — 7 سرخ جھنڈے — 7 red flags |
| 5 | جعلی ویب سائٹس اور ملتے جلتے نام — Fake websites & lookalike domains |
| 6 | سوشل انجینئرنگ — دماغ سے کھیلنے کی چالیں — Social engineering tricks |
| 7 | مثالیں 1–2 — Fake "bank account blocked" SMS + fake prize link (labelled examples) |
| 8 | مثال 3 — Lookalike login page (labelled example) |
| 9 | محفوظ رہنے کے 6 سنہری اصول — 6 golden rules (check sender, never click unknown links, verify via official app/number, 2FA, never share OTP/password, strong unique passwords) |
| 10 | اگر کلک کر دیا یا دھوکہ ہو گیا — What to do if you clicked / got scammed |
| 11–15 | Quiz — 10 multiple-choice questions (2 per slide) |
| 16–19 | Answer key — all 10 answers with a brief explanation each |
| 20 | Closing — 3 things to remember + reporting channels |

## Quiz

10 multiple-choice questions (4 options each) covering: what phishing is, OTP rules,
real vs fake domains, prize scams, urgency tricks, 2FA, unknown links, safe login,
first steps after clicking, and where to report. Correct answers:

1. B — 2. C — 3. A — 4. C — 5. B — 6. B — 7. C — 8. C — 9. B — 10. B

(Each answer is also explained on slides 16–19.)

## Reporting channels cited (verified)

- **FIA Cybercrime helpline: 1991**
- **NCCIA cybercrime helpline: 1799**
- **FIA complaint portal: complaint.fia.gov.pk** (also on the closing slide)

Verified against FIA's Cyber Crime Wing pages and reporting guides, Dec 2026.
The deck advises verifying any helpline number on fia.gov.pk before use, because
fraudsters publish fake helpline numbers.

## How to rebuild

```bash
~/workspace/codealpha/venv/bin/python build_deck.py
```

Build dependencies (all free / open source): `reportlab 5.1.3`,
`arabic-reshaper` + `python-bidi` (for correct Urdu letter-joining and
right-to-left order), and the `Noto Naskh Arabic` font from
`/usr/share/fonts/truetype/noto/`.

Design: navy (`#0F2A4A`) + gold (`#C9A227`) theme, 960 × 540 pt (16:9) slides.

## Verification done

- `pdfinfo`: 20 pages, 960 × 540 pt.
- `pdftotext`: 6,600+ Arabic-script characters extracted — Urdu text is present
  and searchable.
- Every page rendered to PNG (`pdftoppm`) and visually inspected: Urdu shaping is
  correct, no overlapping text, no missing glyphs. (During review, Latin words
  embedded in Urdu lines rendered as dots with the Urdu font, so all Latin text —
  domains, brand names, helpline portals — is drawn with a Latin font or reworded
  into Urdu; the deck was re-checked after that fix.)

## Notes / limits

- Nothing in this task was submitted to CodeAlpha, posted anywhere, or pushed to
  any GitHub repo — files are local only, as instructed.
- The example domains (e.g. `jazzcash-pk-login.com`, `bank-verify-pk.xyz`) are
  invented for teaching only; they are not real malicious links and were not
  visited or tested.
