"""Pruebas sin conexión: reemplazan la API de Ashby por una de mentira."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import ashby  # noqa: E402


class AshbyTests(unittest.TestCase):
    def run_cli(self, argv, existing=()):
        calls = []

        def fake(endpoint, body=None):
            calls.append((endpoint, body))
            if endpoint == "candidate.search":
                return {"success": True, "results": list(existing)}
            return {"success": True, "results": {"id": "new-id"}}

        with mock.patch.object(ashby, "call", fake), contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return ashby.main(argv), calls

    ADD = ["add-candidate", "--name", "Ana", "--email", "a@example.com", "--job-id", "j",
           "--source-id", "s", "--credited-to", "u"]

    def test_dry_run_changes_nothing(self):
        code, calls = self.run_cli(self.ADD)
        self.assertEqual(code, 0)
        self.assertEqual([c[0] for c in calls], ["candidate.search"])

    def test_attribution_goes_on_candidate_and_application(self):
        code, calls = self.run_cli(self.ADD + ["--apply"])
        self.assertEqual(code, 0)
        for endpoint, body in calls[1:]:
            self.assertEqual((body["sourceId"], body["creditedToUserId"]), ("s", "u"), endpoint)
        self.assertEqual(calls[2][1]["candidateId"], "new-id")

    def test_duplicates_are_refused(self):
        code, calls = self.run_cli(self.ADD + ["--apply"], existing=[{"id": "x", "name": "Ana"}])
        self.assertEqual(code, 1)
        self.assertEqual(len(calls), 1)

    def test_campaign_never_starts_without_approval(self):
        code, calls = self.run_cli(["campaign-start", "--sequence-id", "q", "--apply"])
        self.assertEqual((code, calls), (1, []))

    def test_draft_is_never_started(self):
        _, calls = self.run_cli(["campaign-draft", "--candidate-id", "c", "--application-id", "a",
                                 "--template-id", "t", "--apply"])
        self.assertIs(calls[0][1]["start"], False)

    def test_feedback_uses_the_human_score(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
            json.dump({"notes": {"type": "PlainText", "value": "ok"}}, handle)
        self.addCleanup(os.unlink, handle.name)
        _, calls = self.run_cli(["feedback", "--form-id", "f", "--application-id", "a", "--interview-event-id", "e",
                                 "--user-id", "u", "--fields-file", handle.name, "--score-path", "rec",
                                 "--score", "3", "--apply"])
        self.assertIn({"path": "rec", "value": "3"}, calls[0][1]["feedbackForm"]["fieldSubmissions"])

    def test_job_specific_interviews_are_listed(self):
        with mock.patch.object(ashby, "list_all", return_value=[]) as list_all:
            ashby.main(["list", "interviews"])
        list_all.assert_called_once_with("interview.list", {"includeNonSharedInterviews": True})

    def test_schedules_are_limited_to_one_application(self):
        with mock.patch.object(ashby, "list_all", return_value=[]) as list_all, \
                contextlib.redirect_stdout(io.StringIO()):
            ashby.main(["schedules", "--application-id", "a"])
        list_all.assert_called_once_with("interviewSchedule.list", {"applicationId": "a"})

    def test_success_false_is_an_error(self):
        response = mock.MagicMock()
        response.__enter__.return_value = io.BytesIO(b'{"success": false, "errors": ["x"]}')
        with mock.patch.dict(os.environ, {"ASHBY_API_KEY": "k"}), \
                mock.patch("urllib.request.urlopen", return_value=response):
            with self.assertRaises(ashby.AshbyError):
                ashby.call("job.list")

    def test_key_is_only_sent_when_set_locally(self):
        for env, expected in (({}, False), ({"ASHBY_API_KEY": "k"}, True)):
            response = mock.MagicMock()
            response.__enter__.return_value = io.BytesIO(b'{"success": true}')
            with mock.patch.dict(os.environ, env, clear=True), \
                    mock.patch("urllib.request.urlopen", return_value=response) as urlopen:
                ashby.call("job.list")
            self.assertIs(urlopen.call_args[0][0].has_header("Authorization"), expected)
            self.assertIn("propel", urlopen.call_args[0][0].get_header("User-agent"))


if __name__ == "__main__":
    unittest.main()
