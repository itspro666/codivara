from __future__ import annotations

import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import Mock

from runner.control.janitor import EXECUTION_LABEL, cleanup_stale_jobs


class RunnerJanitorTests(unittest.TestCase):
    def test_deletes_only_managed_jobs_older_than_the_cutoff(self):
        now = datetime(2026, 11, 15, 3, 0, tzinfo=timezone.utc)
        old = now - timedelta(minutes=4)
        fresh = now - timedelta(minutes=1)
        batch = Mock()
        batch.list_namespaced_job.return_value = SimpleNamespace(items=[
            SimpleNamespace(metadata=SimpleNamespace(
                name="codivara-exec-old", creation_timestamp=old,
                labels={"app.kubernetes.io/name": "codivara-runner-execution"})),
            SimpleNamespace(metadata=SimpleNamespace(
                name="codivara-exec-fresh", creation_timestamp=fresh,
                labels={"app.kubernetes.io/name": "codivara-runner-execution"})),
            SimpleNamespace(metadata=SimpleNamespace(
                name="unrelated-job", creation_timestamp=old,
                labels={"app.kubernetes.io/name": "other-app"})),
            SimpleNamespace(metadata=SimpleNamespace(
                name="missing-timestamp", creation_timestamp=None,
                labels={"app.kubernetes.io/name": "codivara-runner-execution"})),
        ])

        deleted = cleanup_stale_jobs(batch, "codivara-runner-jobs", now=now)

        self.assertEqual(deleted, 1)
        batch.list_namespaced_job.assert_called_once_with(
            "codivara-runner-jobs", label_selector=EXECUTION_LABEL)
        batch.delete_namespaced_job.assert_called_once_with(
            "codivara-exec-old", "codivara-runner-jobs",
            propagation_policy="Foreground", grace_period_seconds=0)

    def test_normalizes_naive_timestamps_to_utc(self):
        now = datetime(2026, 11, 15, 3, 0)
        old = now - timedelta(minutes=5)
        batch = Mock()
        batch.list_namespaced_job.return_value = SimpleNamespace(items=[
            SimpleNamespace(metadata=SimpleNamespace(
                name="codivara-exec-old", creation_timestamp=old,
                labels={"app.kubernetes.io/name": "codivara-runner-execution"}))
        ])
        self.assertEqual(cleanup_stale_jobs(batch, "codivara-runner-jobs", now=now), 1)

    def test_rejects_an_unsafe_short_cleanup_window(self):
        batch = Mock()
        with self.assertRaises(ValueError):
            cleanup_stale_jobs(batch, "codivara-runner-jobs", stale_after_seconds=1)
        batch.list_namespaced_job.assert_not_called()

    def test_does_not_delete_jobs_at_the_staleness_boundary(self):
        now = datetime(2026, 11, 15, 3, 0, tzinfo=timezone.utc)
        at_boundary = now - timedelta(seconds=180)
        batch = Mock()
        batch.list_namespaced_job.return_value = SimpleNamespace(items=[
            SimpleNamespace(metadata=SimpleNamespace(
                name="codivara-exec-boundary", creation_timestamp=at_boundary,
                labels={"app.kubernetes.io/name": "codivara-runner-execution"}))
        ])
        self.assertEqual(cleanup_stale_jobs(batch, "codivara-runner-jobs", now=now), 0)
        batch.delete_namespaced_job.assert_not_called()

    def test_rejects_empty_namespace_before_listing_jobs(self):
        batch = Mock()
        with self.assertRaises(ValueError):
            cleanup_stale_jobs(batch, "", now=datetime(2026, 11, 15, 3, 0, tzinfo=timezone.utc))
        batch.list_namespaced_job.assert_not_called()

    def test_kubernetes_list_failure_is_propagated_for_cronjob_retry(self):
        batch = Mock()
        batch.list_namespaced_job.side_effect = RuntimeError("Kubernetes API unavailable")
        with self.assertRaisesRegex(RuntimeError, "Kubernetes API unavailable"):
            cleanup_stale_jobs(batch, "codivara-runner-jobs", now=datetime(2026, 11, 15, 3, 0, tzinfo=timezone.utc))
        batch.delete_namespaced_job.assert_not_called()

if __name__ == "__main__":
    unittest.main()
