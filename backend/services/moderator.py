import re
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

MODEL_NAME = "unitary/toxic-bert"

_tokenizer = None
_model = None
_device = None

PII_PATTERNS = {
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "PHONE": r"(?<!\d)(?:\+?\d{1,3}[-.\s]?)?(?:\d[-.\s]?){9,12}\d(?!\d)",
    "ID": r"\b(?:ID|IDENTIFICATION)\s*[:#-]\s*[A-Z0-9-]{5,20}\b",
}


def load_model():
    global _tokenizer, _model, _device

    if _model is None:
        _device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        _tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        _model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
        _model.to(_device)
        _model.eval()

    return _tokenizer, _model, _device


def detect_pii(text):
    return [
        pii_type
        for pii_type, pattern in PII_PATTERNS.items()
        if re.search(pattern, text, flags=re.IGNORECASE)
    ]


def redact_pii(text):
    sanitized = text
    for pii_type, pattern in PII_PATTERNS.items():
        sanitized = re.sub(
            pattern,
            f"[REDACTED_{pii_type}]",
            sanitized,
            flags=re.IGNORECASE,
        )
    return sanitized


def analyze_comment(comment):
    tokenizer, model, device = load_model()

    encoded = tokenizer(
        comment,
        return_tensors="pt",
        truncation=True,
        max_length=512,
    )
    encoded = {k: v.to(device) for k, v in encoded.items()}

    with torch.no_grad():
        logits = model(**encoded).logits

    probs = torch.sigmoid(logits)[0]
    return {
        model.config.id2label[idx]: float(prob.item())
        for idx, prob in enumerate(probs)
    }


def get_final_status(score):
    if score < 0.45:
        return "PUBLISHED"
    if score <= 0.75:
        return "HELD"
    return "BLOCKED"


def moderate_comment(comment):
    found_pii = detect_pii(comment)
    sanitized_text = redact_pii(comment)
    raw_scores = analyze_comment(sanitized_text)

    max_score = max(raw_scores.values())

    return {
        "sanitized_text": sanitized_text,
        "pii_detected": bool(found_pii),
        "pii_types": found_pii,
        "toxicity_scores": {label: round(val, 4) for label, val in raw_scores.items()},
        "max_score": round(max_score, 4),
        "status": get_final_status(max_score),
    }