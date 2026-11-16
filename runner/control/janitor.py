"""Bounded cleanup for suspended or otherwise stale execution Jobs.

The janitor deliberately lists and deletes Job metadata only. It never lists
Secrets (Kubernetes Secret list responses include secret data). Per-case Secrets
are owned by their Job and are garbage-collected when the Job is deleted.
"""
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from typing import Any

STALE_AFTER_SECONDS = 180
EXECUTION_LABEL = "app.kubernetes.io/name=codivara-runner-execution"


def cleanup_stale_jobs(batch_api: Any, namespace: str, *, now: datetime | None = None,
                       stale_after_seconds: int = STALE_AFTER_SECONDS) -> int:
    """Delete execution Jobs older than the bounded execution lifecycle.

    Missing/unparseable timestamps are skipped safely. Kubernetes foreground
    deletion removes dependent Pods and the per-case Secret owner reference
    allows garbage collection without granting the janitor Secret list access.
    """
    if not isinstance(namespace, str) or not namespace.strip() or namespace != namespace.strip():
        raise ValueError("namespace must be a non-empty, trimmed namespace name")
    if stale_after_seconds < 60:
        raise ValueError("stale_after_seconds must be at least 60")
    instant = now or datetime.now(timezone.utc)
    if instant.tzinfo is None:
        instant = instant.replace(tzinfo=timezone.utc)
    else:
        instant = instant.astimezone(timezone.utc)
    cutoff = instant - timedelta(seconds=stale_after_seconds)
    jobs = batch_api.list_namespaced_job(namespace, label_selector=EXECUTION_LABEL)
    deleted = 0
    for job in getattr(jobs, "items", []) or []:
        metadata = getattr(job, "metadata", None)
        name = getattr(metadata, "name", None)
        created = getattr(metadata, "creation_timestamp", None)
        labels = getattr(metadata, "labels", None) or {}
        if not name or labels.get("app.kubernetes.io/name") != "codivara-runner-execution":
            continue
        if not isinstance(created, datetime):
            continue
        if created.tzinfo is None:
            created = created.replace(tzinfo=timezone.utc)
        if created >= cutoff:
            continue
        batch_api.delete_namespaced_job(
            name, namespace, propagation_policy="Foreground", grace_period_seconds=0
        )
        deleted += 1
    return deleted


def main() -> None:
    from kubernetes import client, config

    config.load_incluster_config()
    namespace = os.environ.get("RUNNER_JOBS_NAMESPACE", "codivara-runner-jobs")
    deleted = cleanup_stale_jobs(client.BatchV1Api(), namespace)
    print(f"Codivara runner janitor deleted {deleted} stale execution Job(s).", flush=True)


if __name__ == "__main__":
    main()
