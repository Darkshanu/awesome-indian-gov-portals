import json
import unittest
from pathlib import Path

from verify_portals import is_official_host, validate_dataset


class TestPortalsDataset(unittest.TestCase):
    def setUp(self) -> None:
        self.data_path = Path(__file__).resolve().parent.parent / "data" / "portals.json"
        self.dataset = json.loads(self.data_path.read_text(encoding="utf-8"))

    def test_real_dataset_is_valid(self) -> None:
        self.assertEqual(validate_dataset(self.dataset), [])
        self.assertGreaterEqual(len(self.dataset["portals"]), 20)

    def test_rejects_non_official_host(self) -> None:
        sample = {
            "portals": [
                {
                    "id": "bad",
                    "name": "Fake",
                    "name_hi": "नकली",
                    "category": "exams",
                    "scope": "central",
                    "url": "https://fake-example.com/",
                    "description": "Should fail host validation.",
                }
            ]
        }
        errors = validate_dataset(sample)
        self.assertTrue(any("not an official" in e for e in errors))

    def test_rejects_http_url(self) -> None:
        sample = {
            "portals": [
                {
                    "id": "insecure",
                    "name": "HTTP Only",
                    "name_hi": "असुरक्षित",
                    "category": "exams",
                    "scope": "central",
                    "url": "http://ssc.gov.in/",
                    "description": "Should fail HTTPS requirement.",
                }
            ]
        }
        errors = validate_dataset(sample)
        self.assertTrue(any("https://" in e for e in errors))

    def test_official_host_helper(self) -> None:
        self.assertTrue(is_official_host("pfms.nic.in"))
        self.assertTrue(is_official_host("cmkamal.up.gov.in"))
        self.assertTrue(is_official_host("www.ibps.in"))
        self.assertFalse(is_official_host("ssc-gov-in.fake.xyz"))


if __name__ == "__main__":
    unittest.main()
