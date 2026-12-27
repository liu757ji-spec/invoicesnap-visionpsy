"""Backends: mock (pipeline proof, no download) + Transformers (real VisionPsy2)."""
from __future__ import annotations

import json
import os

from prompts import EXTRACTION_PROMPT

# Mock answers keyed by sample filename. These mirror samples/ground_truth.json,
# with the blurry sample deliberately containing one misread digit so the
# validator's exception path is exercised. Mock output is NEVER presented as a
# real model result; RESULTS.md records real runs separately.
_MOCK = {
    "invoice-clean.png": {
        "vendor": "Lotus Candle Supply Co.", "invoice_no": "INV-1042",
        "date": "2026-12-18", "currency": "USD",
        "line_items": [
            {"description": "Soy wax flakes 10kg", "qty": 2, "unit_price": 38.50, "amount": 77.00},
            {"description": "Cotton wicks (100)", "qty": 3, "unit_price": 6.20, "amount": 18.60},
            {"description": "Amber jars 240ml (24)", "qty": 1, "unit_price": 21.40, "amount": 21.40},
        ],
        "subtotal": 117.00, "tax": 9.36, "shipping": 8.00, "total": 134.36,
    },
    "invoice-blurry.png": {  # total misread 134.36 -> 184.36 on purpose (mock)
        "vendor": "Lotus Candle Supply Co.", "invoice_no": "INV-1043",
        "date": "2026-12-19", "currency": "USD",
        "line_items": [
            {"description": "Fragrance oil cedar 500ml", "qty": 2, "unit_price": 14.75, "amount": 29.50},
            {"description": "Kraft boxes (50)", "qty": 2, "unit_price": 11.00, "amount": 22.00},
        ],
        "subtotal": 51.50, "tax": 4.12, "shipping": 6.50, "total": 112.12,
    },
    "invoice-confusing.png": {
        "vendor": "Meera Textiles", "invoice_no": None,
        "date": "2026-12-20", "currency": "INR",
        "line_items": [
            {"description": "Cotton tote blanks", "qty": 100, "unit_price": 85, "amount": 8500},
            {"description": "Screen print setup", "qty": 1, "unit_price": 1500, "amount": 1500},
        ],
        "subtotal": 10000, "tax": 500, "shipping": 0, "total": 10500,
    },
}


def mock_answer(image_path: str) -> str:
    name = os.path.basename(image_path)
    if name not in _MOCK:
        raise SystemExit(f"mock backend only knows the bundled samples, got {name}")
    return json.dumps(_MOCK[name])


def transformers_answer(image_path: str, model_id: str = "qvac/VisionPsy2-850M") -> str:
    """Real VisionPsy2 via stock Transformers (official reference path).

    Image goes before the question; enable_thinking=False, per the official
    example in github.com/tether-ai-research/qvac-visionpsy2.
    """
    import torch  # lazy: mock path must work with zero dependencies
    from PIL import Image
    from transformers import AutoModelForImageTextToText, AutoProcessor

    processor = AutoProcessor.from_pretrained(model_id)
    model = AutoModelForImageTextToText.from_pretrained(
        model_id, dtype=torch.bfloat16, device_map="auto")
    image = Image.open(image_path).convert("RGB")
    messages = [{"role": "user", "content": [
        {"type": "image", "image": image},
        {"type": "text", "text": EXTRACTION_PROMPT},
    ]}]
    inputs = processor.apply_chat_template(
        messages, add_generation_prompt=True, tokenize=True,
        return_dict=True, return_tensors="pt",
        enable_thinking=False).to(model.device)
    generated = model.generate(**inputs, max_new_tokens=1024)
    trimmed = generated[0][inputs["input_ids"].shape[1]:]
    return processor.decode(trimmed, skip_special_tokens=True)
