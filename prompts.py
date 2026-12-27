"""Extraction prompt + schema for InvoiceSnap (single source of truth)."""

EXTRACTION_PROMPT = """Read this supplier invoice or receipt image and extract the data.
Reply with ONLY a JSON object, no markdown fences, no explanation, in exactly this shape:
{
  "vendor": "string or null",
  "invoice_no": "string or null",
  "date": "YYYY-MM-DD or null",
  "currency": "ISO code like USD, INR, CNY or null",
  "line_items": [
    {"description": "string", "qty": number, "unit_price": number, "amount": number}
  ],
  "subtotal": number or null,
  "tax": number or null,
  "shipping": number or null,
  "total": number or null
}
Rules:
- Copy numbers exactly as printed; do not compute or guess missing values, use null.
- If a value is unreadable, use null rather than inventing it.
- Keep line items in the order they appear."""

SCHEMA_KEYS = {
    "vendor", "invoice_no", "date", "currency", "line_items",
    "subtotal", "tax", "shipping", "total",
}
LINE_ITEM_KEYS = {"description", "qty", "unit_price", "amount"}
