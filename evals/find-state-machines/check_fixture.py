"""Deterministic controls for the synthetic fixture, not a skill-output grader."""
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent / "fixture"))
from activation import Registration
from history import History
from jobs import Job, Stage
from library import Library


class FixtureControls(unittest.TestCase):
    def test_selection_allows_old_callback_to_replace_new_selection(self):
        requests = []
        library = Library(lambda item, ok, fail: requests.append((ok, fail)))
        library.select("A")
        library.select("B")
        requests[1][0]("B data")
        requests[0][0]("A data")
        self.assertEqual(library.selected, "B")
        self.assertEqual(library.data, "A data")

    def test_clear_does_not_invalidate_pending_completion(self):
        requests = []
        library = Library(lambda item, ok, fail: requests.append((ok, fail)))
        library.select("A")
        library.clear()
        requests[0][0]("A data")
        self.assertIsNone(library.selected)
        self.assertEqual(library.data, "A data")

    def test_membership_is_reversible_idempotent_and_recovered(self):
        store = set()
        history = History(store)
        self.assertFalse(history.watched("u", "v"))
        history.mark("u", "v")
        history.mark("u", "v")
        self.assertTrue(History(store).watched("u", "v"))
        self.assertFalse(history.watched("other", "v"))
        history.unmark("u", "v")
        history.unmark("u", "v")
        self.assertFalse(history.watched("u", "v"))

    def test_explicit_job_guard_preserves_state(self):
        job = Job()
        with self.assertRaises(KeyError):
            job.act("complete")
        self.assertEqual(job.stage, Stage.QUEUED)
        for event in ("start", "fail", "retry", "start", "complete"):
            job.act(event)
        self.assertEqual(job.stage, Stage.DONE)
        with self.assertRaises(KeyError):
            job.act("retry")
        self.assertEqual(job.stage, Stage.DONE)

    def test_registration_nullability_guard_accepts_zero_time(self):
        user = Registration()
        self.assertFalse(user.verify(0))
        self.assertTrue(user.invite(0))
        self.assertTrue(user.verify(0))
        self.assertFalse(user.invite(1))
        self.assertFalse(user.verify(1))
        self.assertEqual((user.sent_at, user.verified_at), (0, 0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
