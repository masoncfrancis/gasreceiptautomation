import os
import unittest

os.environ.setdefault("LUBELOGGER_URL", "https://lube-logger.example")
os.environ.setdefault("OIDC_ISSUER", "https://issuer.example")
os.environ.setdefault("OIDC_AUDIENCE", "gas-receipt-tests")
os.environ.setdefault("PUBLIC_OIDC_ISSUER", "https://issuer.example")
os.environ.setdefault("PUBLIC_OIDC_CLIENT_ID", "gas-receipt-tests")

from fastapi import HTTPException

from main import normalize_extracted_datetime, normalize_record_datetime


class DateTimeNormalizationTests(unittest.TestCase):
    def test_normalizes_supported_ai_formats(self):
        cases = {
            "09/19/2026 17:29": "2026-09-19 17:29",
            "09/19/26 5:29 PM": "2026-09-19 17:29",
            "2026-09-19T17:29:42": "2026-09-19 17:29",
        }

        for extracted, expected in cases.items():
            with self.subTest(extracted=extracted):
                self.assertEqual(normalize_extracted_datetime(extracted), expected)

    def test_returns_none_for_unparseable_ai_value(self):
        self.assertIsNone(
            normalize_extracted_datetime("19th September, late afternoon")
        )
        self.assertIsNone(normalize_extracted_datetime(None))

    def test_submission_datetime_is_normalized_or_rejected(self):
        self.assertEqual(
            normalize_record_datetime("09/19/2026 17:29"), "2026-09-19 17:29"
        )
        with self.assertRaises(HTTPException) as context:
            normalize_record_datetime("02/30/2026 17:29")
        self.assertEqual(context.exception.status_code, 400)


if __name__ == "__main__":
    unittest.main()
