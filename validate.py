"""Deterministic validation: the model reads, code checks the money."""
from __future__ import annotations

import json
import re
from datetime import date

from prompts import LINE_ITEM_KEYS, SCHEMA_KEYS

TOL = 0.01  # one cent


def parse_model_answer(text: str) -> dict:
    """Extract the JSON object from a raw model answer (fences tolerated)."""
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.MULTILINE).strip()
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise ValueError("no JSON object in model answer")
    return json.loads(text[start:end + 1])


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate(data: dict) -> list[str]:
    """Return a list of exception strings; empty means the row is ledger-ready."""
    problems: list[str] = []
    if not isinstance(data, dict):
        return ["answer is not a JSON object"]
    missing = SCHEMA_KEYS - data.keys()
    if missing:
        problems.append(f"missing keys: {sorted(missing)}")

    items = data.get("line_items")
    if not isinstance(items, list) or not items:
        problems.append("line_items missing or empty")
        items = []
    items_sum = 0.0
    for i, it in enumerate(items):
        if not isinstance(it, dict) or not LINE_ITEM_KEYS <= it.keys():
            problems.append(f"line_items[{i}] malformed")
            continue
        if _num(it.get("qty")) and _num(it.get("unit_price")) and _num(it.get("amount")):
            if abs(it["qty"] * it["unit_price"] - it["amount"]) > TOL:
                problems.append(
                    f"line_items[{i}] qty*unit_price={it['qty'] * it['unit_price']:.2f} "
                    f"!= amount {it['amount']:.2f}")
            items_sum += it["amount"]
        else:
            problems.append(f"line_items[{i}] has non-numeric qty/price/amount")

    subtotal, tax, shipping, total = (data.get(k) for k in
                                      ("subtotal", "tax", "shipping", "total"))
    if items and _num(subtotal) and abs(items_sum - subtotal) > TOL:
        problems.append(f"line items sum {items_sum:.2f} != subtotal {subtotal:.2f}")
    if _num(subtotal) and _num(total):
        computed = subtotal + (tax if _num(tax) else 0) + (shipping if _num(shipping) else 0)
        if abs(computed - total) > TOL:
            problems.append(
                f"subtotal+tax+shipping={computed:.2f} != total {total:.2f} "
                f"(difference {computed - total:+.2f})")
    if total is None:
        problems.append("total is null (unreadable?) - needs human entry")

    d = data.get("date")
    if d is not None:
        try:
            parsed = date.fromisoformat(d)
            if parsed.year < 2000 or parsed > date.today():
                problems.append(f"date {d} looks wrong")
        except (ValueError, TypeError):
            problems.append(f"date {d!r} is not YYYY-MM-DD")
    if not data.get("vendor"):
        problems.append("vendor missing")
    return problems


def ledger_row(data: dict) -> dict:
    """Flatten a validated extraction into one profit-ledger CSV row."""
    return {
        "date": data.get("date") or "",
        "vendor": data.get("vendor") or "",
        "invoice_no": data.get("invoice_no") or "",
        "currency": data.get("currency") or "",
        "items": len(data.get("line_items") or []),
        "subtotal": data.get("subtotal"),
        "tax": data.get("tax"),
        "shipping": data.get("shipping"),
        "total": data.get("total"),
    }
