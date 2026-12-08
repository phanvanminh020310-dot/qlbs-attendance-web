import math
import unittest

from security import is_authorized, validate_embedding, validate_image_base64


class SecurityTest(unittest.TestCase):
    def test_transition_mode_without_key(self):
        self.assertTrue(is_authorized(None, ""))

    def test_key_required_when_configured(self):
        self.assertFalse(is_authorized(None, "secret"))
        self.assertFalse(is_authorized("wrong", "secret"))
        self.assertTrue(is_authorized("secret", "secret"))

    def test_embedding_must_be_512_finite_values(self):
        self.assertEqual(len(validate_embedding([0.0] * 512)), 512)
        with self.assertRaises(ValueError):
            validate_embedding([0.0] * 511)
        with self.assertRaises(ValueError):
            validate_embedding([math.inf] + [0.0] * 511)

    def test_image_must_not_be_empty(self):
        with self.assertRaises(ValueError):
            validate_image_base64("")


if __name__ == "__main__":
    unittest.main()
