import json
import re
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

def scale_is_consistent(amount, scale):
    fractional_digits = len(amount.split(".", 1)[1]) if "." in amount else 0
    return fractional_digits == scale


class ContractExampleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "docs/schemas/resultado.v1.schema.json").read_text())
        cls.example = json.loads((ROOT / "examples/resultado-sintetico.json").read_text())
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema)

    def test_schema_accepts_synthetic_success_and_rejects_invalid_envelopes(self):
        self.assertEqual(list(self.validator.iter_errors(self.example)), [])
        invalid = {**self.example, "status": "error"}
        self.assertTrue(list(self.validator.iter_errors(invalid)))
        invalid_money = {**self.example, "amount": {**self.example["amount"], "amount": 1234.56}}
        self.assertTrue(list(self.validator.iter_errors(invalid_money)))

    def test_synthetic_error_envelope_validates(self):
        error_result = {
            "contractVersion": "1.0",
            "requestId": "exemplo-sintetico-002",
            "status": "error",
            "error": {"code": "INVALID_INPUT", "message": "Entrada sintética inválida."},
        }
        self.assertEqual(list(self.validator.iter_errors(error_result)), [])

    def test_money_scale_matches_fractional_digits(self):
        self.assertTrue(scale_is_consistent(self.example["amount"]["amount"], self.example["amount"]["scale"]))
        self.assertFalse(scale_is_consistent("1.2", 0))
        self.assertFalse(scale_is_consistent("1.234", 2))

    def test_schema_declares_interoperable_contract(self):
        self.assertEqual(self.schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(self.schema["type"], "object")
        self.assertCountEqual(self.schema["required"], ["contractVersion", "requestId", "status"])
        self.assertEqual(len(self.schema["oneOf"]), 2)
        self.assertIn("money", self.schema["$defs"])
        self.assertIn("error", self.schema["$defs"])

    def test_synthetic_money_uses_exact_decimal_string_and_explicit_scale(self):
        amount = self.example["amount"]
        self.assertEqual(self.example["status"], "success")
        self.assertIsInstance(amount["amount"], str)
        self.assertRegex(amount["amount"], r"^-?[0-9]{1,18}(\.[0-9]{1,18})?$")
        self.assertNotIn("e", amount["amount"].lower())
        self.assertRegex(amount["currency"], r"^[A-Z]{3}$")
        self.assertGreaterEqual(amount["scale"], 0)

    def test_error_contract_is_stable_and_safe_in_shape(self):
        error_schema = self.schema["$defs"]["error"]
        self.assertIn("code", error_schema["required"])
        self.assertIn("message", error_schema["required"])
        self.assertNotIn("details", error_schema["properties"])
        self.assertFalse(error_schema["additionalProperties"])
        self.assertRegex("INVALID_INPUT", error_schema["properties"]["code"]["pattern"])

    def test_version_format(self):
        self.assertRegex(self.example["contractVersion"], re.compile(r"^[0-9]+\.[0-9]+$"))
        self.assertNotRegex("1.0.1", re.compile(r"^[0-9]+\.[0-9]+$"))


if __name__ == "__main__":
    unittest.main()
