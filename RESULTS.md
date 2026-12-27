# Results — InvoiceSnap (Track 01 · Everyday apps)

Model setup (fill from the real run): VisionPsy2-850M / 490M, backend
(Transformers / llama.cpp GGUF), device, prompt = `prompts.py:EXTRACTION_PROMPT`,
image-before-question, `enable_thinking=False`.

> Status: skeleton prepared 2026-12-26. The three examples below are filled
> during the hackathon window (11–17 Jan 2027) with verbatim model answers.
> Mock-backend output is never recorded here as a model result.

## Example 1 — clean invoice (`samples/invoice-clean.png`)
- Expected: vendor Lotus Candle Supply Co., total USD 134.36, 3 line items.
- Model answer (verbatim): _TBD real run_
- Final result / corrections: _TBD_

## Example 2 — blurry invoice (`samples/invoice-blurry.png`) ← tricky case
- Expected: total USD 62.12 (51.50 + 4.12 tax + 6.50 shipping).
- Model answer (verbatim): _TBD real run_
- Final result / corrections: validator must flag any total that does not equal
  subtotal+tax+shipping; human corrects the flagged field only.
- What we'd like Research to improve: _TBD from the real failure mode
  (e.g. digit confusion under blur, decimal placement)._

## Example 3 — confusing layout (`samples/invoice-confusing.png`)
- Expected: vendor Meera Textiles, total INR 10500, no invoice number,
  date 2026-12-20 (printed DD/MM/YYYY), GST 500, shipping 0.
- Model answer (verbatim): _TBD real run_
- Final result / corrections: _TBD_

## If all three work
What might still go wrong: handwritten totals, multi-page invoices, currencies
with no decimal subunit, tax-inclusive line items double-counted, rotated photos.
