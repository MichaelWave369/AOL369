"""AOL369 portable continuity capsules (R0.1)."""
from __future__ import annotations

import hashlib
import json
import re

SCHEMA = "aol369.continuity.v1"
MAX_BYTES = 64 * 1024
DIGEST = re.compile(r"sha256:[0-9a-f]{64}", re.ASCII)


def _fields(value, names):
    if type(value) is not dict or set(value) != set(names):
        raise ValueError("unexpected fields")


def _text(value, limit):
    if (type(value) is not str or not 1 <= len(value) <= limit
            or not value.strip()
            or any(ord(c) < 32 or 127 <= ord(c) <= 159
                   or 0xD800 <= ord(c) <= 0xDFFF for c in value)):
        raise ValueError("invalid text")


def _digest(value):
    if type(value) is not str or DIGEST.fullmatch(value) is None:
        raise ValueError("invalid digest")


def _list(value, limit):
    if type(value) is not list or len(value) > limit:
        raise ValueError("invalid list")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("utf-8")


def content_digest(raw):
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def validate_payload(payload):
    _fields(payload, ("schema", "agent", "project", "summary", "next_steps",
                      "evidence", "predecessor", "authority", "permissions"))
    if payload["schema"] != SCHEMA or payload["authority"] != "NONE":
        raise ValueError("schema or authority")
    if type(payload["permissions"]) is not list or payload["permissions"]:
        raise ValueError("permissions forbidden")
    for name in ("agent", "project"):
        _text(payload[name], 128)
    _text(payload["summary"], 4096)
    _list(payload["next_steps"], 32)
    for item in payload["next_steps"]:
        _text(item, 512)
    _list(payload["evidence"], 64)
    seen = set()
    for item in payload["evidence"]:
        _fields(item, ("label", "digest"))
        _text(item["label"], 128)
        _digest(item["digest"])
        if item["label"] in seen:
            raise ValueError("duplicate evidence label")
        seen.add(item["label"])
    if payload["predecessor"] is not None:
        _digest(payload["predecessor"])


def seal(payload):
    validate_payload(payload)
    raw = canonical(payload)
    envelope = {"payload": json.loads(raw), "digest": content_digest(raw)}
    if len(canonical(envelope)) > MAX_BYTES:
        raise ValueError("capsule too large")
    return envelope


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def _reject(_):
    raise ValueError("nonfinite number")


def verify(raw, expected=None):
    if type(raw) is not bytes or not 1 <= len(raw) <= MAX_BYTES:
        raise ValueError("capsule size")
    try:
        obj = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique,
                         parse_constant=_reject)
    except (UnicodeError, RecursionError) as exc:
        raise ValueError("invalid capsule encoding or nesting") from exc
    _fields(obj, ("payload", "digest"))
    _digest(obj["digest"])
    rebuilt = seal(obj["payload"])
    if obj["digest"] != rebuilt["digest"]:
        raise ValueError("digest mismatch")
    if expected is not None:
        _digest(expected)
        if expected != obj["digest"]:
            raise ValueError("expected digest mismatch")
    return {
        "digest": obj["digest"], "payload": rebuilt["payload"],
        "integrity_verified": True, "expected_digest_matched": expected is not None,
        "identity_authenticated": False, "evidence_verified": False,
        "lineage_verified": False, "execution_authorized": False,
    }


def demo():
    return seal({
        "schema": SCHEMA, "agent": "demo-agent", "project": "AOL369",
        "summary": "Synthetic handoff example. No external work asserted.",
        "next_steps": ["Review the continuity contract"],
        "evidence": [{"label": "synthetic example",
                      "digest": content_digest(b"example")}],
        "predecessor": None, "authority": "NONE", "permissions": [],
    })
