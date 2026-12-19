#!/usr/bin/env python3
"""Prevent quiz analytics event payloads from being written to application logs."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CONSUMER = (ROOT / "backend/src/main/java/com/backendatlas/learning/KafkaQuizEventConsumer.java").read_text(encoding="utf-8")
EVENT = (ROOT / "backend/src/main/java/com/backendatlas/learning/QuizCompletedEvent.java").read_text(encoding="utf-8")
PUBLISHER = (ROOT / "backend/src/main/java/com/backendatlas/learning/KafkaQuizEventPublisher.java").read_text(encoding="utf-8")

checks = {
    "quiz analytics event includes user-identifying and activity fields": all(
        field in EVENT for field in ("Long userId", "Long attemptId", "Long topicId", "scorePercent")
    ),
    "Kafka consumer does not interpolate the raw event payload into logs": "log.info(\"Analytics consumer received quiz completion event\");" in CONSUMER
        and "eventJson);" not in CONSUMER and "eventJson," not in CONSUMER,
    "Kafka consumer retains its explicit feature flag": '@ConditionalOnProperty(prefix="app.kafka", name="enabled", havingValue="true")' in CONSUMER,
    # The current implementation uses a transactional outbox: the quiz event is
    # serialized before it is stored, and this publisher sends the stored payload.
    # Keep the older direct-publisher shape accepted for historical branches too.
    "publisher transports serialized events without logging serialized payloads": (
        ("mapper.writeValueAsString(event)" in PUBLISHER
         and "log.error(\"Kafka publish failed for quiz attempt {}\", event.attemptId(), failure);" in PUBLISHER)
        or ("event.getPayload()" in PUBLISHER and "log.warn(\"Kafka outbox delivery failed for event {}; retry scheduled (attempt {})\"" in PUBLISHER)
    ) and "log.error(\"Kafka publish failed: {}\", json" not in PUBLISHER,
}
failed = [name for name, passed in checks.items() if not passed]
for name, passed in checks.items():
    print(("PASS" if passed else "FAIL") + " — " + name)
print(f"\nKafka event log privacy contracts: {len(checks)-len(failed)}/{len(checks)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; production log retention/access controls require separate operational verification.")
