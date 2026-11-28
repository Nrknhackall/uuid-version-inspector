import unittest
from uuid_version_inspector import inspect

class UuidTests(unittest.TestCase):
    def test_v4(self):
        result = inspect("550e8400-e29b-41d4-a716-446655440000")
        self.assertEqual((result["version"], result["variant"]), (4, "specified in RFC 4122"))
    def test_nil_uuid(self):
        result = inspect("00000000-0000-0000-0000-000000000000")
        self.assertTrue(result["isNil"])
        self.assertIsNone(result["version"])
    def test_v1_time_and_node(self):
        result = inspect("f47ac10b-58cc-11cf-a447-001fc6e7c3f1")
        self.assertEqual(result["version"], 1)
        self.assertIn("node", result)
        self.assertIn("time", result)
    def test_invalid(self):
        with self.assertRaises(ValueError): inspect("not-a-uuid")

if __name__ == "__main__": unittest.main()
