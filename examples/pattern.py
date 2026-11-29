#!/usr/bin/env python3
"""Flatten a social post fixture into a timestamped record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"id":"123","date":"2026-03-04T05:06:07Z","content":"hello","author":"alice"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"id": data.get("id", ""), "created_at": data.get("date", ""), "text": data.get("content", ""), "author": data.get("author", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
