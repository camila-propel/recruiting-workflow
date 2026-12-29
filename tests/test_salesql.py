"""Pruebas sin conexión para la búsqueda de mails."""
import contextlib
import io
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import salesql  # noqa: E402

EMAILS = [{"email": "work@example.com", "type": "Work", "status": "Valid"},
          {"email": "old@example.com", "type": "Direct", "status": "Unverifiable"},
          {"email": "me@example.com", "type": "Direct", "status": "Valid"}]


class SalesQLTests(unittest.TestCase):
    def test_only_verified_personal_emails(self):
        self.assertEqual(salesql.personal_emails({"emails": EMAILS}), ["me@example.com"])
        self.assertEqual(salesql.personal_emails({"person": {"emails": EMAILS}}), ["me@example.com"])

    def test_person_not_found(self):
        self.assertEqual(salesql.personal_emails(None), [])

    def test_name_alone_is_not_enough(self):
        with mock.patch.object(salesql, "get") as get, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(salesql.main(["find", "--name", "Ana"]), 1)
        get.assert_not_called()


if __name__ == "__main__":
    unittest.main()
