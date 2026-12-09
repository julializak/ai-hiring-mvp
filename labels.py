import json
from pathlib import Path

SAMPLE_PATH = Path(__file__).parent / "data" / "sample.json"


def load_sample():
    """Read data/sample.json and return it as a dict."""
    with open(SAMPLE_PATH, encoding="utf-8") as f:
        return json.load(f)


def get_labels(data, applicant_id):
    """Return the checklist labels for one applicant.

    Shape:
        {
          "labels": {item_key: [status, reason, [resume line ids]], ...},
          "extra":  [skills listed with nothing behind them, ...]
        }
    where status is "backed", "claimed" or "missing".

    For now this just returns the pre-made labels from sample.json.
    A real LLM call could replace it later, returning the same shape,
    and nothing else would need to change.
    """
    applicant = data["applicants"][applicant_id]
    return {"labels": applicant["labels"], "extra": applicant["extra"]}
