import copy
import json
import unittest

from aol369 import MAX_BYTES, canonical, demo, seal, verify


class CapsuleTests(unittest.TestCase):
    def setUp(self):
        self.envelope = demo()
        self.payload = self.envelope["payload"]

    def test_round_trip(self):
        result = verify(canonical(self.envelope), self.envelope["digest"])
        self.assertTrue(result["integrity_verified"])
        self.assertTrue(result["expected_digest_matched"])
        for field in ("identity_authenticated", "evidence_verified",
                      "lineage_verified", "execution_authorized"):
            self.assertFalse(result[field])

    def test_deterministic(self):
        self.assertEqual(demo(), demo())
        self.assertEqual(seal(dict(reversed(list(self.payload.items())))),
                         self.envelope)

    def test_tampering(self):
        self.envelope["payload"]["summary"] = "changed"
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            verify(canonical(self.envelope))

    def test_wrong_expected_digest(self):
        with self.assertRaisesRegex(ValueError, "expected digest mismatch"):
            verify(canonical(self.envelope), "sha256:" + "0" * 64)

    def test_authority_denied(self):
        for key, value in (("authority", "ADMIN"), ("permissions", ["write"])):
            payload = dict(self.payload, **{key: value})
            with self.assertRaises(ValueError):
                seal(payload)

    def test_unexpected_fields(self):
        with self.assertRaises(ValueError):
            seal(dict(self.payload, execute=True))

    def test_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            verify(b'{"payload":{},"payload":{},"digest":""}')

    def test_bad_inputs(self):
        for raw in (b"", b"\xff", b"x" * (MAX_BYTES + 1), b'{"x":NaN}',
                    b"[" * 2000 + b"]" * 2000):
            with self.subTest(size=len(raw)), self.assertRaises(ValueError):
                verify(raw)

    def test_invalid_payload(self):
        for key, value in (("agent", " "), ("project", 123),
                           ("summary", "x\n"),
                           ("summary", "\ud800"),
                           ("next_steps", ["x"] * 33),
                           ("predecessor", "unknown"),
                           ("evidence", [{"label": "x", "digest": "bad"}])):
            with self.subTest(key=key), self.assertRaises(ValueError):
                seal(dict(self.payload, **{key: value}))

    def test_duplicate_evidence(self):
        payload = copy.deepcopy(self.payload)
        payload["evidence"] *= 2
        with self.assertRaisesRegex(ValueError, "duplicate evidence"):
            seal(payload)

    def test_predecessor_does_not_prove_lineage(self):
        payload = dict(self.payload, predecessor=self.envelope["digest"])
        result = verify(canonical(seal(payload)))
        self.assertFalse(result["lineage_verified"])

    def test_seal_detaches_input(self):
        result = seal(self.payload)
        self.payload["next_steps"].append("changed")
        self.assertNotEqual(result["payload"], self.payload)

    def test_pretty_json(self):
        self.assertTrue(verify(json.dumps(self.envelope, indent=2).encode())
                        ["integrity_verified"])
